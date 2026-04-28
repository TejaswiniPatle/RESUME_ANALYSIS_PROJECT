# Final server launcher with proper app context
import os
import sys

os.chdir(r'C:\Users\hp\OneDrive\Desktop\jasmine')
sys.path.insert(0, os.getcwd())

from app_advanced import app, db

# Setup database
with app.app_context():
    db.create_all()
    # Import job data after db is created
    from models import Job
    from job_data import JOB_DATABASE
    import json
    
    if Job.query.count() == 0:
        for job_data in JOB_DATABASE:
            job = Job(
                title=job_data['title'],
                company=job_data['company'],
                location=job_data['location'],
                experience=str(job_data.get('experience_years', 0)) + ' years',
                salary=job_data.get('salary_range', 'Not specified'),
                description=job_data['description'],
                required_skills=json.dumps(job_data['required_skills']),
                preferred_skills=json.dumps(job_data['preferred_skills']),
                active=True
            )
            db.session.add(job)
        db.session.commit()
    
    print("\n" + "="*70)
    print("   AI RESUME SCREENING & JOB RECOMMENDATION SYSTEM")
    print("="*70)
    print("\n   URL: http://127.0.0.1:5000")
    print("   Database: OK")
    print("   Jobs loaded:", Job.query.count())
    print("\n   Press CTRL+C to stop")
    print("="*70 + "\n")

# Enable detailed error logging
import logging
logging.basicConfig(level=logging.DEBUG)
app.config['PROPAGATE_EXCEPTIONS'] = True

# Run server with Flask (more stable on Windows than Waitress)
app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False, threaded=True)
