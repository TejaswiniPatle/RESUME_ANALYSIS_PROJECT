"""
Complete Setup Script
This script will set up everything from scratch
"""
import os
import sys
from app_advanced import app, db
from models import User
from werkzeug.security import generate_password_hash

def setup_complete_system():
    """Setup complete system with database and admin user"""
    
    print("=" * 60)
    print("  AI RESUME SCREENING SYSTEM - COMPLETE SETUP")
    print("=" * 60)
    print()
    
    with app.app_context():
        # Step 1: Create all tables
        print("📦 Step 1: Creating database tables...")
        try:
            db.create_all()
            print("✅ Database tables created successfully!")
        except Exception as e:
            print(f"❌ Error creating tables: {str(e)}")
            return
        
        # Step 2: Check if admin exists
        print()
        print("👤 Step 2: Checking for admin user...")
        admin = User.query.filter_by(username='admin').first()
        
        if admin:
            print("⚠️  Admin user already exists!")
            print(f"   Username: {admin.username}")
            print(f"   Email: {admin.email}")
            print()
            response = input("   Do you want to reset admin password? (yes/no): ")
            if response.lower() == 'yes':
                admin.set_password('admin123')
                db.session.commit()
                print("✅ Admin password reset to: admin123")
            else:
                print("ℹ️  Skipped password reset")
        else:
            # Create admin user
            print("📝 Creating admin user...")
            admin = User(
                username='admin',
                email='admin@example.com',
                full_name='Admin User',
                is_admin=True
            )
            admin.set_password('admin123')
            
            try:
                db.session.add(admin)
                db.session.commit()
                print("✅ Admin user created successfully!")
            except Exception as e:
                print(f"❌ Error creating admin: {str(e)}")
                db.session.rollback()
                return
        
        # Step 3: Initialize jobs
        print()
        print("💼 Step 3: Checking job listings...")
        from models import Job
        import json
        from job_data import JOB_DATABASE
        
        job_count = Job.query.count()
        if job_count == 0:
            print(f"📥 Adding {len(JOB_DATABASE)} sample jobs...")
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
                print(f"✅ {len(JOB_DATABASE)} jobs added successfully!")
            except Exception as e:
                print(f"❌ Error adding jobs: {str(e)}")
                db.session.rollback()
        else:
            print(f"ℹ️  Database already has {job_count} jobs")
        
        # Step 4: Get statistics
        print()
        print("=" * 60)
        print("  SETUP COMPLETE - SYSTEM READY!")
        print("=" * 60)
        print()
        
        # Display stats
        from models import Resume, Application
        print("📊 Database Statistics:")
        print(f"   👥 Users: {User.query.count()}")
        print(f"   💼 Jobs: {Job.query.count()}")
        print(f"   📄 Resumes: {Resume.query.count()}")
        print(f"   📝 Applications: {Application.query.count()}")
        print()
        
        # Admin credentials
        print("🔑 Admin Login Credentials:")
        print("   Username: admin")
        print("   Password: admin123")
        print("   Email: admin@example.com")
        print()
        
        # URLs
        print("🌐 Application URLs:")
        print("   Main App: http://localhost:5000")
        print("   Admin Panel: http://localhost:5000/admin")
        print("   Login: http://localhost:5000/login")
        print()
        
        # API Endpoints
        print("📡 API Endpoints:")
        print("   GET  /api/jobs - List all jobs")
        print("   GET  /api/stats - System statistics")
        print("   POST /api/analyze - Analyze resume")
        print("   POST /api/jobs/search - Search jobs by skills")
        print("   GET  /api/health - Health check")
        print()
        
        print("=" * 60)
        print("  🎉 Ready to use! Run: python app_advanced.py")
        print("=" * 60)
        print()


if __name__ == '__main__':
    setup_complete_system()
