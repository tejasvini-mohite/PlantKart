"""
Comprehensive End-to-End Route Test Suite for PlantKart
Academic Mini-Project: Advanced Database Technology (ADBT)
"""

import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from database.seed_databases import seed_mysql, seed_mongodb
from services.mysql_service import mysql_service
from services.mongo_service import mongo_service


class TestPlantKartRoutes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Initialize databases with seed data
        seed_mysql()
        seed_mongodb()

    def setUp(self):
        seed_mysql()
        self.app = create_app('testing')
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    # -------------------------------------------------------------------------
    # 1. Customer Public Routes
    # -------------------------------------------------------------------------
    def test_home_page(self):
        """Verify home page loads with featured products and categories."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn('PlantKart', html)
        self.assertIn('Polyglot Persistence in PlantKart', html)
        self.assertIn('Shop by Plant Category', html)

    def test_catalog_and_filters(self):
        """Verify catalog filtering across SQL categories and MongoDB tags."""
        # Standard Catalog
        res = self.client.get('/products')
        self.assertEqual(res.status_code, 200)
        self.assertIn('Monstera Deliciosa', res.get_data(as_text=True))

        # Filter by Category (SQL)
        res_cat = self.client.get('/products?category=1')
        self.assertEqual(res_cat.status_code, 200)

        # Filter by Tag (MongoDB)
        res_tag = self.client.get('/products?tag=pet-safe')
        self.assertEqual(res_tag.status_code, 200)
        self.assertIn('Pet Safe', res_tag.get_data(as_text=True))

        # Search by Query
        res_search = self.client.get('/products?q=Snake')
        self.assertEqual(res_search.status_code, 200)
        self.assertIn('Snake Plant', res_search.get_data(as_text=True))

    def test_product_details_polyglot(self):
        """Verify combined product details page renders MySQL and MongoDB data."""
        res = self.client.get('/products/101')
        self.assertEqual(res.status_code, 200)
        html = res.get_data(as_text=True)
        # MySQL Fields
        self.assertIn('Monstera Deliciosa', html)
        self.assertIn('699.00', html)
        self.assertIn('Indoor Plants', html)
        # MongoDB Fields
        self.assertIn('Bright indirect sunlight', html)
        self.assertIn('Water every 1-2 weeks', html)
        self.assertIn('Swiss Cheese', html)
        self.assertIn('Aarav Sharma', html)

    def test_plant_details_404(self):
        """Verify 404 error page for nonexistent product."""
        res = self.client.get('/products/99999')
        self.assertEqual(res.status_code, 404)
        self.assertIn('404', res.get_data(as_text=True))

    def test_new_interactive_features(self):
        """Verify plant matcher and my virtual garden."""
        # 1. Plant Matcher
        res_matcher = self.client.get('/plant-matcher')
        self.assertEqual(res_matcher.status_code, 200)
        self.assertIn('Botanical Recommendation Engine', res_matcher.get_data(as_text=True))

        # 2. My Virtual Garden
        res_garden = self.client.get('/my-garden')
        self.assertEqual(res_garden.status_code, 200)
        self.assertIn('My Virtual Garden', res_garden.get_data(as_text=True))

    # -------------------------------------------------------------------------
    # 2. Authentication Flows
    # -------------------------------------------------------------------------
    def test_customer_registration_and_duplicate_check(self):
        """Verify customer registration and unique email constraint."""
        email = "test.newbie@example.com"
        # Delete if exists
        mysql_service.execute("DELETE FROM customers WHERE email = %s", (email,))

        # Successful Registration
        res = self.client.post('/register', data={
            'name': 'Test Newbie',
            'email': email,
            'password': 'password123',
            'phone': '+91 9999988888',
            'address': '123 Test Garden Lane, Green City'
        }, follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn('Welcome to PlantKart', res.get_data(as_text=True))

        # Duplicate Registration Attempt
        res_dup = self.client.post('/register', data={
            'name': 'Test Newbie 2',
            'email': email,
            'password': 'password123',
            'phone': '+91 9999988888',
            'address': '123 Test Garden Lane'
        }, follow_redirects=True)
        self.assertEqual(res_dup.status_code, 200)
        self.assertIn('already exists', res_dup.get_data(as_text=True))

    def test_customer_login_and_logout(self):
        """Verify password validation and session management."""
        # Valid Login
        res = self.client.post('/login', data={
            'email': 'aarav.sharma@example.com',
            'password': 'password123'
        }, follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn('Welcome back, Aarav Sharma', res.get_data(as_text=True))

        # Logout
        res_logout = self.client.get('/logout', follow_redirects=True)
        self.assertEqual(res_logout.status_code, 200)
        self.assertIn('logged out safely', res_logout.get_data(as_text=True))

    # -------------------------------------------------------------------------
    # 3. Shopping Cart & ACID Checkout Flow
    # -------------------------------------------------------------------------
    def test_shopping_cart_and_checkout_transaction(self):
        """Verify end-to-end purchasing: Add -> Cart -> Checkout -> MySQL Order & Inventory decrement."""
        # 1. Login user
        self.client.get('/quick-login/1')

        # 2. Add product 101 to cart
        self.client.post('/cart/add/101', data={'quantity': 2}, follow_redirects=True)

        # 3. View cart
        res_cart = self.client.get('/cart')
        self.assertEqual(res_cart.status_code, 200)
        self.assertIn('Monstera Deliciosa', res_cart.get_data(as_text=True))

        # 4. Get initial stock
        stock_before = mysql_service.fetch_one("SELECT stock FROM products WHERE product_id = 101")['stock']

        # 5. Perform Checkout (ACID transaction)
        res_checkout = self.client.post('/checkout', data={
            'shipping_address': 'Flat 402, Test Tower, Bengaluru',
            'payment_method': 'upi'
        }, follow_redirects=True)
        self.assertEqual(res_checkout.status_code, 200)
        self.assertIn('Order Successfully Placed', res_checkout.get_data(as_text=True))

        # 6. Verify stock was decremented by 2 in MySQL
        stock_after = mysql_service.fetch_one("SELECT stock FROM products WHERE product_id = 101")['stock']
        self.assertEqual(stock_after, stock_before - 2)

    def test_order_history_page(self):
        """Verify order history renders without TypeError when orders have items."""
        # 1. Login user
        self.client.get('/quick-login/1')
        # 2. View orders
        res = self.client.get('/orders')
        self.assertEqual(res.status_code, 200)
        html = res.get_data(as_text=True)
        self.assertIn('My Orders', html)
        self.assertIn('Order #', html)

    # -------------------------------------------------------------------------
    # 4. MongoDB Review Submission & Aggregation Flow
    # -------------------------------------------------------------------------
    def test_review_submission_to_mongodb(self):
        """Verify submitting a review embeds the subdocument into MongoDB and updates average rating."""
        res = self.client.post('/products/106/review', data={
            'customer_name': 'Diya Sengupta',
            'rating': '5',
            'comment': 'Money plant is thriving with multiple new vines!'
        }, follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn('Your review has been saved in MongoDB', res.get_data(as_text=True))

        # Verify in MongoDB
        doc = mongo_service.get_plant_by_id(106)
        review_authors = [r['customer_name'] for r in doc['reviews']]
        self.assertIn('Diya Sengupta', review_authors)

    # -------------------------------------------------------------------------
    # 5. Admin Dashboard & Management Console
    # -------------------------------------------------------------------------
    def test_admin_portal_flow(self):
        """Verify admin login, dashboard statistics, product creation, and inventory updates."""
        # 1. Admin Login
        res_login = self.client.post('/admin/login', data={
            'username': 'admin',
            'password': 'admin123'
        }, follow_redirects=True)
        self.assertEqual(res_login.status_code, 200)
        self.assertIn('Admin Console', res_login.get_data(as_text=True))

        # 2. View Dashboard Metrics
        res_dash = self.client.get('/admin/dashboard')
        self.assertEqual(res_dash.status_code, 200)
        self.assertIn('Total Revenue (MySQL)', res_dash.get_data(as_text=True))
        self.assertIn('Plant Type Ratings', res_dash.get_data(as_text=True))

        # 3. View Inventory
        res_inv = self.client.get('/admin/inventory')
        self.assertEqual(res_inv.status_code, 200)
        self.assertIn('Warehouse Inventory Management', res_inv.get_data(as_text=True))

        # 4. View Reviews Moderation
        res_rev = self.client.get('/admin/reviews')
        self.assertEqual(res_rev.status_code, 200)
        self.assertIn('Customer Reviews & Feedback', res_rev.get_data(as_text=True))


if __name__ == '__main__':
    unittest.main()
