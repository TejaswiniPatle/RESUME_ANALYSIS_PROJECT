"""
Run server with Waitress (production-ready WSGI server for Windows)
"""
import sys
import traceback

if __name__ == '__main__':
    try:
        print("=" * 70)
        print("         AI RESUME SCREENING SYSTEM - SERVER STARTING")
        print("=" * 70)
        
        print("\n[1/3] Importing application...")
        from waitress import serve
        from app import app
        print("✓ Application imported successfully")
        
        print("\n[2/3] Configuring server...")
        print("  → Host: 127.0.0.1 (localhost only)")
        print("  → Port: 8080")
        print("  → Threads: 4")
        
        print("\n[3/3] Starting server...")
        print("=" * 70)
        print("\n✓ Server is now running!")
        print("\n  Access the website at:")
        print("    → http://127.0.0.1:8080")
        print("    → http://localhost:8080")
        print("\n  Press CTRL+C to stop the server")
        print("=" * 70)
        print()
        
        serve(app, host='127.0.0.1', port=8080, threads=4, _quiet=False)
        print("\n\nServer has stopped.")
    except KeyboardInterrupt:
        print("\n\nServer stopped by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ ERROR: {e}")
        print(f"\nError Type: {type(e).__name__}")
        print("\nFull Traceback:")
        traceback.print_exc()
        sys.exit(1)
