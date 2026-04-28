# -*- coding: utf-8 -*-
import sys
import os
import io
import logging

# Fix unicode output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Enable logging
logging.basicConfig(level=logging.DEBUG)

from app_advanced import app, init_database

if __name__ == '__main__':
    print("Starting AI Resume System...")
    
    init_database()
    print("Database ready!")
    
    print("Server running on http://127.0.0.1:5000")
    print("Press Ctrl+C to stop\n")
    
    # Keep server alive
    try:
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=True,
            use_reloader=False,
            threaded=True
        )
    except KeyboardInterrupt:
        print("\nServer stopped")
