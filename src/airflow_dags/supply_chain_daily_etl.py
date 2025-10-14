"""
Production Supply Chain Daily ETL Pipeline
==========================================
Orchestrates data ingestion, quality checks, transformation, ML model training,
and reporting for supply chain optimization.
"""

from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.providers.postgres.operators.postgres import PostgresOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.operators.email import EmailOperator
from airflow.sensors.filesystem import FileSensor
from airflow.models import Variable
import logging

# Production configuration
default_args = {
    'owner': 'data-engineering-team',
    'depends_on_past': True,
    'start_date': datetime(2025, 10, 1),
    'email_on_failure': True,
    'email_on_retry': False,
    'email': ['alerts@supplychain.com'],
    'retries': 2,
    'retry_delay': timedelta(minutes=15),
    'retry_exponential_backoff': True,
    'max_retry_delay': timedelta(hours=1)
}

def check_data_freshness(**context):
    """Check if source data is fresh enough for processing."""
    pg_hook = PostgresHook(postgres_conn_id='postgres_default')
    
    # Check latest transaction timestamp
    latest_transaction = pg_hook.get_first("""
        SELECT MAX(timestamp) as latest_ts 
        FROM sales_transactions
    """)[0]
    
    if not latest_transaction:
        raise ValueError("No sales transactions found in database")
    
    hours_diff = (datetime.now() - latest_transaction).total_seconds() / 3600
    
    if hours_diff > 25:  # More than 25 hours old
        raise ValueError(f"Data is {hours_diff:.1f} hours old - too stale for processing")
    
    logging.info(f"Data freshness check passed. Latest data: {latest_transaction}")
    return True

def run_data_quality_checks(**context):
    """Run comprehensive data quality checks."""
    pg_hook = PostgresHook(postgres_conn_id='postgres_default')
    
    checks = [
        {
            'name': 'Sales transactions count',
            'query': 'SELECT COUNT(*) FROM sales_transactions WHERE DATE(timestamp) = CURRENT_DATE - INTERVAL \'1 day\'',
            'min_threshold': 100
        },
        {
            'name': 'Inventory movements count', 
            'query': 'SELECT COUNT(*) FROM inventory_movements WHERE DATE(timestamp) = CURRENT_DATE - INTERVAL \'1 day\'',
            'min_threshold': 50
        },
        {
            'name': 'Negative inventory check',
            'query': '''
                SELECT COUNT(*) FROM (
                    SELECT product_id, warehouse_id, SUM(quantity) as total_qty
                    FROM inventory_movements 
                    GROUP BY product_id, warehouse_id
                    HAVING SUM(quantity) < -1000
                ) negative_inventory
            ''',
            'max_threshold': 5
        },
        {
            'name': 'Price anomaly check',
            'query': '''
                SELECT COUNT(*) FROM sales_transactions st
                JOIN products p ON st.product_id = p.product_id
                WHERE st.price > p.price * 2 OR st.price < p.price * 0.1
                AND DATE(st.timestamp) = CURRENT_DATE - INTERVAL '1 day'
            ''',
            'max_threshold': 10
        }
    ]
    
    failed_checks = []
    
    for check in checks:
        result = pg_hook.get_first(check['query'])[0]
        
        if 'min_threshold' in check and result < check['min_threshold']:
            failed_checks.append(f"{check['name']}: {result} < {check['min_threshold']}")
        elif 'max_threshold' in check and result > check['max_threshold']:
            failed_checks.append(f"{check['name']}: {result} > {check['max_threshold']}")
        else:
            logging.info(f"✓ {check['name']}: {result}")
    
    if failed_checks:
        raise ValueError(f"Data quality checks failed: {'; '.join(failed_checks)}")
    
    logging.info("All data quality checks passed!")
    return True

