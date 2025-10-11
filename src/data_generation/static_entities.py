"""
Generate static entities: products, warehouses, suppliers.
"""
import random
import faker
from .generator_utils import random_id, random_float
from .data_schema import Product, Warehouse, Supplier

fake = faker.Faker()

def generate_products(num_products, supplier_ids, categories):
    products = []
    for _ in range(num_products):
        supplier_id = random.choice(supplier_ids)
        category = random.choice(categories)
        p = Product(
            product_id=random_id("P", 6),
            name = (
                fake.word().capitalize()
                + " "
                + fake.word().capitalize()
                + " "
                + str(random.randint(100, 999))
            ),
            category=category,
            price=random_float(2, 500, 2),
            supplier_id=supplier_id
        )
        products.append(p)
    return products

def generate_warehouses(locations):
    warehouses = []
    for idx, loc in enumerate(locations):
        w = Warehouse(
            warehouse_id=random_id("W", 4),
            city=loc["city"],
            state=loc["state"],
            capacity=loc.get("capacity", 10000),
        )
        warehouses.append(w)
    return warehouses

def generate_suppliers(num_suppliers):
    suppliers = []
    for _ in range(num_suppliers):
        s = Supplier(
            supplier_id=random_id("S", 5),
            name=fake.unique.company(),
            contact=fake.unique.phone_number(),
            reliability=random_float(0.75, 0.99, 2),
            lead_time_days=random.randint(2, 14)
        )
        suppliers.append(s)
    return suppliers
