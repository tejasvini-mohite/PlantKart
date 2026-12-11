"""
PlantKart Admin Blueprint
Comprehensive administrative dashboard and polyglot management console.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from services.integration_service import integration_service
from services.mysql_service import mysql_service
from services.mongo_service import mongo_service
from routes.auth import admin_required

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


@admin_bp.before_request
def check_admin_access():
    """Enforce admin authorization on all /admin/* routes except /admin/login."""
    if request.endpoint == 'auth.admin_login' or request.endpoint == 'admin.login':
        return
    if not session.get('is_admin'):
        flash("Administrator privileges required.", "warning")
        return redirect(url_for('auth.admin_login'))


@admin_bp.route('/dashboard')
def dashboard():
    """Admin Dashboard combining MySQL transactions and MongoDB reviews/ratings."""
    metrics = integration_service.get_dashboard_metrics()
    return render_template('admin/dashboard.html', metrics=metrics)


@admin_bp.route('/products')
def products():
    """Catalog management view."""
    catalog = integration_service.get_catalog()
    return render_template('admin/products.html', products=catalog)


@admin_bp.route('/products/new', methods=['GET', 'POST'])
def add_product():
    """Creates a new product across both MySQL and MongoDB."""
    categories = mysql_service.fetch_all("SELECT * FROM categories ORDER BY category_name ASC")

    if request.method == 'POST':
        product_name = request.form.get('product_name', '').strip()
        category_id = request.form.get('category_id')
        price = request.form.get('price')
        stock = request.form.get('stock', 10)
        plant_type = request.form.get('plant_type', 'Indoor Plant')
        description = request.form.get('description', '').strip()
        sunlight = request.form.get('sunlight', '').strip()
        watering = request.form.get('watering', '').strip()
        soil_type = request.form.get('soil_type', '').strip()
        temperature = request.form.get('temperature', '').strip()
        indoor_outdoor = request.form.get('indoor_outdoor', 'Indoor')
        pet_safe = bool(request.form.get('pet_safe'))
        difficulty_level = request.form.get('difficulty_level', 'Easy')
        tags_raw = request.form.get('tags', '')
        care_raw = request.form.get('care_instructions', '')

        tags = [t.strip() for t in tags_raw.split(',') if t.strip()]
        care_instructions = [c.strip() for c in care_raw.split('\n') if c.strip()]

        product_data = {
            'product_name': product_name,
            'category_id': category_id,
            'price': price,
            'stock': stock,
            'plant_type': plant_type,
            'description': description,
            'sunlight': sunlight,
            'watering': watering,
            'soil_type': soil_type,
            'temperature': temperature,
            'indoor_outdoor': indoor_outdoor,
            'pet_safe': pet_safe,
            'difficulty_level': difficulty_level,
            'tags': tags,
            'care_instructions': care_instructions,
            'image_url': '/static/images/default_plant.jpg'
        }

        new_id = integration_service.create_product(product_data)
        flash(f"Product '{product_name}' (ID: {new_id}) successfully created in MySQL & MongoDB!", "success")
        return redirect(url_for('admin.products'))

    return render_template('admin/product_form.html', categories=categories, product=None, is_edit=False)


@admin_bp.route('/products/edit/<int:product_id>', methods=['GET', 'POST'])
def edit_product(product_id):
    """Edits an existing product in both MySQL and MongoDB."""
    plant = integration_service.get_product_details(product_id)
    if not plant:
        flash("Product not found.", "danger")
        return redirect(url_for('admin.products'))

    categories = mysql_service.fetch_all("SELECT * FROM categories ORDER BY category_name ASC")

    if request.method == 'POST':
        product_name = request.form.get('product_name', '').strip()
        category_id = request.form.get('category_id')
        price = request.form.get('price')
        stock = request.form.get('stock', 0)
        plant_type = request.form.get('plant_type', 'Indoor Plant')
        description = request.form.get('description', '').strip()
        sunlight = request.form.get('sunlight', '').strip()
        watering = request.form.get('watering', '').strip()
        soil_type = request.form.get('soil_type', '').strip()
        temperature = request.form.get('temperature', '').strip()
        indoor_outdoor = request.form.get('indoor_outdoor', 'Indoor')
        pet_safe = bool(request.form.get('pet_safe'))
        difficulty_level = request.form.get('difficulty_level', 'Easy')
        tags_raw = request.form.get('tags', '')
        care_raw = request.form.get('care_instructions', '')

        tags = [t.strip() for t in tags_raw.split(',') if t.strip()]
        care_instructions = [c.strip() for c in care_raw.split('\n') if c.strip()]

        product_data = {
            'product_name': product_name,
            'category_id': category_id,
            'price': price,
            'stock': stock,
            'plant_type': plant_type,
            'description': description,
            'sunlight': sunlight,
            'watering': watering,
            'soil_type': soil_type,
            'temperature': temperature,
            'indoor_outdoor': indoor_outdoor,
            'pet_safe': pet_safe,
            'difficulty_level': difficulty_level,
            'tags': tags,
            'care_instructions': care_instructions,
            'image_url': plant['image_url']
        }

        integration_service.update_product(product_id, product_data)
        flash(f"Product '{product_name}' updated across both databases!", "success")
        return redirect(url_for('admin.products'))

    return render_template('admin/product_form.html', categories=categories, product=plant, is_edit=True)


@admin_bp.route('/products/delete/<int:product_id>', methods=['POST'])
def delete_product(product_id):
    """Deletes product from MongoDB and MySQL."""
    try:
        mongo_service.delete_plant_details(product_id)
        mysql_service.execute("DELETE FROM inventory WHERE product_id = %s", (product_id,))
        mysql_service.execute("DELETE FROM products WHERE product_id = %s", (product_id,))
        flash(f"Product {product_id} deleted successfully from MySQL and MongoDB.", "info")
    except Exception as e:
        flash(f"Could not delete product: {str(e)}", "danger")

    return redirect(url_for('admin.products'))


@admin_bp.route('/categories', methods=['GET', 'POST'])
def categories():
    """Category management view."""
    if request.method == 'POST':
        name = request.form.get('category_name', '').strip()
        desc = request.form.get('description', '').strip()
        if name:
            try:
                mysql_service.execute(
                    "INSERT INTO categories (category_name, description) VALUES (%s, %s)",
                    (name, desc)
                )
                flash(f"Category '{name}' created in MySQL.", "success")
            except Exception as e:
                flash(f"Error creating category: {str(e)}", "danger")
        return redirect(url_for('admin.categories'))

    category_list = mysql_service.fetch_all("""
        SELECT c.*, COUNT(p.product_id) as product_count
        FROM categories c
        LEFT JOIN products p ON c.category_id = p.category_id
        GROUP BY c.category_id, c.category_name, c.description, c.created_at
        ORDER BY c.category_id ASC
    """)
    return render_template('admin/categories.html', categories=category_list)


@admin_bp.route('/inventory', methods=['GET', 'POST'])
def inventory():
    """Inventory management view."""
    if request.method == 'POST':
        product_id = request.form.get('product_id')
        new_qty = request.form.get('quantity')
        try:
            qty = int(new_qty)
            status = 'in_stock' if qty > 10 else ('low_stock' if qty > 0 else 'out_of_stock')
            mysql_service.execute("UPDATE products SET stock = %s, status = %s WHERE product_id = %s", (qty, status, product_id))
            mysql_service.execute("UPDATE inventory SET quantity_available = %s WHERE product_id = %s", (qty, product_id))
            flash(f"Inventory for product {product_id} updated to {qty}.", "success")
        except Exception as e:
            flash(f"Failed to update inventory: {str(e)}", "danger")
        return redirect(url_for('admin.inventory'))

    inventory_items = mysql_service.fetch_all("""
        SELECT p.product_id, p.product_name, p.stock, p.status, c.category_name, i.last_updated
        FROM products p
        JOIN categories c ON p.category_id = c.category_id
        LEFT JOIN inventory i ON p.product_id = i.product_id
        ORDER BY p.stock ASC
    """)
    return render_template('admin/inventory.html', inventory=inventory_items)


@admin_bp.route('/orders')
def orders():
    """Order management view."""
    all_orders = mysql_service.fetch_all("""
        SELECT o.*, c.name as customer_name, c.email as customer_email, p.payment_method, p.payment_status
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        LEFT JOIN payments p ON o.order_id = p.order_id
        ORDER BY o.order_date DESC
    """)
    return render_template('admin/orders.html', orders=all_orders)


@admin_bp.route('/orders/status/<int:order_id>', methods=['POST'])
def update_order_status(order_id):
    """Updates order status in MySQL."""
    new_status = request.form.get('order_status')
    if new_status in ('pending', 'confirmed', 'shipped', 'delivered', 'cancelled'):
        mysql_service.execute("UPDATE orders SET order_status = %s WHERE order_id = %s", (new_status, order_id))
        flash(f"Order #{order_id} status updated to '{new_status}'.", "info")
    return redirect(url_for('admin.orders'))


@admin_bp.route('/customers')
def customers():
    """Customer directory view."""
    customer_list = mysql_service.fetch_all("""
        SELECT c.*, COUNT(o.order_id) as total_orders, COALESCE(SUM(o.total_amount), 0) as total_spent
        FROM customers c
        LEFT JOIN orders o ON c.customer_id = o.customer_id
        GROUP BY c.customer_id, c.name, c.email, c.phone, c.address, c.created_at
        ORDER BY total_spent DESC
    """)
    return render_template('admin/customers.html', customers=customer_list)


@admin_bp.route('/payments')
def payments():
    """Payments ledger view."""
    payment_list = mysql_service.fetch_all("""
        SELECT p.*, o.customer_id, c.name as customer_name, o.order_status
        FROM payments p
        JOIN orders o ON p.order_id = o.order_id
        JOIN customers c ON o.customer_id = c.customer_id
        ORDER BY p.payment_date DESC
    """)
    return render_template('admin/payments.html', payments=payment_list)


@admin_bp.route('/reviews')
def reviews():
    """Reviews moderation view extracted from MongoDB documents."""
    plants = mongo_service.get_all_plants()
    all_reviews = []
    for plant in plants:
        pid = plant.get('product_id')
        p_name = plant.get('description', '')[:30]
        # Query product name from MySQL
        prod = mysql_service.fetch_one("SELECT product_name FROM products WHERE product_id = %s", (pid,))
        p_title = prod['product_name'] if prod else f"Product #{pid}"

        for rev in plant.get('reviews', []):
            all_reviews.append({
                'product_id': pid,
                'product_name': p_title,
                'customer_name': rev.get('customer_name', 'Customer'),
                'rating': rev.get('rating', 5.0),
                'comment': rev.get('comment', ''),
                'review_date': rev.get('review_date', '')
            })

    return render_template('admin/reviews.html', reviews=all_reviews)
