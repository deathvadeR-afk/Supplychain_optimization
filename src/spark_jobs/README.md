# Spark Streaming Jobs for Supply Chain Optimization

This directory contains Apache Spark streaming jobs that process real-time data from Kafka topics and persist aggregated results to PostgreSQL.

## Overview

Four streaming jobs process different types of supply chain data:

1. **Inventory Movements** - Tracks warehouse inventory changes
2. **Sales Transactions** - Processes sales data
3. **IoT Sensor Data** - Handles sensor readings from warehouses
4. **Delivery Events** - Monitors delivery status updates

## Files

### Main Spark Jobs
- [consume_inventory_stream.py](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/consume_inventory_stream.py) - Processes inventory movements
- [consume_sales_stream.py](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/consume_sales_stream.py) - Processes sales transactions
- [consume_iot_stream.py](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/consume_iot_stream.py) - Processes IoT sensor data
- [consume_delivery_stream.py](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/consume_delivery_stream.py) - Processes delivery events

### Utility Scripts
- [run_all_jobs.py](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/run_all_jobs.py) - Run all Spark jobs simultaneously
- [test_configurations.py](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/test_configurations.py) - Verify configurations
- [spark_config.ps1](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/spark_config.ps1) - PowerShell script to set Java options

### Windows Batch Files
- [run_inventory_job_with_java14.bat](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/run_inventory_job_with_java14.bat) - Run inventory job with Java 14
- [run_sales_job_with_java14.bat](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/run_sales_job_with_java14.bat) - Run sales job with Java 14
- [run_iot_job_with_java14.bat](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/run_iot_job_with_java14.bat) - Run IoT job with Java 14
- [run_delivery_job_with_java14.bat](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/run_delivery_job_with_java14.bat) - Run delivery job with Java 14

### Documentation
- [RUNNING_GUIDE.md](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/RUNNING_GUIDE.md) - Detailed instructions for running jobs
- [SOLUTION_SUMMARY.md](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/SOLUTION_SUMMARY.md) - Summary of implemented solution

## Prerequisites

1. Java 14 or 17 (Java 25+ has compatibility issues)
2. Python 3.8+
3. Running Kafka and PostgreSQL services
4. Required Python packages:
   ```
   pip install pyspark kafka-python psycopg2-binary
   ```

## Quick Start

1. Ensure Kafka and PostgreSQL are running:
   ```bash
   # From project root
   docker-compose -f docker/docker-compose.yml up -d
   ```

2. Run individual jobs:
   ```bash
   # Windows (using batch files)
   run_inventory_job_with_java14.bat
   
   # Or manually set environment and run
   python consume_inventory_stream.py
   ```

3. Or run all jobs simultaneously:
   ```bash
   python run_all_jobs.py
   ```

## Configuration

The jobs are configured to connect to services using `host.docker.internal`:
- Kafka: `host.docker.internal:9092`
- PostgreSQL: `host.docker.internal:5432`

Environment variables can be used to override these defaults:
- `POSTGRES_HOST`
- `POSTGRES_PORT`
- `POSTGRES_DB`
- `POSTGRES_USER`
- `POSTGRES_PASSWORD`

## Data Flow

1. Jobs consume JSON data from Kafka topics
2. Data is parsed and processed using Spark Structured Streaming
3. Aggregations are computed (e.g., sum, average, count)
4. Results are written to PostgreSQL tables every 30 seconds

## PostgreSQL Tables

- `inventory_stream_aggregates` - Inventory movement aggregations
- `sales_stream_aggregates` - Sales transaction aggregations
- `iot_stream_aggregates` - IoT sensor data aggregations
- `delivery_stream_aggregates` - Delivery event aggregations

## Troubleshooting

See [RUNNING_GUIDE.md](file:///E:/Codecademy/Data_engineering/supply-chain-optimization/src/spark_jobs/RUNNING_GUIDE.md) for detailed troubleshooting information.

## License

This project is part of the Codecademy Data Engineering curriculum.