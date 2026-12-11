# 🌱 PlantKart – Online Plant & Gardening Store Management System

**Academic Mini-Project:** Advanced Database Technology (ADBT)  
**Core Architectural Concept:** Polyglot Persistence (MySQL + MongoDB + Python Flask)  

---

## 📌 Architecture Diagram

```mermaid
flowchart TD
    subgraph Client Layer [Modern Responsive Frontend]
        UI_Customer[Customer Storefront: Catalog, Details, Cart, Checkout, Reviews]
        UI_Admin[Admin Console: KPI Dashboard, Product CRUD, Inventory, Orders]
    end

    subgraph Application Middleware [Python 3 & Flask Framework]
        Flask_App[Flask Web App: app.py & config.py]
        Routes[Blueprints: auth, products, orders, reviews, admin]
        IntegrationSvc[Integration Service: In-Memory Joining & Synthesis]
        MySQLSvc[MySQL Service: Connection Pooling & ACID Transactions]
        MongoSvc[MongoDB Service: PyMongo Client & Aggregation Pipelines]
    end

    subgraph Polyglot Persistence Storage Layer
        subgraph MySQL_DB [MySQL Database: plantkart_sql]
            T1[(customers)]
            T2[(categories)]
            T3[(products)]
            T4[(orders)]
            T5[(order_items)]
            T6[(payments)]
            T7[(inventory)]
        end

        subgraph Mongo_DB [MongoDB Database: plantkart_nosql]
            C1[(plant_details Collection)]
            D1[Polymorphic Care Specs: Sunlight, Watering, Soil, Temp]
            D2[Embedded Arrays: Care Steps & User Reviews]
            D3[Multikey Indexes: tags, plant_type, average_rating]
        end
    end

    UI_Customer <--> Routes
    UI_Admin <--> Routes
    Routes --> IntegrationSvc
    IntegrationSvc --> MySQLSvc
    IntegrationSvc --> MongoSvc
    MySQLSvc <--> MySQL_DB
    MongoSvc <--> Mongo_DB
```

---

## 🎓 HOW TO EXPLAIN THIS PROJECT TO MY MAM

> *Use these 10 structured points during your mini-project presentation or viva:*

### 1. Why I selected PlantKart:
"I chose an **Online Plant & Gardening Store** because a botanical domain perfectly justifies **Polyglot Persistence**. Commercial data (pricing, orders, inventory) requires strict relational guarantees, while botanical data (watering cycles, sunlight, soil mixes, pet-safety, multi-step care guides) is highly semi-structured and polymorphic."

### 2. What problem the system solves:
"Traditional systems force all data into a single database. Storing rich plant care guides and embedded reviews in SQL creates sparse tables with many NULL columns or expensive multi-table JOINs. Conversely, storing financial checkouts in NoSQL lacks strict ACID transactions. PlantKart solves this by utilizing **Polyglot Persistence**."

### 3. Why I used MySQL:
"MySQL is used for **structured, transactional, and relational data** where ACID compliance, strict data types, unique constraints, and foreign key referential integrity are essential."

### 4. Why I used MongoDB:
"MongoDB is used for **semi-structured, flexible, and content-heavy botanical documents**. Different plant species possess different attributes (e.g. flowering season, pet-safety, dormancy). MongoDB allows dynamic schema flexibility without requiring table alterations or migrations."

### 5. How both databases are integrated:
"Both databases are unified using **`product_id`** as the common key.
- In MySQL, `product_id` is the Primary Key of the `products` table.
- In MongoDB, `product_id` is an indexed, unique field in the `plant_details` collection.
The Python Flask application queries both databases and combines the relational and document models in memory."

### 6. What data is stored in each database:
- **MySQL (`plantkart_sql`)**: Customers, Categories, Base Products (name, price, stock), Orders, Order Items, Payments, and Warehouse Inventory.
- **MongoDB (`plantkart_nosql`)**: Descriptions, Plant Types, Sunlight, Watering, Soil Type, Temperature, Care Instructions, Tags, Pet-Safety, and Embedded Customer Reviews.

