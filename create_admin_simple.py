"""
Simple Admin Creation Script
Run this after starting the app for the first time
"""
import sqlite3
from werkzeug.security import generate_password_hash

# Connect to database
conn = sqlite3.connect('instance/resume_system.db')
cursor = conn.cursor()

# Check if admin exists
cursor.execute("SELECT * FROM users WHERE username = 'admin'")
admin = cursor.fetchone()

if admin:
    print("❌ Admin user already exists!")
    print("Username: admin")
    print("\nTo reset password, delete the user first from database.")
else:
    # Create admin
    password_hash = generate_password_hash('admin123')
    
    cursor.execute("""
        INSERT INTO users (username, email, password_hash, full_name, is_admin, created_at)
        VALUES (?, ?, ?, ?, ?, datetime('now'))
    """, ('admin', 'admin@example.com', password_hash, 'Admin User', 1))
    
    conn.commit()
    
    print("✅ Admin user created successfully!")
    print("")
    print("=" * 50)
    print("  LOGIN CREDENTIALS")
    print("=" * 50)
    print("  Username: admin")
    print("  Password: admin123")
    print("  Email: admin@example.com")
    print("=" * 50)
    print("")
    print("⚠️  IMPORTANT: Change the password after first login!")
    print("")
    print("🌐 Login at: http://localhost:5000/login")
    print("🔐 Admin panel: http://localhost:5000/admin")

conn.close()
