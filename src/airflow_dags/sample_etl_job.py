#!/usr/bin/env python3
"""
Sample ETL job for Airflow orchestration
This script demonstrates a simple ETL process that could be orchestrated by Airflow
"""

import pandas as pd
import psycopg2
import os
from datetime import datetime

def extract_data():
    """Extract data from source (simulated)"""
    print("Extracting data...")
    # In a real scenario, this would connect to a data source
    # For now, we'll simulate with sample data
    data = {
        'id': [1, 2, 3, 4, 5],
        'name': ['Product A', 'Product B', 'Product C', 'Product D', 'Product E'],
        'quantity': [100, 200, 150, 300, 75],
        'price': [10.99, 25.50, 15.75, 30.00, 8.25]
    }
    df = pd.DataFrame(data)
    print(f"Extracted {len(df)} records")
    return df

def transform_data(df):
    """Transform the data"""
    print("Transforming data...")
    # Add a total value column
    df['total_value'] = df['quantity'] * df['price']
    
    # Add timestamp
    df['processed_at'] = datetime.now()
    
    print(f"Transformed data: {len(df)} records with {len(df.columns)} columns")
    return df

def load_data(df):
    """Load data to destination (simulated)"""
    print("Loading data...")
    # In a real scenario, this would load to a database or data warehouse
    # For now, we'll just print the results
    print("Data loaded successfully:")
    print(df.to_string(index=False))
    return True

def main():
    """Main ETL process"""
    print("=" * 50)
    print("Starting ETL Process")
    print("=" * 50)
    
    # Extract
    data = extract_data()
    
    # Transform
    transformed_data = transform_data(data)
    
    # Load
    success = load_data(transformed_data)
    
    if success:
        print("=" * 50)
        print("ETL Process Completed Successfully")
        print("=" * 50)
    else:
        print("=" * 50)
        print("ETL Process Failed")
        print("=" * 50)

if __name__ == "__main__":
    main()