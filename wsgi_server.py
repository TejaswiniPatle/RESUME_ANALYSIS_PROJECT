"""
HTTP server using built-in Python http.server with Flask WSGI
"""
import sys
from wsgiref.simple_server import make_server
from app import app

if __name__ == '__main__':
    print("=" * 70)
    print("         AI RESUME SCREENING SYSTEM")
    print("=" * 70)
    print("\n✓ Starting WSGI server on http://127.0.0.1:8080")
    print("\n  Open your browser and visit:")
    print("    → http://127.0.0.1:8080")
    print("    → http://localhost:8080")
    print("\n  Press CTRL+C to stop")
    print("=" * 70)
    print()
    
    try:
        with make_server('127.0.0.1', 8080, app) as httpd:
            print("✓ Server is running and listening for requests...\n")
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n✓ Server stopped")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
