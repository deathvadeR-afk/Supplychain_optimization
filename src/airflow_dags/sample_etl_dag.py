from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'supply-chain',
    'depends_on_past': False,
    'start_date': datetime(2023, 10, 14),
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

with DAG(
    'sample_etl_dag',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:
    
    # Example: Run a Python ETL job
    run_python_etl = BashOperator(
        task_id='run_python_etl',
        bash_command='python /opt/airflow/dags/sample_etl_job.py'
    )

    # You can add spark-submit, data quality checks, etc.
    run_python_etl