#!/usr/bin/env python3
"""
Validation script for Airflow setup
This script checks if the Airflow setup is complete and ready for use
"""

import requests
import time

def check_airflow_web_ui():
    """Check if Airflow web UI is accessible"""
    try:
        # Wait a moment for services to start
        time.sleep(5)
        
        # Try to access Airflow web UI
        response = requests.get('http://localhost:8080', timeout=10)
        
        if response.status_code == 200:
            print("✅ Airflow web UI is accessible")
            return True
        else:
            print(f"⚠️  Airflow web UI returned status code: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Airflow web UI at http://localhost:8080")
        print("   Make sure the Airflow container is running and port 8080 is exposed")
        return False
    except Exception as e:
        print(f"❌ Error checking Airflow web UI: {str(e)}")
        return False

def check_dag_files():
    """Check if DAG files exist"""
    import os
    
    dag_files = [
        'sample_etl_dag.py',
        'comprehensive_supply_chain_dag.py',
        'sample_etl_job.py',
        'spark_etl_job.py',
        'load_to_postgres.py'
    ]
    
    base_path = '/opt/airflow/dags' if os.path.exists('/opt/airflow/dags') else '.'
    
    all_exist = True
    for dag_file in dag_files:
        file_path = os.path.join(base_path, dag_file)
        if os.path.exists(file_path):
            print(f"✅ DAG file exists: {dag_file}")
        else:
            print(f"❌ DAG file missing: {dag_file}")
            all_exist = False
    
    return all_exist

def main():
    """Main validation function"""
    print("=" * 60)
    print("Airflow Setup Validation")
    print("=" * 60)
    
    # Check DAG files
    print("\n1. Checking DAG files...")
    dag_files_ok = check_dag_files()
    
    # Check web UI
    print("\n2. Checking Airflow web UI...")
    web_ui_ok = check_airflow_web_ui()
    
    # Summary
    print("\n" + "=" * 60)
    print("Validation Summary:")
    print("=" * 60)
    
    if dag_files_ok and web_ui_ok:
        print("✅ All checks passed! Airflow setup is complete.")
        print("\nNext steps:")
        print("1. Open your browser and go to http://localhost:8080")
        print("2. Log in with username: admin, password: admin")
        print("3. You should see the DAGs in the Airflow UI")
    else:
        print("⚠️  Some checks failed. Please review the output above.")
        
        if not dag_files_ok:
            print("   - Check that all DAG files are in the correct directory")
            
        if not web_ui_ok:
            print("   - Check that the Airflow container is running")
            print("   - Check that port 8080 is properly exposed")
            print("   - Check Docker logs: docker logs supplychain_airflow")

if __name__ == "__main__":
    main()