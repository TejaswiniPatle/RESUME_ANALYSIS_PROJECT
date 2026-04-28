"""
Simple Flask Application - Mock Interview Practice
No authentication required
"""
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
import json
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SESSION_TYPE'] = 'filesystem'

# Import interview modules
from interview_generator import InterviewGenerator
from response_evaluator import ResponseEvaluator

interview_generator = InterviewGenerator()
response_evaluator = ResponseEvaluator()


@app.route('/')
def index():
    """Home page with Practice Mock Interview button"""
    return render_template('simple_index.html')


@app.route('/interview/select-type')
def select_interview_type():
    """Select interview type page"""
    interview_types = [
        {
            'id': 'technical',
            'name': 'Technical Interview',
            'icon': '💻',
            'description': 'Practice coding, algorithms, and technical questions',
            'questions': 10,
            'duration': '30-40 mins'
        },
        {
            'id': 'hr',
            'name': 'HR Interview',
            'icon': '👔',
            'description': 'Practice behavioral and HR questions',
            'questions': 8,
            'duration': '20-30 mins'
        },
        {
            'id': 'behavioral',
            'name': 'Behavioral Interview',
            'icon': '🗣️',
            'description': 'Practice situational and behavioral questions',
            'questions': 8,
            'duration': '25-35 mins'
        },
        {
            'id': 'mixed',
            'name': 'Mixed Interview',
            'icon': '🎯',
            'description': 'Combination of technical, HR, and behavioral questions',
            'questions': 12,
            'duration': '40-50 mins'
        },
        {
            'id': 'data-science',
            'name': 'Data Science Interview',
            'icon': '📊',
            'description': 'Practice ML, statistics, and data analysis questions',
            'questions': 10,
            'duration': '35-45 mins'
        },
        {
            'id': 'web-development',
            'name': 'Web Development Interview',
            'icon': '🌐',
            'description': 'Practice frontend, backend, and full-stack questions',
            'questions': 10,
            'duration': '30-40 mins'
        }
    ]
    
    return render_template('interview_type_selection.html', interview_types=interview_types)


@app.route('/interview/start/<interview_type>')
def start_interview(interview_type):
    """Start interview based on selected type"""
    
    # Define skills based on interview type
    skills_map = {
        'technical': ['Python', 'JavaScript', 'Data Structures', 'Algorithms', 'OOP'],
        'hr': ['Communication', 'Leadership', 'Teamwork', 'Problem Solving'],
        'behavioral': ['Conflict Resolution', 'Time Management', 'Adaptability', 'Decision Making'],
        'mixed': ['Python', 'JavaScript', 'Communication', 'Teamwork', 'Problem Solving'],
        'data-science': ['Python', 'Machine Learning', 'Statistics', 'Data Analysis', 'SQL'],
        'web-development': ['HTML', 'CSS', 'JavaScript', 'React', 'Node.js', 'Database']
    }
    
    skills = skills_map.get(interview_type, ['Python', 'Communication'])
    
    # Generate interview questions
    if interview_type == 'technical':
        interview_data = interview_generator.generate_interview(
            skills, num_technical=10, num_hr=0, num_behavioral=0
        )
    elif interview_type == 'hr':
        interview_data = interview_generator.generate_interview(
            skills, num_technical=0, num_hr=8, num_behavioral=0
        )
    elif interview_type == 'behavioral':
        interview_data = interview_generator.generate_interview(
            skills, num_technical=0, num_hr=0, num_behavioral=8
        )
    elif interview_type == 'data-science':
        interview_data = interview_generator.generate_interview(
            skills, num_technical=8, num_hr=2, num_behavioral=0
        )
    elif interview_type == 'web-development':
        interview_data = interview_generator.generate_interview(
            skills, num_technical=8, num_hr=2, num_behavioral=0
        )
    else:  # mixed
        interview_data = interview_generator.generate_interview(
            skills, num_technical=5, num_hr=4, num_behavioral=3
        )
    
    # Rename keys for template compatibility
    interview_data['technical_questions'] = interview_data.pop('technical', [])
    interview_data['hr_questions'] = interview_data.pop('hr', [])
    interview_data['behavioral_questions'] = interview_data.pop('behavioral', [])
    
    # Store in session
    session['interview_data'] = interview_data
    session['interview_type'] = interview_type
    session['current_question'] = 0
    session['responses'] = []
    
    return redirect(url_for('conduct_interview'))


@app.route('/interview/conduct')
def conduct_interview():
    """Display interview questions"""
    interview_data = session.get('interview_data')
    if not interview_data:
        flash('No active interview found. Please start a new interview.', 'warning')
        return redirect(url_for('select_interview_type'))
    
    current_question = session.get('current_question', 0)
    interview_type = session.get('interview_type', 'mixed')
    
    return render_template('interview_conduct.html',
                         interview_data=interview_data,
                         interview_type=interview_type,
                         current_question=current_question)


@app.route('/interview/submit-answer', methods=['POST'])
def submit_answer():
    """Submit answer and move to next question"""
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
        
        # Check if interview is complete
        if current_question + 1 >= len(all_questions):
            return jsonify({'completed': True, 'redirect': url_for('interview_results')})
        else:
            return jsonify({'completed': False, 'next_question': current_question + 1})
    
    return jsonify({'error': 'Invalid question number'}), 400


@app.route('/interview/results')
def interview_results():
    """Display interview results"""
    responses = session.get('responses', [])
    interview_type = session.get('interview_type', 'mixed')
    
    if not responses:
        flash('No interview results found. Please complete an interview first.', 'warning')
        return redirect(url_for('select_interview_type'))
    
    # Calculate scores
    total_score = 0
    technical_score = 0
    hr_score = 0
    behavioral_score = 0
    
    technical_count = 0
    hr_count = 0
    behavioral_count = 0
    
    for response in responses:
        score = response['evaluation'].get('score', 0)
        total_score += score
        
        question_type = response['question'].get('type', 'technical')
        if question_type == 'technical':
            technical_score += score
            technical_count += 1
        elif question_type == 'hr':
            hr_score += score
            hr_count += 1
        else:
            behavioral_score += score
            behavioral_count += 1
    
    overall_score = (total_score / len(responses)) if responses else 0
    
    results = {
        'overall_score': round(overall_score, 2),
        'technical_score': round(technical_score / technical_count, 2) if technical_count > 0 else 0,
        'hr_score': round(hr_score / hr_count, 2) if hr_count > 0 else 0,
        'behavioral_score': round(behavioral_score / behavioral_count, 2) if behavioral_count > 0 else 0,
        'total_questions': len(responses),
        'responses': responses
    }
    
    return render_template('interview_results.html',
                         results=results,
                         interview_type=interview_type)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
