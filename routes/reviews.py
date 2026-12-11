"""
PlantKart Reviews Blueprint
Handles customer review submissions into MongoDB embedded document arrays
and triggers real-time rating aggregations.
"""

from flask import Blueprint, request, redirect, url_for, flash, session
from services.mongo_service import mongo_service
from routes.auth import login_required

reviews_bp = Blueprint('reviews', __name__)


@reviews_bp.route('/products/<int:product_id>/review', methods=['POST'])
def submit_review(product_id):
    """
    Submits a customer review directly into MongoDB:
    Stores customer feedback as an embedded document in the plant_details collection.
    """
    rating_val = request.form.get('rating')
    comment = request.form.get('comment', '').strip()

    if not rating_val:
        flash("Please select a star rating.", "warning")
        return redirect(url_for('products.details', product_id=product_id))

    try:
        rating = float(rating_val)
        if not (1.0 <= rating <= 5.0):
            raise ValueError
    except ValueError:
        flash("Rating must be between 1 and 5 stars.", "danger")
        return redirect(url_for('products.details', product_id=product_id))

    # Determine customer info from session or input form
    if 'customer_id' in session and session['customer_id']:
        customer_id = session['customer_id']
        customer_name = session.get('customer_name', 'Verified Buyer')
    else:
        customer_name = request.form.get('customer_name', '').strip() or 'Green Thumb Guest'
        customer_id = 999  # Guest identifier

    # Add review document via MongoService
    try:
        mongo_service.add_review(
            product_id=product_id,
            customer_id=customer_id,
            customer_name=customer_name,
            rating=rating,
            comment=comment
        )
        flash(f"Thank you, {customer_name}! Your review has been saved in MongoDB.", "success")
    except Exception as e:
        flash(f"Failed to submit review: {str(e)}", "danger")

    return redirect(url_for('products.details', product_id=product_id))
