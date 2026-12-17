"""Local HTTP server, 127.0.0.1:11500 only, zero dependencies."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import analyze, demo_routine
from .web import PAGE

PORT = 11500


class Handler(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara1150", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(200, analyze(demo_routine()))
        elif self.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self._json(404, {"ok": False, "error": "not found"})

    def do_POST(self):
        if self.path != "/api/plan":
            self._json(404, {"ok": False, "error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            if length > 1_000_000:
                raise ValueError("request body too large (max 1 MB)")
            data = json.loads(self.rfile.read(length) or b"{}")
            routine = data.get("routine", data)
            self._json(200, analyze(routine, day=data.get("day", "mon"),
                                    now=data.get("now", "09:00")))
        except Exception as exc:  # validation errors are user-facing
            self._json(400, {"ok": False, "error": str(exc)})

    def log_message(self, *args):
        pass


def make_server(port=PORT):
    return HTTPServer(("127.0.0.1", port), Handler)


def serve(port=PORT):
    print(f"ARA 1150 Elder Companion at http://127.0.0.1:{port}/ (local only)")
    make_server(port).serve_forever()
