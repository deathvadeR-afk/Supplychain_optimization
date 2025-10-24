#!/usr/bin/env python3
"""
Simple test script to check if we can connect to Airflow
"""

import requests
import time

def test_airflow_connection():
    """Test if we can connect to Airflow"""
    try:
        print("Testing connection to Airflow web UI...")
        response = requests.get('http://localhost:8080', timeout=5)
        print(f"Response status code: {response.status_code}")
        if response.status_code == 200:
            print("✅ Successfully connected to Airflow web UI")
            return True
        else:
            print(f"⚠️  Received status code {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Airflow web UI")
        print("   Make sure Airflow is running and accessible on port 8080")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    print("Airflow Connection Test")
    print("=" * 30)
    success = test_airflow_connection()
    if success:
        print("\n🎉 Airflow is ready!")
        print("Open your browser and go to http://localhost:8080")
        print("Login with username: admin, password: admin")
    else:
        print("\n⚠️  Connection failed")
        print("Check that the Airflow container is running:")
        print("docker ps | grep airflow")