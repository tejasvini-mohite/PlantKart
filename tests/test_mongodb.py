"""
Test Suite for MongoDB Database Service & Document Operations
Academic Mini-Project: Advanced Database Technology (ADBT)
"""

import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.mongo_service import mongo_service
from database.seed_databases import seed_mongodb


class TestMongoService(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Seed MongoDB before running tests
        seed_mongodb()

    def setUp(self):
        self.mongo = mongo_service

    def test_plant_details_count(self):
        """Verify plant detail documents exist."""
        plants = self.mongo.get_all_plants()
        self.assertGreaterEqual(len(plants), 15)

    def test_plant_by_product_id(self):
        """Verify fetching document by product_id integer."""
        doc = self.mongo.get_plant_by_id(101)
        self.assertIsNotNone(doc)
        self.assertEqual(doc['product_id'], 101)
        self.assertEqual(doc['plant_type'], 'Indoor Foliage')
        self.assertIn('Monstera', doc['description'])
        self.assertIn('indirect sunlight', doc['sunlight'])
        self.assertIsInstance(doc['care_instructions'], list)
        self.assertGreater(len(doc['care_instructions']), 0)
        self.assertIn('tropical', doc['tags'])

    def test_polymorphic_schema_fields(self):
        """Verify polymorphic schema differences between plants."""
        # Flowering plant has flowering_season
        flowering_doc = self.mongo.get_plant_by_id(104)
        self.assertIn('flowering_season', flowering_doc)

        # Tool/supply does not have sunlight/flowering
        tool_doc = self.mongo.get_plant_by_id(114)
        self.assertEqual(tool_doc['plant_type'], 'Gardening Tool')

    def test_embedded_reviews_array(self):
        """Verify embedded review documents inside plant_details."""
        doc = self.mongo.get_plant_by_id(102)
        reviews = doc.get('reviews', [])
        self.assertGreaterEqual(len(reviews), 2)
        rev1 = reviews[0]
        self.assertIn('customer_name', rev1)
        self.assertIn('rating', rev1)
        self.assertIn('comment', rev1)

    def test_add_review_and_recalculate_rating(self):
        """Verify pushing a new review document updates reviews array & avg rating."""
        res = self.mongo.add_review(
            product_id=113,
            customer_id=3,
            customer_name="Rohan Verma",
            rating=5.0,
            comment="Spider plant arrived in top health, spreading lots of baby shoots!"
        )
        self.assertIsNotNone(res)
        self.assertEqual(res['rating'], 5.0)

        # Verify review persisted in MongoDB
        updated_doc = self.mongo.get_plant_by_id(113)
        self.assertEqual(len(updated_doc['reviews']), 1)
        self.assertEqual(updated_doc['reviews'][0]['customer_name'], "Rohan Verma")
        self.assertEqual(updated_doc['average_rating'], 5.0)

    def test_keyword_search(self):
        """Verify MongoDB regex search across multiple attributes."""
        results = self.mongo.search_by_keyword("succulent")
        self.assertGreater(len(results), 0)
        product_ids = [p['product_id'] for p in results]
        self.assertTrue(102 in product_ids or 107 in product_ids or 108 in product_ids)

    def test_aggregation_pipeline(self):
        """Verify MongoDB aggregation pipeline for ratings and stats."""
        stats = self.mongo.get_overall_stats()
        self.assertGreaterEqual(stats['total_plants'], 15)
        self.assertGreater(stats['total_reviews'], 5)
        self.assertGreater(stats['overall_avg_rating'], 4.0)


if __name__ == '__main__':
    unittest.main()
