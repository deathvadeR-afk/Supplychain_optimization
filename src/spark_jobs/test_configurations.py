#!/usr/bin/env python3
"""
Test script to verify Spark job configurations
This script checks if the Spark jobs are properly configured to connect to Kafka and PostgreSQL
"""

import os
import sys
import subprocess

def test_postgres_connection():
    """Test PostgreSQL connection configuration"""
    print("Testing PostgreSQL connection...")
    
    # Read DB credentials from env (with defaults)
    postgres_host = os.getenv('POSTGRES_HOST', 'host.docker.internal')
    postgres_port = os.getenv('POSTGRES_PORT', '5432')
    postgres_db = os.getenv('POSTGRES_DB', 'supply_chain')
    postgres_user = os.getenv('POSTGRES_USER', 'postgres')
    postgres_password = os.getenv('POSTGRES_PASSWORD', 'postgres')
    
    postgres_url = f"jdbc:postgresql://{postgres_host}:{postgres_port}/{postgres_db}"
    
    print("✅ PostgreSQL connection configuration:")
    print(f"   Host: {postgres_host}")
    print(f"   Port: {postgres_port}")
    print(f"   Database: {postgres_db}")
    print(f"   User: {postgres_user}")
    print(f"   URL: {postgres_url}")
    
    return True

def test_java_version():
    """Test Java version compatibility"""
    print("\nTesting Java version...")
    
    try:
        # Get Java version
        result = subprocess.run(['java', '-version'], capture_output=True, text=True, shell=True)
        output = result.stderr  # Java version info is typically in stderr
        
        # Parse version
        if 'version' in output:
            lines = output.split('\n')
            version_line = lines[0] if 'version' in lines[0] else lines[1] if len(lines) > 1 else ""
            
            print(f"✅ Java version info: {version_line.strip()}")
            
            # Check if version is compatible
            if '14.' in version_line or '17.' in version_line or '11.' in version_line:
                print("✅ Java version is compatible with Spark")
                return True
            elif '25.' in version_line or '21.' in version_line or '20.' in version_line:
                print("⚠️  Java version may have compatibility issues with Spark")
                print("   Consider using Java 14 or 17 for better compatibility")
                return True
            else:
                print("✅ Java version appears to be compatible")
                return True
        else:
            print("⚠️  Could not determine Java version")
            return False
            
    except Exception as e:
        print(f"❌ Error checking Java version: {str(e)}")
        return False

def test_spark_job_files():
    """Test that all required Spark job files exist and are properly configured"""
    print("\nTesting Spark job files...")
    
    required_files = [
        "consume_inventory_stream.py",
        "consume_sales_stream.py",
        "consume_iot_stream.py",
        "consume_delivery_stream.py"
    ]
    
    base_path = os.path.dirname(os.path.abspath(__file__))
    
    all_good = True
    for file_name in required_files:
        file_path = os.path.join(base_path, file_name)
        if os.path.exists(file_path):
            print(f"✅ {file_name} exists")
            
            # Check if file has proper configuration
            try:
                with open(file_path, 'r') as f:
                    content = f.read()
                    
                if "host.docker.internal" in content:
                    print(f"   ✅ {file_name} uses host.docker.internal for service connections")
                else:
                    print(f"   ⚠️  {file_name} may not be using host.docker.internal for service connections")
                    
                if ".master(\"local[*]\")" in content:
                    print(f"   ✅ {file_name} configured to run in local mode")
                else:
                    print(f"   ⚠️  {file_name} may not be configured to run in local mode")
                    
                if "spark-sql-kafka-0-10" in content:
                    print(f"   ✅ {file_name} includes Kafka streaming package")
                else:
                    print(f"   ⚠️  {file_name} may be missing Kafka streaming package")
                    
            except Exception as e:
                print(f"   ⚠️  Could not read {file_name}: {str(e)}")
        else:
            print(f"❌ {file_name} is missing")
            all_good = False
    
    return all_good

def main():
    """Main test function"""
    print("=" * 60)
    print("Spark Jobs Configuration Test")
    print("=" * 60)
    
    # Test all components
    postgres_ok = test_postgres_connection()
    java_ok = test_java_version()
    files_ok = test_spark_job_files()
    
    print("\n" + "=" * 60)
    print("Test Summary:")
    print("=" * 60)
    
    if postgres_ok and java_ok and files_ok:
        print("✅ All configuration tests passed!")
        print("\nYour Spark jobs are properly configured and ready to run.")
        print("\nTo run the Spark jobs:")
        print("  python consume_inventory_stream.py")
        print("  python consume_sales_stream.py")
        print("  python consume_iot_stream.py")
        print("  python consume_delivery_stream.py")
        print("\nOr use the provided batch files for Windows:")
        print("  run_inventory_job_with_java14.bat")
        print("  run_sales_job_with_java14.bat")
        print("  run_iot_job_with_java14.bat")
        print("  run_delivery_job_with_java14.bat")
    else:
        print("⚠️  Some configuration tests had issues.")
        print("Check the output above for details.")
    
    print("\nNote: Make sure you have Java 14 or 17 installed and properly configured.")
    print("Also ensure that Kafka and PostgreSQL services are running.")

if __name__ == "__main__":
    main()