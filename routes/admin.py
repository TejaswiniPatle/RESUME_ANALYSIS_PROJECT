"""
Admin Routes
Admin panel for managing jobs, users, and viewing analytics
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from functools import wraps
import json
from datetime import datetime, timedelta
from sqlalchemy import func

from models import db, User, Job, Resume, Application

bp = Blueprint('admin', __name__, url_prefix='/admin')


def admin_required(f):
    """Decorator to check if user is admin"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Please login to access admin panel', 'error')
            return redirect(url_for('login'))
        
        # Check if user is admin
        if not current_user.is_admin:
            flash('Access denied. Admin privileges required.', 'error')
            return redirect(url_for('dashboard'))
        
        return f(*args, **kwargs)
    return decorated_function


@bp.route('/')
@login_required
@admin_required
def admin_dashboard():
    """Admin dashboard with overview"""
    # Get statistics
    total_users = User.query.count()
    total_resumes = Resume.query.count()
    total_jobs = Job.query.count()
    total_applications = Application.query.count()
    active_jobs = Job.query.filter_by(active=True).count()
    
    # Recent users
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    
    # Recent applications
    recent_applications = Application.query.order_by(Application.applied_at.desc()).limit(10).all()
    
    # Applications by status
    pending_apps = Application.query.filter_by(status='pending').count()
    accepted_apps = Application.query.filter_by(status='accepted').count()
    rejected_apps = Application.query.filter_by(status='rejected').count()
    
    stats = {
        'total_users': total_users,
        'total_resumes': total_resumes,
        'total_jobs': total_jobs,
        'total_applications': total_applications,
        'active_jobs': active_jobs,
        'pending_apps': pending_apps,
        'accepted_apps': accepted_apps,
        'rejected_apps': rejected_apps
    }
    
    return render_template('admin/dashboard.html',
                         stats=stats,
                         recent_users=recent_users,
                         recent_applications=recent_applications)


# ==================== JOB MANAGEMENT ====================

@bp.route('/jobs')
@login_required
@admin_required
def manage_jobs():
    """Manage all jobs"""
    page = request.args.get('page', 1, type=int)
    jobs = Job.query.order_by(Job.posted_at.desc()).paginate(page=page, per_page=20, error_out=False)
    return render_template('admin/jobs.html', jobs=jobs)


