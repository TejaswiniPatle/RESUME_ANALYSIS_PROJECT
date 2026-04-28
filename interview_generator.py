"""
AI Mock Interview Generator
Generates personalized interview questions based on detected skills
"""
import random
from typing import List, Dict, Any


class InterviewGenerator:
    """Generate personalized interview questions based on skills and role"""
    
    # Technical Questions Database - Categorized by Skill
    TECHNICAL_QUESTIONS = {
        'python': [
            "Explain the difference between list and tuple in Python.",
            "What are Python decorators and how do you use them?",
            "Describe the Global Interpreter Lock (GIL) in Python.",
            "How does memory management work in Python?",
            "Explain list comprehensions and when to use them.",
            "What is the difference between deep copy and shallow copy?",
            "How do you handle exceptions in Python?",
            "Explain the concept of generators and iterators.",
            "What are lambda functions and when should you use them?",
            "Describe Python's memory management and garbage collection."
        ],
        'javascript': [
            "Explain the difference between var, let, and const.",
            "What is event delegation in JavaScript?",
            "Describe how promises work in JavaScript.",
            "What is the difference between == and === in JavaScript?",
            "Explain closures and provide a practical example.",
            "What is the event loop in JavaScript?",
            "Describe prototype-based inheritance.",
            "What are arrow functions and how do they differ from regular functions?",
            "Explain async/await and how it improves asynchronous code.",
            "What is hoisting in JavaScript?"
        ],
        'react': [
            "Explain the virtual DOM and how React uses it.",
            "What are React hooks and why were they introduced?",
            "Describe the component lifecycle methods in React.",
            "What is the difference between controlled and uncontrolled components?",
            "Explain Redux and its role in state management.",
            "What is prop drilling and how can you avoid it?",
            "Describe the useEffect hook and its use cases.",
            "What is React Context API and when should you use it?",
            "Explain the difference between class and functional components.",
            "How do you optimize performance in React applications?"
        ],
        'java': [
            "Explain the difference between JDK, JRE, and JVM.",
            "What is the difference between abstract class and interface?",
            "Describe the concept of multithreading in Java.",
            "What is garbage collection in Java?",
            "Explain the SOLID principles with examples.",
            "What are Java collections and describe the hierarchy.",
            "Describe exception handling in Java.",
            "What is the difference between String, StringBuilder, and StringBuffer?",
            "Explain the concept of serialization and deserialization.",
            "What are generics in Java and why are they useful?"
        ],
        'sql': [
            "Explain the difference between INNER JOIN and OUTER JOIN.",
            "What is database normalization and why is it important?",
            "Describe the ACID properties in databases.",
            "What is the difference between WHERE and HAVING clauses?",
            "Explain indexing and its impact on query performance.",
            "What are stored procedures and triggers?",
            "Describe the difference between DELETE, TRUNCATE, and DROP.",
            "What is a subquery and when should you use it?",
            "Explain primary key vs foreign key.",
            "What are database transactions and how do they work?"
        ],
        'aws': [
            "Explain the difference between EC2 and Lambda.",
            "What is S3 and what are its use cases?",
            "Describe the concept of VPC in AWS.",
            "What is the difference between RDS and DynamoDB?",
            "Explain auto-scaling in AWS.",
            "What are IAM roles and policies?",
            "Describe CloudFormation and Infrastructure as Code.",
            "What is the difference between ELB and ALB?",
            "Explain AWS security best practices.",
            "What is CloudWatch and how do you use it for monitoring?"
        ],
        'docker': [
            "Explain the difference between containers and virtual machines.",
            "What is a Docker image and how is it different from a container?",
            "Describe the Docker architecture.",
            "What is a Dockerfile and what are its key instructions?",
            "Explain Docker volumes and their use cases.",
            "What is Docker Compose and when should you use it?",
            "Describe container orchestration and Kubernetes.",
            "What is the difference between CMD and ENTRYPOINT?",
            "Explain Docker networking modes.",
            "How do you optimize Docker images for production?"
        ],
        'machine learning': [
            "Explain the difference between supervised and unsupervised learning.",
            "What is overfitting and how do you prevent it?",
            "Describe the bias-variance tradeoff.",
            "What is the difference between classification and regression?",
            "Explain gradient descent and its variants.",
            "What are neural networks and how do they work?",
            "Describe cross-validation and its importance.",
            "What is feature engineering and why is it important?",
            "Explain the concept of regularization (L1 and L2).",
            "What evaluation metrics do you use for classification problems?"
        ],
        'data structures': [
            "Explain the difference between array and linked list.",
            "What is a hash table and how does it work?",
            "Describe binary search trees and their properties.",
            "What is the time complexity of common operations on a stack?",
            "Explain the difference between BFS and DFS.",
            "What is a heap data structure and its applications?",
            "Describe the working of a queue and its variants.",
            "What are graphs and how are they represented?",
            "Explain the concept of dynamic programming.",
            "What is a trie and when would you use it?"
        ],
        'default': [
            "Describe your approach to debugging complex technical issues.",
            "How do you stay updated with the latest technologies?",
            "Explain a challenging technical problem you solved recently.",
            "What is your experience with version control systems?",
            "How do you ensure code quality in your projects?",
            "Describe your testing strategy for applications.",
            "What is your approach to learning new technologies?",
            "How do you handle technical debt in projects?",
            "Explain your experience with agile methodologies.",
            "What development tools and IDEs do you prefer and why?"
        ]
    }
    
    # HR Questions
    HR_QUESTIONS = [
        "Tell me about yourself.",
        "Why do you want to work for our company?",
        "What are your greatest strengths?",
        "What is your biggest weakness?",
        "Where do you see yourself in 5 years?",
        "Why should we hire you?",
        "What motivates you?",
        "How do you handle stress and pressure?",
        "What is your salary expectation?",
        "Why are you leaving your current position?",
        "What makes you unique?",
        "How do you prioritize your work?",
        "What is your work style?",
        "How do you handle criticism?",
        "What are your hobbies and interests?",
        "Do you prefer working independently or in a team?",
        "What is your ideal work environment?",
        "How do you handle tight deadlines?",
        "What professional achievement are you most proud of?",
        "Do you have any questions for us?"
    ]
    
    # Behavioral Questions (STAR method)
    BEHAVIORAL_QUESTIONS = [
        "Describe a time when you had to work under pressure. How did you handle it?",
        "Tell me about a time you failed. What did you learn from it?",
        "Give an example of a goal you set and how you achieved it.",
        "Describe a situation where you had to work with a difficult team member.",
        "Tell me about a time you showed leadership.",
        "Describe a situation where you had to meet a tight deadline.",
        "Give an example of when you went above and beyond for a project.",
        "Tell me about a time you had to learn something new quickly.",
        "Describe a conflict you had at work and how you resolved it.",
        "Give an example of when you had to make a difficult decision.",
        "Tell me about a time you received constructive criticism.",
        "Describe a situation where you had to adapt to change.",
        "Give an example of when you worked on a team to achieve a common goal.",
        "Tell me about a time you took initiative on a project.",
        "Describe a situation where you had to prioritize multiple tasks.",
        "Give an example of when you solved a complex problem.",
        "Tell me about a time you had to persuade someone.",
        "Describe a situation where you improved a process or system.",
        "Give an example of when you dealt with an ambiguous situation.",
        "Tell me about a time you mentored or helped a colleague."
    ]
    
    def __init__(self):
        self.technical_db = self.TECHNICAL_QUESTIONS
        self.hr_db = self.HR_QUESTIONS
        self.behavioral_db = self.BEHAVIORAL_QUESTIONS
    
    def generate_interview(self, skills: List[str], 
                          num_technical: int = 5,
                          num_hr: int = 3,
                          num_behavioral: int = 3) -> Dict[str, Any]:
        """
        Generate a complete mock interview based on skills
        
        Args:
            skills: List of detected skills from resume
            num_technical: Number of technical questions
            num_hr: Number of HR questions
            num_behavioral: Number of behavioral questions
            
        Returns:
            Dictionary containing categorized questions
        """
        technical_questions = self._generate_technical_questions(skills, num_technical)
        hr_questions = random.sample(self.hr_db, min(num_hr, len(self.hr_db)))
        behavioral_questions = random.sample(self.behavioral_db, min(num_behavioral, len(self.behavioral_db)))
        
        return {
            'technical': technical_questions,
            'hr': hr_questions,
            'behavioral': behavioral_questions,
            'total_questions': len(technical_questions) + len(hr_questions) + len(behavioral_questions),
            'difficulty': self._determine_difficulty(skills),
            'estimated_duration': self._estimate_duration(
                len(technical_questions), 
                len(hr_questions), 
                len(behavioral_questions)
            )
        }
    
    def _generate_technical_questions(self, skills: List[str], num_questions: int) -> List[Dict[str, str]]:
        """Generate technical questions based on detected skills"""
        questions = []
        skills_lower = [s.lower() for s in skills]
        
        # Match skills to question categories
        matched_skills = []
        for skill in skills_lower:
            for key in self.technical_db.keys():
                if skill in key or key in skill:
                    matched_skills.append(key)
                    break
        
        # Remove duplicates
        matched_skills = list(set(matched_skills))
        
        # If no matches, use default questions
        if not matched_skills:
            matched_skills = ['default']
        
        # Generate questions proportionally from matched skills
        questions_per_skill = max(1, num_questions // len(matched_skills))
        
        for skill in matched_skills:
            if skill in self.technical_db:
                available_questions = self.technical_db[skill]
                selected = random.sample(
                    available_questions, 
                    min(questions_per_skill, len(available_questions))
                )
                for q in selected:
                    questions.append({
                        'question': q,
                        'category': skill,
                        'type': 'technical'
                    })
        
        # Fill remaining slots with random technical questions
        while len(questions) < num_questions:
            random_skill = random.choice(matched_skills)
            remaining = self.technical_db[random_skill]
            available = [q for q in remaining if not any(item['question'] == q for item in questions)]
            if available:
                questions.append({
                    'question': random.choice(available),
                    'category': random_skill,
                    'type': 'technical'
                })
            else:
                break
        
        return questions[:num_questions]
    
    def _determine_difficulty(self, skills: List[str]) -> str:
        """Determine interview difficulty based on number and type of skills"""
        skill_count = len(skills)
        
        if skill_count < 5:
            return 'Entry Level'
        elif skill_count < 10:
            return 'Mid Level'
        elif skill_count < 15:
            return 'Senior Level'
        else:
            return 'Expert Level'
    
    def _estimate_duration(self, tech_count: int, hr_count: int, behavioral_count: int) -> str:
        """Estimate interview duration"""
        # Technical: ~5 min each, HR: ~3 min each, Behavioral: ~5 min each
        total_minutes = (tech_count * 5) + (hr_count * 3) + (behavioral_count * 5)
        
        if total_minutes < 30:
            return f"{total_minutes} minutes"
        else:
            hours = total_minutes // 60
            minutes = total_minutes % 60
            if minutes == 0:
                return f"{hours} hour{'s' if hours > 1 else ''}"
            else:
                return f"{hours} hour{'s' if hours > 1 else ''} {minutes} minutes"
    
    def get_question_tips(self, question_type: str) -> str:
        """Get tips for answering different question types"""
        tips = {
            'technical': "Be clear and concise. Explain your thought process. Use examples when possible.",
            'hr': "Be honest and authentic. Relate your answer to the role. Show enthusiasm.",
            'behavioral': "Use the STAR method (Situation, Task, Action, Result). Be specific with examples."
        }
        return tips.get(question_type, "Take your time to think before answering.")
