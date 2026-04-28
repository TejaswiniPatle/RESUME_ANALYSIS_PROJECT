"""
WSGI Entry Point for Production Deployment
Use with Waitress, Gunicorn, or other WSGI servers
"""
import os
from main_app import create_app

# Create application instance
app = create_app(os.getenv('FLASK_ENV', 'production'))

if __name__ == '__main__':
    # Production server using Waitress
    from waitress import serve
    print("🚀 Starting production server with Waitress...")
    print(f"📍 Server running at http://{app.config['HOST']}:{app.config['PORT']}")
    serve(app, host=app.config['HOST'], port=app.config['PORT'])
