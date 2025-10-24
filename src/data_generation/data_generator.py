"""
Data generator for supply chain optimization project.
Creates static and dynamic datasets for use in pipeline, APIs, ML, etc.
"""

import yaml
import os
import json
from pathlib import Path
from src.data_generation.static_entities import generate_products, generate_warehouses, generate_suppliers
from src.data_generation.data_schema import *
from src.data_generation.generator_utils import random_datetime
from datetime import datetime, timedelta
import random

# Load config
config_path = os.getenv("CONFIG_PATH", "config/config.yaml")
with open(config_path) as f:
    CONFIG = yaml.safe_load(f)

DATA_DIR = Path("data/raw")
DATA_DIR.mkdir(parents=True, exist_ok=True)

# 1. Generate Suppliers, Warehouses, Products
suppliers = generate_suppliers(CONFIG["data_generation"]["num_suppliers"])
warehouses = generate_warehouses(CONFIG["warehouses"]["locations"])
supplier_ids = [s["supplier_id"] for s in suppliers]
categories = CONFIG["products"]["categories"]
products = generate_products(CONFIG["data_generation"]["num_products"], supplier_ids, categories)

# Save static entity data
with open(DATA_DIR / "suppliers.json", "w") as f:
    json.dump(suppliers, f, indent=2)
with open(DATA_DIR / "warehouses.json", "w") as f:
    json.dump(warehouses, f, indent=2)
with open(DATA_DIR / "products.json", "w") as f:
    json.dump(products, f, indent=2)

print(f"Generated: {len(products)} products, {len(warehouses)} warehouses, {len(suppliers)} suppliers.")

# You can continue with dynamic data (transactions, inventory) in similar modular functions
