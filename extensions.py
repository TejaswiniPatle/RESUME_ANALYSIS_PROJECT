"""
Flask Extensions Initialization
Centralizes all Flask extension initialization
"""
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'


@login_manager.user_loader
def load_user(user_id):
    """Load user by ID for Flask-Login"""
    from models import User
    return User.query.get(int(user_id))


def init_extensions(app):
    """
    Initialize Flask extensions with the app
    
    Args:
        app: Flask application instance
    """
    db.init_app(app)
    login_manager.init_app(app)

