"""
zen_demo_portal.py
A tiny LOCAL practice portal so the framework can be run without a real account.
It is NOT the Zen portal. It has the same kind of pages: a login form, a dashboard
with a profile menu and a Logout link.

Start it in one terminal:      python tools/zen_demo_portal.py
Then in another terminal:
    set ZEN_BASE_URL=http://127.0.0.1:8001/login
    set ZEN_USERNAME=demo@example.com
    set ZEN_PASSWORD=demo_pass
    pytest
"""
import http.server
import urllib.parse

LOGIN = """<html><head><title>Demo Portal</title></head><body><h1>Demo Portal</h1>%s
<form method="post" action="/login"><label>Email</label>
<input type="text" name="email" placeholder="Enter your mail" required>
<label>Password</label><input type="password" name="password" placeholder="Enter your password" required>
<button type="submit">Sign in</button></form></body></html>"""
DASH = """<html><head><title>Dashboard</title></head><body><h1>Dashboard</h1>
<button aria-label="Profile menu" onclick="document.getElementById('m').style.display='block'">Profile</button>
<div id="m" style="display:none"><a href="/logout">Logout</a></div></body></html>"""


class Handler(http.server.BaseHTTPRequestHandler):
    def _send(self, body, code=200, headers=()):
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/html")
        self.send_header("Content-Length", str(len(data)))
        for key, value in headers:
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?")[0]
        logged_in = "session=ok" in (self.headers.get("Cookie") or "")
        if path == "/dashboard" and logged_in:
            self._send(DASH)
        elif path == "/logout":
            self._send("", 303, [("Location", "/login"), ("Set-Cookie", "session=; Max-Age=0; Path=/")])
        else:
            self._send(LOGIN % "")

    def do_POST(self):
        size = int(self.headers.get("Content-Length", 0))
        form = urllib.parse.parse_qs(self.rfile.read(size).decode())
        if form.get("email") == ["demo@example.com"] and form.get("password") == ["demo_pass"]:
            self._send("", 303, [("Location", "/dashboard"), ("Set-Cookie", "session=ok; Path=/")])
        else:
            self._send(LOGIN % '<div role="alert">Invalid credentials</div>')

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    print("Demo portal on http://127.0.0.1:8001/login  (CTRL+C to stop)")
    http.server.ThreadingHTTPServer(("127.0.0.1", 8001), Handler).serve_forever()
