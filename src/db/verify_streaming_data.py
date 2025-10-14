"""
Verification script to check if data is being written to PostgreSQL tables
"""

import os
import psycopg2
from psycopg2 import sql

# Read DB credentials from env
POSTGRES_HOST = os.getenv('POSTGRES_HOST', 'localhost')
POSTGRES_PORT = os.getenv('POSTGRES_PORT', '5432')
POSTGRES_DB = os.getenv('POSTGRES_DB', 'supply_chain')
POSTGRES_USER = os.getenv('POSTGRES_USER', 'postgres')
POSTGRES_PASSWORD = os.getenv('POSTGRES_PASSWORD', 'postgres')

def check_table_data(table_name):
    """Check if a table has data and display a sample"""
    try:
        # Connect to PostgreSQL
        conn = psycopg2.connect(
            host=POSTGRES_HOST,
            port=POSTGRES_PORT,
            database=POSTGRES_DB,
            user=POSTGRES_USER,
            password=POSTGRES_PASSWORD
        )
        cursor = conn.cursor()
        
        # Check if table exists
        cursor.execute("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_name = %s
            );
        """, (table_name,))
        
        table_exists = cursor.fetchone()[0]
        
        if not table_exists:
            print(f"Table {table_name} does not exist")
            return
        
        # Count rows in table
        cursor.execute(sql.SQL("SELECT COUNT(*) FROM {}").format(sql.Identifier(table_name)))
        row_count = cursor.fetchone()[0]
        
        print(f"Table {table_name}: {row_count} rows")
        
        # Show sample data if table has rows
        if row_count > 0:
            cursor.execute(sql.SQL("SELECT * FROM {} LIMIT 5").format(sql.Identifier(table_name)))
            rows = cursor.fetchall()
            
            # Get column names
            cursor.execute(sql.SQL("""
                SELECT column_name 
                FROM information_schema.columns 
                WHERE table_name = %s
                ORDER BY ordinal_position
            """), (table_name,))
            columns = [col[0] for col in cursor.fetchall()]
            
            print(f"Sample data from {table_name}:")
            print(" | ".join(columns))
            print("-" * (len(" | ".join(columns)) + 10))
            for row in rows:
                print(" | ".join(str(val) for val in row))
            print()
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"Error checking table {table_name}: {e}")

if __name__ == "__main__":
    tables = [
        "inventory_stream_aggregates",
        "sales_stream_aggregates", 
        "iot_stream_aggregates",
        "delivery_stream_aggregates"
    ]
    
    print("Checking PostgreSQL tables for streaming data...")
    print("=" * 50)
    
    for table in tables:
        check_table_data(table)