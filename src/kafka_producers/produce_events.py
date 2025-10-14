"""
Kafka producer for streaming event data into supply chain pipeline
"""

import json
import time
import random
import os
from kafka import KafkaProducer

KAFKA_BOOTSTRAP_SERVERS = 'localhost:9092'
EVENT_TYPES = [
    ("sales-transactions", "sales_transactions.json"),
    ("inventory-movements", "inventory_movements.json"),
    ("iot-sensor-data", "iot_sensor_data.json"),
    ("delivery-events", "delivery_events.json")
]

# Use absolute path for data directory
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(CURRENT_DIR, "..", "..", "data", "raw")

def produce_events(topic, source_file, sleep_time=0.01, sample_size=10000):
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )
    print(f"Producing events from {source_file} to Kafka topic '{topic}'...")

    file_path = os.path.join(DATA_DIR, source_file)
    # Normalize the path
    file_path = os.path.normpath(file_path)
    print(f"Looking for file at: {file_path}")
    
    with open(file_path, "r") as f:
        data = json.load(f)
    # Shuffle, pick a random sample (limit stream for demo)
    if sample_size and len(data) > sample_size:
        data = random.sample(data, sample_size)
        
    for record in data:
        producer.send(topic, record)
        time.sleep(sleep_time)  # Simulate real-time events!
    producer.flush()
    print(f"✓ Uploaded {len(data)} messages to {topic}")

if __name__ == "__main__":
    # Change sample_size or sleep_time for larger/faster streaming!
    for topic, source_file in EVENT_TYPES:
        produce_events(topic, source_file, sleep_time=0.01, sample_size=5000)