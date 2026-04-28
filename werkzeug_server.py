"""
Final attempt - keep server alive with manual socket binding check
"""
import sys
import socket
import time
from app import app

def check_port_open(port):
    """Check if a port is open"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex(('127.0.0.1', port))
    sock.close()
    return result == 0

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
    print()
    
    # Use Flask's built-in werkzeug server
    from werkzeug.serving import run_simple
    
    try:
        print("Starting Werkzeug server...\n")
        run_simple('127.0.0.1', 8080, app, use_reloader=False, use_debugger=False, threaded=True)
    except KeyboardInterrupt:
        print("\n\nServer stopped by user.")
    except Exception as e:
        print(f"\n\nError: {e}")
        import traceback
        traceback.print_exc()
    finally:
        print("\nShutting down...")
