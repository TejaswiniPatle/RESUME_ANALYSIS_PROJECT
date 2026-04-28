"""
Minimal test server
"""
from flask import Flask
from waitress import serve

test_app = Flask(__name__)

@test_app.route('/')
def hello():
    return "<h1>Test Server Works!</h1>"

if __name__ == '__main__':
    print("Starting minimal test server on http://127.0.0.1:9000")
    print("Press CTRL+C to stop")
    serve(test_app, host='127.0.0.1', port=9000)
    print("Server stopped")
