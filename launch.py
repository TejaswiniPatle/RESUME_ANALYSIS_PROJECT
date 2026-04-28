# Simple Flask server launcher
import os
import sys

# Ensure we're in the right directory
os.chdir(r'C:\Users\hp\OneDrive\Desktop\jasmine')
sys.path.insert(0, os.getcwd())

# Import and initialize
from app_advanced import app, init_database

# Initialize database
with app.app_context():
    init_database()

# Start server
if __name__ == '__main__':
    from waitress import serve
    print("\n" + "="*60)
    print("   AI RESUME SCREENING SYSTEM - SERVER STARTING")
    print("="*60)
    print("\n   URL: http://127.0.0.1:5000")
    print("\n   Press CTRL+C to stop\n")
    print("="*60 + "\n")
    
    serve(app, host='127.0.0.1', port=5000, threads=6)
