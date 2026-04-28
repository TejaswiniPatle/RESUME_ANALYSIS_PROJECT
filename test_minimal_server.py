"""Minimal Flask app to test admin blueprint"""
from flask import Flask
from flask_login import LoginManager
from models import db

app = Flask(__name__)
app.secret_key = 'test-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///resume_system.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Register admin blueprint
from routes.admin import bp as admin_bp
app.register_blueprint(admin_bp)

@app.route('/')
def index():
    return "Home page works!"

@app.route('/debug-routes')
def debug_routes():
    routes = []
    for rule in app.url_map.iter_rules():
        routes.append(f"{rule.rule} -> {rule.endpoint}")
    return "<br>".join(routes)

@login_manager.user_loader
def load_user(user_id):
    from models import User
    return User.query.get(int(user_id))

if __name__ == '__main__':
    print("Starting minimal test server...")
    print(f"Admin routes registered: {[r.rule for r in app.url_map.iter_rules() if '/admin' in r.rule]}")
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
