"""Simple runner for the Flask app"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app_advanced import app, init_database

if __name__ == '__main__':
    print("="*60)
    print("🚀 AI Resume Screening System - Starting Server")
    print("="*60)
    print("\nInitializing database...")
    init_database()
    print("✅ Database ready!")
    print("\n📍 Access the application at:")
    print("   - http://localhost:5000")
    print("   - http://127.0.0.1:5000")
    print("\n⌨️  Press CTRL+C to stop the server\n")
    print("="*60 + "\n")
    
    # Run with Flask development server
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)
