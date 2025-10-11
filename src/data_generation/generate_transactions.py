"""
Generate synthetic sales transactions and inventory movement events
"""

import random
import json
import yaml
from datetime import datetime, timedelta
from pathlib import Path

from src.data_generation.data_schema import SalesTransaction, InventoryMovement
from src.data_generation.static_entities import generate_products, generate_warehouses, generate_suppliers

# Load config (reuse from previous step)
with open("config/config.yaml") as f:
    CONFIG = yaml.safe_load(f)

DATA_DIR = Path("data/raw")
DATA_DIR.mkdir(exist_ok=True)

# Load generated static datasets
with open(DATA_DIR / "products.json") as f:
    products = json.load(f)
with open(DATA_DIR / "warehouses.json") as f:
    warehouses = json.load(f)
with open(DATA_DIR / "suppliers.json") as f:
    suppliers = json.load(f)

NUM_TRANSACTIONS = 500_000
NUM_MOVEMENTS = 250_000

def generate_sales_transactions(num_records, products, warehouses, days_back=365):
    transactions = []
    now = datetime.now()
    for i in range(num_records):
        product = random.choice(products)
        warehouse = random.choice(warehouses)
        timestamp = now - timedelta(days=random.randint(0, days_back), minutes=random.randint(0, 1440))
        quantity = random.randint(1, 20)
        price = round(product['price'] * (1 + random.uniform(-0.1, 0.1)), 2)  # add up to ±10% variation
        transactions.append(
            SalesTransaction(
                transaction_id=f"T{i:07d}",
                timestamp=timestamp.isoformat(),
                product_id=product['product_id'],
                warehouse_id=warehouse['warehouse_id'],
                quantity=quantity,
                price=price
            )
        )
    return transactions

def generate_inventory_movements(num_records, products, warehouses, days_back=365):
    movements = []
    movement_types = ['receive', 'ship', 'transfer', 'adjustment', 'return']
    now = datetime.now()
    for i in range(num_records):
        product = random.choice(products)
        warehouse = random.choice(warehouses)
        timestamp = now - timedelta(days=random.randint(0, days_back), hours=random.randint(0, 24))
        quantity = random.randint(-10, 40)  # allow for negative for shipments/returns
        movement_type = random.choices(
            movement_types,
            weights=[0.2, 0.4, 0.2, 0.1, 0.1]
        )[0]
        movements.append(
            InventoryMovement(
                event_id=f"E{i:07d}",
                timestamp=timestamp.isoformat(),
                product_id=product['product_id'],
                warehouse_id=warehouse['warehouse_id'],
                movement_type=movement_type,
                quantity=quantity
            )
        )
    return movements

if __name__ == "__main__":
    print("Generating sales transactions...")
    transactions = generate_sales_transactions(NUM_TRANSACTIONS, products, warehouses)

    print("Generating inventory movement events...")
    movements = generate_inventory_movements(NUM_MOVEMENTS, products, warehouses)

    print("Writing data to disk...")
    with open(DATA_DIR / "sales_transactions.json", "w") as f:
        json.dump(transactions, f, indent=2)
    with open(DATA_DIR / "inventory_movements.json", "w") as f:
        json.dump(movements, f, indent=2)

    print(f"✓ Created {NUM_TRANSACTIONS} sales transactions, {NUM_MOVEMENTS} inventory movements.")
