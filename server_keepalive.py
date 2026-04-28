# -*- coding: utf-8 -*-
"""
Server starter with keep-alive loop
"""
import sys
import os
import threading
import time

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app_advanced import app, init_database

def run_flask():
    """Run Flask in a separate thread"""
    app.run(
        host='127.0.0.1',
        port=5000,
        debug=False,
        use_reloader=False,
        threaded=True
    )

if __name__ == '__main__':
    print("=" * 60)
    print("  AI Resume Screening & Job Recommendation System")
    print("=" * 60)
    print("\nInitializing database...")
    
    init_database()
    
    print("Database ready!")
    print("\n🚀 Starting server on http://127.0.0.1:5000")
    print("\n📱 Open your browser and go to:")
    print("   → http://127.0.0.1:5000")
    print("   → http://localhost:5000")
    print("\n⏹  To stop: Press Ctrl+C\n")
    print("-" * 60)
    
    # Run Flask server in daemon thread
    server_thread = threading.Thread(target=run_flask, daemon=True)
    server_thread.start()
    
    # Give server time to start
    time.sleep(2)
    print("\n✓ Server is running!\n")
    
    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped by user.")
        sys.exit(0)
