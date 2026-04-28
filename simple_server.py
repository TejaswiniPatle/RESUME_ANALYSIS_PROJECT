"""
Simple Flask server for testing
"""
from app import app

if __name__ == '__main__':
    print("=" * 60)
    print("Starting Flask Development Server")
    print("=" * 60)
    print("\n Server will be available at:")
    print("  - http://127.0.0.1:8080")
    print("  - http://localhost:8080")
    print("\nPress CTRL+C to stop\n")
    print("=" * 60)
    
    # Run without reloader to avoid import issues
    app.run(host='127.0.0.1', port=8080, debug=False, use_reloader=False)
