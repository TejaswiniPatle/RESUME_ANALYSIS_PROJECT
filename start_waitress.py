"""
Start the Flask app using Waitress WSGI server
"""
import sys
import traceback

try:
    print("Loading application...")
    from waitress import serve
    from app import app
    
    print("=" * 60)
    print("AI Resume Screening & Job Recommendation System")
    print("=" * 60)
    print("\nServer starting on:")
    print("  - http://127.0.0.1:5000")
    print("  - http://localhost:5000")
    print("\nPress CTRL+C to stop the server\n")
    print("=" * 60)
    
    serve(app, host='0.0.0.0', port=5000, threads=4)
except Exception as e:
    print("\n" + "=" * 60)
    print("ERROR: Failed to start server")
    print("=" * 60)
    print(f"\nError: {str(e)}")
    print("\nFull traceback:")
    traceback.print_exc()
    print("\nPress Enter to exit...")
    input()
    sys.exit(1)
