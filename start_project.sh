#!/bin/bash

# Supply Chain Optimization Project - Startup Script
# This script helps you get started with the project step by step

echo "=============================================="
echo " Supply Chain Optimization Project Startup"
echo "=============================================="
echo

# Check if Docker is installed
if ! command -v docker &> /dev/null
then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null
then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✅ Docker and Docker Compose are installed"
echo

# Step 1: Set up Python environment
echo "Step 1: Setting up Python environment..."
if [ -f "setup_environment.sh" ]; then
    ./setup_environment.sh
    echo "✅ Python environment setup complete"
else
    echo "⚠️  setup_environment.sh not found. Make sure to set up your Python environment manually."
fi
echo

# Step 2: Start Docker services
echo "Step 2: Starting Docker services..."
if [ -f "docker/docker-compose.yml" ]; then
    cd docker
    docker-compose up -d
    cd ..
    echo "✅ Docker services started"
else
    echo "❌ docker/docker-compose.yml not found"
    exit 1
fi
echo

# Wait for services to initialize
echo "Waiting 30 seconds for services to initialize..."
sleep 30
echo

# Step 3: Initialize Airflow
echo "Step 3: Initializing Airflow..."
if [ -f "scripts/init_airflow.sh" ]; then
    ./scripts/init_airflow.sh
    echo "✅ Airflow initialized"
else
    echo "⚠️  scripts/init_airflow.sh not found. You may need to initialize Airflow manually."
fi
echo

# Step 4: Generate data
echo "Step 4: Generating sample data..."
if [ -f "src/data_generation/data_generator.py" ]; then
    python src/data_generation/data_generator.py
    echo "✅ Static data generated"
else
    echo "❌ src/data_generation/data_generator.py not found"
fi

if [ -f "src/data_generation/generate_transactions.py" ]; then
    python src/data_generation/generate_transactions.py
    echo "✅ Transactional data generated"
else
    echo "❌ src/data_generation/generate_transactions.py not found"
fi

if [ -f "src/data_generation/generate_iot_and_delivery.py" ]; then
    python src/data_generation/generate_iot_and_delivery.py
    echo "✅ IoT and delivery data generated"
else
    echo "❌ src/data_generation/generate_iot_and_delivery.py not found"
fi
echo

echo "=============================================="
echo " Startup Complete!"
echo "=============================================="
echo
echo "You can now access the services:"
echo "- Airflow UI: http://localhost:8080 (admin/admin)"
echo "- PostgreSQL: localhost:5432 (postgres/postgres)"
echo "- Kafka: localhost:9092"
echo
echo "Next steps:"
echo "1. Start streaming data: python src/kafka_producers/produce_events.py"
echo "2. Process streaming data: python src/spark_jobs/consume_inventory_stream.py"
echo "3. Visit Airflow UI and trigger DAGs"
echo