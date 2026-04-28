"""
Email Notification Service
Send email notifications for applications, status updates, etc.
"""
import os
from flask import current_app
from flask_mail import Mail, Message
from threading import Thread


mail = Mail()


def send_async_email(app, msg):
    """Send email asynchronously"""
    with app.app_context():
        try:
            mail.send(msg)
        except Exception as e:
            current_app.logger.error(f"Email error: {str(e)}")


def send_email(subject, recipient, text_body, html_body=None):
    """Send email"""
    msg = Message(
        subject=subject,
        sender=current_app.config['MAIL_DEFAULT_SENDER'],
        recipients=[recipient]
    )
    msg.body = text_body
    if html_body:
        msg.html = html_body
    
    # Send asynchronously
    Thread(target=send_async_email, args=(current_app._get_current_object(), msg)).start()


def send_welcome_email(user):
    """Send welcome email to new users"""
    subject = "Welcome to AI Resume Screening System!"
    
    text_body = f"""
    Hi {user.full_name or user.username},
    
    Welcome to AI Resume Screening System!
    
    Your account has been created successfully. You can now:
    - Upload and analyze your resume
    - Get personalized job recommendations
    - Track your applications
    - Generate professional cover letters
    
    Login at: {current_app.config.get('APP_URL', 'http://localhost:5000')}
    
    Best regards,
    AI Resume Screening Team
    """
    
    html_body = f"""
    <html>
        <body>
            <h2>Welcome to AI Resume Screening System!</h2>
            <p>Hi {user.full_name or user.username},</p>
            <p>Your account has been created successfully. You can now:</p>
            <ul>
                <li>Upload and analyze your resume</li>
                <li>Get personalized job recommendations</li>
                <li>Track your applications</li>
                <li>Generate professional cover letters</li>
            </ul>
            <p><a href="{current_app.config.get('APP_URL', 'http://localhost:5000')}">Login Now</a></p>
            <p>Best regards,<br>AI Resume Screening Team</p>
        </body>
    </html>
    """
    
    send_email(subject, user.email, text_body, html_body)


def send_application_confirmation(user, job, application):
    """Send confirmation email after job application"""
    subject = f"Application Submitted - {job.title} at {job.company}"
    
    text_body = f"""
    Hi {user.full_name or user.username},
    
    Your application for {job.title} at {job.company} has been submitted successfully!
    
    Job Details:
    - Position: {job.title}
    - Company: {job.company}
    - Location: {job.location}
    - Match Score: {application.match_score:.1f}%
    
    Application Status: {application.status}
    
    You can track your application status in your dashboard.
    
    Best regards,
    AI Resume Screening Team
    """
    
    html_body = f"""
    <html>
        <body>
            <h2>Application Submitted Successfully!</h2>
            <p>Hi {user.full_name or user.username},</p>
            <p>Your application for <strong>{job.title}</strong> at <strong>{job.company}</strong> has been submitted!</p>
            
            <h3>Job Details:</h3>
            <ul>
                <li><strong>Position:</strong> {job.title}</li>
                <li><strong>Company:</strong> {job.company}</li>
                <li><strong>Location:</strong> {job.location}</li>
                <li><strong>Match Score:</strong> {application.match_score:.1f}%</li>
            </ul>
            
            <p><strong>Status:</strong> {application.status}</p>
            <p><a href="{current_app.config.get('APP_URL', 'http://localhost:5000')}/dashboard">View Dashboard</a></p>
            
            <p>Best regards,<br>AI Resume Screening Team</p>
        </body>
    </html>
    """
    
    send_email(subject, user.email, text_body, html_body)


def send_status_update(user, job, application, old_status, new_status):
    """Send email when application status changes"""
    subject = f"Application Update - {job.title} at {job.company}"
    
    status_messages = {
        'pending': 'Your application is being reviewed.',
        'interviewing': 'Congratulations! You have been selected for an interview.',
        'accepted': 'Congratulations! Your application has been accepted!',
        'rejected': 'Thank you for your interest. Unfortunately, we are moving forward with other candidates.'
    }
    
    message = status_messages.get(new_status.lower(), f'Your application status has been updated to {new_status}.')
    
    text_body = f"""
    Hi {user.full_name or user.username},
    
    Your application status for {job.title} at {job.company} has been updated.
    
    Previous Status: {old_status}
    New Status: {new_status}
    
    {message}
    
    View your application: {current_app.config.get('APP_URL', 'http://localhost:5000')}/dashboard
    
    Best regards,
    AI Resume Screening Team
    """
    
    html_body = f"""
    <html>
        <body>
            <h2>Application Status Update</h2>
            <p>Hi {user.full_name or user.username},</p>
            <p>Your application status for <strong>{job.title}</strong> at <strong>{job.company}</strong> has been updated.</p>
            
            <p><strong>Previous Status:</strong> {old_status}</p>
            <p><strong>New Status:</strong> {new_status}</p>
            
            <p>{message}</p>
            
            <p><a href="{current_app.config.get('APP_URL', 'http://localhost:5000')}/dashboard">View Dashboard</a></p>
            
            <p>Best regards,<br>AI Resume Screening Team</p>
        </body>
    </html>
    """
    
    send_email(subject, user.email, text_body, html_body)


def send_resume_analysis_complete(user, resume, score):
    """Send email when resume analysis is complete"""
    subject = "Resume Analysis Complete"
    
    text_body = f"""
    Hi {user.full_name or user.username},
    
    Your resume analysis is complete!
    
    Resume: {resume.filename}
    Overall Score: {score:.1f}/100
    
    Skills Detected: {len(resume.skills.split(',')) if resume.skills else 0}
    
    View detailed analysis: {current_app.config.get('APP_URL', 'http://localhost:5000')}/dashboard
    
    Best regards,
    AI Resume Screening Team
    """
    
    html_body = f"""
    <html>
        <body>
            <h2>Resume Analysis Complete!</h2>
            <p>Hi {user.full_name or user.username},</p>
            <p>Your resume analysis is complete!</p>
            
            <h3>Analysis Results:</h3>
            <ul>
                <li><strong>Resume:</strong> {resume.filename}</li>
                <li><strong>Overall Score:</strong> {score:.1f}/100</li>
                <li><strong>Skills Detected:</strong> {len(resume.skills.split(',')) if resume.skills else 0}</li>
            </ul>
            
            <p><a href="{current_app.config.get('APP_URL', 'http://localhost:5000')}/dashboard">View Detailed Analysis</a></p>
            
            <p>Best regards,<br>AI Resume Screening Team</p>
        </body>
    </html>
    """
    
    send_email(subject, user.email, text_body, html_body)