### 7. How an order is processed:
"When a customer clicks Checkout, Flask initiates a **MySQL ACID Transaction**:
1. Checks and locks product stock.
2. Inserts a new record into `orders`.
3. Inserts each item into `order_items`.
4. Decrements `products.stock` and updates `inventory.quantity_available`.
5. Inserts payment information into `payments`.
6. Issues a `COMMIT` if all steps succeed, or a `ROLLBACK` if any step fails."

### 8. How reviews are stored:
"Customer reviews are stored as **embedded subdocuments** in the `reviews` array within MongoDB's `plant_details` collection. When a review is posted, PyMongo issues a `$push` update and executes an **Aggregation Pipeline** (`$match` $\rightarrow$ `$unwind` $\rightarrow$ `$group`) to recalculate the plant's average rating in real-time."

### 9. How Python connects both databases:
"We built two dedicated service layers:
- `MySQLService`: Manages connection pooling, parameterized queries, and atomic transaction blocks using `mysql-connector-python`.
- `MongoService`: Manages PyMongo connections, document queries, embedded updates, and aggregation pipelines.
- `IntegrationService`: Acts as the bridge that calls both services and synthesizes complete product views."

### 10. What ADBT concepts are demonstrated:
- **Relational SQL:** DDL, Primary Keys, Foreign Keys, CHECK constraints, UNIQUE indexes, Parameterized queries, Joins, Group By, Aggregates, and ACID Transactions.
- **NoSQL Document Store:** Document collections, Embedded subdocument arrays, Polymorphic schemas, `$push`, `$set`, `$unwind`, `$group` Aggregation pipelines, and Multikey indexing.
- **Polyglot Persistence Architecture:** Dual database middleware orchestration.

---

## 🚀 Setup & Execution Instructions

### Prerequisites
1. **Python 3.10+**
2. **MySQL Server 8.0+**
3. **MongoDB Community Server 6.0+**

### Step 1: Clone or Navigate to Directory
```powershell
cd C:\Users\tejas\.gemini\antigravity\scratch\PlantKart
```

### Step 2: Configure Environment Variables
Copy `.env.example` to `.env` and verify your credentials:
```ini
SECRET_KEY=plantkart_adbt_super_secret_session_key_2026
FLASK_ENV=development
FLASK_DEBUG=True
PORT=5000

# MySQL Credentials
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=root
MYSQL_DATABASE=plantkart_sql

# MongoDB URI
MONGO_URI=mongodb://localhost:27017/
MONGO_DATABASE=plantkart_nosql
```

### Step 3: Install Python Dependencies
```powershell
pip install -r requirements.txt
```

### Step 4: Seed MySQL and MongoDB Databases
Run the unified polyglot seeder:
```powershell
python database/seed_databases.py
```
*This automatically populates:*
- 5 MySQL Categories
- 10 MySQL Customers
- 15 MySQL Products & Inventory records
- 10 MySQL Orders, Items & Payments
- 15 Rich MongoDB Plant Documents with care specs, polymorphic fields, and embedded reviews
- Generates 16 botanical catalog images

### Step 5: Run Automated Verification Tests
```powershell
python -m unittest discover -s tests
```
*(All 29 unit and end-to-end integration tests should pass.)*

### Step 6: Start the Flask Application
```powershell
python app.py
```

### Step 7: Open in Browser
Open your browser and visit:
👉 **`http://127.0.0.1:5000`**

---

## 🔑 Pre-Configured Demo Credentials

| Role | Username / Email | Password | Description |
| :--- | :--- | :--- | :--- |
| **Administrator** | `admin` or `admin@plantkart.com` | `admin123` | Full access to KPI Dashboard, Inventory, Products, and Orders |
| **Customer 1** | `aarav.sharma@example.com` | `password123` | Pre-seeded customer with active order history |
| **Customer 2** | `priya.patel@example.com` | `password123` | Pre-seeded customer with reviews |

