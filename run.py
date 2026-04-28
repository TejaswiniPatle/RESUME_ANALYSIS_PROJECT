import os
import sys
import traceback
import time

os.environ['FLASK_ENV'] = 'development'

print("🔍 Importing modules...")
from app_advanced import app, init_database
from waitress import serve
print("✅ Modules imported successfully")

print("🚀 Starting AI Resume Screening System...")
init_database()
print("✅ Database initialized")
print("🌐 Server starting on http://127.0.0.1:5000")
print("📌 Press Ctrl+C to stop the server\n")

try:
    # Use Flask development server for better debugging
    print("=" * 70)
    print("⚡ STARTING FLASK SERVER...")
    print("=" * 70)
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False, threaded=True)
except KeyboardInterrupt:
    print("\n\n✅ Server stopped by user")
    sys.exit(0)
except OSError as e:
    if "address already in use" in str(e).lower():
        print(f"\n❌ Port 5000 is already in use!")
        print("Try closing other Python processes or use a different port.")
    else:
        print(f"\n❌ OS ERROR: {e}")
    traceback.print_exc()
    input("\nPress Enter to exit...")
    sys.exit(1)
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\n📋 Full traceback:")
    traceback.print_exc()
    input("\nPress Enter to exit...")
    sys.exit(1)
