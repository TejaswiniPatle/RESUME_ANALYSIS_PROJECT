"""
Simple Run Script for Development
Starts the application in development mode
"""
import os
import sys

# Set environment to development
os.environ['FLASK_ENV'] = 'development'

from main_app import app

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 AI Resume Screening System - Development Server")
    print("=" * 60)
    print(f"📍 Server running at: http://{app.config['HOST']}:{app.config['PORT']}")
    print("📝 Environment: Development")
    print("🔧 Debug mode: ON")
    print("=" * 60)
    print("\nPress CTRL+C to stop the server\n")
    
    app.run(
        host=app.config['HOST'],
        port=app.config['PORT'],
        debug=True
    )
