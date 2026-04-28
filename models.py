"""
Database Models for AI Resume Screening System
"""
from extensions import db
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash


class User(UserMixin, db.Model):
    """User model for authentication"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    full_name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    resumes = db.relationship('Resume', backref='user', lazy=True, cascade='all, delete-orphan')
    applications = db.relationship('Application', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set the user's password"""
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        """Verify the user's password"""
        return check_password_hash(self.password, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class Resume(db.Model):
    """Resume model to store uploaded resumes and analysis"""
    __tablename__ = 'resumes'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    filename = db.Column(db.String(255), nullable=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Extracted information
    raw_text = db.Column(db.Text)
    extracted_name = db.Column(db.String(100))
    extracted_email = db.Column(db.String(120))
    extracted_phone = db.Column(db.String(20))
    skills = db.Column(db.Text)  # JSON string
    
    # Scores
    overall_score = db.Column(db.Float)
    ats_score = db.Column(db.Float)
    completeness_score = db.Column(db.Float)
    skill_diversity_score = db.Column(db.Float)
    
    def __repr__(self):
        return f'<Resume {self.filename}>'


class Job(db.Model):
    """Job listing model"""
    __tablename__ = 'jobs'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    company = db.Column(db.String(200), nullable=False)
    location = db.Column(db.String(200))
    experience = db.Column(db.String(100))
    salary = db.Column(db.String(100))
    description = db.Column(db.Text)
    required_skills = db.Column(db.Text)  # JSON string
    preferred_skills = db.Column(db.Text)  # JSON string
    active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    applications = db.relationship('Application', backref='job', lazy=True)
    
    def __repr__(self):
        return f'<Job {self.title} at {self.company}>'


class Application(db.Model):
    """Job application model"""
    __tablename__ = 'applications'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'), nullable=False)
    resume_id = db.Column(db.Integer, db.ForeignKey('resumes.id'))
    status = db.Column(db.String(20), default='pending')  # pending, accepted, rejected
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    match_score = db.Column(db.Float)
    
    def __repr__(self):
        return f'<Application User:{self.user_id} Job:{self.job_id}>'


class MockInterview(db.Model):
    """Mock Interview model to store interview sessions"""
    __tablename__ = 'mock_interviews'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    resume_id = db.Column(db.Integer, db.ForeignKey('resumes.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)
    
    # Interview details
    difficulty_level = db.Column(db.String(50))
    total_questions = db.Column(db.Integer)
    questions_answered = db.Column(db.Integer, default=0)
    
    # Scores
    overall_score = db.Column(db.Float)
    technical_score = db.Column(db.Float)
    hr_score = db.Column(db.Float)
    behavioral_score = db.Column(db.Float)
    
    # Data
    questions_data = db.Column(db.Text)  # JSON string
    responses_data = db.Column(db.Text)  # JSON string
    evaluation_data = db.Column(db.Text)  # JSON string
    
    # Status
    status = db.Column(db.String(20), default='in_progress')  # in_progress, completed
    
    def __repr__(self):
        return f'<MockInterview {self.id} User:{self.user_id}>'

