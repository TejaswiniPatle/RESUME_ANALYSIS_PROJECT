"""
Main Application - AI Resume Screening & Job Recommendation System
Professional Flask Application with Authentication, Database, and Advanced Features
"""
from flask import Flask
import logging
from logging.handlers import RotatingFileHandler
import os

from config import config
from models import db
from extensions import login_manager, init_extensions


def create_app(config_name='default'):
    """
    Application factory pattern
    
    Args:
        config_name: Configuration environment (development, production, testing)
    
    Returns:
        Configured Flask application
    """
    app = Flask(__name__)
    
    # Load configuration
    config_name = os.getenv('FLASK_ENV', config_name)
    app.config.from_object(config[config_name])
    config[config_name].init_app(app)
    
    # Initialize extensions
    init_extensions(app)
    
    # Setup logging
    setup_logging(app)
    
    # Register blueprints
    register_blueprints(app)
    
    # Register error handlers
    register_error_handlers(app)
    
    # Create database tables
    with app.app_context():
        db.create_all()
        initialize_database()
    
    return app


def setup_logging(app):
    """Configure application logging"""
    if not app.debug and not app.testing:
        # Create logs directory if it doesn't exist
        if not os.path.exists('logs'):
            os.makedirs('logs')
        
        # File handler
        file_handler = RotatingFileHandler(
            'logs/resume_app.log',
            maxBytes=10240000,  # 10MB
            backupCount=10
        )
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
        ))
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)
        
        app.logger.setLevel(logging.INFO)
        app.logger.info('Resume Screening App startup')


def register_blueprints(app):
    """Register application blueprints"""
    from routes import auth, main, resume, jobs, api
    
    app.register_blueprint(auth.bp)
    app.register_blueprint(main.bp)
    app.register_blueprint(resume.bp)
    app.register_blueprint(jobs.bp)
    app.register_blueprint(api.bp)


def register_error_handlers(app):
    """Register error handlers"""
    from routes import errors
    
    app.register_blueprint(errors.bp)


def initialize_database():
    """Initialize database with sample data"""
    from models import Job
    from job_data import JOB_DATABASE
    import json
    
    # Add sample jobs if database is empty
    if Job.query.count() == 0:
        for job_data in JOB_DATABASE:
            job = Job(
                title=job_data['title'],
                company=job_data['company'],
                location=job_data['location'],
                experience=job_data['experience'],
                salary=job_data['salary'],
                description=job_data['description'],
                required_skills=json.dumps(job_data['required_skills']),
                preferred_skills=json.dumps(job_data['preferred_skills']),
                active=True
            )
            db.session.add(job)
        
        try:
            db.session.commit()
            print("✅ Database initialized with sample jobs")
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error initializing database: {e}")


# Create application instance
app = create_app()


if __name__ == '__main__':
    # Only for development - use waitress or gunicorn in production
    app.run(
        host=app.config['HOST'],
        port=app.config['PORT'],
        debug=app.config['DEBUG']
    )
