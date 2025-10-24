# Supply Chain Optimization System

A comprehensive real-time data engineering platform for supply chain analytics and optimization. This system implements a modern data pipeline architecture that handles streaming data from various sources, processes it in real-time using Apache Spark, orchestrates workflows with Apache Airflow, and stores processed data in PostgreSQL for analysis.

## Project Overview

This project demonstrates a complete end-to-end data engineering solution for supply chain optimization with the following capabilities:

- Real-time data ingestion from multiple sources (sales, inventory, IoT sensors, deliveries)
- Stream processing with Apache Spark Structured Streaming
- Workflow orchestration with Apache Airflow
- Data storage and querying with PostgreSQL
- Data quality validation
- Scalable microservices architecture using Docker

## Architecture

The system follows a modern Lambda/Lambda architecture pattern with the following components:

1. **Data Generation Layer**
   - Synthetic data generators for products, warehouses, suppliers
   - Realistic transaction and event simulation

2. **Ingestion Layer**
   - Apache Kafka for real-time event streaming
   - Kafka producers for different event types

3. **Processing Layer**
   - Apache Spark Structured Streaming for real-time processing
   - Batch processing capabilities for historical data analysis

4. **Orchestration Layer**
   - Apache Airflow for workflow management and scheduling
   - Complex DAGs for coordinating data pipelines

5. **Storage Layer**
   - PostgreSQL for structured data storage
   - Schema-defined tables for all entities

6. **Infrastructure**
   - Docker Compose for containerized deployment
   - Redis for Airflow task queuing
   - Zookeeper for Kafka coordination

## Key Components

### Data Sources
- **Sales Transactions**: Real-time point-of-sale data
- **Inventory Movements**: Stock level changes and warehouse activities
- **IoT Sensor Data**: Environmental monitoring (temperature, humidity)
- **Delivery Tracking**: Shipment and logistics tracking
- **Static Entities**: Products, warehouses, suppliers

### Technologies Used
- **Stream Processing**: Apache Spark (PySpark 3.5.0)
- **Message Queue**: Apache Kafka
- **Workflow Orchestration**: Apache Airflow (2.8.0)
- **Database**: PostgreSQL
- **Containerization**: Docker
- **Programming Languages**: Python
- **Data Processing**: Pandas, NumPy
- **Machine Learning**: Scikit-learn, Statsmodels

## Directory Structure

```
.
├── config/                 # Configuration files (YAML)
├── docker/                 # Docker Compose setup
├── docs/                   # Documentation
├── notebooks/              # Jupyter notebooks for analysis
├── scripts/                # Environment setup scripts
├── src/
│   ├── airflow_dags/       # Airflow workflow definitions
│   ├── data_generation/    # Synthetic data generators
│   ├── db/                 # Database schemas and loaders
│   ├── kafka_producers/    # Kafka event producers
│   ├── spark_jobs/         # Spark streaming consumers
│   └── utils/             # Shared utilities
├── tests/                  # Unit and integration tests
└── requirements.txt        # Python dependencies
```

## Implementation Status

✅ **Fully Implemented Components**:
- Docker containerization with all services (PostgreSQL, Kafka, Spark, Airflow)
- Data generation for all entity types
- Kafka producers for streaming data
- Spark Structured Streaming jobs for all data types
- PostgreSQL database schema and connection utilities
- Apache Airflow DAGs with complex workflow orchestration
- Configuration management system
- Environment setup scripts

🔧 **Partially Implemented/Planned Features**:
- Advanced machine learning models for demand forecasting
- Real-time dashboard and visualization
- RESTful API for external integrations
- Comprehensive test suite
- Detailed documentation for all modules

## Getting Started - Step by Step Guide

### Prerequisites
Before you begin, make sure you have the following installed:
- Docker and Docker Compose
- Conda or Python 3.10+
- Git (optional, for version control)
- At least 8GB RAM (16GB recommended)

### Step 1: Set up the Python Environment
First, create and activate a Python environment with all required dependencies:

```bash
# On Linux/Mac:
./setup_environment.sh
conda activate supply-chain-env

# On Windows (using PowerShell):
# You'll need to manually create the conda environment:
# conda create -n supply-chain-env python=3.10
# conda activate supply-chain-env
# pip install -r requirements.txt
```

