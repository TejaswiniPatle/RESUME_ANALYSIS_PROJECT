from app_advanced import app, init_database
import sys

if __name__ == '__main__':
    try:
        init_database()
        print("=" * 70)
        print(" SERVER STARTING - http://127.0.0.1:5000")
        print("=" * 70)
        app.run(host='0.0.0.0', port=5000, debug=True, threaded=True)
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
