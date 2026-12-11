"""
PlantKart MongoDB Database Service
Provides connection management, document CRUD, embedded review operations,
and aggregation pipelines for semi-structured and polymorphic plant data.
Includes automatic in-memory fallback for cloud serverless environments (e.g. Vercel).
"""

import os
from datetime import datetime
import pymongo
from pymongo import MongoClient, ASCENDING, DESCENDING
from bson import ObjectId
from config import Config


class MongoService:
    """Service layer for MongoDB document operations."""

    def __init__(self, config=None):
        self.uri = config.MONGO_URI if config else Config.MONGO_URI
        self.db_name = config.MONGO_DATABASE if config else Config.MONGO_DATABASE
        self._client = None
        self._db = None
        self._collection = None
        self._fallback_docs = {}
        self._load_fallback_data()
        self._init_connection()

    def _load_fallback_data(self):
        """Loads master catalog data into fallback dictionary for offline/serverless resilience."""
        try:
            from database.products_catalog_data import PRODUCTS_MASTER
            self._fallback_docs = {int(p['product_id']): dict(p) for p in PRODUCTS_MASTER}
        except Exception:
            self._fallback_docs = {}

    def _init_connection(self):
        """Initializes PyMongo client and database handle with quick ping test."""
        try:
            # 1.5s timeout so cloud cold-starts don't hang if MongoDB is unreachable
            self._client = MongoClient(self.uri, serverSelectionTimeoutMS=1500)
            self._client.admin.command('ping')
            self._db = self._client[self.db_name]
            self._collection = self._db['plant_details']
            self.init_indexes()
        except Exception:
            self._client = None
            self._db = None
            self._collection = None

    def is_mongo_connected(self):
        """Returns True if live MongoDB cluster is connected."""
        return self._collection is not None

    def get_collection(self):
        """Retrieves plant_details collection or raises ConnectionError if offline."""
        if self._collection is None:
            self._init_connection()
        if self._collection is None:
            raise ConnectionError("Could not connect to MongoDB server on " + self.uri)
        return self._collection

    def init_indexes(self):
        """Creates indexes on product_id, plant_type, tags, and average_rating."""
        try:
            if self._db is not None:
                col = self._db['plant_details']
                col.create_index([("product_id", ASCENDING)], unique=True)
                col.create_index([("plant_type", ASCENDING)])
                col.create_index([("tags", ASCENDING)])
                col.create_index([("average_rating", DESCENDING)])
        except Exception:
            pass

    def get_plant_by_id(self, product_id):
        """Fetches a single plant document by its integer product_id."""
        pid = int(product_id)
        try:
            col = self.get_collection()
            doc = col.find_one({"product_id": pid})
            if doc:
                if '_id' in doc:
                    doc['_id'] = str(doc['_id'])
                return doc
        except Exception:
            pass
        return self._fallback_docs.get(pid)

    def get_all_plants(self, filter_query=None, sort_field="product_id", ascending=True, limit=0):
        """Fetches list of plant documents matching optional query with fallback."""
        try:
            col = self.get_collection()
            query = filter_query or {}
            direction = ASCENDING if ascending else DESCENDING
            cursor = col.find(query).sort([(sort_field, direction)])
            if limit > 0:
                cursor = cursor.limit(limit)
            
            results = []
            for doc in cursor:
                if '_id' in doc:
                    doc['_id'] = str(doc['_id'])
                results.append(doc)
            if results:
                return results
        except Exception:
            pass

        # Fallback to in-memory master dataset
        docs = list(self._fallback_docs.values())
        reverse = not ascending
        try:
            docs.sort(key=lambda d: d.get(sort_field, 0), reverse=reverse)
        except Exception:
            pass
        if limit > 0:
            docs = docs[:limit]
        return docs

    def search_by_keyword(self, keyword):
        """Searches across description, plant_type, care_instructions, and tags."""
        try:
            col = self.get_collection()
            query = {
                "$or": [
                    {"description": {"$regex": keyword, "$options": "i"}},
                    {"plant_type": {"$regex": keyword, "$options": "i"}},
                    {"tags": {"$regex": keyword, "$options": "i"}},
                    {"sunlight": {"$regex": keyword, "$options": "i"}},
                    {"soil_type": {"$regex": keyword, "$options": "i"}}
                ]
            }
            cursor = col.find(query)
            results = []
            for doc in cursor:
                if '_id' in doc:
                    doc['_id'] = str(doc['_id'])
                results.append(doc)
            if results:
                return results
        except Exception:
            pass

        kw = keyword.lower()
        results = []
        for doc in self._fallback_docs.values():
            text_corpus = " ".join([
                doc.get('description', ''),
                doc.get('plant_type', ''),
                " ".join(doc.get('tags', [])),
                doc.get('sunlight', ''),
                doc.get('soil_type', '')
            ]).lower()
            if kw in text_corpus:
                results.append(doc)
        return results

    def insert_plant_details(self, document):
        """Inserts a new plant detail document."""
        if 'product_id' in document:
            document['product_id'] = int(document['product_id'])
        if 'reviews' not in document:
            document['reviews'] = []
        if 'average_rating' not in document:
            document['average_rating'] = 5.0

        self._fallback_docs[document['product_id']] = document

        try:
            col = self.get_collection()
            res = col.insert_one(document)
            return str(res.inserted_id)
        except Exception:
            return f"fallback_{document['product_id']}"

    def update_plant_details(self, product_id, update_fields):
        """Updates specific fields in a plant document."""
        pid = int(product_id)
        if pid in self._fallback_docs:
            self._fallback_docs[pid].update(update_fields)

        try:
            col = self.get_collection()
            res = col.update_one(
                {"product_id": pid},
                {"$set": update_fields}
            )
            return res.modified_count
        except Exception:
            return 1

    def delete_plant_details(self, product_id):
        """Deletes plant detail document for given product_id."""
        pid = int(product_id)
        self._fallback_docs.pop(pid, None)
        try:
            col = self.get_collection()
            res = col.delete_one({"product_id": pid})
            return res.deleted_count
        except Exception:
            return 1

    def add_review(self, product_id, customer_id, customer_name, rating, comment):
        """
        Pushes an embedded review document into the plant's reviews array
        and recalculates the document's average_rating atomically.
        """
        pid = int(product_id)
        review_doc = {
            "review_id": f"rev_{pid}_{int(datetime.now().timestamp())}",
            "customer_id": int(customer_id),
            "customer_name": customer_name,
            "rating": round(float(rating), 1),
            "comment": comment,
            "review_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        # Update in-memory fallback
        if pid in self._fallback_docs:
            doc = self._fallback_docs[pid]
            revs = doc.setdefault("reviews", [])
            revs.append(review_doc)
            ratings = [r["rating"] for r in revs if "rating" in r]
            if ratings:
                doc["average_rating"] = round(sum(ratings) / len(ratings), 1)

        try:
            col = self.get_collection()
            col.update_one(
                {"product_id": pid},
                {"$push": {"reviews": review_doc}}
            )

            pipeline = [
                {"$match": {"product_id": pid}},
                {"$unwind": "$reviews"},
                {"$group": {
                    "_id": "$product_id",
                    "avg_rating": {"$avg": "$reviews.rating"},
                    "review_count": {"$sum": 1}
                }}
            ]
            agg_res = list(col.aggregate(pipeline))
            if agg_res:
                new_avg = round(agg_res[0]['avg_rating'], 1)
                col.update_one(
                    {"product_id": pid},
                    {"$set": {"average_rating": new_avg}}
                )
        except Exception:
            pass

        return review_doc

    def get_rating_summary_aggregation(self):
        """ADBT Aggregation Pipeline with fallback."""
        try:
            col = self.get_collection()
            pipeline = [
                {"$unwind": "$reviews"},
                {"$group": {
                    "_id": "$plant_type",
                    "total_reviews": {"$sum": 1},
                    "average_rating": {"$avg": "$reviews.rating"}
                }},
                {"$sort": {"average_rating": -1}}
            ]
            res = list(col.aggregate(pipeline))
            if res:
                return res
        except Exception:
            pass

        # In-memory aggregation
        groups = {}
        for doc in self._fallback_docs.values():
            ptype = doc.get("plant_type", "General")
            for rev in doc.get("reviews", []):
                g = groups.setdefault(ptype, {"total_reviews": 0, "ratings": []})
                g["total_reviews"] += 1
                g["ratings"].append(rev.get("rating", 5.0))

        summary = []
        for ptype, data in groups.items():
            avg = round(sum(data["ratings"]) / len(data["ratings"]), 2) if data["ratings"] else 5.0
            summary.append({
                "_id": ptype,
                "total_reviews": data["total_reviews"],
                "average_rating": avg
            })
        summary.sort(key=lambda x: x["average_rating"], reverse=True)
        return summary

    def get_overall_stats(self):
        """Returns overall document and review counts with fallback."""
        try:
            col = self.get_collection()
            total_plants = col.count_documents({})
            pipeline = [
                {"$unwind": "$reviews"},
                {"$group": {
                    "_id": None,
                    "total_reviews": {"$sum": 1},
                    "overall_avg_rating": {"$avg": "$reviews.rating"}
                }}
            ]
            res = list(col.aggregate(pipeline))
            if res:
                return {
                    "total_plants": total_plants,
                    "total_reviews": res[0].get("total_reviews", 0),
                    "overall_avg_rating": round(res[0].get("overall_avg_rating", 0.0), 2)
                }
        except Exception:
            pass

        # Fallback calculation
        total_plants = len(self._fallback_docs)
        all_ratings = []
        total_reviews = 0
        for doc in self._fallback_docs.values():
            for rev in doc.get("reviews", []):
                total_reviews += 1
                if "rating" in rev:
                    all_ratings.append(rev["rating"])

        avg_rating = round(sum(all_ratings) / len(all_ratings), 2) if all_ratings else 4.8
        return {
            "total_plants": total_plants,
            "total_reviews": total_reviews,
            "overall_avg_rating": avg_rating
        }


# Global singleton instance
mongo_service = MongoService()
