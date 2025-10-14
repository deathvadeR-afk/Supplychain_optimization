#!/bin/bash

echo "Initializing Airflow for Supply Chain Optimization..."

# Wait for postgres
sleep 10

# Initialize Airflow database
docker exec supplychain_airflow_webserver airflow db init

# Create admin user
docker exec supplychain_airflow_webserver airflow users create \
    --username admin \
    --password admin123 \
    --firstname Supply \
    --lastname Chain \
    --role Admin \
    --email admin@supplychain.com

echo "Airflow initialized successfully!"
echo "Access at: http://localhost:8080"
echo "Username: admin"
echo "Password: admin123"