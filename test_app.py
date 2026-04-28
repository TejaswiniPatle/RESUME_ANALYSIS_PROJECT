# -*- coding: utf-8 -*-
import sys
import traceback

# Set UTF-8 output
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

try:
    from app_advanced import app, init_database
    print("OK - App imported")
    
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    
    init_database()
    print("OK - Database initialized")
    
    # Test the index route with detailed error
    with app.test_client() as client:
        print("\nTesting / route...")
        response = client.get('/')
        print(f"Status: {response.status_code}")
        if response.status_code == 500:
            print("\nERROR - Server returned 500")
        else:
            print("OK - Route works!")
        
except Exception as e:
    print(f"ERROR - {e}")
    traceback.print_exc()