def calculate_inventory_metrics(**context):
    """Calculate current inventory levels and reorder points."""
    pg_hook = PostgresHook(postgres_conn_id='postgres_default')
    
    # Create or refresh inventory summary table
    pg_hook.run("""
        DROP TABLE IF EXISTS current_inventory_summary;
        
        CREATE TABLE current_inventory_summary AS
        WITH inventory_balance AS (
            SELECT 
                product_id,
                warehouse_id,
                SUM(CASE 
                    WHEN movement_type IN ('receive', 'return') THEN quantity
                    WHEN movement_type IN ('ship', 'transfer') THEN -quantity
                    ELSE quantity
                END) as current_stock
            FROM inventory_movements
            GROUP BY product_id, warehouse_id
        ),
        sales_velocity AS (
            SELECT 
                product_id,
                warehouse_id,
                AVG(quantity) as avg_daily_sales,
                STDDEV(quantity) as sales_stddev
            FROM sales_transactions
            WHERE timestamp >= CURRENT_DATE - INTERVAL '30 days'
            GROUP BY product_id, warehouse_id
        )
        SELECT 
            ib.product_id,
            ib.warehouse_id,
            ib.current_stock,
            COALESCE(sv.avg_daily_sales, 0) as avg_daily_sales,
            COALESCE(sv.sales_stddev, 0) as sales_stddev,
            -- Simple reorder point calculation
            GREATEST(
                COALESCE(sv.avg_daily_sales * 7, 0) + 
                COALESCE(sv.sales_stddev * 2, 0),
                10
            ) as reorder_point,
            CASE 
                WHEN ib.current_stock <= GREATEST(
                    COALESCE(sv.avg_daily_sales * 7, 0) + 
                    COALESCE(sv.sales_stddev * 2, 0),
                    10
                ) THEN 'LOW_STOCK'
                WHEN ib.current_stock <= 0 THEN 'OUT_OF_STOCK'
                ELSE 'NORMAL'
            END as stock_status,
            CURRENT_TIMESTAMP as calculated_at
        FROM inventory_balance ib
        LEFT JOIN sales_velocity sv ON ib.product_id = sv.product_id 
                                    AND ib.warehouse_id = sv.warehouse_id;
        
        CREATE INDEX idx_current_inventory_product_warehouse 
        ON current_inventory_summary(product_id, warehouse_id);
        
        CREATE INDEX idx_current_inventory_status 
        ON current_inventory_summary(stock_status);
    """)
    
    # Log summary statistics
    stats = pg_hook.get_first("""
        SELECT 
            COUNT(*) as total_skus,
            COUNT(CASE WHEN stock_status = 'OUT_OF_STOCK' THEN 1 END) as out_of_stock,
            COUNT(CASE WHEN stock_status = 'LOW_STOCK' THEN 1 END) as low_stock,
            COUNT(CASE WHEN stock_status = 'NORMAL' THEN 1 END) as normal_stock
        FROM current_inventory_summary
    """)
    
    logging.info(f"Inventory calculation complete: Total SKUs: {stats[0]}, "
                f"Out of Stock: {stats[1]}, Low Stock: {stats[2]}, Normal: {stats[3]}")
    
    # Alert if too many stockouts
    if stats[1] > 100:  # More than 100 SKUs out of stock
        raise ValueError(f"Critical: {stats[1]} SKUs are out of stock!")
    
    return stats

