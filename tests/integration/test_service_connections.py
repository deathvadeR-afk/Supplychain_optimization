"""
Integration tests for service connections
"""

import unittest
import sys


class TestServiceConnections(unittest.TestCase):
    """Test cases for service connections"""

    def test_postgres_connection(self):
        """Test PostgreSQL connection"""
        try:
            import psycopg2
        except ImportError:
            self.skipTest("psycopg2 not available")
            
        try:
            conn = psycopg2.connect(
                host="localhost",
                port="5432",
                database="supply_chain",
                user="postgres",
                password="postgres"
            )
            self.assertTrue(conn is not None)
            conn.close()
        except Exception as e:
            self.fail(f"PostgreSQL connection failed: {e}")

    def test_kafka_connection(self):
        """Test Kafka connection"""
        try:
            from kafka import KafkaProducer
        except ImportError:
            self.skipTest("kafka-python not available")
            
        try:
            producer = KafkaProducer(
                bootstrap_servers='localhost:9092',
                api_version=(0, 10, 1)
            )
            self.assertTrue(producer is not None)
            producer.close()
        except Exception as e:
            self.fail(f"Kafka connection failed: {e}")

    def test_kafka_consumer(self):
        """Test Kafka consumer creation"""
        try:
            from kafka import KafkaConsumer
        except ImportError:
            self.skipTest("kafka-python not available")
            
        try:
            consumer = KafkaConsumer(
                bootstrap_servers='localhost:9092',
                api_version=(0, 10, 1),
                group_id='test_group'
            )
            self.assertTrue(consumer is not None)
            consumer.close()
        except Exception as e:
            self.fail(f"Kafka consumer creation failed: {e}")


if __name__ == '__main__':
    unittest.main()