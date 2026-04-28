import os
import sys
import traceback

os.chdir(r'C:\Users\hp\OneDrive\Desktop\jasmine')

try:
    print("Step 1: Importing...")
    from app_advanced import app, db
    print("OK")
    
    print("Step 2: Initializing database...")
    with app.app_context():
        db.create_all()
    print("OK")
    
    print("Step 3: Starting Waitress server...")
    from waitress import serve
    print("OK - Waitress imported")
    
    print("Step 4: Calling serve()...")
    serve(app, host='127.0.0.1', port=5000)
    
    print("Server stopped normally")
    
except Exception as e:
    print(f"\nERROR: {e}")
    print("\nFull traceback:")
    traceback.print_exc()
    input("\nPress Enter to exit...")
