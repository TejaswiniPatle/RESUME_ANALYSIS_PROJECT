"""
Main Routes
Handles home page, about, and dashboard
"""
from flask import Blueprint, render_template, session, request, redirect, url_for, flash
from flask_login import login_required, current_user

from models import Resume, Application, Job

bp = Blueprint('main', __name__)


@bp.route('/')
def index():
    """Home page"""
    if current_user.is_authenticated:
        return render_template('index.html', user=current_user)
    
    # Pass experience info from session for guest users
    exp_type = session.get('experience_type')
    years = session.get('years')
    
    return render_template('index.html', experience_type=exp_type, years=years)


@bp.route('/experience', methods=['GET', 'POST'])
def experience():
    """Handle experience level selection and store in session"""
    try:
        if request.method == 'POST':
            exp_type = request.form.get('experience_type')
            years = request.form.get('years') if exp_type == 'experienced' else None
            
            # Validate input
            if not exp_type:
                flash('Please select an experience level', 'error')
                return redirect(url_for('main.index'))
            
            # Store in session
            session['experience_type'] = exp_type
            session['years'] = years
            
            # Save to user profile if logged in
            if current_user.is_authenticated:
                # You can add a field to user model later if needed
                pass
            
            flash('Experience level saved! Now upload your resume to get job recommendations.', 'success')
            return redirect(url_for('main.index'))
        
        # GET request - redirect to home
        return redirect(url_for('main.index'))
    except Exception as e:
        print(f"Error in experience route: {str(e)}")
        flash('An error occurred. Please try again.', 'error')
        return redirect(url_for('main.index'))


@bp.route('/dashboard')
@login_required
def dashboard():
    """User dashboard with statistics"""
    # Get user's resumes
    resumes = Resume.query.filter_by(user_id=current_user.id).order_by(Resume.uploaded_at.desc()).all()
    
    # Get user's applications
    applications = Application.query.filter_by(user_id=current_user.id).order_by(Application.applied_at.desc()).limit(10).all()
    
    # Calculate statistics
    total_resumes = len(resumes)
    total_applications = Application.query.filter_by(user_id=current_user.id).count()
    
    # Get average resume score
    avg_score = 0
    if resumes:
        scores = [r.overall_score for r in resumes if r.overall_score]
        if scores:
            avg_score = round(sum(scores) / len(scores), 1)
    
    # Recent stats
    recent_resume = resumes[0] if resumes else None
    
    return render_template('dashboard.html',
                         resumes=resumes,
                         applications=applications,
                         total_resumes=total_resumes,
                         total_applications=total_applications,
                         avg_score=avg_score,
                         recent_resume=recent_resume)


@bp.route('/about')
def about():
    """About page"""
    return render_template('about.html')


@bp.route('/resume-builder')
def resume_builder():
    """Resume builder page"""
    return render_template('resume_builder.html')


@bp.route('/analytics')
@login_required
def analytics():
    """Analytics page"""
    return render_template('analytics.html')


@bp.route('/test-experience')
def test_experience():
    """Test page for experience route"""
    return render_template('test_experience.html')
