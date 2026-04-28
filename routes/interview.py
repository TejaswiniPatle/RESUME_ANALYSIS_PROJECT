"""
Interview Routes
Handles mock interview generation and evaluation
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import login_required, current_user
import json
from datetime import datetime

from models import db, Resume, MockInterview
from interview_generator import InterviewGenerator
from response_evaluator import ResponseEvaluator
from skill_extractor import SkillExtractor

bp = Blueprint('interview', __name__, url_prefix='/interview')

# Initialize modules
interview_generator = InterviewGenerator()
response_evaluator = ResponseEvaluator()
skill_extractor = SkillExtractor()


@bp.route('/start')
@login_required
def start():
    """Display interview start page with resume selection"""
    resumes = Resume.query.filter_by(user_id=current_user.id).order_by(Resume.uploaded_at.desc()).all()
    
    if not resumes:
        flash('Please upload a resume first to start a mock interview.', 'warning')
        return redirect(url_for('resume.upload'))
    
    return render_template('interview/start.html', resumes=resumes)


@bp.route('/generate', methods=['POST'])
@login_required
def generate():
    """Generate interview questions based on resume"""
    resume_id = request.form.get('resume_id')
    num_technical = int(request.form.get('num_technical', 5))
    num_hr = int(request.form.get('num_hr', 3))
    num_behavioral = int(request.form.get('num_behavioral', 3))
    
    if not resume_id:
        flash('Please select a resume.', 'error')
        return redirect(url_for('interview.start'))
    
    resume = Resume.query.get_or_404(resume_id)
    
    if resume.user_id != current_user.id:
        flash('Access denied.', 'error')
        return redirect(url_for('interview.start'))
    
    # Extract skills from resume
    skills = json.loads(resume.skills) if resume.skills else []
    
    # Generate interview questions
    interview_data = interview_generator.generate_interview(
        skills, 
        num_technical=num_technical,
        num_hr=num_hr,
        num_behavioral=num_behavioral
    )
    
    # Create mock interview record
    mock_interview = MockInterview(
        user_id=current_user.id,
        resume_id=resume_id,
        difficulty_level=interview_data['difficulty'],
        total_questions=interview_data['total_questions'],
        questions_data=json.dumps(interview_data),
        status='in_progress'
    )
    db.session.add(mock_interview)
    db.session.commit()
    
    return redirect(url_for('interview.conduct', interview_id=mock_interview.id))


@bp.route('/conduct/<int:interview_id>')
@login_required
def conduct(interview_id):
    """Display interview questions for answering"""
    interview = MockInterview.query.get_or_404(interview_id)
    
    if interview.user_id != current_user.id:
        flash('Access denied.', 'error')
        return redirect(url_for('interview.start'))
    
    if interview.status == 'completed':
        flash('This interview has already been completed.', 'info')
        return redirect(url_for('interview.results', interview_id=interview_id))
    
    questions_data = json.loads(interview.questions_data)
    
    return render_template('interview/conduct.html', 
                         interview=interview,
                         questions_data=questions_data)


@bp.route('/submit/<int:interview_id>', methods=['POST'])
@login_required
def submit(interview_id):
    """Submit interview responses and evaluate"""
    interview = MockInterview.query.get_or_404(interview_id)
    
    if interview.user_id != current_user.id:
        return jsonify({'error': 'Access denied'}), 403
    
    # Get responses from form
    responses = {}
    for key in request.form:
        if key.startswith('response_'):
            question_index = key.replace('response_', '')
            responses[question_index] = request.form[key]
    
    # Get questions data
    questions_data = json.loads(interview.questions_data)
    
    # Prepare Q&A pairs for evaluation
    qa_pairs = []
    
    # Technical questions
    for i, q in enumerate(questions_data['technical']):
        response = responses.get(f'tech_{i}', '')
        if response.strip():
            qa_pairs.append({
                'question': q['question'],
                'response': response,
                'question_type': 'technical',
                'category': q.get('category', 'general')
            })
    
    # HR questions
    for i, q in enumerate(questions_data['hr']):
        response = responses.get(f'hr_{i}', '')
        if response.strip():
            qa_pairs.append({
                'question': q,
                'response': response,
                'question_type': 'hr',
                'category': 'hr'
            })
    
    # Behavioral questions
    for i, q in enumerate(questions_data['behavioral']):
        response = responses.get(f'behavioral_{i}', '')
        if response.strip():
            qa_pairs.append({
                'question': q,
                'response': response,
                'question_type': 'behavioral',
                'category': 'behavioral'
            })
    
    # Evaluate all responses
    evaluation_result = response_evaluator.batch_evaluate(qa_pairs)
    
    # Calculate category scores
    tech_scores = [e['overall_score'] for e in evaluation_result['individual_evaluations'] 
                   if qa_pairs[evaluation_result['individual_evaluations'].index(e)]['question_type'] == 'technical']
    hr_scores = [e['overall_score'] for e in evaluation_result['individual_evaluations'] 
                 if qa_pairs[evaluation_result['individual_evaluations'].index(e)]['question_type'] == 'hr']
    behavioral_scores = [e['overall_score'] for e in evaluation_result['individual_evaluations'] 
                        if qa_pairs[evaluation_result['individual_evaluations'].index(e)]['question_type'] == 'behavioral']
    
    # Update interview record
    interview.completed_at = datetime.utcnow()
    interview.status = 'completed'
    interview.questions_answered = len(qa_pairs)
    interview.overall_score = evaluation_result['average_score']
    interview.technical_score = round(sum(tech_scores) / len(tech_scores), 1) if tech_scores else 0
    interview.hr_score = round(sum(hr_scores) / len(hr_scores), 1) if hr_scores else 0
    interview.behavioral_score = round(sum(behavioral_scores) / len(behavioral_scores), 1) if behavioral_scores else 0
    interview.responses_data = json.dumps(responses)
    interview.evaluation_data = json.dumps({
        'qa_pairs': qa_pairs,
        'evaluations': evaluation_result
    })
    
    db.session.commit()
    
    flash('Interview completed! View your results below.', 'success')
    return redirect(url_for('interview.results', interview_id=interview_id))


@bp.route('/results/<int:interview_id>')
@login_required
def results(interview_id):
    """Display interview results and evaluation"""
    interview = MockInterview.query.get_or_404(interview_id)
    
    if interview.user_id != current_user.id:
        flash('Access denied.', 'error')
        return redirect(url_for('interview.start'))
    
    if interview.status != 'completed':
        flash('Please complete the interview first.', 'warning')
        return redirect(url_for('interview.conduct', interview_id=interview_id))
    
    # Load evaluation data
    evaluation_data = json.loads(interview.evaluation_data) if interview.evaluation_data else {}
    
    return render_template('interview/results.html',
                         interview=interview,
                         evaluation_data=evaluation_data)


@bp.route('/history')
@login_required
def history():
    """Display user's interview history"""
    interviews = MockInterview.query.filter_by(user_id=current_user.id).order_by(MockInterview.created_at.desc()).all()
    
    return render_template('interview/history.html', interviews=interviews)


