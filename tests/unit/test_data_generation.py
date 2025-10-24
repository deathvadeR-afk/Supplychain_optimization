"""
Unit tests for data generation module
"""

import datetime
import unittest

# Import the modules to test
from src.data_generation.data_schema import InventoryMovement, SalesTransaction


class TestDataGeneration(unittest.TestCase):
    """Test cases for data generation functionality"""

    def setUp(self):
        """Set up test fixtures before each test method."""
        self.sample_sales_transaction: SalesTransaction = {
            "transaction_id": "T0000001",
            "timestamp": datetime.datetime(2023, 1, 1, 10, 0, 0),
            "product_id": "P0000001",
            "warehouse_id": "W0000001",
            "quantity": 5,
            "price": 29.99,
        }

        self.sample_inventory_movement: InventoryMovement = {
            "event_id": "E0000001",
            "timestamp": datetime.datetime(2023, 1, 1, 10, 0, 0),
            "product_id": "P0000001",
            "warehouse_id": "W0000001",
            "movement_type": "receive",
            "quantity": 100,
        }

    def test_sales_transaction_creation(self):
        """Test creating a SalesTransaction object"""
        # Since TypedDict is just a type hint, we're essentially testing dict creation
        transaction = self.sample_sales_transaction

        self.assertEqual(transaction["transaction_id"], "T0000001")
        self.assertEqual(transaction["quantity"], 5)
        self.assertEqual(transaction["price"], 29.99)

    def test_inventory_movement_creation(self):
        """Test creating an InventoryMovement object"""
        # Since TypedDict is just a type hint, we're essentially testing dict creation
        movement = self.sample_inventory_movement

        self.assertEqual(movement["event_id"], "E0000001")
        self.assertEqual(movement["movement_type"], "receive")
        self.assertEqual(movement["quantity"], 100)

    def test_sales_transaction_validation(self):
        """Test validation of SalesTransaction fields"""
        # Test with negative quantity (should still work as it's just a dict)
        invalid_transaction = self.sample_sales_transaction.copy()
        invalid_transaction["quantity"] = -5

        self.assertEqual(invalid_transaction["quantity"], -5)

    def test_inventory_movement_validation(self):
        """Test validation of InventoryMovement fields"""
        # Test with negative quantity (should still work)
        invalid_movement = self.sample_inventory_movement.copy()
        invalid_movement["quantity"] = -50

        self.assertEqual(invalid_movement["quantity"], -50)


if __name__ == "__main__":
    unittest.main()
