"""
Generate synthetic IoT sensor readings and delivery event records
"""

import random
import json
import yaml
from datetime import datetime, timedelta
from pathlib import Path

from src.data_generation.data_schema import IoTSensorData, DeliveryRecord

# Load config
with open("config/config.yaml") as f:
    CONFIG = yaml.safe_load(f)

DATA_DIR = Path("data/raw")
DATA_DIR.mkdir(exist_ok=True)

# Load warehouses for sensor/device events
with open(DATA_DIR / "warehouses.json") as f:
    warehouses = json.load(f)

NUM_IOT_READINGS = 50_000
NUM_DELIVERY_EVENTS = 20_000

def generate_iot_data(num_records, warehouses, sensor_types=None, days_back=60):
    if sensor_types is None:
        sensor_types = ["temperature", "humidity"]
    sensor_data = []
    now = datetime.now()

    for i in range(num_records):
        warehouse = random.choice(warehouses)
        timestamp = now - timedelta(days=random.randint(0, days_back), minutes=random.randint(0, 1440))
        sensor_type = random.choice(sensor_types)
        value = (
            random.uniform(15, 30) if sensor_type == "temperature"
            else random.uniform(30, 90)
        )
        sensor_data.append(
            IoTSensorData(
                record_id = f"IOT{i:06d}",
                timestamp = timestamp.isoformat(),
                warehouse_id = warehouse["warehouse_id"],
                sensor_type = sensor_type,
                value = round(value, 2)
            )
        )
    return sensor_data

def generate_delivery_events(num_records, warehouses, days_back=60):
    delivery_data = []
    now = datetime.now()
    status_options = ["pending", "in_transit", "delivered", "failed"]
    
    # Start coordinates (simulate cities)
    coords = {
        "New York": (40.7128, -74.0060),
        "Los Angeles": (34.0522, -118.2437),
        "Chicago": (41.8781, -87.6298),
        "Houston": (29.7604, -95.3698),
        "Phoenix": (33.4484, -112.0740)
    }
    
    for i in range(num_records):
        warehouse = random.choice(warehouses)
        city = warehouse["city"]
        lat, lon = coords.get(city, (40.0 + random.random(), -74.0 + random.random()))
        timestamp = now - timedelta(days=random.randint(0, days_back), hours=random.randint(0, 24))
        status = random.choices(
            status_options,
            weights=[0.1, 0.4, 0.45, 0.05]
        )[0]
        delivery_data.append(
            DeliveryRecord(
                delivery_id = f"D{i:06d}",
                timestamp = timestamp.isoformat(),
                shipment_id = f"SHP{random.randint(1000,9999)}",
                vehicle_id = f"V{random.randint(100,999)}",
                warehouse_id = warehouse["warehouse_id"],
                status = status,
                latitude = round(lat + random.uniform(-0.1, 0.1), 5),
                longitude = round(lon + random.uniform(-0.1, 0.1), 5)
            )
        )
    return delivery_data

if __name__ == "__main__":
    print("Generating IoT sensor data...")
    iot_data = generate_iot_data(NUM_IOT_READINGS, warehouses)

    print("Generating delivery event data...")
    delivery_events = generate_delivery_events(NUM_DELIVERY_EVENTS, warehouses)

    print("Writing IoT sensor and delivery event data to disk...")
    with open(DATA_DIR / "iot_sensor_data.json", "w") as f:
        json.dump(iot_data, f, indent=2)
    with open(DATA_DIR / "delivery_events.json", "w") as f:
        json.dump(delivery_events, f, indent=2)

    print(f"✓ Created {NUM_IOT_READINGS} IoT sensor records, {NUM_DELIVERY_EVENTS} delivery event records.")