def generate_daily_report(**context):
    """Generate daily supply chain performance report."""
    pg_hook = PostgresHook(postgres_conn_id='postgres_default')
    
    # Get key metrics
    report_data = pg_hook.get_first("""
        WITH daily_metrics AS (
            SELECT 
                COUNT(*) as total_transactions,
                SUM(quantity * price) as total_revenue,
                AVG(price) as avg_transaction_value
            FROM sales_transactions
            WHERE DATE(timestamp) = CURRENT_DATE - INTERVAL '1 day'
        ),
        inventory_status AS (
            SELECT 
                COUNT(*) as total_skus,
                COUNT(CASE WHEN stock_status = 'OUT_OF_STOCK' THEN 1 END) as out_of_stock_count,
                COUNT(CASE WHEN stock_status = 'LOW_STOCK' THEN 1 END) as low_stock_count
            FROM current_inventory_summary
        )
        SELECT 
            dm.total_transactions,
            dm.total_revenue,
            dm.avg_transaction_value,
            inv.total_skus,
            inv.out_of_stock_count,
            inv.low_stock_count,
            ROUND(100.0 * inv.out_of_stock_count / inv.total_skus, 2) as stockout_rate
        FROM daily_metrics dm, inventory_status inv
    """)
    
    # Store report in database
    pg_hook.run("""
        INSERT INTO daily_performance_reports 
        (report_date, total_transactions, total_revenue, avg_transaction_value, 
         total_skus, out_of_stock_count, low_stock_count, stockout_rate, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (report_date) DO UPDATE SET
            total_transactions = EXCLUDED.total_transactions,
            total_revenue = EXCLUDED.total_revenue,
            avg_transaction_value = EXCLUDED.avg_transaction_value,
            total_skus = EXCLUDED.total_skus,
            out_of_stock_count = EXCLUDED.out_of_stock_count,
            low_stock_count = EXCLUDED.low_stock_count,
            stockout_rate = EXCLUDED.stockout_rate,
            updated_at = CURRENT_TIMESTAMP
    """, parameters=(
        context['ds'],  # Airflow execution date
        *report_data,
        datetime.now()
    ))
    
    logging.info(f"Daily report generated: Revenue: ${report_data[1]:,.2f}, "
                f"Stockout Rate: {report_data[6]}%")
    
    return report_data

# Create the DAG
with DAG(
    'supply_chain_daily_etl',
    default_args=default_args,
    description='Production Supply Chain Daily ETL Pipeline',
    schedule_interval='0 2 * * *',  # Run at 2 AM daily
    catchup=False,
    max_active_runs=1,
    tags=['supply-chain', 'etl', 'production']
) as dag:

    # Create necessary tables if they don't exist
    create_tables = PostgresOperator(
        task_id='create_tables',
        postgres_conn_id='postgres_default',
        sql="""
            CREATE TABLE IF NOT EXISTS daily_performance_reports (
                report_date DATE PRIMARY KEY,
                total_transactions INTEGER,
                total_revenue NUMERIC(15,2),
                avg_transaction_value NUMERIC(10,2),
                total_skus INTEGER,
                out_of_stock_count INTEGER,
                low_stock_count INTEGER,
                stockout_rate NUMERIC(5,2),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """,
        retries=0
    )

    # Data freshness check
    check_freshness = PythonOperator(
        task_id='check_data_freshness',
        python_callable=check_data_freshness
    )

    # Data quality validation
    quality_checks = PythonOperator(
        task_id='run_data_quality_checks',
        python_callable=run_data_quality_checks
    )

    # Calculate inventory metrics
    inventory_calculation = PythonOperator(
        task_id='calculate_inventory_metrics',
        python_callable=calculate_inventory_metrics
    )

    # Generate daily report
    daily_report = PythonOperator(
        task_id='generate_daily_report',
        python_callable=generate_daily_report
    )

    # Send success notification
    success_notification = EmailOperator(
        task_id='send_success_notification',
        to=['team@supplychain.com'],
        subject='Supply Chain ETL - Daily Pipeline Completed Successfully',
        html_content="""
        <h3>Supply Chain Daily ETL Pipeline - Success</h3>
        <p>The daily supply chain ETL pipeline has completed successfully.</p>
        <p><strong>Execution Date:</strong> {{ ds }}</p>
        <p><strong>Duration:</strong> {{ (ti.end_date - ti.start_date).total_seconds() }} seconds</p>
        <p>Check the dashboard for updated metrics and reports.</p>
        """,
        trigger_rule='all_success'
    )

    # Task dependencies
    create_tables >> check_freshness >> quality_checks >> inventory_calculation >> daily_report >> success_notification