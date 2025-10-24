from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

default_args = {
    'owner': 'supply-chain',
    'depends_on_past': False,
    'start_date': datetime(2023, 10, 14),
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

def check_data_quality():
    """Simple data quality check function"""
    print("Running data quality checks...")
    # In a real scenario, this would use Great Expectations or similar tools
    # For now, we'll simulate a simple check
    print("Data quality check passed!")
    return True

with DAG(
    'comprehensive_supply_chain_dag',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:
    
    # Task 1: Load data to PostgreSQL
    load_data_postgres = BashOperator(
        task_id='load_data_postgres',
        bash_command='python /opt/airflow/dags/load_to_postgres.py'
    )
    
    # Task 2: Run Spark job
    run_spark_job = BashOperator(
        task_id='run_spark',
        bash_command='spark-submit /opt/airflow/dags/spark_etl_job.py'
    )
    
    # Task 3: Validate data with Great Expectations (simulated)
    validate_data_gx = PythonOperator(
        task_id='validate_data_gx',
        python_callable=check_data_quality
    )
    
    # Task 4: Run Python ETL job
    run_python_etl = BashOperator(
        task_id='run_python_etl',
        bash_command='python /opt/airflow/dags/sample_etl_job.py'
    )
    
    # Set task dependencies
    load_data_postgres >> run_spark_job >> validate_data_gx >> run_python_etl