@bp.route('/evaluate-response', methods=['POST'])
def evaluate_response_api():
    """API endpoint to evaluate a single response in real-time"""
    data = request.get_json()
    
    question = data.get('question', '')
    response = data.get('response', '')
    question_type = data.get('question_type', 'technical')
    
    if not question or not response:
        return jsonify({'error': 'Missing question or response'}), 400
    
    evaluation = response_evaluator.evaluate_response(question, response, question_type)
    
    return jsonify(evaluation)


@bp.route('/tips/<question_type>')
def get_tips(question_type):
    """Get tips for answering specific question types"""
    tips = interview_generator.get_question_tips(question_type)
    return jsonify({'tips': tips})


# ========================================
# PRACTICE INTERVIEW ROUTES (NO LOGIN REQUIRED)
# ========================================

@bp.route('/select-type')
def select_type():
    """Display interview type selection page (no login required)"""
    return render_template('interview_type_selection.html')


@bp.route('/start/<interview_type>')
def start_practice(interview_type):
    """Start practice interview with selected type (no login required)"""
    # Define skill sets for different interview types
    skill_sets = {
        'technical': ['Python', 'JavaScript', 'SQL', 'React', 'Node.js', 'Git', 'REST API', 'Docker'],
        'hr': ['Communication', 'Leadership', 'Problem Solving', 'Teamwork', 'Adaptability'],
        'behavioral': ['Leadership', 'Conflict Resolution', 'Teamwork', 'Initiative', 'Time Management'],
        'data-science': ['Python', 'Machine Learning', 'SQL', 'Statistics', 'Pandas', 'TensorFlow', 'Data Analysis'],
        'web-development': ['JavaScript', 'React', 'Node.js', 'HTML', 'CSS', 'REST API', 'MongoDB', 'Git'],
        'mixed': ['Python', 'JavaScript', 'Leadership', 'Communication', 'Problem Solving', 'SQL']
    }
    
    skills = skill_sets.get(interview_type, skill_sets['mixed'])
    
    # Generate interview questions
    interview_data = interview_generator.generate_interview(
        skills,
        num_technical=5 if interview_type in ['technical', 'data-science', 'web-development', 'mixed'] else 0,
        num_hr=5 if interview_type == 'hr' else 3,
        num_behavioral=5 if interview_type == 'behavioral' else 3
    )
    
    # Rename keys to match template expectations
    interview_data['technical_questions'] = interview_data.pop('technical', [])
    interview_data['hr_questions'] = interview_data.pop('hr', [])
    interview_data['behavioral_questions'] = interview_data.pop('behavioral', [])
    
    # Store in session
    session['interview_data'] = interview_data
    session['interview_type'] = interview_type
    session['current_question'] = 0
    session['responses'] = []
    
    return redirect(url_for('interview.conduct_practice'))


