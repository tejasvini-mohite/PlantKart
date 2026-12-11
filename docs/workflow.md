# Application Workflows

End-to-end operational sequence diagrams and state transitions in **PlantKart**.

---

## 1. Order Placement & ACID Transaction Workflow

```mermaid
sequenceDiagram
    autonumber
    actor Customer
    participant Flask as Flask Controller (orders.py)
    participant MySQL as MySQL Database (plantkart_sql)

    Customer->>Flask: POST /checkout (address, payment_method)
    Flask->>MySQL: START TRANSACTION
    Flask->>MySQL: SELECT stock FROM products WHERE product_id = ? FOR UPDATE
    alt Stock Insufficient
        Flask->>MySQL: ROLLBACK
        Flask-->>Customer: Return Error "Insufficient Stock"
    else Stock Available
        Flask->>MySQL: INSERT INTO orders (customer_id, total_amount, order_status)
        Flask->>MySQL: INSERT INTO order_items (order_id, product_id, quantity, price, subtotal)
        Flask->>MySQL: UPDATE products SET stock = stock - qty WHERE product_id = ?
        Flask->>MySQL: UPDATE inventory SET quantity_available = quantity_available - qty WHERE product_id = ?
        Flask->>MySQL: INSERT INTO payments (order_id, amount, payment_method, status, txn_ref)
        Flask->>MySQL: COMMIT
        Flask-->>Customer: Render Order Confirmation #Order_ID
    end
```

---

## 2. Review Submission Workflow

```mermaid
sequenceDiagram
    autonumber
    actor Customer
    participant Flask as Flask Controller (reviews.py)
    participant Mongo as MongoDB (plantkart_nosql)

    Customer->>Flask: POST /products/{id}/review (rating, comment)
    Flask->>Mongo: db.plant_details.updateOne({product_id}, {$push: {reviews: reviewDoc}})
    Flask->>Mongo: db.plant_details.aggregate([$match, $unwind, $group avg_rating])
    Flask->>Mongo: db.plant_details.updateOne({product_id}, {$set: {average_rating: newAvg}})
    Flask-->>Customer: Flash Success & Redirect to /products/{id}
```

---

## 3. Product Catalog & Search Workflow

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Flask as Flask Controller (products.py)
    participant MySQL as MySQL Service
    participant Mongo as MongoDB Service

    User->>Flask: GET /products?category=1&tag=pet-safe&q=palm
    Flask->>MySQL: SELECT * FROM products WHERE category_id=1
    Flask->>Mongo: db.plant_details.find({tags: "pet-safe"})
    Flask->>Flask: In-memory join & filter on product_id
    Flask-->>User: Render Products Grid with Category pills & Care specs
```
