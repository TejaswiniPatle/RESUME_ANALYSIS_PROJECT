"""
Resume Routes
Handles resume upload, analysis, and viewing
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
import os
import json

from models import db, Resume, Job
from resume_parser import ResumeParser
from skill_extractor import SkillExtractor
from job_matcher import JobMatcher
from resume_scorer import ResumeScorer

bp = Blueprint('resume', __name__, url_prefix='/resume')

# Initialize modules
resume_parser = ResumeParser()
skill_extractor = SkillExtractor()
job_matcher = JobMatcher()
resume_scorer = ResumeScorer()


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']


@bp.route('/upload', methods=['GET', 'POST'])
def upload():
    """Handle resume upload and analysis"""
    if request.method == 'POST':
        # Check if file was uploaded
        if 'resume' not in request.files:
            flash('No file uploaded', 'error')
            return redirect(url_for('main.index'))
        
        file = request.files['resume']
        
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(url_for('main.index'))
        
        if file and allowed_file(file.filename):
            try:
                # Save file
                filename = secure_filename(file.filename)
                filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                
                # Parse resume
                resume_data = resume_parser.parse_resume(filepath)
                
                # Extract skills
                skills = skill_extractor.extract_skills(resume_data['raw_text'])
                
                # Score resume (stored in database for tracking, but not displayed in job recommendations)
                score_result = resume_scorer.score_resume(resume_data['raw_text'], skills)
                
                # Save to database if user is logged in
                if current_user.is_authenticated:
                    resume_record = Resume(
                        user_id=current_user.id,
                        filename=filename,
                        raw_text=resume_data['raw_text'],
                        extracted_name=resume_data['name'],
                        extracted_email=resume_data['email'],
                        extracted_phone=resume_data['phone'],
                        skills=json.dumps(skills),
                        overall_score=score_result['overall_score'],
                        ats_score=score_result['breakdown']['ats'],
                        completeness_score=score_result['breakdown']['structure'],
                        skill_diversity_score=score_result['breakdown']['skills']
                    )
                    db.session.add(resume_record)
                    db.session.commit()
                    
                    # Redirect to view resume
                    flash('Resume uploaded and analyzed successfully!', 'success')
                    os.remove(filepath)
                    return redirect(url_for('resume.view', resume_id=resume_record.id))
                else:
                    # Store in session for guest users (no ATS score displayed in job recommendations)
                    session['resume_data'] = {
                        'name': resume_data['name'],
                        'email': resume_data['email'],
                        'phone': resume_data['phone'],
                        'skills': skills,
                        'raw_text': resume_data['raw_text']
                    }
                    os.remove(filepath)
                    flash('Resume analyzed successfully!', 'success')
                    return redirect(url_for('resume.guest_results'))
            
            except Exception as e:
                current_app.logger.error(f"Error processing resume: {str(e)}")
                flash(f'Error processing resume: {str(e)}', 'error')
                return redirect(url_for('main.index'))
        else:
            flash('Invalid file type. Please upload a PDF file.', 'error')
            return redirect(url_for('main.index'))
    
    return render_template('index.html')


@bp.route('/<int:resume_id>')
@login_required
def view(resume_id):
    """View resume analysis results"""
    resume = Resume.query.get_or_404(resume_id)
    
    if resume.user_id != current_user.id:
        flash('Access denied', 'error')
        return redirect(url_for('main.dashboard'))
    
    skills = json.loads(resume.skills) if resume.skills else []
    categorized_skills = skill_extractor.categorize_skills(skills)
    
    # Get experience level from session
    exp_type = session.get('experience_type')
    years = session.get('years')
    
    # Filter jobs based on experience level
    from job_data import get_all_jobs
    all_jobs = get_all_jobs()
    
    # Filter jobs for freshers (0-2 years experience)
    if exp_type == 'fresher':
        filtered_jobs = [job for job in all_jobs if job.get('experience_years', 99) <= 2]
        # If no entry-level jobs found, show all jobs
        if not filtered_jobs:
            filtered_jobs = all_jobs
    elif exp_type == 'experienced' and years:
        # For experienced, show jobs within their experience range (±2 years)
        years_int = int(float(years))
        filtered_jobs = [job for job in all_jobs if 
                        abs(job.get('experience_years', 0) - years_int) <= 2]
        # If no jobs in experience range, show all jobs
        if not filtered_jobs:
            filtered_jobs = all_jobs
    else:
        # No filter, show all jobs
        filtered_jobs = all_jobs
    
    # Get job recommendations with filtered jobs
    recommendations = job_matcher.recommend_jobs(skills, top_n=15, jobs=filtered_jobs)
    
    # Add job model objects to recommendations
    for rec in recommendations:
        job_id = rec['job']['id']
        job_model = Job.query.get(job_id)
        if job_model:
            rec['job_model'] = job_model
    
    # Get skill gap analysis
    skill_gap = job_matcher.get_skill_gap_analysis(skills)
    
    # Don't show ATS score in job recommendation flow
    # (ATS score is only for the dedicated ATS checker feature)
    
    return render_template('results.html',
                         resume=resume,
                         name=resume.extracted_name,
                         email=resume.extracted_email,
                         phone=resume.extracted_phone,
                         skills=skills,
                         categorized_skills=categorized_skills,
                         recommendations=recommendations,
                         skill_gap=skill_gap,
                         score_result=None,
                         experience_type=exp_type,
                         is_guest=False)


@bp.route('/guest-results')
def guest_results():
    """View results for guest users (no login)"""
    resume_data = session.get('resume_data')
    
    if not resume_data:
        flash('No resume data found. Please upload a resume.', 'error')
        return redirect(url_for('main.index'))
    
    skills = resume_data['skills']
    categorized_skills = skill_extractor.categorize_skills(skills)
    
    # Get experience level from session
    exp_type = session.get('experience_type')
    years = session.get('years')
    
    # Filter jobs based on experience level
    from job_data import get_all_jobs
    all_jobs = get_all_jobs()
    
    # Filter jobs for freshers (0-2 years experience)
    if exp_type == 'fresher':
        filtered_jobs = [job for job in all_jobs if job.get('experience_years', 99) <= 2]
        # If no entry-level jobs found, show all jobs
        if not filtered_jobs:
            filtered_jobs = all_jobs
    elif exp_type == 'experienced' and years:
        # For experienced, show jobs within their experience range (±2 years)
        years_int = int(float(years))
        filtered_jobs = [job for job in all_jobs if 
                        abs(job.get('experience_years', 0) - years_int) <= 2]
        # If no jobs in experience range, show all jobs
        if not filtered_jobs:
            filtered_jobs = all_jobs
    else:
        # No filter, show all jobs
        filtered_jobs = all_jobs
    
    recommendations = job_matcher.recommend_jobs(skills, top_n=15, jobs=filtered_jobs)
    skill_gap = job_matcher.get_skill_gap_analysis(skills)
    
    # Add job models
    for rec in recommendations:
        job_id = rec['job']['id']
        job_model = Job.query.get(job_id)
        if job_model:
            rec['job_model'] = job_model
    
    # Don't show ATS score in job recommendation flow
    # (ATS score is only for the dedicated ATS checker feature)
    
    return render_template('results.html',
                         resume=None,
                         name=resume_data['name'],
                         email=resume_data['email'],
                         phone=resume_data['phone'],
                         skills=skills,
                         categorized_skills=categorized_skills,
                         recommendations=recommendations,
                         skill_gap=skill_gap,
                         score_result=None,
                         experience_type=exp_type,
                         is_guest=True)


@bp.route('/ats-checker', methods=['POST'])
def ats_checker():
    """ATS Checker - Analyze resume for ATS compatibility with comprehensive scoring"""
    if 'ats_resume' not in request.files:
        flash('No file uploaded for ATS check', 'error')
        return redirect(url_for('main.index'))
    
    file = request.files['ats_resume']
    
    if file.filename == '':
        flash('No file selected for ATS check', 'error')
        return redirect(url_for('main.index'))
    
    if file and allowed_file(file.filename):
        try:
            filename = secure_filename(file.filename)
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Parse resume
            import PyPDF2
            with open(filepath, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                text = " ".join(page.extract_text() or '' for page in reader.pages)
            
            # Extract skills for comprehensive scoring
            skills = skill_extractor.extract_skills(text)
            
            # Use comprehensive scoring system
            score_result = resume_scorer.score_resume(text, skills)
            
            # Extract overall ATS score and feedback
            overall_score = score_result['overall_score']
            grade = score_result['grade']
            breakdown = score_result['breakdown']
            feedback = score_result['feedback']
            
            # Clean up uploaded file
            os.remove(filepath)
            
            return render_template('ats_score.html',
                                 ats_score=int(overall_score),
                                 filename=filename,
                                 grade=grade,
                                 breakdown=breakdown,
                                 feedback=feedback,
                                 skills_count=len(skills))
        
        except Exception as e:
            current_app.logger.error(f"Error in ATS check: {str(e)}")
            flash(f'Error processing ATS check: {str(e)}', 'error')
            return redirect(url_for('main.index'))
    else:
        flash('Invalid file type for ATS check. Please upload a PDF file.', 'error')
        return redirect(url_for('main.index'))
