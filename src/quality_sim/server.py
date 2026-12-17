import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import demo, simulate
from .web import pagina_html
PORT = 12340
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, code, ctype, body):
        data = body.encode("utf-8")
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/": self._send(200, "text/html; charset=utf-8", pagina_html())
        elif self.path == "/api/health": self._send(200, "application/json", json.dumps({"ok": True, "agente": "ara1234", "porta": PORT}))
        elif self.path == "/api/demo": self._send(200, "application/json", json.dumps(demo()))
        else: self._send(404, "application/json", json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path != "/api/simulate": return self._send(404, "application/json", json.dumps({"error": "not found"}))
        try:
            body = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            self._send(200, "application/json", json.dumps(simulate(json.loads(body))))
        except Exception as e:
            self._send(400, "application/json", json.dumps({"error": str(e)}))
def serve():
    print(f"ARA 1234 Factory Quality Simulator at http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
