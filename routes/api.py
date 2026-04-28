"""
API Routes
RESTful API endpoints for resume analysis
"""
from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename
import os

from resume_parser import ResumeParser
from skill_extractor import SkillExtractor
from job_matcher import JobMatcher

bp = Blueprint('api', __name__, url_prefix='/api')

# Initialize modules
resume_parser = ResumeParser()
skill_extractor = SkillExtractor()
job_matcher = JobMatcher()


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in current_app.config['ALLOWED_EXTENSIONS']


@bp.route('/analyze', methods=['POST'])
def analyze_resume():
    """
    API endpoint for resume analysis
    
    Accept: multipart/form-data with 'resume' file (PDF)
    Returns: JSON with candidate info, skills, and job recommendations
    """
    if 'resume' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['resume']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Only PDF files are allowed.'}), 400
    
    try:
        # Save file temporarily
        filename = secure_filename(file.filename)
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Parse resume
        resume_data = resume_parser.parse_resume(filepath)
        
        # Extract skills
        skills = skill_extractor.extract_skills(resume_data['raw_text'])
        
        # Get job recommendations
        recommendations = job_matcher.recommend_jobs(skills, top_n=10)
        
        # Clean up file
        os.remove(filepath)
        
        # Format response
        return jsonify({
            'success': True,
            'candidate_info': {
                'name': resume_data['name'],
                'email': resume_data['email'],
                'phone': resume_data['phone']
            },
            'skills': skills,
            'skill_count': len(skills),
            'recommendations': [
                {
                    'job_title': rec['job']['title'],
                    'company': rec['job']['company'],
                    'location': rec['job']['location'],
                    'experience': rec['job']['experience'],
                    'salary': rec['job']['salary'],
                    'match_score': rec['overall_score'],
                    'required_skill_match': rec['required_match'],
                    'matched_skills': rec['matched_required_skills'],
                    'missing_skills': rec['missing_required_skills']
                }
                for rec in recommendations
            ]
        }), 200
    
    except Exception as e:
        current_app.logger.error(f"API Error: {str(e)}")
        return jsonify({'error': str(e)}), 500


@bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'AI Resume Screening System',
        'version': '2.0'
    }), 200
