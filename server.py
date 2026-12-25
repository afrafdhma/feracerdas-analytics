import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import psycopg
from kpi import report


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/kpi":
            self.send_error(404)
            return
        try:
            with psycopg.connect(os.getenv("DATABASE_URL", "")) as db:
                body = json.dumps(report(db)).encode()
        except psycopg.Error:
            self.send_error(503)
            return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    ThreadingHTTPServer((os.getenv("ANALYTICS_HOST", "127.0.0.1"), int(os.getenv("ANALYTICS_PORT", "8082"))), Handler).serve_forever()
