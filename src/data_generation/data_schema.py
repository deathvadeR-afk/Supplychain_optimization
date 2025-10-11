"""
Data Schemas for Supply Chain Optimization
-------------------------------------------
Defines the structure for product, warehouse, supplier, transaction, inventory, sensor, and delivery data.
"""

from typing import TypedDict, Dict, Any, List
import datetime

class Product(TypedDict):
    product_id: str
    name: str
    category: str
    price: float
    supplier_id: str

class Warehouse(TypedDict):
    warehouse_id: str
    city: str
    state: str
    capacity: int

class Supplier(TypedDict):
    supplier_id: str
    name: str
    contact: str
    reliability: float  # 0 to 1
    lead_time_days: int

class SalesTransaction(TypedDict):
    transaction_id: str
    timestamp: datetime.datetime
    product_id: str
    warehouse_id: str
    quantity: int
    price: float

class InventoryMovement(TypedDict):
    event_id: str
    timestamp: datetime.datetime
    product_id: str
    warehouse_id: str
    movement_type: str  # 'receive', 'ship', 'transfer', etc.
    quantity: int

class IoTSensorData(TypedDict):
    record_id: str
    timestamp: datetime.datetime
    warehouse_id: str
    sensor_type: str    # 'temperature', 'humidity'
    value: float

class DeliveryRecord(TypedDict):
    delivery_id: str
    timestamp: datetime.datetime
    shipment_id: str
    vehicle_id: str
    warehouse_id: str
    status: str         # 'in_transit', 'delivered', etc.
    latitude: float
    longitude: float
