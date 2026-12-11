"""
PlantKart Application Entrypoint
ADBT Academic Mini-Project: Polyglot Persistence (MySQL + MongoDB)
"""

import os
from flask import Flask, jsonify, render_template, request, session
from config import config_by_name, Config
from services.mysql_service import mysql_service
from services.mongo_service import mongo_service


def create_app(config_name=None):
    """Application factory pattern."""
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')

    app = Flask(
        __name__,
        static_folder=Config.STATIC_FOLDER,
        template_folder=Config.TEMPLATE_FOLDER
    )
    
    app.config.from_object(config_by_name.get(config_name, config_by_name['default']))

    # Register Blueprints
    from routes.auth import auth_bp
    from routes.products import products_bp
    from routes.orders import orders_bp
    from routes.reviews import reviews_bp
    from routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(orders_bp)
    app.register_blueprint(reviews_bp)
    app.register_blueprint(admin_bp)

    # Context Processor for Global Template Variables
    @app.context_processor
    def inject_global_data():
        """Injects shopping cart badge count, user session, and DB info into all templates."""
        cart = session.get('cart', {})
        cart_count = sum(int(qty) for qty in cart.values()) if cart else 0
        
        # Check active database status for the academic UI indicator
        is_mysql = mysql_service.is_mysql_connected()
        is_mongo = True
        try:
            mongo_service.get_collection()
        except Exception:
            is_mongo = False

        return {
            'cart_count': cart_count,
            'current_user': {
                'id': session.get('customer_id'),
                'name': session.get('customer_name'),
                'email': session.get('customer_email'),
                'is_admin': session.get('is_admin', False)
            },
            'db_status': {
                'mysql': is_mysql,
                'mongodb': is_mongo,
                'sql_db': app.config.get('MYSQL_DATABASE', 'plantkart_sql'),
                'nosql_db': app.config.get('MONGO_DATABASE', 'plantkart_nosql')
            }
        }

    # API Health Check Endpoint
    @app.route('/health')
    def health_check():
        """Health check endpoint displaying polyglot status."""
        return jsonify({
            'status': 'healthy',
            'app': 'PlantKart E-Commerce System',
            'environment': app.config.get('FLASK_ENV'),
            'polyglot_architecture': {
                'sql_database': app.config.get('MYSQL_DATABASE'),
                'nosql_database': app.config.get('MONGO_DATABASE'),
                'mysql_live': mysql_service.is_mysql_connected()
            }
        }), 200

    # 404 Error Handler
    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('404.html'), 404

    # 500 Error Handler
    @app.errorhandler(500)
    def server_error(e):
        return render_template('500.html', error=str(e)), 500

    return app


# WSGI application callable for Vercel serverless / production environments
app = create_app('production' if os.environ.get('VERCEL') else os.environ.get('FLASK_ENV', 'development'))


if __name__ == '__main__':
    port = app.config.get('PORT', 5000)
    debug = app.config.get('DEBUG', True)
    print("=" * 60)
    print("  PLANTKART - Polyglot Persistence E-Commerce System")
    print(f"  SQL Database    : {app.config.get('MYSQL_DATABASE')}")
    print(f"  NoSQL Database  : {app.config.get('MONGO_DATABASE')}")
    print(f"  Running locally : http://127.0.0.1:{port}")
    print("=" * 60)
    app.run(host='0.0.0.0', port=port, debug=debug)
