"""
PlantKart Orders Blueprint
Handles shopping cart state, transactional checkout in MySQL,
inventory deduction, payment logging, and order history tracking.
"""

from datetime import datetime
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from services.mysql_service import mysql_service
from services.integration_service import integration_service
from routes.auth import login_required

orders_bp = Blueprint('orders', __name__)


def get_cart_items():
    """Calculates full details and total price for items in user session cart."""
    cart = session.get('cart', {})
    cart_items = []
    total_amount = 0.0

    for pid_str, quantity in list(cart.items()):
        try:
            pid = int(pid_str)
            qty = int(quantity)
            if qty <= 0:
                continue
            
            plant = integration_service.get_product_details(pid)
            if plant:
                subtotal = plant['price'] * qty
                total_amount += subtotal
                cart_items.append({
                    'product_id': pid,
                    'product_name': plant['product_name'],
                    'price': plant['price'],
                    'stock': plant['stock'],
                    'quantity': qty,
                    'subtotal': subtotal,
                    'image_url': plant['image_url'],
                    'category_name': plant['category_name']
                })
        except ValueError:
            pass

    return cart_items, round(total_amount, 2)


@orders_bp.route('/cart')
def view_cart():
    """Renders user shopping cart."""
    cart_items, total_amount = get_cart_items()
    return render_template('cart.html', cart_items=cart_items, total_amount=total_amount)


@orders_bp.route('/cart/add/<int:product_id>', methods=['POST', 'GET'])
def add_to_cart(product_id):
    """Adds product to session cart."""
    quantity = int(request.form.get('quantity', request.args.get('quantity', 1)))
    if quantity < 1:
        quantity = 1

    # Check available stock in MySQL
    product = mysql_service.fetch_one("SELECT product_name, stock FROM products WHERE product_id = %s", (product_id,))
    if not product:
        flash("Product not found.", "danger")
        return redirect(url_for('products.catalog'))

    cart = session.get('cart', {})
    pid_str = str(product_id)
    current_qty = cart.get(pid_str, 0)
    new_qty = current_qty + quantity

    if new_qty > product['stock']:
        flash(f"Sorry, only {product['stock']} units of {product['product_name']} are available in stock.", "warning")
        cart[pid_str] = product['stock']
    else:
        cart[pid_str] = new_qty
        flash(f"Added {product['product_name']} to your cart.", "success")

    session['cart'] = cart
    session.modified = True

    return redirect(request.referrer or url_for('orders.view_cart'))


@orders_bp.route('/cart/update', methods=['POST'])
def update_cart():
    """Updates quantities of cart items."""
    cart = session.get('cart', {})
    for key in list(request.form.keys()):
        if key.startswith('qty_'):
            pid_str = key.replace('qty_', '')
            try:
                qty = int(request.form[key])
                if qty > 0:
                    cart[pid_str] = qty
                else:
                    cart.pop(pid_str, None)
            except ValueError:
                pass

    session['cart'] = cart
    session.modified = True
    flash("Shopping cart updated.", "info")
    return redirect(url_for('orders.view_cart'))


@orders_bp.route('/cart/remove/<int:product_id>')
def remove_from_cart(product_id):
    """Removes a specific product from cart."""
    cart = session.get('cart', {})
    pid_str = str(product_id)
    if pid_str in cart:
        cart.pop(pid_str)
        session['cart'] = cart
        session.modified = True
        flash("Item removed from cart.", "info")
    return redirect(url_for('orders.view_cart'))


