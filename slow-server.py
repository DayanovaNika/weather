import time
from http.server import HTTPServer, BaseHTTPRequestHandler


class SlowHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # time.sleep(2) 
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"{}")


HTTPServer(("localhost", 8001), SlowHandler).serve_forever()