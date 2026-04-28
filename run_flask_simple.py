"""
Simple Flask server runner with blocking loop
"""
from app import app
import threading
import time

def run_server():
    app.run(host='127.0.0.1', port=8080, debug=False, use_reloader=False, threaded=True)

if __name__ == '__main__':
    print("=" * 70)
    print("         AI RESUME SCREENING SYSTEM")
    print("=" * 70)
    print("\nStarting server...")
    print("\n✓ Server will be available at:")
    print("  → http://127.0.0.1:8080")
    print("  → http://localhost:8080")
    print("\nPress CTRL+C to stop\n")
    print("=" * 70)
    
    # Run server in a thread
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nServer stopped.")