*(The login page also includes 1-Click Quick Demo Login buttons for examiner convenience.)*

---

## 📂 Project Directory Structure

```
PlantKart/
├── app.py                     # Main Flask Application Entrypoint
├── config.py                  # Environment Configuration Class
├── requirements.txt           # Python Dependencies
├── .env.example               # Configuration Template
├── .env                       # Local Environment File
├── README.md                  # Comprehensive Guide & Presentation Notes
│
├── database/
│   ├── mysql_schema.sql       # Relational DDL (7 Tables, Foreign Keys, Constraints)
│   ├── mysql_sample_data.sql  # Relational DML (10 Customers, 15 Products, Orders, Payments)
│   ├── mongodb_sample_data.js # MongoDB Seed (15 Rich Documents & Indexes)
│   ├── generate_images.py     # Botanical SVG Image Generator
│   └── seed_databases.py     # Unified Database Seeding Script
│
├── routes/
│   ├── auth.py                # Registration, Login, Admin Login, Quick Demo Logins
│   ├── products.py            # Home, Hybrid Catalog, Combined Polyglot Product Details
│   ├── orders.py              # Cart Management & MySQL ACID Transaction Checkout
│   ├── reviews.py             # MongoDB Embedded Review Submissions & Aggregations
│   └── admin.py               # KPI Dashboard, Product CRUD, Inventory, Orders, Payments
│
├── services/
│   ├── mysql_service.py       # MySQL Connection Pooling & Parameterized CRUD
│   ├── mongo_service.py       # PyMongo Document Operations & Aggregation Pipelines
│   └── integration_service.py # Polyglot Integration Engine linking SQL & NoSQL
│
├── templates/
│   ├── base.html              # Layout with Polyglot Status Banner & Navbar
│   ├── index.html             # Landing Page & Polyglot Architecture Explainer Box
│   ├── products.html          # Catalog with Category & Tag Filtering
│   ├── product_details.html   # Split SQL Commercial & MongoDB Botanical Care View
│   ├── cart.html              # Shopping Cart with Stock Validation
│   ├── checkout.html          # ACID Order Placement & Payment Method Selection
│   ├── order_confirmation.html# Transaction Invoice & Confirmation
│   ├── orders.html            # Customer Order History & Tracking
│   ├── login.html             # Customer Login with 1-Click Quick Demo Buttons
│   ├── register.html          # Customer Registration
│   ├── 404.html & 500.html    # Error Handlers
│   └── admin/
│       ├── dashboard.html     # Unified SQL/NoSQL Analytics Dashboard
│       ├── products.html      # Product Catalog Manager
│       ├── product_form.html  # Cross-Database Add/Edit Product Form
│       ├── inventory.html     # Warehouse Inventory Manager
│       ├── categories.html    # Category Manager
│       ├── orders.html        # Order Fulfillment Status Modifier
│       ├── customers.html     # Customer Spending Directory
│       ├── payments.html      # Financial Payments Ledger
│       ├── reviews.html       # Reviews Moderation
│       └── login.html         # Admin Portal Login
│
├── static/
│   ├── css/style.css          # Botanical Theme Stylesheet
│   ├── js/script.js           # Client-side Interactions
│   └── images/                # Botanical SVG Product Illustrations
│
├── tests/
│   ├── test_phase1.py         # App factory & config tests
│   ├── test_mysql.py          # Relational schema, joins, transactions
│   ├── test_mongodb.py        # Documents, reviews array, aggregations
│   ├── test_integration.py    # Polyglot query synthesis & multi-DB CRUD
│   └── test_app_routes.py     # End-to-end route tests
│
└── docs/
    ├── project_overview.md    # Problem statement, scope & tech stack
    ├── database_design.md     # Relational ER diagrams & Mongo schemas
    ├── sql_nosql_integration.md # Detailed integration mechanics
    ├── workflow.md            # Sequence diagrams for orders & reviews
    └── viva_questions.md      # 30+ ADBT Viva Questions & Model Answers
```
