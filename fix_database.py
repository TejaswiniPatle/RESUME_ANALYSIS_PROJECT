"""
Fix Database - Add is_admin column and recreate with proper schema
"""
from app_advanced import app, db
from models import User, Job, Resume, Application
import json
from job_data import JOB_DATABASE

def fix_database():
    """Recreate database with correct schema"""
    with app.app_context():
        # Drop all tables and recreate
        print("Dropping all tables...")
        db.drop_all()
        
        print("Creating tables with new schema...")
        db.create_all()
        
        # Create admin user
        print("Creating admin user...")
        admin = User(
            username='admin',
            email='admin@example.com',
            full_name='Administrator',
            is_admin=True
        )
        admin.set_password('admin123')
        db.session.add(admin)
        
        # Add sample jobs
        print("Adding sample jobs...")
        for job_data in JOB_DATABASE[:10]:  # Add first 10 jobs
            job = Job(
                title=job_data['title'],
                company=job_data['company'],
                location=job_data['location'],
                experience=f"{job_data.get('experience_years', 0)} years",
                salary=job_data.get('salary_range', 'Competitive'),
                description=job_data['description'],
                required_skills=json.dumps(job_data['required_skills']),
                preferred_skills=json.dumps(job_data['preferred_skills']),
                active=True
            )
            db.session.add(job)
        
        db.session.commit()
        print("✅ Database fixed successfully!")
        print("\n📝 Admin Credentials:")
        print("   Username: admin")
        print("   Password: admin123")
        print("\n✅ 10 sample jobs added")

if __name__ == '__main__':
    fix_database()
