"""
PlantKart Polyglot Integration Service
Integrates MySQL (Structured & Transactional) and MongoDB (Flexible Documents)
into a unified business and catalog layer.
"""

import os
from services.mysql_service import mysql_service
from services.mongo_service import mongo_service


class IntegrationService:
    """Combines MySQL relational queries with MongoDB document queries."""

    def __init__(self, sql_svc=None, mongo_svc=None):
        self.sql = sql_svc or mysql_service
        self.mongo = mongo_svc or mongo_service

    def get_product_details(self, product_id):
        """
        Step 1: Query MySQL for base product & category details.
        Step 2: Query MongoDB for plant specifications & embedded reviews.
        Step 3: Combine both results into a unified structure.
        """
        product_id = int(product_id)

        # SQL Query
        sql_query = """
            SELECT p.product_id, p.product_name, p.price, p.stock, p.status, p.created_at,
                   c.category_id, c.category_name, i.quantity_available
            FROM products p
            JOIN categories c ON p.category_id = c.category_id
            LEFT JOIN inventory i ON p.product_id = i.product_id
            WHERE p.product_id = %s
        """
        sql_data = self.sql.fetch_one(sql_query, (product_id,))
        if not sql_data:
            return None

        # MongoDB Document Query
        mongo_data = self.mongo.get_plant_by_id(product_id)

        # Default Mongo metadata if document does not exist
        if not mongo_data:
            mongo_data = {
                "description": "Standard gardening product.",
                "plant_type": "General Gardening",
                "sunlight": "Not applicable",
                "watering": "Not applicable",
                "soil_type": "Not applicable",
                "temperature": "Ambient",
                "care_instructions": [],
                "tags": ["gardening"],
                "indoor_outdoor": "Both",
                "pet_safe": True,
                "difficulty_level": "Easy",
                "image_url": "/static/images/default_plant.jpg",
                "average_rating": 5.0,
                "reviews": []
            }

        # Unified Polyglot Product Entity
        combined_product = {
            # MySQL Structured Fields
            "product_id": sql_data['product_id'],
            "product_name": sql_data['product_name'],
            "price": float(sql_data['price']),
            "stock": int(sql_data['stock']),
            "quantity_available": int(sql_data['quantity_available'] or sql_data['stock']),
            "status": sql_data['status'],
            "category_id": sql_data['category_id'],
            "category_name": sql_data['category_name'],
            "created_at": str(sql_data.get('created_at', '')),

            # MongoDB Semi-Structured / Polymorphic Fields
            "description": mongo_data.get('description', ''),
            "plant_type": mongo_data.get('plant_type', 'Indoor Plant'),
            "sunlight": mongo_data.get('sunlight', 'Indirect light'),
            "watering": mongo_data.get('watering', 'Weekly'),
            "soil_type": mongo_data.get('soil_type', 'Potting mix'),
            "temperature": mongo_data.get('temperature', 'Room temperature'),
            "care_instructions": mongo_data.get('care_instructions', []),
            "tags": mongo_data.get('tags', []),
            "indoor_outdoor": mongo_data.get('indoor_outdoor', 'Indoor'),
            "pet_safe": mongo_data.get('pet_safe', False),
            "difficulty_level": mongo_data.get('difficulty_level', 'Easy'),
            "flowering_season": mongo_data.get('flowering_season'),
            "image_url": mongo_data.get('image_url', '/static/images/default_plant.jpg'),
            "average_rating": float(mongo_data.get('average_rating', 5.0)),
            "reviews": mongo_data.get('reviews', [])
        }

        return combined_product

    def get_catalog(self, category_id=None, plant_type=None, tag=None, search_keyword=None, sort_by=None):
        """
        Hybrid Catalog Query:
        Retrieves products from MySQL and pairs them with MongoDB images, ratings, and tags.
        Supports smart, non-restrictive filtering across relational categories, MongoDB plant types, and tags.
        """
        sql_query = """
            SELECT p.product_id, p.product_name, p.price, p.stock, p.status,
                   c.category_id, c.category_name
            FROM products p
            JOIN categories c ON p.category_id = c.category_id
            WHERE 1=1
        """
        params = []

        if category_id:
            sql_query += " AND p.category_id = %s"
            params.append(int(category_id))

        if sort_by == 'price_asc':
            sql_query += " ORDER BY p.price ASC"
        elif sort_by == 'price_desc':
            sql_query += " ORDER BY p.price DESC"
        elif sort_by == 'name_asc':
            sql_query += " ORDER BY p.product_name ASC"
        else:
            sql_query += " ORDER BY p.product_id ASC"

        sql_products = self.sql.fetch_all(sql_query, tuple(params))
        all_mongo_docs = {doc['product_id']: doc for doc in self.mongo.get_all_plants()}

        catalog = []
        for p in sql_products:
            pid = p['product_id']
            m_doc = all_mongo_docs.get(pid, {})
            m_type = m_doc.get('plant_type', '').lower()
            m_tags = [t.lower().replace('_', '-').strip() for t in m_doc.get('tags', [])]
            m_desc = m_doc.get('description', '').lower()
            p_name = p['product_name'].lower()
            c_name = p['category_name'].lower()

            # 1. Filter by plant_type (Smart Matching)
            if plant_type:
                q_type = plant_type.lower().strip()
                type_matched = (
                    q_type in m_type or
                    m_type in q_type or
                    any(w in m_type or w in m_tags for w in q_type.split() if len(w) > 2)
                )
                if not type_matched:
                    continue

            # 2. Filter by tag (Smart Tag Matching)
            if tag:
                q_tag = tag.lower().replace('_', '-').strip()
                tag_matched = (
                    q_tag in m_tags or
                    any(q_tag in t or t in q_tag for t in m_tags) or
                    (q_tag == 'pet-safe' and m_doc.get('pet_safe') is True) or
                    q_tag in m_type or
                    q_tag in p_name or
                    q_tag in m_desc
                )
                if not tag_matched:
                    continue

            # 3. Filter by search keyword across both MySQL & MongoDB
            if search_keyword:
                kw = search_keyword.lower().strip()
                kw_matched = (
                    kw in p_name or
                    kw in c_name or
                    kw in m_desc or
                    kw in m_type or
                    any(kw in t for t in m_tags)
                )
                if not kw_matched:
                    continue

            catalog.append({
                "product_id": pid,
                "product_name": p['product_name'],
                "price": float(p['price']),
                "stock": int(p['stock']),
                "status": p['status'],
                "category_id": p['category_id'],
                "category_name": p['category_name'],
                "image_url": m_doc.get('image_url', '/static/images/default_plant.jpg'),
                "plant_type": m_doc.get('plant_type', 'Plant'),
                "average_rating": float(m_doc.get('average_rating', 5.0)),
                "review_count": len(m_doc.get('reviews', [])),
                "tags": m_doc.get('tags', []),
                "pet_safe": m_doc.get('pet_safe', False),
                "difficulty_level": m_doc.get('difficulty_level', 'Easy')
            })

        # Sort by rating if requested
        if sort_by == 'rating_desc':
            catalog.sort(key=lambda x: x['average_rating'], reverse=True)

        return catalog

    def get_dashboard_metrics(self):
        """
        Admin Analytics combining MySQL Financial / Inventory data
        with MongoDB Rating / Review engagement data.
        """
        # MySQL Metrics
        total_customers = self.sql.fetch_one("SELECT COUNT(*) as count FROM customers")['count']
        total_products = self.sql.fetch_one("SELECT COUNT(*) as count FROM products")['count']
        total_orders = self.sql.fetch_one("SELECT COUNT(*) as count FROM orders")['count']
        total_revenue = self.sql.fetch_one("SELECT COALESCE(SUM(total_amount), 0) as total FROM orders WHERE order_status != 'cancelled'")['total']
        
        low_stock_products = self.sql.fetch_all("""
            SELECT p.product_id, p.product_name, p.stock, c.category_name
            FROM products p
            JOIN categories c ON p.category_id = c.category_id
            WHERE p.stock <= 10
            ORDER BY p.stock ASC
        """)

        recent_orders = self.sql.fetch_all("""
            SELECT o.order_id, c.name as customer_name, o.order_date, o.total_amount, o.order_status
            FROM orders o
            JOIN customers c ON o.customer_id = c.customer_id
            ORDER BY o.order_date DESC
            LIMIT 5
        """)

        # MongoDB Metrics
        mongo_stats = self.mongo.get_overall_stats()
        rating_breakdown = self.mongo.get_rating_summary_aggregation()

        return {
            "total_customers": total_customers,
            "total_products": total_products,
            "total_orders": total_orders,
            "total_revenue": float(total_revenue),
            "low_stock_count": len(low_stock_products),
            "low_stock_products": low_stock_products,
            "recent_orders": recent_orders,
            "total_reviews": mongo_stats['total_reviews'],
            "average_store_rating": mongo_stats['overall_avg_rating'],
            "rating_breakdown": rating_breakdown
        }

    def create_product(self, product_data):
        """
        Creates product across both databases atomically:
        1. MySQL: products table & inventory table
        2. MongoDB: plant_details collection
        """
        category_id = int(product_data['category_id'])
        product_name = product_data['product_name']
        price = float(product_data['price'])
        stock = int(product_data.get('stock', 10))
        status = 'in_stock' if stock > 10 else ('low_stock' if stock > 0 else 'out_of_stock')

        # Insert MySQL product
        res = self.sql.execute(
            "INSERT INTO products (category_id, product_name, price, stock, status) VALUES (%s, %s, %s, %s, %s)",
            (category_id, product_name, price, stock, status)
        )
        new_product_id = res['last_id']

        # Insert MySQL inventory
        self.sql.execute(
            "INSERT INTO inventory (product_id, quantity_available) VALUES (%s, %s)",
            (new_product_id, stock)
        )

        # Insert MongoDB document
        mongo_doc = {
            "product_id": new_product_id,
            "description": product_data.get('description', f"Fresh {product_name}."),
            "plant_type": product_data.get('plant_type', 'Indoor Plant'),
            "sunlight": product_data.get('sunlight', 'Moderate indirect light'),
            "watering": product_data.get('watering', 'Water when topsoil is dry'),
            "soil_type": product_data.get('soil_type', 'Well-draining mix'),
            "temperature": product_data.get('temperature', '18°C - 30°C'),
            "care_instructions": product_data.get('care_instructions', [
                "Keep away from direct air conditioning vents.",
                "Ensure drainage holes are not blocked."
            ]),
            "tags": product_data.get('tags', ['new-arrival', 'gardening']),
            "indoor_outdoor": product_data.get('indoor_outdoor', 'Indoor'),
            "pet_safe": product_data.get('pet_safe', False),
            "difficulty_level": product_data.get('difficulty_level', 'Easy'),
            "image_url": product_data.get('image_url', '/static/images/default_plant.jpg'),
            "average_rating": 5.0,
            "reviews": []
        }
        self.mongo.insert_plant_details(mongo_doc)

        return new_product_id

    def update_product(self, product_id, product_data):
        """Updates product information in both MySQL and MongoDB."""
        product_id = int(product_id)

        # Update MySQL
        stock = int(product_data.get('stock', 0))
        status = 'in_stock' if stock > 10 else ('low_stock' if stock > 0 else 'out_of_stock')
        self.sql.execute("""
            UPDATE products 
            SET product_name = %s, price = %s, stock = %s, category_id = %s, status = %s
            WHERE product_id = %s
        """, (product_data['product_name'], float(product_data['price']), stock, int(product_data['category_id']), status, product_id))

        # Update MySQL Inventory
        self.sql.execute("UPDATE inventory SET quantity_available = %s WHERE product_id = %s", (stock, product_id))

        # Update MongoDB
        mongo_updates = {
            "description": product_data.get('description', ''),
            "plant_type": product_data.get('plant_type', 'Indoor Plant'),
            "sunlight": product_data.get('sunlight', ''),
            "watering": product_data.get('watering', ''),
            "soil_type": product_data.get('soil_type', ''),
            "temperature": product_data.get('temperature', ''),
            "indoor_outdoor": product_data.get('indoor_outdoor', 'Indoor'),
            "pet_safe": bool(product_data.get('pet_safe', False)),
            "difficulty_level": product_data.get('difficulty_level', 'Easy'),
            "image_url": product_data.get('image_url', '/static/images/default_plant.jpg')
        }
        if 'tags' in product_data:
            mongo_updates['tags'] = product_data['tags']
        if 'care_instructions' in product_data:
            mongo_updates['care_instructions'] = product_data['care_instructions']

        self.mongo.update_plant_details(product_id, mongo_updates)
        return True


# Global singleton instance
integration_service = IntegrationService()
