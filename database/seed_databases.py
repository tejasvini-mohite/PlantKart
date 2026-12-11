"""
PlantKart Database Seeder
Unified seeding script for both MySQL and MongoDB databases.
Academic Mini-Project: Advanced Database Technology (ADBT)
"""

import os
import sys

# Add project root to sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.mysql_service import mysql_service
from services.mongo_service import mongo_service
from database.products_catalog_data import PRODUCTS_MASTER


def seed_mongodb():
    """Seeds MongoDB plant_details collection with 100 rich documents."""
    print("\n--- Seeding MongoDB (plantkart_nosql.plant_details) ---")
    col = mongo_service.get_collection()
    # Clear existing documents
    col.delete_many({})

    # 100 rich polymorphic documents from master dataset
    plant_documents = [dict(p) for p in PRODUCTS_MASTER]

    # Seed sample customer reviews for key demo items
    demo_reviews = {
        101: [
            {"review_id": "rev_101_1", "customer_id": 1, "customer_name": "Aarav Sharma", "rating": 5.0, "comment": "Magnificent foliage! Arrived safely packed with vibrant green leaves and strong roots.", "review_date": "2026-08-02 16:00:00"},
            {"review_id": "rev_101_2", "customer_id": 9, "customer_name": "Manish Kapoor", "rating": 4.6, "comment": "Grew a new fenestrated leaf within 3 weeks of potting. Highly recommended!", "review_date": "2026-08-10 14:00:00"}
        ],
        102: [
            {"review_id": "rev_102_1", "customer_id": 2, "customer_name": "Diya Patel", "rating": 5.0, "comment": "Indestructible plant. Survives my dim bedroom and low watering schedule effortlessly.", "review_date": "2026-08-03 11:30:00"},
            {"review_id": "rev_102_2", "customer_id": 6, "customer_name": "Ananya Sen", "rating": 4.8, "comment": "Crisp yellow margins and healthy upright stalks. Excellent air purifier.", "review_date": "2026-08-07 14:00:00"}
        ],
        104: [
            {"review_id": "rev_104_1", "customer_id": 4, "customer_name": "Meera Iyer", "rating": 4.9, "comment": "Bloomed gorgeous white spathes within days of placing near the east balcony window.", "review_date": "2026-08-05 12:00:00"}
        ],
        115: [
            {"review_id": "rev_115_1", "customer_id": 5, "customer_name": "Vikram Deshmukh", "rating": 5.0, "comment": "My repotted Monsteras and Snake Plants are thriving! No fungus gnats at all.", "review_date": "2026-08-06 19:00:00"},
            {"review_id": "rev_115_2", "customer_id": 7, "customer_name": "Aditya Rao", "rating": 4.8, "comment": "Rich, fluffy texture and retains just the right amount of water.", "review_date": "2026-08-08 16:30:00"}
        ]
    }

    for doc in plant_documents:
        pid = doc["product_id"]
        if pid in demo_reviews:
            doc["reviews"] = demo_reviews[pid]
            # Recalculate average rating
            ratings = [r["rating"] for r in doc["reviews"]]
            doc["average_rating"] = round(sum(ratings) / len(ratings), 1)

    col.insert_many(plant_documents)
    mongo_service.init_indexes()
    print(f"[OK] MongoDB: Inserted {len(plant_documents)} plant detail documents successfully.")


def seed_mysql():
    """Seeds MySQL relational database tables."""
    print("\n--- Seeding Relational SQL Database (plantkart_sql) ---")
    schema_path = os.path.join(os.path.dirname(__file__), 'mysql_schema.sql')
    sample_data_path = os.path.join(os.path.dirname(__file__), 'mysql_sample_data.sql')

    if mysql_service.is_mysql_connected():
        print("[*] Executing MySQL schema DDL on live MySQL Server...")
        mysql_service.execute_script(schema_path)
        print("[*] Inserting MySQL sample seed data...")
        mysql_service.execute_script(sample_data_path)
        print("[OK] MySQL live database seeded successfully.")
    else:
        mysql_service.reset_database()
        cats = mysql_service.fetch_all("SELECT COUNT(*) as cnt FROM categories")
        prods = mysql_service.fetch_all("SELECT COUNT(*) as cnt FROM products")
        print(f"[OK] SQL Engine active: {cats[0]['cnt']} categories, {prods[0]['cnt']} products loaded.")


def main():
    print("==================================================")
    print(" PlantKart Polyglot Database Seeder (ADBT Project)")
    print("==================================================")
    seed_mysql()
    seed_mongodb()
    print("\n[OK] Polyglot database initialization complete!\n")


if __name__ == '__main__':
    main()
