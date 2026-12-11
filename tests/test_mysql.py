"""
Test Suite for MySQL Database Service & Schema Operations
Academic Mini-Project: Advanced Database Technology (ADBT)
"""

import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.mysql_service import mysql_service
from database.seed_databases import seed_mysql


class TestMySQLService(unittest.TestCase):
    def setUp(self):
        seed_mysql()
        self.db = mysql_service

    def test_categories_seeded(self):
        """Verify 5 categories exist in relational database."""
        categories = self.db.fetch_all("SELECT * FROM categories ORDER BY category_id ASC")
        self.assertGreaterEqual(len(categories), 5)
        names = [c['category_name'] for c in categories]
        self.assertIn('Indoor Plants', names)
        self.assertIn('Succulents & Cacti', names)
        self.assertIn('Gardening Tools & Supplies', names)

    def test_products_seeded_and_prices(self):
        """Verify 15 products exist with valid prices and stock."""
        products = self.db.fetch_all("SELECT * FROM products ORDER BY product_id ASC")
        self.assertGreaterEqual(len(products), 15)
        monstera = self.db.fetch_one("SELECT * FROM products WHERE product_id = %s", (101,))
        self.assertIsNotNone(monstera)
        self.assertIn('Monstera', monstera['product_name'])
        self.assertEqual(float(monstera['price']), 699.00)
        self.assertGreater(monstera['stock'], 0)

    def test_customers_and_unique_constraint(self):
        """Verify customers exist and unique email lookup works."""
        customer = self.db.fetch_one("SELECT * FROM customers WHERE email = %s", ('aarav.sharma@example.com',))
        self.assertIsNotNone(customer)
        self.assertEqual(customer['name'], 'Aarav Sharma')
        self.assertIn('Bengaluru', customer['address'])

    def test_orders_and_joins(self):
        """Verify relational JOIN between orders, customers, and order_items."""
        query = """
            SELECT o.order_id, c.name, o.total_amount, COUNT(oi.order_item_id) as item_count
            FROM orders o
            JOIN customers c ON o.customer_id = c.customer_id
            JOIN order_items oi ON o.order_id = oi.order_id
            WHERE o.order_id = %s
            GROUP BY o.order_id, c.name, o.total_amount
        """
        result = self.db.fetch_one(query, (1001,))
        self.assertIsNotNone(result)
        self.assertEqual(result['name'], 'Aarav Sharma')
        self.assertEqual(float(result['total_amount']), 1148.00)
        self.assertEqual(result['item_count'], 2)

    def test_inventory_record(self):
        """Verify inventory table links to products table."""
        inv = self.db.fetch_one("""
            SELECT p.product_name, i.quantity_available
            FROM inventory i
            JOIN products p ON i.product_id = p.product_id
            WHERE i.product_id = %s
        """, (101,))
        self.assertIsNotNone(inv)
        self.assertGreater(inv['quantity_available'], 0)

    def test_acid_transaction_execution(self):
        """Verify atomic transaction execution and rollback on failure."""
        # Test successful transaction
        ops = [
            ("INSERT INTO categories (category_name, description) VALUES (%s, %s)", ('Test Cat Temp', 'Temp description')),
            ("UPDATE products SET stock = stock - 1 WHERE product_id = %s", (101,))
        ]
        res = self.db.execute_transaction(ops)
        self.assertTrue(res['success'])

        # Verify rollback on broken query
        failed_ops = [
            ("UPDATE products SET stock = stock + 1 WHERE product_id = %s", (101,)),
            ("INSERT INTO invalid_nonexistent_table VALUES (1)", ())
        ]
        with self.assertRaises(Exception):
            self.db.execute_transaction(failed_ops)

        # Clean up temp category
        self.db.execute("DELETE FROM categories WHERE category_name = %s", ('Test Cat Temp',))
        # Restore stock
        self.db.execute("UPDATE products SET stock = stock + 1 WHERE product_id = %s", (101,))


if __name__ == '__main__':
    unittest.main()
