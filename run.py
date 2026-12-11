"""
PlantKart Quick Launcher
Seeds databases if needed, launches Flask server, and opens default web browser.
"""

import os
import sys
import time
import webbrowser
import threading

# Ensure current directory is on sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app import create_app
from database.seed_databases import seed_mysql, seed_mongodb


def open_browser(port=5001):
    """Wait 1.5 seconds then open the web application in user's default browser."""
    time.sleep(1.5)
    url = f"http://127.0.0.1:{port}"
    print(f"\n[+] Launching default web browser at: {url}")
    webbrowser.open(url)


def main():
    print("=" * 65)
    print("  PLANTKART – Polyglot Persistence E-Commerce Management System")
    print("  Advanced Database Technology (ADBT) Mini-Project")
    print("=" * 65)

    # 1. Seed Databases
    try:
        print("\n[*] Checking database states...")
        seed_mysql()
        seed_mongodb()
    except Exception as e:
        print(f"[!] Seeder notice: {e}")

    # 2. Get Port
    app = create_app('development')
    port = int(app.config.get('PORT', 5001))

    # 3. Start browser opener thread
    threading.Thread(target=open_browser, args=(port,), daemon=True).start()

    # 4. Start Flask Web Server
    print(f"\n[+] Server listening on http://127.0.0.1:{port}")
    print("[+] Press CTRL+C in this terminal to stop the server.\n")
    app.run(host='0.0.0.0', port=port, debug=False)


if __name__ == '__main__':
    main()
