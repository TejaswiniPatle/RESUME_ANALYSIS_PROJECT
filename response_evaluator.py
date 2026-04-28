"""
Interview Response Evaluator
Evaluates candidate responses using NLP techniques
"""
import re
from typing import Dict, List, Any
from collections import Counter


class ResponseEvaluator:
    """Evaluate interview responses using NLP"""
    
    # Positive keywords for sentiment analysis
    POSITIVE_KEYWORDS = {
        'achieved', 'accomplished', 'improved', 'increased', 'developed', 'created',
        'led', 'managed', 'optimized', 'enhanced', 'successful', 'effective',
        'innovative', 'collaborated', 'implemented', 'delivered', 'exceeded',
        'streamlined', 'resolved', 'reduced', 'gained', 'mastered', 'proficient',
        'expert', 'experienced', 'passionate', 'motivated', 'dedicated', 'proactive'
    }
    
    # Negative/weak keywords
    WEAK_KEYWORDS = {
        'maybe', 'perhaps', 'probably', 'might', 'somewhat', 'kind of', 'sort of',
        'i think', 'i guess', 'not sure', 'difficult', 'struggled', 'failed',
        'unable', 'couldn\'t', 'never', 'problem', 'issue', 'mistake'
    }
    
    # Technical terms (shows depth of knowledge)
    TECHNICAL_INDICATORS = {
        'algorithm', 'architecture', 'framework', 'methodology', 'implementation',
        'deployment', 'optimization', 'performance', 'scalability', 'security',
        'testing', 'debugging', 'integration', 'api', 'database', 'cloud',
        'microservices', 'containerization', 'ci/cd', 'version control'
    }
    
    # STAR method keywords for behavioral questions
    STAR_KEYWORDS = {
        'situation': ['when', 'scenario', 'context', 'background', 'situation'],
        'task': ['responsible', 'assigned', 'goal', 'objective', 'task', 'challenge'],
        'action': ['did', 'acted', 'implemented', 'developed', 'created', 'built', 'took'],
        'result': ['result', 'outcome', 'achievement', 'impact', 'success', 'improved']
    }
    
    def __init__(self):
        pass
    
    def evaluate_response(self, question: str, response: str, question_type: str) -> Dict[str, Any]:
        """
        Evaluate a candidate's response to an interview question
        
        Args:
            question: The interview question
            response: The candidate's response
            question_type: Type of question (technical, hr, behavioral)
            
        Returns:
            Dictionary containing evaluation metrics and feedback
        """
        response_lower = response.lower()
        
        # Basic metrics
        word_count = len(response.split())
        sentence_count = len([s for s in re.split(r'[.!?]+', response) if s.strip()])
        
        # Evaluation scores
        scores = {
            'completeness': self._evaluate_completeness(response, question_type),
            'clarity': self._evaluate_clarity(response),
            'confidence': self._evaluate_confidence(response_lower),
            'technical_depth': self._evaluate_technical_depth(response_lower) if question_type == 'technical' else 0,
            'structure': self._evaluate_structure(response_lower, question_type)
        }
        
        # Calculate overall score
        if question_type == 'technical':
            overall = (scores['completeness'] * 0.25 + 
                      scores['clarity'] * 0.2 + 
                      scores['confidence'] * 0.2 + 
                      scores['technical_depth'] * 0.25 + 
                      scores['structure'] * 0.1)
        elif question_type == 'behavioral':
            overall = (scores['completeness'] * 0.25 + 
                      scores['clarity'] * 0.2 + 
                      scores['confidence'] * 0.2 + 
                      scores['structure'] * 0.35)
        else:  # HR
            overall = (scores['completeness'] * 0.3 + 
                      scores['clarity'] * 0.25 + 
                      scores['confidence'] * 0.3 + 
                      scores['structure'] * 0.15)
        
        # Generate feedback
        feedback = self._generate_feedback(scores, word_count, question_type)
        
        return {
            'overall_score': round(overall, 1),
            'scores': scores,
            'word_count': word_count,
            'sentence_count': sentence_count,
            'feedback': feedback,
            'strengths': self._identify_strengths(scores, response_lower),
            'improvements': self._identify_improvements(scores, response_lower, question_type),
            'grade': self._get_grade(overall)
        }
    
    def _evaluate_completeness(self, response: str, question_type: str) -> float:
        """Evaluate if the response is complete enough"""
        word_count = len(response.split())
        
        # Ideal word counts by question type
        ideal_counts = {
            'technical': (100, 250),
            'behavioral': (150, 300),
            'hr': (80, 200)
        }
        
        min_words, max_words = ideal_counts.get(question_type, (100, 250))
        
        if word_count < min_words * 0.5:
            return 3.0  # Too short
        elif word_count < min_words:
            return 6.0  # Short but acceptable
        elif word_count <= max_words:
            return 10.0  # Perfect length
        elif word_count <= max_words * 1.5:
            return 8.0  # Slightly long
        else:
            return 6.0  # Too long
    
    def _evaluate_clarity(self, response: str) -> float:
        """Evaluate clarity based on sentence structure"""
        words = response.split()
        sentences = [s for s in re.split(r'[.!?]+', response) if s.strip()]
        
        if not sentences:
            return 0.0
        
        avg_sentence_length = len(words) / len(sentences)
        
        # Ideal sentence length: 15-25 words
        if 15 <= avg_sentence_length <= 25:
            return 10.0
        elif 10 <= avg_sentence_length < 15 or 25 < avg_sentence_length <= 30:
            return 8.0
        elif 8 <= avg_sentence_length < 10 or 30 < avg_sentence_length <= 35:
            return 6.0
        else:
            return 4.0
    
    def _evaluate_confidence(self, response_lower: str) -> float:
        """Evaluate confidence level based on language used"""
        # Count positive vs weak keywords
        positive_count = sum(1 for word in self.POSITIVE_KEYWORDS if word in response_lower)
        weak_count = sum(1 for phrase in self.WEAK_KEYWORDS if phrase in response_lower)
        
        # Calculate confidence score
        word_count = len(response_lower.split())
        if word_count == 0:
            return 0.0
        
        positive_ratio = (positive_count / word_count) * 100
        weak_ratio = (weak_count / word_count) * 100
        
        score = 5.0 + (positive_ratio * 10) - (weak_ratio * 15)
        return max(0.0, min(10.0, score))
    
    def _evaluate_technical_depth(self, response_lower: str) -> float:
        """Evaluate technical depth for technical questions"""
        technical_count = sum(1 for term in self.TECHNICAL_INDICATORS if term in response_lower)
        
        word_count = len(response_lower.split())
        if word_count == 0:
            return 0.0
        
        # Score based on technical term density
        technical_density = (technical_count / word_count) * 100
        
        if technical_density >= 5:
            return 10.0
        elif technical_density >= 3:
            return 8.0
        elif technical_density >= 2:
            return 6.0
        elif technical_density >= 1:
            return 4.0
        else:
            return 2.0
    
    def _evaluate_structure(self, response_lower: str, question_type: str) -> float:
        """Evaluate response structure"""
        if question_type == 'behavioral':
            # Check for STAR method
            star_score = 0
            for component, keywords in self.STAR_KEYWORDS.items():
                if any(keyword in response_lower for keyword in keywords):
                    star_score += 2.5
            return min(10.0, star_score)
        else:
            # Check for logical structure (introduction, body, conclusion indicators)
            has_intro = any(phrase in response_lower for phrase in ['i would', 'i believe', 'in my experience', 'first'])
            has_conclusion = any(phrase in response_lower for phrase in ['therefore', 'in conclusion', 'finally', 'overall'])
            
            score = 5.0
            if has_intro:
                score += 2.5
            if has_conclusion:
                score += 2.5
            return score
    
    def _generate_feedback(self, scores: Dict[str, float], word_count: int, question_type: str) -> str:
        """Generate personalized feedback"""
        feedback_parts = []
        
        # Completeness feedback
        if scores['completeness'] >= 8:
            feedback_parts.append("Good response length.")
        elif scores['completeness'] < 6:
            feedback_parts.append("Consider providing more details in your answer.")
        
        # Clarity feedback
        if scores['clarity'] >= 8:
            feedback_parts.append("Clear and well-structured sentences.")
        elif scores['clarity'] < 6:
            feedback_parts.append("Try to use more concise sentences for better clarity.")
        
        # Confidence feedback
        if scores['confidence'] >= 7:
            feedback_parts.append("Confident and positive language.")
        elif scores['confidence'] < 5:
            feedback_parts.append("Use more assertive language to show confidence.")
        
        # Type-specific feedback
        if question_type == 'technical' and scores.get('technical_depth', 0) < 6:
            feedback_parts.append("Include more technical details and terminology.")
        
        if question_type == 'behavioral' and scores.get('structure', 0) < 7:
            feedback_parts.append("Use the STAR method (Situation, Task, Action, Result) for better structure.")
        
        return " ".join(feedback_parts) if feedback_parts else "Good response overall."
    
    def _identify_strengths(self, scores: Dict[str, float], response_lower: str) -> List[str]:
        """Identify strengths in the response"""
        strengths = []
        
        if scores['completeness'] >= 8:
            strengths.append("Comprehensive answer")
        if scores['clarity'] >= 8:
            strengths.append("Clear communication")
        if scores['confidence'] >= 7:
            strengths.append("Confident delivery")
        if scores.get('technical_depth', 0) >= 7:
            strengths.append("Strong technical knowledge")
        if scores.get('structure', 0) >= 7:
            strengths.append("Well-structured response")
        
        # Check for specific examples
        if any(word in response_lower for word in ['example', 'instance', 'case', 'project']):
            strengths.append("Used concrete examples")
        
        return strengths if strengths else ["Attempted the question"]
    
    def _identify_improvements(self, scores: Dict[str, float], response_lower: str, question_type: str) -> List[str]:
        """Identify areas for improvement"""
        improvements = []
        
        if scores['completeness'] < 7:
            improvements.append("Provide more comprehensive details")
        if scores['clarity'] < 7:
            improvements.append("Improve sentence structure and clarity")
        if scores['confidence'] < 6:
            improvements.append("Use more confident and assertive language")
        if scores.get('technical_depth', 0) < 6 and question_type == 'technical':
            improvements.append("Include more technical terminology and depth")
        if scores.get('structure', 0) < 6:
            if question_type == 'behavioral':
                improvements.append("Follow the STAR method for behavioral questions")
            else:
                improvements.append("Organize your answer with a clear structure")
        
        # Check for filler words
        filler_words = ['um', 'uh', 'like', 'you know', 'actually']
        if any(filler in response_lower for filler in filler_words):
            improvements.append("Reduce filler words")
        
        return improvements if improvements else ["Keep practicing to improve further"]
    
    def _get_grade(self, score: float) -> str:
        """Convert numerical score to letter grade"""
        if score >= 9.0:
            return 'A+'
        elif score >= 8.5:
            return 'A'
        elif score >= 8.0:
            return 'A-'
        elif score >= 7.5:
            return 'B+'
        elif score >= 7.0:
            return 'B'
        elif score >= 6.5:
            return 'B-'
        elif score >= 6.0:
            return 'C+'
        elif score >= 5.5:
            return 'C'
        elif score >= 5.0:
            return 'C-'
        else:
            return 'D'
    
    def batch_evaluate(self, qa_pairs: List[Dict]) -> Dict[str, Any]:
        """
        Evaluate multiple question-answer pairs
        
        Args:
            qa_pairs: List of dicts with 'question', 'response', 'question_type'
            
        Returns:
            Overall evaluation results
        """
        evaluations = []
        total_score = 0
        
        for pair in qa_pairs:
            eval_result = self.evaluate_response(
                pair['question'], 
                pair['response'], 
                pair['question_type']
            )
            evaluations.append(eval_result)
            total_score += eval_result['overall_score']
        
        avg_score = total_score / len(qa_pairs) if qa_pairs else 0
        
        return {
            'individual_evaluations': evaluations,
            'average_score': round(avg_score, 1),
            'overall_grade': self._get_grade(avg_score),
            'total_questions': len(qa_pairs),
            'summary': self._generate_summary(evaluations)
        }
    
    def _generate_summary(self, evaluations: List[Dict]) -> str:
        """Generate overall summary of interview performance"""
        if not evaluations:
            return "No responses to evaluate."
        
        avg_score = sum(e['overall_score'] for e in evaluations) / len(evaluations)
        
        if avg_score >= 8.5:
            return "Excellent performance! Strong candidate with clear communication and depth of knowledge."
        elif avg_score >= 7.5:
            return "Very good performance. Shows competence with room for minor improvements."
        elif avg_score >= 6.5:
            return "Good performance. Demonstrates basic understanding with some areas to develop."
        elif avg_score >= 5.5:
            return "Fair performance. Needs improvement in multiple areas."
        else:
            return "Needs significant improvement. Consider more preparation and practice."