@bp.route('/jobs/create', methods=['GET', 'POST'])
@login_required
@admin_required
def create_job():
    """Create new job"""
    if request.method == 'POST':
        try:
            # Get form data
            job = Job(
                title=request.form.get('title'),
                company=request.form.get('company'),
                location=request.form.get('location'),
                experience=request.form.get('experience'),
                salary=request.form.get('salary'),
                description=request.form.get('description'),
                required_skills=json.dumps(request.form.get('required_skills', '').split(',')),
                preferred_skills=json.dumps(request.form.get('preferred_skills', '').split(',')),
                job_type=request.form.get('job_type', 'Full-time'),
                remote=request.form.get('remote') == 'on',
                active=True
            )
            
            db.session.add(job)
            db.session.commit()
            
            flash('Job created successfully!', 'success')
            return redirect(url_for('admin.manage_jobs'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error creating job: {str(e)}', 'error')
    
    return render_template('admin/job_form.html', job=None)


@bp.route('/jobs/<int:job_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_job(job_id):
    """Edit existing job"""
    job = Job.query.get_or_404(job_id)
    
    if request.method == 'POST':
        try:
            job.title = request.form.get('title')
            job.company = request.form.get('company')
            job.location = request.form.get('location')
            job.experience = request.form.get('experience')
            job.salary = request.form.get('salary')
            job.description = request.form.get('description')
            job.required_skills = json.dumps(request.form.get('required_skills', '').split(','))
            job.preferred_skills = json.dumps(request.form.get('preferred_skills', '').split(','))
            job.job_type = request.form.get('job_type', 'Full-time')
            job.remote = request.form.get('remote') == 'on'
            
            db.session.commit()
            flash('Job updated successfully!', 'success')
            return redirect(url_for('admin.manage_jobs'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating job: {str(e)}', 'error')
    
    return render_template('admin/job_form.html', job=job)


@bp.route('/jobs/<int:job_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_job(job_id):
    """Delete job"""
    job = Job.query.get_or_404(job_id)
    try:
        db.session.delete(job)
        db.session.commit()
        flash('Job deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting job: {str(e)}', 'error')
    
    return redirect(url_for('admin.manage_jobs'))


@bp.route('/jobs/<int:job_id>/toggle', methods=['POST'])
@login_required
@admin_required
def toggle_job_status(job_id):
    """Toggle job active status"""
    job = Job.query.get_or_404(job_id)
    try:
        job.active = not job.active
        db.session.commit()
        status = 'activated' if job.active else 'deactivated'
        flash(f'Job {status} successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error updating job status: {str(e)}', 'error')
    
    return redirect(url_for('admin.manage_jobs'))


# ==================== USER MANAGEMENT ====================

@bp.route('/users')
@login_required
@admin_required
def manage_users():
    """Manage all users"""
    page = request.args.get('page', 1, type=int)
    users = User.query.order_by(User.created_at.desc()).paginate(page=page, per_page=20, error_out=False)
    return render_template('admin/users.html', users=users)


@bp.route('/users/<int:user_id>')
@login_required
@admin_required
def view_user(user_id):
    """View user details"""
    user = User.query.get_or_404(user_id)
    resumes = Resume.query.filter_by(user_id=user_id).all()
    applications = Application.query.filter_by(user_id=user_id).all()
    
    return render_template('admin/user_detail.html',
                         user=user,
                         resumes=resumes,
                         applications=applications)


@bp.route('/users/<int:user_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_user(user_id):
    """Delete user"""
    if user_id == current_user.id:
        flash('Cannot delete your own account!', 'error')
        return redirect(url_for('admin.manage_users'))
    
    user = User.query.get_or_404(user_id)
    try:
        db.session.delete(user)
        db.session.commit()
        flash('User deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting user: {str(e)}', 'error')
    
    return redirect(url_for('admin.manage_users'))


# ==================== APPLICATION MANAGEMENT ====================

@bp.route('/applications')
@login_required
@admin_required
def manage_applications():
    """Manage all applications"""
    page = request.args.get('page', 1, type=int)
    status_filter = request.args.get('status', 'all')
    
    query = Application.query
    if status_filter != 'all':
        query = query.filter_by(status=status_filter)
    
    applications = query.order_by(Application.applied_at.desc()).paginate(page=page, per_page=20, error_out=False)
    
    return render_template('admin/applications.html',
                         applications=applications,
                         status_filter=status_filter)


@bp.route('/applications/<int:app_id>/update-status', methods=['POST'])
@login_required
@admin_required
def update_application_status(app_id):
    """Update application status"""
    application = Application.query.get_or_404(app_id)
    new_status = request.form.get('status')
    
    if new_status in ['pending', 'accepted', 'rejected', 'interviewing']:
        try:
            application.status = new_status
            db.session.commit()
            flash(f'Application status updated to {new_status}!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating status: {str(e)}', 'error')
    else:
        flash('Invalid status!', 'error')
    
    return redirect(url_for('admin.manage_applications'))


# ==================== ANALYTICS ====================

@bp.route('/analytics')
@login_required
@admin_required
def analytics():
    """View analytics and reports"""
    # User growth (last 30 days)
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    new_users = User.query.filter(User.created_at >= thirty_days_ago).count()
    
    # Application statistics
    app_stats = db.session.query(
        Application.status,
        func.count(Application.id)
    ).group_by(Application.status).all()
    
    # Top companies by applications
    top_companies = db.session.query(
        Job.company,
        func.count(Application.id).label('app_count')
    ).join(Application).group_by(Job.company).order_by(func.count(Application.id).desc()).limit(10).all()
    
    # Top skills from resumes
    all_resumes = Resume.query.all()
    skill_count = {}
    for resume in all_resumes:
        if resume.skills:
            skills = json.loads(resume.skills)
            for skill in skills:
                skill_count[skill] = skill_count.get(skill, 0) + 1
    
    top_skills = sorted(skill_count.items(), key=lambda x: x[1], reverse=True)[:20]
    
    return render_template('admin/analytics.html',
                         new_users=new_users,
                         app_stats=app_stats,
                         top_companies=top_companies,
                         top_skills=top_skills)


# ==================== API ENDPOINTS FOR ADMIN ====================

@bp.route('/api/stats')
@login_required
@admin_required
def api_stats():
    """Get statistics in JSON format"""
    stats = {
        'total_users': User.query.count(),
        'total_resumes': Resume.query.count(),
        'total_jobs': Job.query.count(),
        'active_jobs': Job.query.filter_by(active=True).count(),
        'total_applications': Application.query.count(),
        'pending_applications': Application.query.filter_by(status='pending').count(),
        'accepted_applications': Application.query.filter_by(status='accepted').count(),
        'rejected_applications': Application.query.filter_by(status='rejected').count()
    }
    return jsonify(stats)


@bp.route('/api/recent-activity')
@login_required
@admin_required
def api_recent_activity():
    """Get recent activity"""
    recent_users = User.query.order_by(User.created_at.desc()).limit(5).all()
    recent_apps = Application.query.order_by(Application.applied_at.desc()).limit(10).all()
    
    activity = {
        'recent_users': [{'id': u.id, 'username': u.username, 'created_at': u.created_at.isoformat()} for u in recent_users],
        'recent_applications': [{'id': a.id, 'job_title': a.job.title, 'user': a.user.username, 'status': a.status, 'applied_at': a.applied_at.isoformat()} for a in recent_apps]
    }
    
    return jsonify(activity)
