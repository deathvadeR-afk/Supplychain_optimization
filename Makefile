# Makefile for Supply Chain Optimization Project

# Variables
PYTHON := python3
PIP := pip3
DOCKER := docker
DOCKER_COMPOSE := docker-compose

# Default target
.PHONY: help
help:
	@echo "Supply Chain Optimization Project - Makefile"
	@echo ""
	@echo "Usage:"
	@echo "  make setup              - Set up the development environment"
	@echo "  make install            - Install Python dependencies"
	@echo "  make test               - Run all tests"
	@echo "  make test-unit          - Run unit tests"
	@echo "  make test-integration   - Run integration tests"
	@echo "  make lint               - Run code linting"
	@echo "  make format             - Format code with black and isort"
	@echo "  make type-check         - Run type checking with mypy"
	@echo "  make docker-dev         - Start development environment with Docker"
	@echo "  make docker-down        - Stop Docker development environment"
	@echo "  make clean              - Clean up temporary files"
	@echo "  make data-gen           - Generate sample data"
	@echo "  make airflow-init       - Initialize Airflow"
	@echo ""

# Setup development environment
.PHONY: setup
setup:
	@echo "Setting up development environment..."
	./setup_environment.sh

# Install Python dependencies
.PHONY: install
install:
	@echo "Installing Python dependencies..."
	$(PIP) install -r requirements.txt
	$(PIP) install -r requirements-dev.txt

# Run all tests
.PHONY: test
test: test-unit test-integration

# Run unit tests
.PHONY: test-unit
test-unit:
	@echo "Running unit tests..."
	$(PYTHON) -m pytest tests/unit -v

# Run integration tests
.PHONY: test-integration
test-integration:
	@echo "Running integration tests..."
	$(PYTHON) -m pytest tests/integration -v

# Run code linting
.PHONY: lint
lint:
	@echo "Running code linting..."
	$(PYTHON) -m flake8 .

# Format code
.PHONY: format
format:
	@echo "Formatting code..."
	$(PYTHON) -m black .
	$(PYTHON) -m isort .

# Run type checking
.PHONY: type-check
type-check:
	@echo "Running type checking..."
	$(PYTHON) -m mypy --package src

# Start development environment with Docker
.PHONY: docker-dev
docker-dev:
	@echo "Starting development environment with Docker..."
	$(DOCKER_COMPOSE) -f docker-compose.dev.yml up -d

# Stop Docker development environment
.PHONY: docker-down
docker-down:
	@echo "Stopping Docker development environment..."
	$(DOCKER_COMPOSE) -f docker-compose.dev.yml down

# Clean up temporary files
.PHONY: clean
clean:
	@echo "Cleaning up temporary files..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf .pytest_cache
	rm -rf .mypy_cache
	rm -rf htmlcov
	rm -rf .coverage

# Generate sample data
.PHONY: data-gen
data-gen:
	@echo "Generating sample data..."
	$(PYTHON) src/data_generation/data_generator.py
	$(PYTHON) src/data_generation/generate_transactions.py
	$(PYTHON) src/data_generation/generate_iot_and_delivery.py

# Initialize Airflow
.PHONY: airflow-init
airflow-init:
	@echo "Initializing Airflow..."
	./scripts/init_airflow.sh

# Run Kafka producer
.PHONY: kafka-producer
kafka-producer:
	@echo "Running Kafka producer..."
	$(PYTHON) src/kafka_producers/produce_events.py

# Run Spark jobs
.PHONY: spark-jobs
spark-jobs:
	@echo "Running Spark streaming jobs..."
	$(PYTHON) src/spark_jobs/consume_inventory_stream.py & \
	$(PYTHON) src/spark_jobs/consume_sales_stream.py & \
	$(PYTHON) src/spark_jobs/consume_iot_stream.py & \
	$(PYTHON) src/spark_jobs/consume_delivery_stream.py