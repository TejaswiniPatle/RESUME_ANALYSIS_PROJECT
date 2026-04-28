# WSGI Application Entry Point
import os
import sys

# Set working directory
os.chdir(r'C:\Users\hp\OneDrive\Desktop\jasmine')

# Initialize app
from app_advanced import app, db

# Initialize database in app context
with app.app_context():
    db.create_all()
    print("Database initialized")

# Export the app
application = app

if __name__ == '__main__':
    print("\n" + "="*70)
    print("   AI RESUME SCREENING & JOB RECOMMENDATION SYSTEM")
    print("="*70)
    print("\n   Server: http://127.0.0.1:5000")
    print("   Status: Running...")
    print("\n   Press CTRL+C to stop the server")
    print("="*70 + "\n")
    
    from waitress import serve
    serve(application, host='0.0.0.0', port=5000, threads=6, channel_timeout=120)
