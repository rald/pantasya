#!/usr/bin/env python3

import http.server
import socketserver

HOST = "185.125.171.77"
PORT = 14344

# Use the standard Handler which automatically provides directory listings
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer((HOST, PORT), Handler) as httpd:
    print(f"Serving at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop the server.")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
