"""
Test Suite for SQL + NoSQL Polyglot Integration Layer
Academic Mini-Project: Advanced Database Technology (ADBT)
"""

import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.integration_service import integration_service
from services.mysql_service import mysql_service
from database.seed_databases import seed_mysql, seed_mongodb
from services.mongo_service import mongo_service


class TestIntegrationService(unittest.TestCase):
    def setUp(self):
        seed_mysql()
        self.svc = integration_service

    def test_get_combined_product_details(self):
        """
        Core ADBT Test:
        Verifies that product_id 101 retrieves:
        - MySQL: product_id, product_name, price, stock, category_name
        - MongoDB: description, sunlight, watering, care_instructions, reviews
        """
        plant = self.svc.get_product_details(101)
        self.assertIsNotNone(plant)

        # Verify SQL Attributes
        self.assertEqual(plant['product_id'], 101)
        self.assertIn('Monstera', plant['product_name'])
        self.assertEqual(plant['price'], 699.00)
        self.assertEqual(plant['category_name'], 'Indoor Plants')
        self.assertGreater(plant['stock'], 0)

        # Verify MongoDB Attributes
        self.assertIn('Swiss Cheese', plant['description'])
        self.assertIn('indirect sunlight', plant['sunlight'])
        self.assertIsInstance(plant['care_instructions'], list)
        self.assertGreaterEqual(len(plant['care_instructions']), 2)
        self.assertIn('tropical', plant['tags'])
        self.assertIsInstance(plant['reviews'], list)
        self.assertGreaterEqual(len(plant['reviews']), 2)
        self.assertEqual(plant['reviews'][0]['customer_name'], 'Aarav Sharma')

    def test_combined_catalog_search_and_filters(self):
        """Verifies filtering by category, tags, and keywords."""
        # 1. Filter by category
        indoor_plants = self.svc.get_catalog(category_id=1)
        self.assertGreaterEqual(len(indoor_plants), 4)
        for p in indoor_plants:
            self.assertEqual(p['category_id'], 1)

        # 2. Filter by MongoDB tag
        pet_safe_items = self.svc.get_catalog(tag='pet-safe')
        self.assertGreater(len(pet_safe_items), 0)
        for p in pet_safe_items:
            self.assertTrue('pet-safe' in p['tags'] or p.get('pet_safe'))

        # 3. Search keyword matching across both DBs
        search_res = self.svc.get_catalog(search_keyword='Monstera')
        self.assertGreaterEqual(len(search_res), 1)
        self.assertEqual(search_res[0]['product_id'], 101)

    def test_admin_dashboard_metrics(self):
        """Verifies polyglot dashboard data aggregation."""
        metrics = self.svc.get_dashboard_metrics()
        self.assertIn('total_customers', metrics)
        self.assertIn('total_products', metrics)
        self.assertIn('total_orders', metrics)
        self.assertIn('total_revenue', metrics)
        self.assertIn('total_reviews', metrics)
        self.assertIn('average_store_rating', metrics)

        self.assertGreaterEqual(metrics['total_customers'], 10)
        self.assertGreaterEqual(metrics['total_products'], 15)
        self.assertGreaterEqual(metrics['total_orders'], 10)
        self.assertGreater(metrics['total_revenue'], 5000.0)
        self.assertGreaterEqual(metrics['total_reviews'], 5)

    def test_create_and_delete_product_polyglot(self):
        """Verifies creating a product simultaneously across MySQL and MongoDB."""
        new_plant_data = {
            "category_id": 1,
            "product_name": "Calathea Orbifolia",
            "price": 549.00,
            "stock": 18,
            "description": "Exquisite large round leaves striped with metallic silver lines.",
            "plant_type": "Indoor Foliage",
            "sunlight": "Medium to bright indirect light.",
            "watering": "Keep moist with distilled water.",
            "soil_type": "Peat and perlite mix.",
            "temperature": "18°C - 24°C",
            "care_instructions": ["High humidity required.", "Do not use hard tap water."],
            "tags": ["silver-stripe", "indoor", "humidity-lover"],
            "indoor_outdoor": "Indoor",
            "pet_safe": True,
            "difficulty_level": "Moderate",
            "image_url": "/static/images/calathea.jpg"
        }

        # Create
        new_id = self.svc.create_product(new_plant_data)
        self.assertIsNotNone(new_id)

        # Verify SQL
        sql_prod = mysql_service.fetch_one("SELECT * FROM products WHERE product_id = %s", (new_id,))
        self.assertIsNotNone(sql_prod)
        self.assertEqual(sql_prod['product_name'], "Calathea Orbifolia")

        # Verify Mongo
        mongo_doc = mongo_service.get_plant_by_id(new_id)
        self.assertIsNotNone(mongo_doc)
        self.assertIn("silver lines", mongo_doc['description'])
        self.assertTrue(mongo_doc['pet_safe'])

        # Clean up
        mongo_service.delete_plant_details(new_id)
        mysql_service.execute("DELETE FROM inventory WHERE product_id = %s", (new_id,))
        mysql_service.execute("DELETE FROM products WHERE product_id = %s", (new_id,))


if __name__ == '__main__':
    unittest.main()
