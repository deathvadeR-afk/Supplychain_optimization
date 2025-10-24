-- Products Table
CREATE TABLE products (
    product_id VARCHAR(32) PRIMARY KEY,
    name VARCHAR(128),
    category VARCHAR(64),
    price NUMERIC(10,2),
    supplier_id VARCHAR(32)
);

-- Warehouses Table
CREATE TABLE warehouses (
    warehouse_id VARCHAR(32) PRIMARY KEY,
    city VARCHAR(64),
    state VARCHAR(32),
    capacity INTEGER
);

-- Suppliers Table
CREATE TABLE suppliers (
    supplier_id VARCHAR(32) PRIMARY KEY,
    name VARCHAR(128),
    contact VARCHAR(64),
    reliability FLOAT,
    lead_time_days INTEGER
);

-- Sales Transactions Table
CREATE TABLE sales_transactions (
    transaction_id VARCHAR(32) PRIMARY KEY,
    timestamp TIMESTAMP,
    product_id VARCHAR(32),
    warehouse_id VARCHAR(32),
    quantity INTEGER,
    price NUMERIC(10,2)
);

-- Inventory Movements Table
CREATE TABLE inventory_movements (
    event_id VARCHAR(32) PRIMARY KEY,
    timestamp TIMESTAMP,
    product_id VARCHAR(32),
    warehouse_id VARCHAR(32),
    movement_type VARCHAR(32),
    quantity INTEGER
);

-- IoT Sensor Data Table
CREATE TABLE iot_sensor_data (
    record_id VARCHAR(32) PRIMARY KEY,
    timestamp TIMESTAMP,
    warehouse_id VARCHAR(32),
    sensor_type VARCHAR(32),
    value FLOAT
);

-- Delivery Events Table
CREATE TABLE delivery_events (
    delivery_id VARCHAR(32) PRIMARY KEY,
    timestamp TIMESTAMP,
    shipment_id VARCHAR(32),
    vehicle_id VARCHAR(32),
    warehouse_id VARCHAR(32),
    status VARCHAR(32),
    latitude FLOAT,
    longitude FLOAT
);
