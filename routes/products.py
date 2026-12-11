"""
PlantKart Products Blueprint
Handles catalog browsing, search, category filtering, polyglot product details,
plant matcher recommendations, and live polyglot query inspection.
"""

import time
from flask import Blueprint, render_template, request, abort, jsonify
from services.integration_service import integration_service
from services.mysql_service import mysql_service
from services.mongo_service import mongo_service

products_bp = Blueprint('products', __name__)


@products_bp.route('/')
def home():
    """PlantKart Home Page."""
    featured_plants = integration_service.get_catalog(sort_by='rating_desc')[:6]
    categories = mysql_service.fetch_all("SELECT * FROM categories ORDER BY category_id ASC")
    stats = mongo_service.get_overall_stats()

    return render_template(
        'index.html',
        featured_plants=featured_plants,
        categories=categories,
        stats=stats
    )


@products_bp.route('/products')
def catalog():
    """Full Product Catalog with multi-dimensional filtering."""
    category_id = request.args.get('category')
    plant_type = request.args.get('type')
    tag = request.args.get('tag')
    search_keyword = request.args.get('q', '').strip()
    sort_by = request.args.get('sort', 'default')

    # Get filtered catalog through integration service
    products = integration_service.get_catalog(
        category_id=category_id,
        plant_type=plant_type,
        tag=tag,
        search_keyword=search_keyword,
        sort_by=sort_by
    )

    categories = mysql_service.fetch_all("SELECT * FROM categories ORDER BY category_id ASC")

    # Curated plant types for sidebar
    curated_types = [
        {"label": "Indoor Foliage & Vines", "value": "Foliage"},
        {"label": "Air Purifying Plants", "value": "Air Purifying"},
        {"label": "Succulents & Cacti", "value": "Succulent"},
        {"label": "Flowering & Fragrant", "value": "Flowering"},
        {"label": "Palms & Ferns", "value": "Palm"},
        {"label": "Gardening Tools & Soil", "value": "Tool"}
    ]
    
    popular_tags = [
        'pet-safe',
        'air-purifying',
        'indoor',
        'flowering',
        'succulent',
        'low-light',
        'low-maintenance',
        'beginner-friendly',
        'fragrant',
        'medicinal'
    ]

    return render_template(
        'products.html',
        products=products,
        categories=categories,
        curated_types=curated_types,
        popular_tags=popular_tags,
        selected_category=int(category_id) if category_id and category_id.isdigit() else None,
        selected_type=plant_type,
        selected_tag=tag,
        search_keyword=search_keyword,
        sort_by=sort_by
    )


@products_bp.route('/products/<int:product_id>')
def details(product_id):
    """
    Combined Polyglot Product Details Page.
    Fetches base data from MySQL and botanical care/reviews from MongoDB.
    """
    plant = integration_service.get_product_details(product_id)
    if not plant:
        abort(404)

    # Fetch 4 related products from the same category
    related_products = [
        p for p in integration_service.get_catalog(category_id=plant['category_id'])
        if p['product_id'] != product_id
    ][:4]

    return render_template(
        'product_details.html',
        plant=plant,
        related_products=related_products
    )


@products_bp.route('/plant-matcher')
def plant_matcher():
    """Interactive Plant Recommendation Quiz."""
    all_plants = integration_service.get_catalog()
    return render_template('plant_matcher.html', all_plants_json=all_plants)


@products_bp.route('/my-garden')
def my_garden():
    """Personal Virtual Garden & Care Schedule Tracker."""
    return render_template('my_garden.html')