### Step 2: Start the Docker Services
Launch all the required services (PostgreSQL, Kafka, Spark, Airflow):

```bash
# Navigate to the docker directory and start services
cd docker
docker-compose up -d

# This will start containers for:
# - PostgreSQL database
# - Zookeeper (for Kafka)
# - Kafka (message broker)
# - Spark Master and Worker
# - Redis (for Airflow)
# - Airflow Webserver, Scheduler, and Worker
```

Wait a few minutes for all services to initialize properly.

### Step 3: Initialize Airflow
Set up the Airflow database and create an admin user:

```bash
# Run the initialization script
./scripts/init_airflow.sh

# Or manually run these commands:
# docker exec supplychain_airflow_webserver airflow db init
# docker exec supplychain_airflow_webserver airflow users create \
#     --username admin \
#     --password admin \
#     --firstname Admin \
#     --lastname User \
#     --role Admin \
#     --email admin@example.com
```

### Step 4: Generate Sample Data
Create the synthetic data that will be used in the pipeline:

```bash
# Generate static entities (products, warehouses, suppliers)
python src/data_generation/data_generator.py

# Generate transactional data (sales, inventory movements)
python src/data_generation/generate_transactions.py

# Generate IoT and delivery data
python src/data_generation/generate_iot_and_delivery.py
```

### Step 5: Verify Services are Running
Check that all services are up and running:

```bash
# Check running Docker containers
docker ps

# You should see containers for:
# - supplychain_pg
# - supplychain_zk
# - supplychain_kafka
# - supplychain_spark_master
# - supplychain_spark_worker
# - supplychain_redis
# - supplychain_airflow_webserver
# - supplychain_airflow_scheduler
# - supplychain_airflow_worker
```

### Step 6: Access the Services
You can now access the various services through your browser:

- **Airflow UI**: http://localhost:8080 (username: admin, password: admin)
- **PostgreSQL**: localhost:5432 (username: postgres, password: postgres)
- **Kafka**: localhost:9092
- **Spark Master UI**: http://localhost:4040 (when Spark jobs are running)

### Step 7: Start Streaming Data
Begin producing streaming data to Kafka:

```bash
python src/kafka_producers/produce_events.py
```

This script will read the generated JSON data files and send them to Kafka topics.

### Step 8: Process Streaming Data with Spark
Start the Spark streaming jobs to consume and process data from Kafka:

```bash
# Run each streaming job in a separate terminal
python src/spark_jobs/consume_inventory_stream.py
python src/spark_jobs/consume_sales_stream.py
python src/spark_jobs/consume_iot_stream.py
python src/spark_jobs/consume_delivery_stream.py
```

### Step 9: Orchestrate with Airflow
Use Airflow to orchestrate the entire pipeline:

1. Open your browser and go to http://localhost:8080
2. Login with username: admin, password: admin
3. You should see several DAGs in the Airflow UI:
   - `comprehensive_supply_chain_dag`
   - `sample_etl_dag`
4. Toggle the pause switch to "unpause" a DAG
5. Click the "Play" button to trigger a manual run
6. Monitor the progress in the graph or tree view

### Step 10: Monitor and Analyze Results
As data flows through the pipeline:
- Check Airflow for successful DAG runs
- Examine Spark UI at http://localhost:4040 for job progress
- Query PostgreSQL to see processed data
- Review logs in Airflow UI for troubleshooting

## Project Configuration

Configuration is managed through `config/config.yaml` which defines:
- Data generation parameters
- Kafka topic configurations
- Spark processing settings
- Forecasting models and parameters
- Alerting thresholds
- Data quality validation rules

## Data Model

The system uses a normalized relational schema in PostgreSQL:
- **Products**: Product catalog with pricing and supplier information
- **Warehouses**: Storage locations with capacity constraints
- **Suppliers**: Vendor information with reliability metrics
- **Sales Transactions**: Point-of-sale data with timestamps
- **Inventory Movements**: Stock level changes and movements
- **IoT Sensor Data**: Environmental monitoring records
- **Delivery Events**: Logistics and shipment tracking

## Contributing

This project serves as a foundation for a production-ready supply chain analytics platform. Contributions to enhance the machine learning capabilities, add real-time dashboards, or improve the testing infrastructure are welcome.

## License

This project is intended for educational and demonstration purposes.