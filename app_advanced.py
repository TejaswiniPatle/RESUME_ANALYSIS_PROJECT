"""
Flask Application - AI Resume Screening & Job Matching System
"""
from flask import Flask
from extensions import db, login_manager
from config import Config

# Create Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

# Import models
from models import User, Resume, Job, Application, MockInterview

# User loader for Flask-Login  
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Register blueprints
from routes.main import bp as main_bp
from routes.auth import bp as auth_bp
from routes.resume import bp as resume_bp
from routes.jobs import bp as jobs_bp
from routes.api import bp as api_bp
from routes.errors import bp as errors_bp
from routes.interview import bp as interview_bp

app.register_blueprint(main_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(resume_bp, url_prefix='/resume')
app.register_blueprint(jobs_bp, url_prefix='/jobs')
app.register_blueprint(api_bp, url_prefix='/api')
app.register_blueprint(errors_bp)
app.register_blueprint(interview_bp, url_prefix='/interview')

# Create database tables
with app.app_context():
    db.create_all()

def init_database():
    """Initialize the database with tables"""
    with app.app_context():
        db.create_all()
        print("✓ Database tables created successfully")

if __name__ == '__main__':
    app.run(debug=True)
