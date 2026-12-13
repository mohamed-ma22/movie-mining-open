import http.server, socketserver, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        super().end_headers()
    def send_error(self, code, message=None, explain=None):
        if code == 404 and '.' not in self.path.split('/')[-1].split('?')[0]:
            self.path = '/index.html'
            return self.do_GET()
        super().send_error(code, message, explain)
socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(('127.0.0.1', 4300), H) as s:
    print('Movie Mining running at http://localhost:4300 - keep this window open')
    s.serve_forever()
