# Database Design Documentation

Comprehensive schema definitions and design rationale for **PlantKart**.

---

## 1. Relational Database Design (MySQL `plantkart_sql`)

### Logical Entity-Relationship Overview

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : "places"
    CATEGORIES ||--o{ PRODUCTS : "classifies"
    PRODUCTS ||--o{ ORDER_ITEMS : "contains"
    ORDERS ||--|{ ORDER_ITEMS : "includes"
    ORDERS ||--o| PAYMENTS : "billed_by"
    PRODUCTS ||--|| INVENTORY : "monitored_by"

    CUSTOMERS {
        int customer_id PK
        string name
        string email UK
        string password_hash
        string phone
        text address
        timestamp created_at
    }

    CATEGORIES {
        int category_id PK
        string category_name UK
        text description
        timestamp created_at
    }

    PRODUCTS {
        int product_id PK
        int category_id FK
        string product_name
        decimal price "CHECK >= 0"
        int stock "CHECK >= 0"
        enum status
        timestamp created_at
    }

    ORDERS {
        int order_id PK
        int customer_id FK
        timestamp order_date
        decimal total_amount "CHECK >= 0"
        enum order_status
        text shipping_address
    }

    ORDER_ITEMS {
        int order_item_id PK
        int order_id FK
        int product_id FK
        int quantity "CHECK > 0"
        decimal price
        decimal subtotal
    }

    PAYMENTS {
        int payment_id PK
        int order_id FK
        timestamp payment_date
        decimal amount
        enum payment_method
        enum payment_status
        string transaction_ref UK
    }

    INVENTORY {
        int inventory_id PK
        int product_id FK "UNIQUE"
        int quantity_available "CHECK >= 0"
        timestamp last_updated
    }
```

### Table Dictionary & Integrity Rules

1. **`customers`**
   - `customer_id`: INT AUTO_INCREMENT PRIMARY KEY
   - `email`: VARCHAR(150) NOT NULL UNIQUE (Indexed for fast authentication)
   - `password_hash`: VARCHAR(255) NOT NULL (Stores salted hash)

2. **`categories`**
   - `category_id`: INT AUTO_INCREMENT PRIMARY KEY
   - `category_name`: VARCHAR(100) NOT NULL UNIQUE

3. **`products`**
   - `product_id`: INT AUTO_INCREMENT PRIMARY KEY (Common key linking to MongoDB)
   - `category_id`: INT FOREIGN KEY references `categories(category_id)` ON UPDATE CASCADE ON DELETE RESTRICT
   - `price`: DECIMAL(10,2) CHECK (price >= 0)
   - `stock`: INT DEFAULT 0 CHECK (stock >= 0)

4. **`orders`**
   - `order_id`: INT AUTO_INCREMENT PRIMARY KEY
   - `customer_id`: INT FOREIGN KEY references `customers(customer_id)`
   - `order_status`: ENUM('pending', 'confirmed', 'shipped', 'delivered', 'cancelled')

5. **`order_items`**
   - `order_item_id`: INT AUTO_INCREMENT PRIMARY KEY
   - `order_id`: INT FOREIGN KEY references `orders(order_id)` ON DELETE CASCADE
   - `product_id`: INT FOREIGN KEY references `products(product_id)` ON DELETE RESTRICT
   - `quantity`: INT CHECK (quantity > 0)

6. **`payments`**
   - `payment_id`: INT AUTO_INCREMENT PRIMARY KEY
   - `order_id`: INT FOREIGN KEY references `orders(order_id)` ON DELETE CASCADE
   - `payment_method`: ENUM('card', 'upi', 'cod', 'net_banking')
   - `payment_status`: ENUM('completed', 'pending', 'failed')

7. **`inventory`**
   - `inventory_id`: INT AUTO_INCREMENT PRIMARY KEY
   - `product_id`: INT UNIQUE FOREIGN KEY references `products(product_id)` ON DELETE CASCADE
   - `quantity_available`: INT CHECK (quantity_available >= 0)

---

## 2. NoSQL Database Design (MongoDB `plantkart_nosql`)

### Collection: `plant_details`

```json
{
  "_id": ObjectId("64b8a1c9e8f1b2c3d4e5f6a7"),
  "product_id": 101,
  "description": "The Monstera Deliciosa, commonly called the Swiss Cheese Plant...",
  "plant_type": "Indoor Foliage",
  "sunlight": "Bright indirect sunlight",
  "watering": "Water every 1-2 weeks",
  "soil_type": "Well-draining peat-based potting mix",
  "temperature": "18°C - 30°C",
  "care_instructions": [
    "Wipe broad leaves periodically with damp cloth.",
    "Provide a sturdy coco-coir or moss pole.",
    "Maintain 60%+ humidity."
  ],
  "tags": ["indoor", "air-purifying", "tropical", "statement-plant"],
  "indoor_outdoor": "Indoor",
  "pet_safe": false,
  "difficulty_level": "Easy",
  "flowering_season": "Rare indoors",
  "image_url": "/static/images/monstera.jpg",
  "average_rating": 4.8,
  "reviews": [
    {
      "review_id": "rev_101_1",
      "customer_id": 1,
      "customer_name": "Aarav Sharma",
      "rating": 5.0,
      "comment": "Magnificent foliage! Arrived safely packed with vibrant green leaves.",
      "review_date": "2026-08-02 16:00:00"
    }
  ]
}
```

### MongoDB Indexes
1. `{ product_id: 1 }` (Unique): Fast $O(1)$ lookup for details integration.
2. `{ plant_type: 1 }`: Fast categorical filtering.
3. `{ tags: 1 }`: Multikey index on tag array elements.
4. `{ average_rating: -1 }`: Fast top-rated sort operations.
