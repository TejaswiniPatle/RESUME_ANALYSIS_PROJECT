# -*- coding: utf-8 -*-
"""
Simple server starter that keeps running
"""
import sys
import os
import io

# Fix unicode output on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app_advanced import app, init_database

if __name__ == '__main__':
    print("=" * 60)
    print("  AI Resume Screening & Job Recommendation System")
    print("=" * 60)
    print("\nInitializing database...")
    
    init_database()
    
    print("Database ready!")
    print("\nStarting server on http://127.0.0.1:5000")
    print("Open your browser and go to: http://127.0.0.1:5000")
    print("To stop: Press Ctrl+C\n")
    print("-" * 60)
    
    # Run with Flask's built-in server but with threaded=True
    app.run(
        host='127.0.0.1',
        port=5000,
        debug=False,
        use_reloader=False,
        threaded=True
    )
