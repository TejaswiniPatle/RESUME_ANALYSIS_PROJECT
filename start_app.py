import sys
import os

print("=" * 60)
print("AI Resume Screening System - Server Startup")
print("=" * 60)

try:
    print("\n[1/4] Importing Flask app...")
    from app_advanced import app, init_database
    print("✓ App imported successfully")
    
    print("\n[2/4] Initializing database...")
    init_database()
    print("✓ Database initialized")
    
    print("\n[3/4] Importing Waitress server...")
    from waitress import serve
    print("✓ Waitress imported")
    
    print("\n[4/4] Starting server...")
    print("\n" + "=" * 60)
    print("SERVER IS RUNNING!")
    print("=" * 60)
    print("\nOpen your browser and go to:")
    print("  → http://127.0.0.1:5000")
    print("  → http://192.168.1.53:5000 (network)")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 60 + "\n")
    
    # Start server - this blocks until Ctrl+C
    serve(app, host='0.0.0.0', port=5000, threads=4)
    
except KeyboardInterrupt:
    print("\n\n✓ Server stopped by user")
    sys.exit(0)
except Exception as e:
    print(f"\n✗ ERROR: {e}")
    import traceback
    traceback.print_exc()
    input("\nPress Enter to exit...")
    sys.exit(1)
