#!/bin/bash

# Create main project directories
mkdir -p {config,src,tests,data,docker,notebooks,logs,docs}

# Create source code subdirectories
mkdir -p src/{data_generation,kafka_producers,kafka_consumers,spark_jobs,airflow_dags,ml_models,utils,visualization}

# Create data subdirectories
mkdir -p data/{raw,processed,models,exports}

# Create Docker subdirectories
mkdir -p docker/{kafka,spark,airflow,postgres,monitoring}

# Create test subdirectories
mkdir -p tests/{unit,integration}

# Create placeholder files
touch src/__init__.py
touch src/data_generation/__init__.py
touch src/kafka_producers/__init__.py
touch src/kafka_consumers/__init__.py
touch src/spark_jobs/__init__.py
touch src/airflow_dags/__init__.py
touch src/ml_models/__init__.py
touch src/utils/__init__.py
touch src/visualization/__init__.py
touch tests/__init__.py
touch tests/unit/__init__.py
touch tests/integration/__init__.py

# Create configuration files
touch config/config.yaml
touch config/logging.conf

# Create README and documentation
touch README.md
touch docs/ARCHITECTURE.md
touch docs/SETUP.md
touch docs/DATA_DICTIONARY.md

echo "Project structure created successfully!"
