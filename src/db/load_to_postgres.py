"""
Bulk load JSON data into PostgreSQL tables for supply chain optimization project
"""

import os
import json
import yaml
from pathlib import Path
import psycopg2
from psycopg2.extras import execute_values

# Load config
with open("config/config.yaml") as f:
    CONFIG = yaml.safe_load(f)

DATA_DIR = Path("data/raw")

pg_params = {
    "host": os.environ.get("POSTGRES_HOST", "localhost"),
    "port": int(os.environ.get("POSTGRES_PORT", "5432")),
    "dbname": os.environ.get("POSTGRES_DB", "supply_chain"),
    "user": os.environ.get("POSTGRES_USER", "postgres"),
    "password": os.environ.get("POSTGRES_PASSWORD", "postgres"),
}

def create_tables():
    """Create tables in PostgreSQL database"""
    conn = psycopg2.connect(**pg_params)
    cursor = conn.cursor()
    
    # Drop tables if they exist
    tables = [
        "delivery_events",
        "iot_sensor_data",
        "inventory_movements",
        "sales_transactions",
        "suppliers",
        "warehouses",
        "products"
    ]
    
    for table in tables:
        cursor.execute(f"DROP TABLE IF EXISTS {table} CASCADE")
    
    # Read schema file
    schema_path = Path("src/db/schema.sql")
    with open(schema_path, 'r') as f:
        schema_sql = f.read()
    
    # Execute schema SQL
    cursor.execute(schema_sql)
    conn.commit()
    
    cursor.close()
    conn.close()
    print("✓ Created database tables")

def load_table(table_name, file_name, columns):
    rpath = DATA_DIR / file_name
    with open(rpath, 'r') as f:
        data = json.load(f)

    conn = psycopg2.connect(**pg_params)
    cursor = conn.cursor()
    values = [[item.get(col) for col in columns] for item in data]
    sql = f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES %s ON CONFLICT DO NOTHING"
    execute_values(cursor, sql, values)
    conn.commit()
    cursor.close()
    conn.close()
    print(f"✓ Loaded {len(data)} records into {table_name}")

if __name__ == "__main__":
    # First create tables
    create_tables()
    
    # Then load data
    # Product, supplier, warehouse
    load_table(
        "products",
        "products.json",
        ["product_id", "name", "category", "price", "supplier_id"]
    )
    load_table(
        "warehouses",
        "warehouses.json",
        ["warehouse_id", "city", "state", "capacity"]
    )
    load_table(
        "suppliers",
        "suppliers.json",
        ["supplier_id", "name", "contact", "reliability", "lead_time_days"]
    )
    load_table(
        "sales_transactions",
        "sales_transactions.json",
        ["transaction_id", "timestamp", "product_id", "warehouse_id", "quantity", "price"]
    )
    load_table(
        "inventory_movements",
        "inventory_movements.json",
        ["event_id", "timestamp", "product_id", "warehouse_id", "movement_type", "quantity"]
    )
    load_table(
        "iot_sensor_data",
        "iot_sensor_data.json",
        ["record_id", "timestamp", "warehouse_id", "sensor_type", "value"]
    )
    load_table(
        "delivery_events",
        "delivery_events.json",
        ["delivery_id", "timestamp", "shipment_id", "vehicle_id", "warehouse_id", "status", "latitude", "longitude"]
    )