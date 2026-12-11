"""
PlantKart Authentication Blueprint
Handles customer registration, secure login, admin login, and session state.
"""

from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from services.mysql_service import mysql_service

auth_bp = Blueprint('auth', __name__)


def login_required(f):
    """Decorator to enforce customer login for protected routes."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'customer_id' not in session and not session.get('is_admin'):
            flash('Please log in to continue.', 'warning')
            return redirect(url_for('auth.login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """Decorator to enforce admin role."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('is_admin'):
            flash('Admin authorization required.', 'danger')
            return redirect(url_for('auth.admin_login'))
        return f(*args, **kwargs)
    return decorated_function


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Customer registration route."""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        phone = request.form.get('phone', '').strip()
        address = request.form.get('address', '').strip()

        if not name or not email or not password or not phone or not address:
            flash('All fields are required.', 'danger')
            return render_template('register.html', name=name, email=email, phone=phone, address=address)

        # Check if email already registered
        existing = mysql_service.fetch_one("SELECT customer_id FROM customers WHERE email = %s", (email,))
        if existing:
            flash('An account with this email address already exists.', 'danger')
            return render_template('register.html', name=name, phone=phone, address=address)

        # Hash password and insert
        pw_hash = generate_password_hash(password)
        res = mysql_service.execute(
            "INSERT INTO customers (name, email, password_hash, phone, address) VALUES (%s, %s, %s, %s, %s)",
            (name, email, pw_hash, phone, address)
        )

        customer_id = res['last_id']
        session['customer_id'] = customer_id
        session['customer_name'] = name
        session['customer_email'] = email
        session['is_admin'] = False

        flash(f'Welcome to PlantKart, {name}! Your account was created successfully.', 'success')
        return redirect(url_for('products.catalog'))

    return render_template('register.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Customer login route."""
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        next_url = request.form.get('next') or request.args.get('next')

        if not email or not password:
            flash('Please provide both email and password.', 'danger')
            return render_template('login.html', email=email)

        customer = mysql_service.fetch_one("SELECT * FROM customers WHERE email = %s", (email,))
        if customer and check_password_hash(customer['password_hash'], password):
            session['customer_id'] = customer['customer_id']
            session['customer_name'] = customer['name']
            session['customer_email'] = customer['email']
            session['is_admin'] = False
            flash(f"Welcome back, {customer['name']}!", 'success')
            return redirect(next_url or url_for('products.catalog'))
        else:
            flash('Invalid email or password. Please check your credentials.', 'danger')

    return render_template('login.html')


@auth_bp.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Admin login portal."""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        # Standard academic project admin credentials
        if username in ('admin', 'admin@plantkart.com') and password in ('admin123', 'admin'):
            session['is_admin'] = True
            session['admin_user'] = 'Store Administrator'
            session['customer_id'] = None
            session['customer_name'] = 'Administrator'
            flash('Logged in as Administrator.', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Invalid administrator credentials.', 'danger')

    return render_template('admin/login.html')


@auth_bp.route('/quick-login/<int:customer_id>')
def quick_login(customer_id):
    """Convenience helper for viva and examiners to test with pre-seeded users."""
    customer = mysql_service.fetch_one("SELECT * FROM customers WHERE customer_id = %s", (customer_id,))
    if customer:
        session['customer_id'] = customer['customer_id']
        session['customer_name'] = customer['name']
        session['customer_email'] = customer['email']
        session['is_admin'] = False
        flash(f"Logged in as demo user: {customer['name']} ({customer['email']})", 'info')
    return redirect(url_for('products.catalog'))


@auth_bp.route('/logout')
def logout():
    """Clear session and log out."""
    session.clear()
    flash('You have been logged out safely.', 'info')
    return redirect(url_for('products.catalog'))
