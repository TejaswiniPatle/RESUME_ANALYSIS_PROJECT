"""
Create Admin User Script
Run this to create an admin account for your application
"""
from app_advanced import app, db
from models import User

def create_admin():
    """Create admin user"""
    with app.app_context():
        # Check if admin already exists
        admin = User.query.filter_by(username='admin').first()
        
        if admin:
            print("❌ Admin user already exists!")
            print(f"Username: admin")
            return
        
        # Create admin user
        admin = User(
            username='admin',
            email='admin@example.com',
            full_name='Admin User',
            is_admin=True
        )
        admin.set_password('admin123')  # Change this password!
        
        db.session.add(admin)
        db.session.commit()
        
        print("✅ Admin user created successfully!")
        print(f"Username: admin")
        print(f"Password: admin123")
        print("")
        print("⚠️  IMPORTANT: Change the password after first login!")
        print("")
        print("Login at: http://localhost:5000/login")
        print("Admin panel: http://localhost:5000/admin")


if __name__ == '__main__':
    create_admin()
