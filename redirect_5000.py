import sys
from http.server import HTTPServer, BaseHTTPRequestHandler

class RedirectHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(302)
        self.send_header('Location', f'http://127.0.0.1:5001{self.path}')
        self.end_headers()

    def do_POST(self):
        self.send_response(307)
        self.send_header('Location', f'http://127.0.0.1:5001{self.path}')
        self.end_headers()

    def log_message(self, format, *args):
        return

if __name__ == '__main__':
    try:
        httpd = HTTPServer(('127.0.0.1', 5000), RedirectHandler)
        httpd.serve_forever()
    except Exception:
        sys.exit(0)
