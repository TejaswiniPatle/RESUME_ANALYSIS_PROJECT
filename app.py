"""
Flask Application for AI Resume Screening & Job Recommendation System
"""
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask import session
import os
from werkzeug.utils import secure_filename
from resume_parser import ResumeParser
from skill_extractor import SkillExtractor
from job_matcher import JobMatcher


app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'pdf'}

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize modules
resume_parser = ResumeParser()
skill_extractor = SkillExtractor()
job_matcher = JobMatcher()


def allowed_file(filename):

    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# ATS Checker Route (must be after app = Flask(__name__))
@app.route('/ats-checker', methods=['POST'])
def ats_checker():
    """ATS Checker: Upload resume and show proper ATS score using comprehensive scoring"""
    if 'ats_resume' not in request.files:
        flash('No file uploaded for ATS check', 'error')
        return redirect(url_for('index'))
    file = request.files['ats_resume']
    if file.filename == '':
        flash('No file selected for ATS check', 'error')
        return redirect(url_for('index'))
    if file and allowed_file(file.filename):
        try:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Parse resume text
            import PyPDF2
            with open(filepath, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                text = " ".join(page.extract_text() or '' for page in reader.pages)
            
            # Use comprehensive scoring system
            from resume_scorer import ResumeScorer
            skills = skill_extractor.extract_skills(text)
            scorer = ResumeScorer()
            score_result = scorer.score_resume(text, skills)
            
            os.remove(filepath)
            
            return render_template('ats_score.html',
                                 ats_score=int(score_result['overall_score']),
                                 filename=filename,
                                 grade=score_result['grade'],
                                 breakdown=score_result['breakdown'],
                                 feedback=score_result['feedback'],
                                 skills_count=len(skills))
        except Exception as e:
            flash(f'Error processing ATS check: {str(e)}', 'error')
            return redirect(url_for('index'))
    else:
        flash('Invalid file type for ATS check. Please upload a PDF file.', 'error')
        return redirect(url_for('index'))


@app.route('/')
def index():
    """Home page with upload form"""
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_resume():
    """Handle resume upload and processing"""
    # Check if file was uploaded
    if 'resume' not in request.files:
        flash('No file uploaded', 'error')
        return redirect(url_for('index'))
    
    file = request.files['resume']
    
    # Check if file is selected
    if file.filename == '':
        flash('No file selected', 'error')
        return redirect(url_for('index'))
    
    # Check if file is allowed
    if file and allowed_file(file.filename):
        try:
            # Save file
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Parse resume with enhanced extraction
            resume_data = resume_parser.parse_resume(filepath)
            
            # Extract skills with improved algorithm
            skills = skill_extractor.extract_skills(resume_data['raw_text'])
            
            # Get experience from resume or session
            exp_years = resume_data.get('experience_years')
            exp_type = session.get('experience_type')
            years = session.get('years')
            
            # Determine experience level
            if exp_years is not None:
                # Use extracted experience from resume
                if exp_years <= 1:
                    exp_type = 'fresher'
                    years = exp_years
                else:
                    exp_type = 'experienced'
                    years = exp_years
            
            # Filter jobs based on experience with smart matching
            if exp_type == 'fresher' or (exp_years is not None and exp_years <= 1):
                # For freshers: show entry-level jobs (0-2 years exp)
                filtered_jobs = [job for job in job_matcher.jobs if job.get('experience_years', 0) <= 2]
            elif exp_type == 'experienced' or exp_years:
                # For experienced: show jobs within experience range
                exp_value = exp_years if exp_years else (float(years) if years else 3)
                # Show jobs from 1 year less to 2 years more than candidate's experience
                filtered_jobs = [job for job in job_matcher.jobs 
                               if job.get('experience_years', 0) >= max(0, exp_value - 1) 
                               and job.get('experience_years', 0) <= exp_value + 2]
            else:
                filtered_jobs = job_matcher.jobs
            
            # If no filtered jobs, fall back to all jobs
            if not filtered_jobs:
                filtered_jobs = job_matcher.jobs
            
            # Get AI-powered job recommendations with enhanced matching
            recommendations = job_matcher.recommend_jobs(skills, top_n=15, jobs=filtered_jobs)
            
            # Filter to show only good matches (>= 20% required skills)
            recommendations = [r for r in recommendations if r['required_match'] >= 20][:10]
            
            # Get comprehensive skill gap analysis
            skill_gap = job_matcher.get_skill_gap_analysis(skills)
            
            # Categorize skills for better presentation
            categorized_skills = skill_extractor.categorize_skills(skills)
            
            # Calculate comprehensive ATS score
            from resume_scorer import ResumeScorer
            scorer = ResumeScorer()
            score_result = scorer.score_resume(resume_data['raw_text'], skills)
            
            # Generate personalized resume tips
            resume_tips = []
            if len(skills) < 5:
                resume_tips.append('⚠️ Limited skills detected. Make sure to list all your technical and soft skills in a dedicated "Skills" section.')
            
            if exp_type == 'fresher' or (exp_years is not None and exp_years <= 1):
                resume_tips.append('💡 As a fresher, emphasize: academic projects, internships, certifications, hackathons, and relevant coursework.')
                resume_tips.append('📚 Highlight transferable skills, problem-solving abilities, and your passion for learning.')
            elif exp_years and exp_years >= 3:
                resume_tips.append(f'🎯 With {exp_years}+ years of experience, focus on: measurable achievements, leadership examples, and impact metrics.')
                resume_tips.append('📈 Use numbers to quantify your accomplishments (e.g., "Improved performance by 40%").')
            
            if recommendations:
                top_match = recommendations[0]
                if top_match['required_match'] < 60:
                    resume_tips.append(f'📝 Consider learning: {", ".join(top_match["missing_required_skills"][:3])} to improve job matches.')
            
            # Clean up - remove uploaded file
            os.remove(filepath)
            
            return render_template('results.html',
                                 name=resume_data['name'],
                                 email=resume_data['email'],
                                 phone=resume_data['phone'],
                                 skills=skills,
                                 skills_count=len(skills),
                                 categorized_skills=categorized_skills,
                                 recommendations=recommendations,
                                 skill_gap=skill_gap,
                                 score_result=score_result,
                                 resume_tips=resume_tips,
                                 experience_years=exp_years,
                                 education=resume_data.get('education', []))
        
        except Exception as e:
            flash(f'Error processing resume: {str(e)}', 'error')
            return redirect(url_for('index'))
    
    else:
        flash('Invalid file type. Please upload a PDF file.', 'error')
        return redirect(url_for('index'))


@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """API endpoint for resume analysis"""
    if 'resume' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['resume']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        try:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            resume_data = resume_parser.parse_resume(filepath)
            skills = skill_extractor.extract_skills(resume_data['raw_text'])
            recommendations = job_matcher.recommend_jobs(skills, top_n=10)
            
            os.remove(filepath)
            
            return jsonify({
                'candidate_info': {
                    'name': resume_data['name'],
                    'email': resume_data['email'],
                    'phone': resume_data['phone']
                },
                'skills': skills,
                'recommendations': [
                    {
                        'job_title': rec['job']['title'],
                        'company': rec['job']['company'],
                        'location': rec['job']['location'],
                        'match_score': rec['overall_score'],
                        'required_match': rec['required_match'],
                        'matched_skills': rec['matched_required_skills'],
                        'missing_skills': rec['missing_required_skills']
                    }
                    for rec in recommendations
                ]
            })
        
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    return jsonify({'error': 'Invalid file type'}), 400


@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')


@app.errorhandler(413)
def too_large(e):
    """Handle file too large error"""
    flash('File is too large. Maximum size is 16MB.', 'error')
    return redirect(url_for('index'))

@app.route('/experience', methods=['GET', 'POST'])
def experience():
    """Ask user for experience and store in session"""
    if request.method == 'POST':
        exp_type = request.form.get('experience_type')
        years = request.form.get('years') if exp_type == 'experienced' else None
        session['experience_type'] = exp_type
        session['years'] = years
        flash('Experience information saved!', 'success')
        return redirect(url_for('index'))
    return render_template('experience.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
