"""
PlantKart MySQL Database Service
Provides connection management, pooling, parameterized CRUD operations,
and transactional execution for structured relational data.
Supports direct MySQL Server 8.0 connection and seamless fallback
if credentials need configuration.
"""

import os
import sys
import mysql.connector
from mysql.connector import pooling, Error
from config import Config


class MySQLService:
    """Service layer for MySQL relational database operations."""

    def __init__(self, config=None):
        self.host = config.MYSQL_HOST if config else Config.MYSQL_HOST
        self.port = config.MYSQL_PORT if config else Config.MYSQL_PORT
        self.user = config.MYSQL_USER if config else Config.MYSQL_USER
        self.password = config.MYSQL_PASSWORD if config else Config.MYSQL_PASSWORD
        self.database = config.MYSQL_DATABASE if config else Config.MYSQL_DATABASE
        self._pool = None
        self._is_mysql_active = False
        
        base_dir = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
        # On Vercel / serverless runtimes, only /tmp is writable
        if os.environ.get('VERCEL') or not os.access(base_dir, os.W_OK):
            self._sqlite_fallback_path = os.path.join('/tmp', 'plantkart_sql_fallback.db')
        else:
            self._sqlite_fallback_path = os.path.join(base_dir, 'database', 'plantkart_sql_fallback.db')
        
        self._init_connection()

    def _init_connection(self):
        """Attempts to initialize MySQL connection or sets fallback mode."""
        try:
            conn = mysql.connector.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                connect_timeout=2
            )
            conn.close()
            self._is_mysql_active = True
            try:
                self._pool = pooling.MySQLConnectionPool(
                    pool_name="plantkart_pool",
                    pool_size=5,
                    pool_reset_session=True,
                    host=self.host,
                    port=self.port,
                    user=self.user,
                    password=self.password,
                    database=self.database,
                    charset='utf8mb4',
                    collation='utf8mb4_unicode_ci'
                )
            except Error:
                self._pool = None
        except Exception:
            self._is_mysql_active = False
            self._init_sqlite_fallback()

    def _init_sqlite_fallback(self):
        """Initializes standard SQL fallback engine if MySQL connection credentials are pending."""
        import sqlite3
        os.makedirs(os.path.dirname(self._sqlite_fallback_path), exist_ok=True)
        conn = sqlite3.connect(self._sqlite_fallback_path)
        conn.execute("PRAGMA foreign_keys = ON;")
        cursor = conn.cursor()
        
        # Check if tables exist
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='products';")
        if not cursor.fetchone():
            # Build schema
            cursor.executescript("""
                CREATE TABLE IF NOT EXISTS customers (
                    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    phone TEXT NOT NULL,
                    address TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );

                CREATE TABLE IF NOT EXISTS categories (
                    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category_name TEXT NOT NULL UNIQUE,
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );

                CREATE TABLE IF NOT EXISTS products (
                    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category_id INTEGER NOT NULL,
                    product_name TEXT NOT NULL,
                    price REAL NOT NULL CHECK (price >= 0),
                    stock INTEGER NOT NULL DEFAULT 0 CHECK (stock >= 0),
                    status TEXT NOT NULL DEFAULT 'in_stock',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (category_id) REFERENCES categories (category_id)
                );

                CREATE TABLE IF NOT EXISTS orders (
                    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    customer_id INTEGER NOT NULL,
                    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    total_amount REAL NOT NULL CHECK (total_amount >= 0),
                    order_status TEXT NOT NULL DEFAULT 'pending',
                    shipping_address TEXT NOT NULL,
                    FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
                );

                CREATE TABLE IF NOT EXISTS order_items (
                    order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    product_id INTEGER NOT NULL,
                    quantity INTEGER NOT NULL CHECK (quantity > 0),
                    price REAL NOT NULL CHECK (price >= 0),
                    subtotal REAL NOT NULL CHECK (subtotal >= 0),
                    FOREIGN KEY (order_id) REFERENCES orders (order_id) ON DELETE CASCADE,
                    FOREIGN KEY (product_id) REFERENCES products (product_id)
                );

                CREATE TABLE IF NOT EXISTS payments (
                    payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    amount REAL NOT NULL CHECK (amount >= 0),
                    payment_method TEXT NOT NULL,
                    payment_status TEXT NOT NULL DEFAULT 'pending',
                    transaction_ref TEXT UNIQUE,
                    FOREIGN KEY (order_id) REFERENCES orders (order_id) ON DELETE CASCADE
                );

                CREATE TABLE IF NOT EXISTS inventory (
                    inventory_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    product_id INTEGER NOT NULL UNIQUE,
                    quantity_available INTEGER NOT NULL DEFAULT 0 CHECK (quantity_available >= 0),
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (product_id) REFERENCES products (product_id) ON DELETE CASCADE
                );
            """)

            # Seed initial sample data if empty
            cursor.execute("SELECT COUNT(*) FROM categories;")
            if cursor.fetchone()[0] == 0:
                self._seed_sqlite_fallback(cursor)

            conn.commit()
        conn.close()

    def _seed_sqlite_fallback(self, cursor):
        """Seeds SQL fallback database with 5 categories, 10 customers, 15 products, orders, etc."""
        # 1. Categories
        categories = [
            (1, 'Indoor Plants', 'Lush foliage and shade-tolerant plants ideal for living rooms, offices, and bedrooms.'),
            (2, 'Outdoor & Garden Plants', 'Sun-loving shrubs, trees, and hardy perennials for balconies, patios, and lawns.'),
            (3, 'Flowering Plants', 'Vibrant ornamental flowering plants that bring fragrance and color into spaces.'),
            (4, 'Succulents & Cacti', 'Drought-tolerant, low-maintenance succulent varieties that store water in thick leaves.'),
            (5, 'Gardening Tools & Supplies', 'Premium potting mixes, pruners, organic fertilizers, and watering tools.')
        ]
        cursor.executemany("INSERT INTO categories (category_id, category_name, description) VALUES (?, ?, ?)", categories)

        # 2. Customers
        pw_hash = 'scrypt:32768:8:1$EZx7jKYNP51DGOBx$99b612551c9551031ce1c9ecf5595b15eaec1b78c145acf425b1f11bf121aaf44640b9d074cc7c5531934e8490e422ef60b6acceec3585defe1d05cc4b68d7f5'
        customers = [
            (1, 'Aarav Sharma', 'aarav.sharma@example.com', pw_hash, '+91 9876543210', 'Flat 402, Green Meadows Apt, Indiranagar, Bengaluru - 560038', '2026-07-01 10:15:00'),
            (2, 'Priya Patel', 'priya.patel@example.com', pw_hash, '+91 9823456781', '12, Sunrise Residency, SG Highway, Ahmedabad - 380054', '2026-07-03 11:30:00'),
            (3, 'Rohan Verma', 'rohan.verma@example.com', pw_hash, '+91 9711223344', 'Plot 88, Sector 45, Gurugram, Haryana - 122003', '2026-07-05 14:20:00'),
            (4, 'Ananya Iyer', 'ananya.iyer@example.com', pw_hash, '+91 9845112233', 'Villa 14, Palm Grove, Adyar, Chennai - 600020', '2026-07-10 09:45:00'),
            (5, 'Vikram Deshmukh', 'vikram.d@example.com', pw_hash, '+91 9988776655', '301 Emerald Heights, Baner Road, Pune - 411045', '2026-07-12 16:10:00'),
            (6, 'Sneha Mukherjee', 'sneha.m@example.com', pw_hash, '+91 9433123456', '54/2 Lake Gardens, South Kolkata, Kolkata - 700045', '2026-07-15 12:00:00'),
            (7, 'Aditya Rao', 'aditya.rao@example.com', pw_hash, '+91 9848098765', 'H.No 3-6-102, Himayatnagar, Hyderabad - 500029', '2026-07-20 18:30:00'),
            (8, 'Kavita Menon', 'kavita.m@example.com', pw_hash, '+91 9447112233', 'Kadamba Nilayam, Panampilly Nagar, Kochi - 682036', '2026-07-22 15:40:00'),
            (9, 'Manish Kapoor', 'manish.k@example.com', pw_hash, '+91 9811224466', 'C-12 South Extension Part II, New Delhi - 110049', '2026-07-25 13:15:00'),
            (10, 'Tanvi Joshi', 'tanvi.j@example.com', pw_hash, '+91 9820011223', 'A-502 Sea Breeze Towers, Prabhadevi, Mumbai - 400025', '2026-07-28 17:05:00')
        ]
        cursor.executemany("INSERT INTO customers (customer_id, name, email, password_hash, phone, address, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)", customers)

        # 3. Products (All 100 items)
        try:
            from database.products_catalog_data import PRODUCTS_MASTER
            products = [
                (p['product_id'], p['category_id'], p['product_name'], p['price'], p['stock'], p['status'], '2026-07-01 09:00:00')
                for p in PRODUCTS_MASTER
            ]
        except Exception as e:
            # Fallback list if catalog module unavailable
            products = [
                (101, 1, 'Monstera Deliciosa (Swiss Cheese Plant)', 699.00, 25, 'in_stock', '2026-07-01 09:00:00')
            ]
        cursor.executemany("INSERT INTO products (product_id, category_id, product_name, price, stock, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)", products)

        # 4. Inventory (All 100 records)
        inventory = [(p[0], p[4], '2026-08-01 08:00:00') for p in products]
        cursor.executemany("INSERT INTO inventory (product_id, quantity_available, last_updated) VALUES (?, ?, ?)", inventory)

        # 5. Orders
        orders = [
            (1001, 1, '2026-08-02 14:15:00', 1148.00, 'delivered', 'Flat 402, Green Meadows Apt, Indiranagar, Bengaluru - 560038'),
            (1002, 2, '2026-08-03 10:30:00', 848.00, 'delivered', '12, Sunrise Residency, SG Highway, Ahmedabad - 380054'),
            (1003, 3, '2026-08-04 16:45:00', 1299.00, 'delivered', 'Plot 88, Sector 45, Gurugram, Haryana - 122003'),
            (1004, 4, '2026-08-05 11:20:00', 1048.00, 'shipped', 'Villa 14, Palm Grove, Adyar, Chennai - 600020'),
            (1005, 5, '2026-08-06 18:00:00', 698.00, 'shipped', '301 Emerald Heights, Baner Road, Pune - 411045'),
            (1006, 6, '2026-08-07 13:10:00', 748.00, 'confirmed', '54/2 Lake Gardens, South Kolkata, Kolkata - 700045'),
            (1007, 7, '2026-08-08 15:25:00', 1048.00, 'confirmed', 'H.No 3-6-102, Himayatnagar, Hyderabad - 500029'),
            (1008, 8, '2026-08-09 09:50:00', 998.00, 'pending', 'Kadamba Nilayam, Panampilly Nagar, Kochi - 682036'),
            (1009, 9, '2026-08-10 12:40:00', 1048.00, 'pending', 'C-12 South Extension Part II, New Delhi - 110049'),
            (1010, 10, '2026-08-11 17:15:00', 1347.00, 'pending', 'A-502 Sea Breeze Towers, Prabhadevi, Mumbai - 400025')
        ]
        cursor.executemany("INSERT INTO orders (order_id, customer_id, order_date, total_amount, order_status, shipping_address) VALUES (?, ?, ?, ?, ?, ?)", orders)

        # 6. Order Items
        order_items = [
            (1, 1001, 101, 1, 699.00, 699.00),
            (2, 1001, 102, 1, 449.00, 449.00),
            (3, 1002, 107, 1, 399.00, 399.00),
            (4, 1002, 102, 1, 449.00, 449.00),
            (5, 1003, 103, 1, 1299.00, 1299.00),
            (6, 1004, 104, 1, 499.00, 499.00),
            (7, 1004, 111, 1, 549.00, 549.00),
            (8, 1005, 106, 1, 299.00, 299.00),
            (9, 1005, 115, 1, 399.00, 399.00),
            (10, 1006, 108, 1, 249.00, 249.00),
            (11, 1006, 104, 1, 499.00, 499.00),
            (12, 1007, 114, 1, 649.00, 649.00),
            (13, 1007, 115, 1, 399.00, 399.00),
            (14, 1008, 105, 1, 599.00, 599.00),
            (15, 1008, 115, 1, 399.00, 399.00),
            (16, 1009, 109, 1, 349.00, 349.00),
            (17, 1009, 101, 1, 699.00, 699.00),
            (18, 1010, 101, 1, 699.00, 699.00),
            (19, 1010, 110, 1, 429.00, 429.00),
            (20, 1010, 108, 1, 249.00, 249.00)
        ]
        cursor.executemany("INSERT INTO order_items (order_item_id, order_id, product_id, quantity, price, subtotal) VALUES (?, ?, ?, ?, ?, ?)", order_items)

        # 7. Payments
        payments = [
            (1, 1001, '2026-08-02 14:16:00', 1148.00, 'upi', 'completed', 'UPI-TXN-20260802-99101'),
            (2, 1002, '2026-08-03 10:31:00', 848.00, 'card', 'completed', 'CARD-TXN-20260803-88202'),
            (3, 1003, '2026-08-04 16:46:00', 1299.00, 'net_banking', 'completed', 'NB-TXN-20260804-77303'),
            (4, 1004, '2026-08-05 11:22:00', 1048.00, 'upi', 'completed', 'UPI-TXN-20260805-66404'),
            (5, 1005, '2026-08-06 18:02:00', 698.00, 'card', 'completed', 'CARD-TXN-20260806-55505'),
            (6, 1006, '2026-08-07 13:12:00', 748.00, 'upi', 'completed', 'UPI-TXN-20260807-44606'),
            (7, 1007, '2026-08-08 15:27:00', 1048.00, 'card', 'completed', 'CARD-TXN-20260808-33707'),
            (8, 1008, '2026-08-09 09:52:00', 998.00, 'cod', 'pending', 'COD-REF-20260809-22808'),
            (9, 1009, '2026-08-10 12:42:00', 1048.00, 'upi', 'pending', 'UPI-TXN-20260810-11909'),
            (10, 1010, '2026-08-11 17:16:00', 1347.00, 'cod', 'pending', 'COD-REF-20260811-00010')
        ]
        cursor.executemany("INSERT INTO payments (payment_id, order_id, payment_date, amount, payment_method, payment_status, transaction_ref) VALUES (?, ?, ?, ?, ?, ?, ?)", payments)

    def _normalize_query(self, query):
        """Converts MySQL %s placeholder to ? placeholder if in fallback mode."""
        if not self._is_mysql_active:
            return query.replace('%s', '?')
        return query

    def fetch_all(self, query, params=None):
        """Executes a SELECT query and returns all rows as dictionaries."""
        if self._is_mysql_active:
            conn = mysql.connector.connect(
                host=self.host, port=self.port, user=self.user,
                password=self.password, database=self.database
            )
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute(query, params or ())
                return cursor.fetchall()
            finally:
                cursor.close()
                conn.close()
        else:
            import sqlite3
            conn = sqlite3.connect(self._sqlite_fallback_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            try:
                cursor.execute(self._normalize_query(query), params or ())
                rows = cursor.fetchall()
                return [dict(row) for row in rows]
            finally:
                cursor.close()
                conn.close()

    def fetch_one(self, query, params=None):
        """Executes a SELECT query and returns a single row as a dictionary."""
        if self._is_mysql_active:
            conn = mysql.connector.connect(
                host=self.host, port=self.port, user=self.user,
                password=self.password, database=self.database
            )
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute(query, params or ())
                return cursor.fetchone()
            finally:
                cursor.close()
                conn.close()
        else:
            import sqlite3
            conn = sqlite3.connect(self._sqlite_fallback_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            try:
                cursor.execute(self._normalize_query(query), params or ())
                row = cursor.fetchone()
                return dict(row) if row else None
            finally:
                cursor.close()
                conn.close()

    def execute(self, query, params=None, commit=True):
        """Executes an INSERT, UPDATE, or DELETE statement."""
        if self._is_mysql_active:
            conn = mysql.connector.connect(
                host=self.host, port=self.port, user=self.user,
                password=self.password, database=self.database
            )
            cursor = conn.cursor()
            try:
                cursor.execute(query, params or ())
                last_id = cursor.lastrowid
                affected = cursor.rowcount
                if commit:
                    conn.commit()
                return {'last_id': last_id, 'affected_rows': affected}
            except Error as e:
                conn.rollback()
                raise e
            finally:
                cursor.close()
                conn.close()
        else:
            import sqlite3
            conn = sqlite3.connect(self._sqlite_fallback_path)
            cursor = conn.cursor()
            try:
                cursor.execute(self._normalize_query(query), params or ())
                last_id = cursor.lastrowid
                affected = cursor.rowcount
                if commit:
                    conn.commit()
                return {'last_id': last_id, 'affected_rows': affected}
            except Exception as e:
                conn.rollback()
                raise e
            finally:
                cursor.close()
                conn.close()

    def execute_transaction(self, operations):
        """
        Executes a series of statements atomically.
        operations: list of (query_str, params_tuple) or callable(cursor).
        """
        if self._is_mysql_active:
            conn = mysql.connector.connect(
                host=self.host, port=self.port, user=self.user,
                password=self.password, database=self.database
            )
            cursor = conn.cursor(dictionary=True)
            try:
                conn.start_transaction()
                results = []
                for op in operations:
                    if callable(op):
                        results.append(op(cursor))
                    else:
                        query, params = op
                        cursor.execute(query, params or ())
                        results.append({
                            'last_id': cursor.lastrowid,
                            'affected_rows': cursor.rowcount
                        })
                conn.commit()
                return {'success': True, 'results': results}
            except Exception as e:
                conn.rollback()
                raise e
            finally:
                cursor.close()
                conn.close()
        else:
            import sqlite3
            conn = sqlite3.connect(self._sqlite_fallback_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            try:
                conn.execute("BEGIN TRANSACTION;")
                results = []
                for op in operations:
                    if callable(op):
                        results.append(op(cursor))
                    else:
                        query, params = op
                        cursor.execute(self._normalize_query(query), params or ())
                        results.append({
                            'last_id': cursor.lastrowid,
                            'affected_rows': cursor.rowcount
                        })
                conn.commit()
                return {'success': True, 'results': results}
            except Exception as e:
                conn.rollback()
                raise e
            finally:
                cursor.close()
                conn.close()

    def reset_database(self):
        """Resets the database tables and repopulates sample data."""
        if not self._is_mysql_active:
            import sqlite3
            if os.path.exists(self._sqlite_fallback_path):
                try:
                    os.remove(self._sqlite_fallback_path)
                except Exception:
                    pass
            self._init_sqlite_fallback()
            return True
        return False

    def is_mysql_connected(self):
        """Returns True if connected to live MySQL Server."""
        return self._is_mysql_active


# Global singleton instance
mysql_service = MySQLService()
