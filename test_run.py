"""
Test server with better error handling
"""
from app import app
import sys

if __name__ == '__main__':
    try:
        print("=" * 60)
        print("Starting Flask Development Server")
        print("=" * 60)
        print("\nServer will be available at:")
        print("  - http://127.0.0.1:8080")
        print("  - http://localhost:8080")
        print("\nPress CTRL+C to stop\n")
        print("=" * 60)
        
        # Run server
        app.run(host='127.0.0.1', port=8080, debug=False, use_reloader=False, threaded=True)
    except Exception as e:
        print(f"\n ERROR: {e}")
        print(f"Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
