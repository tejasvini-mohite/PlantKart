# SQL + NoSQL Integration Mechanics

This document explains the technical implementation of **Polyglot Persistence** in PlantKart.

---

## 1. The Core Philosophy
Rather than attempting to store everything in a single database (which creates either relational bloat or document integrity issues), PlantKart assigns each database its ideal workload:

```
┌─────────────────────────────────────────────────────────────┐
│                    Python / Flask Backend                   │
│                                                             │
│              IntegrationService (Business Logic)            │
└───────────────┬─────────────────────────────┬───────────────┘
                │ product_id                  │ product_id
                ▼                             ▼
┌───────────────────────────────┐ ┌───────────────────────────┐
│       MySQL Database          │ │     MongoDB Database      │
│  - products (Structured base) │ │  - plant_details          │
│  - categories                 │ │  - care_instructions     │
│  - orders & order_items       │ │  - sunlight / watering    │
│  - inventory stock levels     │ │  - dynamic tags           │
│  - payment records            │ │  - embedded user reviews  │
└───────────────────────────────┘ └───────────────────────────┘
```

---

## 2. Step-by-Step Integration Walkthrough: Product Details Query

When a user visits `/products/101`:

### Step 1: Query Structured MySQL Data
```python
sql_query = """
    SELECT p.product_id, p.product_name, p.price, p.stock, p.status, p.created_at,
           c.category_id, c.category_name, i.quantity_available
    FROM products p
    JOIN categories c ON p.category_id = c.category_id
    LEFT JOIN inventory i ON p.product_id = i.product_id
    WHERE p.product_id = %s
"""
sql_data = mysql_service.fetch_one(sql_query, (101,))
```

### Step 2: Query Semi-Structured MongoDB Document
```python
mongo_data = mongo_service.get_plant_by_id(101)
# PyMongo: db.plant_details.find_one({"product_id": 101})
```

### Step 3: Synthesis in Flask Middleware (`IntegrationService`)
```python
combined_product = {
    # Relational attributes (MySQL)
    "product_id": sql_data['product_id'],
    "product_name": sql_data['product_name'],
    "price": float(sql_data['price']),
    "stock": int(sql_data['stock']),
    "category_name": sql_data['category_name'],

    # Document attributes (MongoDB)
    "description": mongo_data['description'],
    "plant_type": mongo_data['plant_type'],
    "sunlight": mongo_data['sunlight'],
    "watering": mongo_data['watering'],
    "care_instructions": mongo_data['care_instructions'],
    "tags": mongo_data['tags'],
    "average_rating": mongo_data['average_rating'],
    "reviews": mongo_data['reviews']
}
```

### Step 4: Render on Frontend
The unified object is rendered on the split product details view:
- MySQL data renders the commercial buying card with price and stock.
- MongoDB data renders the botanical care tabs, tags, and customer review cards.

---

## 3. Review Submission & Dynamic Mongo Aggregation

When a customer submits a review:
1. Flask issues a PyMongo `$push` to append the review subdocument into `plant_details.reviews`.
2. Flask runs an aggregation pipeline to recompute the arithmetic mean rating:
   ```javascript
   db.plant_details.aggregate([
     { $match: { product_id: 101 } },
     { $unwind: "$reviews" },
     { $group: {
         _id: "$product_id",
         avg_rating: { $avg: "$reviews.rating" },
         count: { $sum: 1 }
     }}
   ])
   ```
3. The new `average_rating` is updated in the document.

---

## 4. Multi-Database Product Creation (Admin)

When an admin creates a new plant:
1. An `INSERT INTO products ...` query runs in MySQL, returning `new_product_id`.
2. An `INSERT INTO inventory (product_id, quantity_available)...` query initializes warehouse stock in MySQL.
3. A MongoDB document is built using `product_id = new_product_id` and inserted via `db.plant_details.insertOne(...)`.
4. Both databases now hold corresponding representations linked by `product_id`.
