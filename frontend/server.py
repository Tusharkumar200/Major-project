#!/usr/bin/env python3
import http.server
import socketserver
import os


script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)
print(f"Serving from: {os.getcwd()}")

PORT = 3000
Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Server running at http://localhost:{PORT}/")
    httpd.serve_forever()