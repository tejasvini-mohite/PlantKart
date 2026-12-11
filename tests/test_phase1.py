"""
Phase 1 Smoke Test
Verifies application factory, configuration loading, and basic routing.
"""

import unittest
import os
import sys

# Ensure PlantKart root is on sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from config import Config


class TestPhase1Setup(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.client = self.app.test_client()

    def test_config_loading(self):
        """Verify configuration fields exist and have correct defaults."""
        self.assertIsNotNone(self.app.config.get('SECRET_KEY'))
        self.assertEqual(self.app.config.get('MYSQL_DATABASE'), 'plantkart_sql_test')
        self.assertEqual(self.app.config.get('MONGO_DATABASE'), 'plantkart_nosql_test')

    def test_health_endpoint(self):
        """Verify health check endpoint returns 200 with polyglot metadata."""
        response = self.client.get('/health')
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data['status'], 'healthy')
        self.assertIn('polyglot_architecture', data)
        self.assertEqual(data['polyglot_architecture']['sql_database'], 'plantkart_sql_test')
        self.assertEqual(data['polyglot_architecture']['nosql_database'], 'plantkart_nosql_test')

    def test_index_endpoint(self):
        """Verify index endpoint responds with 200."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn('PlantKart', html)


if __name__ == '__main__':
    unittest.main()
