from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import time
from handler import handler

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        q = {k: v[0] for k, v in parse_qs(urlparse(self.path).query).items()}
        t = time.perf_counter()
        r = handler({"queryStringParameters": q or None}, None)
        ms = (time.perf_counter() - t) * 1000
        print(f"INVOKE path={self.path} status={r['statusCode']} duration={ms:.3f} ms", flush=True)
        body = r["body"].encode("utf-8")
        self.send_response(r["statusCode"])
        for k, v in r["headers"].items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("0.0.0.0", 8081), H).serve_forever()