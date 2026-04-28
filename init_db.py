"""Initialize database tables"""
from app_advanced import app, db

with app.app_context():
    db.create_all()
    print('✅ Database tables created successfully!')
