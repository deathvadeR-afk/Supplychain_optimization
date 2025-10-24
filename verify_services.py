"""
Simple script to verify that all services are running and accessible
"""

import psycopg2
from kafka import KafkaProducer, KafkaConsumer
import sys

def test_postgres():
    """Test PostgreSQL connection"""
    print("Testing PostgreSQL connection...")
    try:
        conn = psycopg2.connect(
            host="localhost",
            port="5432",
            database="supply_chain",
            user="postgres",
            password="postgres"
        )
        print("✅ PostgreSQL connection successful")
        conn.close()
        return True
    except Exception as e:
        print(f"❌ PostgreSQL connection failed: {e}")
        return False

def test_kafka():
    """Test Kafka connection"""
    print("Testing Kafka connection...")
    try:
        producer = KafkaProducer(
            bootstrap_servers='localhost:9092',
            api_version=(0, 10, 1)
        )
        print("✅ Kafka producer connection successful")
        producer.close()
        
        consumer = KafkaConsumer(
            bootstrap_servers='localhost:9092',
            api_version=(0, 10, 1),
            group_id='test_group'
        )
        print("✅ Kafka consumer connection successful")
        consumer.close()
        return True
    except Exception as e:
        print(f"❌ Kafka connection failed: {e}")
        return False

if __name__ == "__main__":
    print("Verifying service connections...\n")
    
    postgres_ok = test_postgres()
    kafka_ok = test_kafka()
    
    print("\n" + "="*50)
    if postgres_ok and kafka_ok:
        print("✅ All services are accessible!")
    else:
        print("⚠️  Some services are not accessible")
        if not postgres_ok:
            print("   - PostgreSQL connection issue")
        if not kafka_ok:
            print("   - Kafka connection issue")
    print("="*50)