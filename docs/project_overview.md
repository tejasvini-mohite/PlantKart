# PlantKart – Project Overview

**Course:** Advanced Database Technology (ADBT) Mini-Project  
**Domain:** Online Plant & Gardening Store E-Commerce Management System  
**Architecture:** Polyglot Persistence (MySQL + MongoDB + Python Flask)  

---

## 1. Problem Statement
Traditional web applications store all business entities inside a single database paradigm:
- Storing semi-structured botanical care instructions, varying plant parameters (e.g. flowering season, pet-safety, multi-step care checklists), and user reviews in a strict relational schema results in sparse columns, excessive NULL values, complex JSON string parsing, or multi-table JOIN latency.
- Conversely, storing financial transactions, inventory counts, and customer orders inside an unstructured NoSQL database lacks strict ACID transaction guarantees, schema constraints, and foreign key referential integrity.

## 2. Objectives
1. **Demonstrate Polyglot Persistence**: Combine MySQL (Relational) and MongoDB (Document Store) in a single production-ready e-commerce system.
2. **ACID Transaction Guarantees**: Use MySQL for customer identities, order items, stock inventory deductions, and payment status.
3. **Flexible Document Modeling**: Use MongoDB for rich polymorphic plant attributes, care guides, dynamic tags, and embedded review document arrays.
4. **Seamless Python/Flask Middleware Integration**: Build service abstraction layers that combine data across both databases using `product_id` as the common bridge.

## 3. Technology Stack

| Layer | Technology | Role |
| :--- | :--- | :--- |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript, FontAwesome | Responsive botanical theme, product cards, split detail views |
| **Backend** | Python 3, Flask Framework | Routing, session management, middleware integration |
| **Relational Database** | MySQL 8.0 / SQL Engine | Structured data, foreign keys, CHECK constraints, ACID orders |
| **Document Database** | MongoDB 8.3 / PyMongo | Semi-structured specs, embedded review trees, aggregation |
| **Security** | Werkzeug Hashing (`scrypt`), Dotenv | Password hashing, environment variable isolation |

---

## 4. Key Modules

### Customer Modules
1. **Home Page & Value Props**: Botanical hero banner, category explorer, featured plant grid.
2. **Hybrid Product Catalog**: Multi-dimensional search filtering by SQL categories and MongoDB tags.
3. **Split Product Details**: Side-by-side view of SQL commercial info and MongoDB care intelligence.
4. **Shopping Cart**: Real-time quantity management with stock boundary checks.
5. **ACID Checkout & Order Placement**: Multi-table atomic order commitment in MySQL.
6. **Order Confirmation & Tracking**: Customer receipt invoice and status tracking.
7. **Customer Authentication**: Secure registration, login, and quick demo switching.
8. **Customer Reviews**: Dynamic review submission into MongoDB embedded document arrays.

### Admin Console Modules
1. **Analytics Dashboard**: Multi-database KPI dashboard (Revenue/Orders from MySQL + Ratings/Review Counts from MongoDB).
2. **Product Catalog Manager**: Unified cross-database CRUD operations.
3. **Warehouse Inventory Manager**: Real-time stock audit and inline re-stocking.
4. **Order Fulfillment**: Status progression (`pending` $\rightarrow$ `confirmed` $\rightarrow$ `shipped` $\rightarrow$ `delivered`).
5. **Customer Spending Directory**: Lifetime value aggregation.
6. **Payment Ledger**: Audit logs of transactions.
7. **Review Moderation**: Store-wide customer feedback inspection.
