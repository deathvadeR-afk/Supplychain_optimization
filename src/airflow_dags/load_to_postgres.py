#!/usr/bin/env python3
"""
Sample data loader script for Airflow orchestration
This script demonstrates loading data to PostgreSQL that could be orchestrated by Airflow
"""

import psycopg2
import os
from datetime import datetime

def connect_to_postgres():
    """Connect to PostgreSQL database"""
    try:
        conn = psycopg2.connect(
            host="postgres",  # This will work within Docker network
            database="supply_chain",
            user="postgres",
            password="postgres"
        )
        return conn
    except Exception as e:
        print(f"Error connecting to PostgreSQL: {str(e)}")
        raise

def create_sample_table(conn):
    """Create a sample table if it doesn't exist"""
    try:
        cursor = conn.cursor()
        
        create_table_query = """
        CREATE TABLE IF NOT EXISTS sample_inventory (
            id SERIAL PRIMARY KEY,
            product_id VARCHAR(50),
            warehouse_id VARCHAR(50),
            quantity INTEGER,
            last_updated TIMESTAMP
        );
        """
        
        cursor.execute(create_table_query)
        conn.commit()
        print("Sample table created or already exists")
        
    except Exception as e:
        print(f"Error creating table: {str(e)}")
        conn.rollback()
        raise
    finally:
        cursor.close()

def load_sample_data(conn):
    """Load sample data into the table"""
    try:
        cursor = conn.cursor()
        
        # Sample data
        sample_data = [
            ('PROD001', 'WH001', 100, datetime.now()),
            ('PROD002', 'WH001', 200, datetime.now()),
            ('PROD003', 'WH002', 150, datetime.now()),
            ('PROD004', 'WH002', 75, datetime.now()),
            ('PROD005', 'WH001', 300, datetime.now())
        ]
        
        insert_query = """
        INSERT INTO sample_inventory (product_id, warehouse_id, quantity, last_updated)
        VALUES (%s, %s, %s, %s);
        """
        
        cursor.executemany(insert_query, sample_data)
        conn.commit()
        print(f"Loaded {len(sample_data)} records into sample_inventory table")
        
    except Exception as e:
        print(f"Error loading data: {str(e)}")
        conn.rollback()
        raise
    finally:
        cursor.close()

def main():
    """Main data loading process"""
    print("=" * 50)
    print("Starting Data Load Process")
    print("=" * 50)
    
    try:
        # Connect to PostgreSQL
        conn = connect_to_postgres()
        print("Connected to PostgreSQL successfully")
        
        # Create sample table
        create_sample_table(conn)
        
        # Load sample data
        load_sample_data(conn)
        
        # Close connection
        conn.close()
        print("Database connection closed")
        
        print("=" * 50)
        print("Data Load Process Completed Successfully")
        print("=" * 50)
        
    except Exception as e:
        print(f"Error in data loading process: {str(e)}")
        raise

if __name__ == "__main__":
    main()