@bp.route('/conduct')
def conduct_practice():
    """Display current interview question (no login required)"""
    interview_data = session.get('interview_data')
    interview_type = session.get('interview_type')
    current_question = session.get('current_question', 0)
    
    if not interview_data:
        flash('No active interview session. Please start a new interview.', 'warning')
        return redirect(url_for('interview.select_type'))
    
    # Get all questions in order
    all_questions = []
    if 'technical_questions' in interview_data:
        all_questions.extend(interview_data['technical_questions'])
    if 'hr_questions' in interview_data:
        all_questions.extend(interview_data['hr_questions'])
    if 'behavioral_questions' in interview_data:
        all_questions.extend(interview_data['behavioral_questions'])
    
    # Check if interview is complete
    if current_question >= len(all_questions):
        return redirect(url_for('interview.practice_results'))
    
    question = all_questions[current_question]
    total_questions = len(all_questions)
    
    # Add total_questions to interview_data for template
    interview_data['total_questions'] = total_questions
    
    return render_template('interview_conduct.html',
                         question=question,
                         current_question=current_question,
                         total_questions=total_questions,
                         interview_type=interview_type,
                         interview_data=interview_data)


@bp.route('/submit-answer', methods=['POST'])
def submit_answer():
    """Submit answer and move to next question (no login required)"""
    answer = request.form.get('answer', '').strip()
    current_question = session.get('current_question', 0)
    interview_data = session.get('interview_data')
    
    if not interview_data:
        return jsonify({'error': 'No active interview'}), 400
    
    # Get all questions
    all_questions = []
    if 'technical_questions' in interview_data:
        all_questions.extend(interview_data['technical_questions'])
    if 'hr_questions' in interview_data:
        all_questions.extend(interview_data['hr_questions'])
    if 'behavioral_questions' in interview_data:
        all_questions.extend(interview_data['behavioral_questions'])
    
    if current_question < len(all_questions):
        question = all_questions[current_question]
        
        # Extract question text and type
        if isinstance(question, dict):
            question_text = question.get('question', str(question))
            question_type = question.get('type', 'general')
        else:
            question_text = str(question)
            question_type = 'general'
        
        # Evaluate answer
        try:
            evaluation = response_evaluator.evaluate_response(question_text, answer, question_type)
        except Exception as e:
            print(f"Evaluation error: {e}")
            evaluation = {
                'score': 50,
                'feedback': 'Answer recorded.',
                'strengths': [],
                'improvements': []
            }
        
        # Store response
        responses = session.get('responses', [])
        responses.append({
            'question': question,
            'answer': answer,
            'evaluation': evaluation
        })
        session['responses'] = responses
        session['current_question'] = current_question + 1
        session.modified = True  # Force session update
        
        # Check if this was the last question
        if current_question + 1 >= len(all_questions):
            return jsonify({'redirect': url_for('interview.practice_results')})
        
        return jsonify({'success': True, 'redirect': url_for('interview.conduct_practice')})
    
    return jsonify({'error': 'Invalid question index'}), 400


@bp.route('/results')
def practice_results():
    """Display interview results (no login required)"""
    responses = session.get('responses', [])
    interview_type = session.get('interview_type', 'mixed')
    
    if not responses:
        flash('No interview data found. Please complete an interview first.', 'warning')
        return redirect(url_for('interview.select_type'))
    
    # Calculate scores
    total_score = sum(r['evaluation'].get('score', 0) for r in responses)
    average_score = round(total_score / len(responses), 1) if responses else 0
    
    # Category scores
    tech_responses = [r for r in responses if isinstance(r.get('question'), dict) and r['question'].get('type') == 'technical']
    hr_responses = [r for r in responses if not isinstance(r.get('question'), dict) or r.get('question', {}).get('type') == 'hr']
    behavioral_responses = [r for r in responses if isinstance(r.get('question'), dict) and r['question'].get('type') == 'behavioral']
    
    tech_score = round(sum(r['evaluation'].get('score', 0) for r in tech_responses) / len(tech_responses), 1) if tech_responses else None
    hr_score = round(sum(r['evaluation'].get('score', 0) for r in hr_responses) / len(hr_responses), 1) if hr_responses else None
    behavioral_score = round(sum(r['evaluation'].get('score', 0) for r in behavioral_responses) / len(behavioral_responses), 1) if behavioral_responses else None
    
    return render_template('interview_results.html',
                         responses=responses,
                         average_score=average_score,
                         tech_score=tech_score,
                         hr_score=hr_score,
                         behavioral_score=behavioral_score,
                         interview_type=interview_type,
                         total_questions=len(responses))

