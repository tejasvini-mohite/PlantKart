# PlantKart – Viva Questions & Model Answers

**Subject:** Advanced Database Technology (ADBT)  
**Project:** PlantKart – Polyglot Persistence E-Commerce Management System  

---

### Q1. What is the central architectural concept demonstrated in PlantKart?
**Answer:** The project demonstrates **Polyglot Persistence**—the practice of using multiple database management systems (a Relational SQL database and a Document NoSQL database) within the same enterprise application to handle different data access patterns and storage requirements optimal for their nature.

---

### Q2. Why did you choose MySQL for PlantKart? What specific data is stored in MySQL?
**Answer:** MySQL is chosen for structured, relational, and transactional data where ACID guarantees and referential integrity are mandatory.  
In PlantKart, MySQL stores:
1. `customers`: User accounts with unique email constraints and password hashes.
2. `categories` & `products`: Catalog commercial records with strict foreign keys and non-negative price constraints.
3. `orders` & `order_items`: Multi-table financial transactions.
4. `inventory`: Warehouse stock counts synchronized with sales.
5. `payments`: Payment statuses and transaction references.

---

### Q3. Why did you choose MongoDB for PlantKart? What data is stored in MongoDB?
**Answer:** MongoDB is chosen for semi-structured, flexible, and content-heavy botanical information where schema agility and high-speed document retrieval are paramount.  
In PlantKart, MongoDB stores:
1. `plant_details`: Botanical descriptions, sunlight, watering, soil blends, temperature tolerance.
2. **Polymorphic Attributes**: Fields like `flowering_season`, `pet_safe`, and `difficulty_level` that vary across plant species.
3. **Embedded Arrays**: Care instruction step lists and customer reviews/ratings subdocuments.
4. **Multikey Tags**: Arrays like `["pet-safe", "air-purifying", "indoor"]` for rapid filtering.

---

### Q4. How are MySQL and MongoDB linked together?
**Answer:** They are linked using `product_id` as the shared identifier.
- In MySQL, `product_id` is an `INT AUTO_INCREMENT PRIMARY KEY` in the `products` table.
- In MongoDB, `product_id` is an indexed, unique integer field in the `plant_details` collection.
The Python Flask application layer acts as the middleware, querying both databases and combining the relational and document models in memory.

---

### Q5. What are ACID properties and how are they demonstrated during checkout?
**Answer:** ACID stands for:
- **Atomicity:** All operations in the checkout sequence (creating the order record, inserting line items, decrementing product stock, updating inventory, creating payment record) must succeed together. If any step fails, all preceding actions are rolled back (`ROLLBACK`).
- **Consistency:** Database constraints (e.g. `CHECK (stock >= 0)`, Foreign Keys) are maintained.
- **Isolation:** Concurrent checkouts cannot read intermediate uncommitted inventory changes.
- **Durability:** Once committed (`COMMIT`), the order and stock deduction are permanently recorded.

---

### Q6. How does PlantKart handle review submissions in MongoDB?
**Answer:** Reviews are stored as **embedded subdocuments** within the `reviews` array of each plant document.
1. When a user submits a review, a PyMongo `$push` operator appends `{ review_id, customer_id, customer_name, rating, comment, review_date }` into `plant_details.reviews`.
2. A MongoDB aggregation pipeline (`$match`, `$unwind`, `$group`) dynamically recalculates the arithmetic average rating across all reviews.
3. An atomic `$set` updates the `average_rating` field on the root plant document.

---

### Q7. Why not store customer reviews in MySQL?
**Answer:** Storing reviews in MongoDB as embedded documents provides several advantages:
1. **Zero-Join Read Performance:** Opening a product details page fetches the product specs and all customer reviews in a single document read without costly relational JOIN operations.
2. **Document Locality:** Reviews are tightly coupled with the product entity and lifecycle.
3. **Scalability:** High-frequency review submissions can be written without locking relational tables.

---

### Q8. What MongoDB indexes did you create and why?
**Answer:**
1. `{ product_id: 1 }` (Unique Index): Ensures $O(1)$ lookup speed when joining with MySQL data and prevents duplicate records.
2. `{ plant_type: 1 }`: Optimizes categorical queries.
3. `{ tags: 1 }`: Multikey index to accelerate tag filtering (e.g., `#pet-safe`).
4. `{ average_rating: -1 }`: Accelerates sorting by highest-rated plants on the catalog and home page.

---

### Q9. What happens if an item is out of stock during checkout?
**Answer:** Before committing the transaction, the stock is validated. If the requested quantity exceeds the MySQL `stock` column, the checkout transaction raises an exception, triggers a `ROLLBACK`, and returns a user-friendly error notifying the customer of the available inventory.

---

### Q10. What is an Aggregation Pipeline in MongoDB and where is it used here?
**Answer:** An Aggregation Pipeline is a multi-stage data processing framework in MongoDB.
In PlantKart, it is used in two places:
1. **Review Average Recalculation:** `$match` (filters by product_id) $\rightarrow$ `$unwind` (deconstructs reviews array) $\rightarrow$ `$group` (computes `$avg`).
2. **Admin Dashboard Analytics:** Groups reviews by `plant_type` to calculate rating breakdown across botanical categories.

---

### Q11. How is security handled in PlantKart?
**Answer:**
1. **Password Hashing:** Passwords are never stored in plaintext; they are hashed using Werkzeug's `scrypt` hashing algorithm with unique cryptographic salts.
2. **SQL Injection Prevention:** All SQL queries use parameterized queries (prepared statements) rather than direct string interpolation.
3. **Credential Isolation:** Database credentials and session secret keys are managed via environment variables (`.env` / `python-dotenv`).

---

### Q12. What are the advantages and limitations of Polyglot Persistence?
**Answer:**
- **Advantages:** Optimum data modeling per domain need, high read performance for content/reviews, robust financial integrity for orders, flexible schema for polymorphic plant species.
- **Limitations:** Eventual consistency risks across distributed databases, dual database infrastructure maintenance, and application-level join coordination.
