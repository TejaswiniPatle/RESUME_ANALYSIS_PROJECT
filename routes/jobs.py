"""
Job Routes
Handles job listings, details, and applications
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
import json
from datetime import datetime

from models import db, Job, Application, Resume
from cover_letter_generator import CoverLetterGenerator

bp = Blueprint('jobs', __name__, url_prefix='/jobs')

cover_letter_gen = CoverLetterGenerator()


@bp.route('/')
@login_required
def list_jobs():
    """List all available jobs"""
    jobs = Job.query.filter_by(active=True).order_by(Job.posted_at.desc()).all()
    return render_template('jobs.html', jobs=jobs)


@bp.route('/<int:job_id>')
@login_required
def view_job(job_id):
    """View job details"""
    job = Job.query.get_or_404(job_id)
    
    # Check if user has already applied
    existing_application = Application.query.filter_by(
        user_id=current_user.id,
        job_id=job_id
    ).first()
    
    # Get user's best resume
    best_resume = Resume.query.filter_by(user_id=current_user.id).order_by(Resume.overall_score.desc()).first()
    
    return render_template('job_detail.html',
                         job=job,
                         applied=existing_application is not None,
                         application=existing_application,
                         best_resume=best_resume)


@bp.route('/<int:job_id>/apply', methods=['POST'])
@login_required
def apply_job(job_id):
    """Apply to a job"""
    job = Job.query.get_or_404(job_id)
    
    # Check if already applied
    existing = Application.query.filter_by(
        user_id=current_user.id,
        job_id=job_id
    ).first()
    
    if existing:
        flash('You have already applied to this job', 'warning')
        return redirect(url_for('jobs.view_job', job_id=job_id))
    
    # Get resume ID from form
    resume_id = request.form.get('resume_id')
    if not resume_id:
        flash('Please select a resume', 'error')
        return redirect(url_for('jobs.view_job', job_id=job_id))
    
    resume = Resume.query.get(resume_id)
    if not resume or resume.user_id != current_user.id:
        flash('Invalid resume selected', 'error')
        return redirect(url_for('jobs.view_job', job_id=job_id))
    
    # Generate cover letter
    candidate_info = {
        'name': resume.extracted_name or current_user.full_name,
        'email': resume.extracted_email or current_user.email,
        'phone': resume.extracted_phone or current_user.phone,
        'skills': json.loads(resume.skills) if resume.skills else []
    }
    
    job_info = {
        'title': job.title,
        'company': job.company,
        'description': job.description,
        'required_skills': json.loads(job.required_skills) if job.required_skills else []
    }
    
    cover_letter = cover_letter_gen.generate_cover_letter(candidate_info, job_info)
    
    # Create application
    application = Application(
        user_id=current_user.id,
        job_id=job_id,
        resume_id=resume_id,
        status='Applied',
        cover_letter=cover_letter
    )
    
    try:
        db.session.add(application)
        db.session.commit()
        flash('Application submitted successfully!', 'success')
        return redirect(url_for('jobs.view_application', application_id=application.id))
    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Error applying to job: {str(e)}")
        flash('Error submitting application', 'error')
        return redirect(url_for('jobs.view_job', job_id=job_id))


@bp.route('/application/<int:application_id>')
@login_required
def view_application(application_id):
    """View application details"""
    application = Application.query.get_or_404(application_id)
    
    if application.user_id != current_user.id:
        flash('Access denied', 'error')
        return redirect(url_for('main.dashboard'))
    
    return render_template('application_detail.html', application=application)


@bp.route('/applications')
@login_required
def my_applications():
    """View all user's applications"""
    applications = Application.query.filter_by(user_id=current_user.id).order_by(Application.applied_at.desc()).all()
    return render_template('applications.html', applications=applications)