@orders_bp.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    """
    Transactional Checkout Processing:
    Performs ACID transaction in MySQL across orders, order_items, inventory, and payments.
    """
    cart_items, total_amount = get_cart_items()
    if not cart_items:
        flash("Your cart is empty.", "warning")
        return redirect(url_for('products.catalog'))

    customer_id = session.get('customer_id')
    customer = mysql_service.fetch_one("SELECT * FROM customers WHERE customer_id = %s", (customer_id,))

    if request.method == 'POST':
        shipping_address = request.form.get('shipping_address', '').strip()
        payment_method = request.form.get('payment_method', 'upi')

        if not shipping_address:
            flash("Please provide a valid delivery address.", "danger")
            return render_template('checkout.html', cart_items=cart_items, total_amount=total_amount, customer=customer)

        # 1. Verify stock before beginning transaction
        for item in cart_items:
            current_stock = mysql_service.fetch_one(
                "SELECT stock, product_name FROM products WHERE product_id = %s",
                (item['product_id'],)
            )
            if not current_stock or current_stock['stock'] < item['quantity']:
                flash(f"Insufficient stock for {item['product_name']}. Available: {current_stock['stock'] if current_stock else 0}", "danger")
                return redirect(url_for('orders.view_cart'))

        # 2. Execute ACID Order Placement Transaction
        txn_ref = f"PK-{uuid.uuid4().hex[:8].upper()}"
        
        def execute_order_transaction(cursor):
            # A. Insert Order
            cursor.execute(
                mysql_service._normalize_query("INSERT INTO orders (customer_id, total_amount, order_status, shipping_address) VALUES (%s, %s, %s, %s)"),
                (customer_id, total_amount, 'confirmed', shipping_address)
            )
            new_order_id = cursor.lastrowid

            # B. Insert Order Items & Deduct Stock
            for item in cart_items:
                cursor.execute(
                    mysql_service._normalize_query("INSERT INTO order_items (order_id, product_id, quantity, price, subtotal) VALUES (%s, %s, %s, %s, %s)"),
                    (new_order_id, item['product_id'], item['quantity'], item['price'], item['subtotal'])
                )
                cursor.execute(
                    mysql_service._normalize_query("UPDATE products SET stock = stock - %s WHERE product_id = %s"),
                    (item['quantity'], item['product_id'])
                )
                cursor.execute(
                    mysql_service._normalize_query("UPDATE inventory SET quantity_available = quantity_available - %s WHERE product_id = %s"),
                    (item['quantity'], item['product_id'])
                )

            # C. Insert Payment
            cursor.execute(
                mysql_service._normalize_query("INSERT INTO payments (order_id, amount, payment_method, payment_status, transaction_ref) VALUES (%s, %s, %s, %s, %s)"),
                (new_order_id, total_amount, payment_method, 'completed', txn_ref)
            )

            return new_order_id

        try:
            res = mysql_service.execute_transaction([execute_order_transaction])
            new_order_id = res['results'][0]

            # Clear Cart
            session['cart'] = {}
            session.modified = True

            flash("Order placed successfully! Transaction committed.", "success")
            return redirect(url_for('orders.confirmation', order_id=new_order_id))
        except Exception as e:
            flash(f"Transaction failed and rolled back: {str(e)}", "danger")
            return redirect(url_for('orders.view_cart'))

    return render_template('checkout.html', cart_items=cart_items, total_amount=total_amount, customer=customer)


@orders_bp.route('/orders/confirmation/<int:order_id>')
@login_required
def confirmation(order_id):
    """Renders order receipt summary."""
    order = mysql_service.fetch_one("""
        SELECT o.*, p.payment_method, p.payment_status, p.transaction_ref, c.name as customer_name, c.email
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        LEFT JOIN payments p ON o.order_id = p.order_id
        WHERE o.order_id = %s
    """, (order_id,))

    if not order:
        flash("Order not found.", "danger")
        return redirect(url_for('products.catalog'))

    items = mysql_service.fetch_all("""
        SELECT oi.*, p.product_name
        FROM order_items oi
        JOIN products p ON oi.product_id = p.product_id
        WHERE oi.order_id = %s
    """, (order_id,))

    return render_template('order_confirmation.html', order=order, items=items)


@orders_bp.route('/orders')
@login_required
def order_history():
    """Customer order history page."""
    customer_id = session.get('customer_id')
    if not customer_id and session.get('is_admin'):
        return redirect(url_for('admin.orders'))

    orders = mysql_service.fetch_all("""
        SELECT o.*, p.payment_method, p.payment_status
        FROM orders o
        LEFT JOIN payments p ON o.order_id = p.order_id
        WHERE o.customer_id = %s
        ORDER BY o.order_date DESC
    """, (customer_id,))

    # Attach order items for each order
    for o in orders:
        items_list = mysql_service.fetch_all("""
            SELECT oi.*, p.product_name
            FROM order_items oi
            JOIN products p ON oi.product_id = p.product_id
            WHERE oi.order_id = %s
        """, (o['order_id'],))
        o['order_items'] = items_list
        o['items_list'] = items_list

    return render_template('orders.html', orders=orders)
