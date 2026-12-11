"""
Vercel Serverless Function Entrypoint for PlantKart Flask Application.
"""
import sys
import os

# Ensure project root is in sys.path so that app, routes, services, and config are discoverable
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app import create_app

# Vercel looks for the WSGI application instance named `app`
app = create_app('production')
