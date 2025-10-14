#!/usr/bin/env python3
"""
Sample Spark ETL job for Airflow orchestration
This script demonstrates a simple Spark ETL process that could be orchestrated by Airflow
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as spark_sum

def main():
    """Main Spark ETL process"""
    print("=" * 50)
    print("Starting Spark ETL Process")
    print("=" * 50)
    
    # Initialize Spark session
    spark = SparkSession.builder \
        .appName("SupplyChainETL") \
        .master("local[*]") \
        .getOrCreate()
    
    try:
        # In a real scenario, this would read from Kafka, HDFS, or other sources
        # For demonstration, we'll create sample data
        sample_data = [
            ("INV001", "WH001", "PROD001", 100, 10.50),
            ("INV002", "WH001", "PROD002", 200, 25.75),
            ("INV003", "WH002", "PROD001", 150, 10.50),
            ("INV004", "WH002", "PROD003", 75, 30.00),
            ("INV005", "WH001", "PROD004", 300, 5.25)
        ]
        
        columns = ["inventory_id", "warehouse_id", "product_id", "quantity", "unit_price"]
        df = spark.createDataFrame(sample_data, columns)
        
        print("Sample data created:")
        df.show()
        
        # Transform: Calculate total value
        df_with_value = df.withColumn("total_value", col("quantity") * col("unit_price"))
        
        # Aggregate: Sum quantities by warehouse
        warehouse_summary = df_with_value.groupBy("warehouse_id") \
            .agg(
                spark_sum("quantity").alias("total_quantity"),
                spark_sum("total_value").alias("total_value")
            )
        
        print("Warehouse summary:")
        warehouse_summary.show()
        
        # In a real scenario, this would write to a database or data warehouse
        print("Data processed successfully!")
        
    except Exception as e:
        print(f"Error in Spark ETL process: {str(e)}")
        raise
    
    finally:
        # Stop Spark session
        spark.stop()
    
    print("=" * 50)
    print("Spark ETL Process Completed")
    print("=" * 50)

if __name__ == "__main__":
    main()