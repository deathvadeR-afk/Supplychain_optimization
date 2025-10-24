"""
Test Kafka producer for inventory movements
"""

import json
import time
import random
import os
from kafka import KafkaProducer

KAFKA_BOOTSTRAP_SERVERS = 'localhost:9092'
TOPIC = "inventory-movements"
SOURCE_FILE = "inventory_movements.json"

def produce_events():
    producer = KafkaProducer(
        bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
        value_serializer=lambda v: json.dumps(v).encode("utf-8")
    )
    print(f"Producing events from {SOURCE_FILE} to Kafka topic '{TOPIC}'...")

    file_path = os.path.join("data", "raw", SOURCE_FILE)
    print(f"Looking for file at: {file_path}")
    
    with open(file_path, "r") as f:
        data = json.load(f)
    
    # Use a smaller sample for testing
    sample_size = 1000
    if len(data) > sample_size:
        data = random.sample(data, sample_size)
        
    for record in data:
        producer.send(TOPIC, record)
        time.sleep(0.001)  # Simulate real-time events!
    producer.flush()
    print(f"✓ Uploaded {len(data)} messages to {TOPIC}")

if __name__ == "__main__":
    produce_events()