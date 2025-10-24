"""
Supply Chain Real-Time Streaming Monitor
=======================================
Monitors and manages Kafka producers and Spark streaming jobs.
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.sensors.filesystem import FileSensor
import subprocess
import logging

default_args = {
    'owner': 'data-engineering-team',
    'depends_on_past': False,
    'start_date': datetime(2025, 10, 1),
    'email_on_failure': True,
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

def check_kafka_topics(**context):
    """Check if Kafka topics exist and are healthy."""
    topics = ['sales-transactions', 'inventory-movements', 'iot-sensor-data', 'delivery-events']
    
    for topic in topics:
        try:
            result = subprocess.run([
                'docker', 'exec', 'supplychain_kafka', 
                'kafka-topics', '--list', '--bootstrap-server', 'localhost:9092'
            ], capture_output=True, text=True, check=True)
            
            if topic not in result.stdout:
                raise ValueError(f"Kafka topic {topic} not found")
            
            logging.info(f"✓ Kafka topic {topic} is available")
            
        except subprocess.CalledProcessError as e:
            raise ValueError(f"Failed to check Kafka topic {topic}: {e}")
    
    return True

def restart_kafka_producers(**context):
    """Restart Kafka producers if needed."""
    logging.info("Starting Kafka producers...")
    
    try:
        # Run producers in background
        subprocess.Popen([
            'python', '-m', 'src.kafka_producers.produce_events'
        ], cwd='/opt/airflow')
        
        logging.info("Kafka producers started successfully")
        
    except Exception as e:
        logging.error(f"Failed to start Kafka producers: {e}")
        raise

with DAG(
    'supply_chain_streaming_monitor',
    default_args=default_args,
    description='Monitor and manage real-time streaming components',
    schedule_interval='*/15 * * * *',  # Every 15 minutes
    catchup=False,
    tags=['supply-chain', 'streaming', 'monitoring']
) as dag:

    check_topics = PythonOperator(
        task_id='check_kafka_topics',
        python_callable=check_kafka_topics
    )

    restart_producers = PythonOperator(
        task_id='restart_kafka_producers',
        python_callable=restart_kafka_producers
    )

    # Check if Spark streaming jobs are running
    check_spark_jobs = BashOperator(
        task_id='check_spark_streaming_jobs',
        bash_command="""
        # Check if Spark jobs are running (simplified check)
        RUNNING_JOBS=$(docker exec supplychain_spark_master ps aux | grep -c "SparkSubmit" || echo "0")
        
        if [ "$RUNNING_JOBS" -lt "1" ]; then
            echo "Warning: No Spark streaming jobs detected"
            # Could restart jobs here if needed
        else
            echo "✓ Spark streaming jobs are running"
        fi
        """
    )

    check_topics >> restart_producers >> check_spark_jobs