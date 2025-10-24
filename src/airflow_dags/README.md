# Airflow DAGs for Supply Chain Optimization

This directory contains Apache Airflow DAGs (Directed Acyclic Graphs) for orchestrating supply chain data workflows.

## Overview

Airflow is used to orchestrate and monitor the execution of data pipelines, ETL processes, and other automated tasks in the supply chain system.

## DAGs

### 1. sample_etl_dag.py
A simple example DAG that demonstrates basic ETL orchestration:
- Runs a Python ETL job
- Scheduled to run daily
- Includes basic error handling and retries

### 2. comprehensive_supply_chain_dag.py
A more comprehensive DAG that orchestrates multiple steps:
- Loads data to PostgreSQL
- Runs Spark processing jobs
- Validates data quality
- Runs additional Python ETL processes
- Tasks are chained with dependencies

## Files

- `sample_etl_dag.py` - Simple DAG example
- `comprehensive_supply_chain_dag.py` - Complex DAG with multiple steps
- `sample_etl_job.py` - Python ETL script executed by DAGs
- `spark_etl_job.py` - Spark processing script executed by DAGs
- `load_to_postgres.py` - Data loading script executed by DAGs

## Accessing Airflow UI

Once Airflow is running, you can access the web interface at:
- URL: http://localhost:8080
- Username: admin
- Password: admin

## Monitoring and Management

### Checking DAG Status
In the Airflow UI, you can:
- View DAG execution history
- Monitor running tasks
- Check logs for troubleshooting
- Manually trigger DAG runs
- Modify schedules

### Common Operations
1. **Trigger a DAG Run**: Click the "Play" button next to a DAG
2. **View Task Logs**: Click on a task in the DAG graph/tree view
3. **Modify Schedule**: Edit the DAG file and change the schedule_interval
4. **Pause/Unpause DAGs**: Toggle the pause switch in the DAG list

## Adding New DAGs

To add a new DAG:
1. Create a new Python file in this directory
2. Define your DAG using Airflow's Python API
3. Place the file in this directory (it will be automatically picked up by Airflow)
4. Refresh the Airflow UI to see the new DAG

## Best Practices

1. **Error Handling**: Include appropriate try/except blocks in your tasks
2. **Retries**: Configure retry attempts for transient failures
3. **Dependencies**: Properly chain tasks to ensure correct execution order
4. **Logging**: Add informative log messages for debugging
5. **Scheduling**: Choose appropriate schedule intervals for your use case

## Troubleshooting

### Common Issues
1. **DAG Import Errors**: Check Python syntax and imports in DAG files
2. **Task Failures**: Review task logs for specific error messages
3. **Connection Issues**: Verify database and service connectivity
4. **Permission Issues**: Ensure Airflow has necessary file and network permissions

### Useful Commands
```bash
# Check Airflow version
docker exec -it supplychain_airflow airflow version

# List all DAGs
docker exec -it supplychain_airflow airflow dags list

# Trigger a DAG run
docker exec -it supplychain_airflow airflow dags trigger <dag_id>

# Check task logs
docker exec -it supplychain_airflow airflow tasks logs <dag_id> <task_id> <execution_date>
```