@echo off
REM Supply Chain Optimization Project - Startup Script for Windows
REM This script helps you get started with the project step by step

echo ==============================================
echo  Supply Chain Optimization Project Startup
echo ==============================================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not installed. Please install Docker first.
    exit /b 1
)

echo ✅ Docker is installed

REM Check if Docker Compose is installed
docker-compose --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker Compose is not installed. Please install Docker Compose first.
    exit /b 1
)

echo ✅ Docker Compose is installed
echo.

REM Step 1: Start Docker services
echo Step 1: Starting Docker services...
if exist "docker\docker-compose.yml" (
    cd docker
    docker-compose up -d
    cd ..
    echo ✅ Docker services started
) else (
    echo ❌ docker\docker-compose.yml not found
    exit /b 1
)
echo.

REM Wait for services to initialize
echo Waiting 30 seconds for services to initialize...
timeout /t 30 /nobreak >nul
echo.

REM Step 2: Initialize Airflow
echo Step 2: Initializing Airflow...
if exist "scripts\init_airflow.sh" (
    bash scripts/init_airflow.sh
    echo ✅ Airflow initialized
) else (
    echo ⚠️  scripts\init_airflow.sh not found. You may need to initialize Airflow manually.
)
echo.

REM Step 3: Generate data
echo Step 3: Generating sample data...
if exist "src\data_generation\data_generator.py" (
    python src/data_generation/data_generator.py
    echo ✅ Static data generated
) else (
    echo ❌ src\data_generation\data_generator.py not found
)

if exist "src\data_generation\generate_transactions.py" (
    python src/data_generation/generate_transactions.py
    echo ✅ Transactional data generated
) else (
    echo ❌ src\data_generation\generate_transactions.py not found
)

if exist "src\data_generation\generate_iot_and_delivery.py" (
    python src/data_generation/generate_iot_and_delivery.py
    echo ✅ IoT and delivery data generated
) else (
    echo ❌ src\data_generation\generate_iot_and_delivery.py not found
)
echo.

echo ==============================================
echo  Startup Complete!
echo ==============================================
echo.
echo You can now access the services:
echo - Airflow UI: http://localhost:8080 (admin/admin)
echo - PostgreSQL: localhost:5432 (postgres/postgres)
echo - Kafka: localhost:9092
echo.
echo Next steps:
echo 1. Start streaming data: python src\kafka_producers\produce_events.py
echo 2. Process streaming data: python src\spark_jobs\consume_inventory_stream.py
echo 3. Visit Airflow UI and trigger DAGs
echo.