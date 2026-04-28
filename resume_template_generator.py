"""
Resume Template Generator
Generates customized resume templates based on job descriptions
"""
import re
from typing import Dict, List
from skill_extractor import SkillExtractor


class ResumeTemplateGenerator:
    """Generate resume templates based on job requirements"""
    
    def __init__(self):
        self.skill_extractor = SkillExtractor()
        
        # Common job categories and their keywords
        self.job_categories = {
            'software': ['software', 'developer', 'engineer', 'programmer', 'coding', 'development'],
            'data': ['data scientist', 'data analyst', 'machine learning', 'ai', 'analytics'],
            'design': ['designer', 'ux', 'ui', 'graphic', 'creative'],
            'management': ['manager', 'lead', 'director', 'supervisor', 'head'],
            'marketing': ['marketing', 'seo', 'social media', 'content', 'brand'],
            'sales': ['sales', 'business development', 'account', 'customer success'],
            'hr': ['human resource', 'hr', 'recruiter', 'talent acquisition'],
            'finance': ['finance', 'accounting', 'financial', 'accountant']
        }
        
        # Experience levels
        self.experience_levels = {
            'entry': ['entry level', 'junior', 'fresher', '0-1 year', 'graduate'],
            'mid': ['mid level', 'intermediate', '2-5 years', 'experienced'],
            'senior': ['senior', 'lead', 'principal', '5+ years', 'expert']
        }
    
    def analyze_job_description(self, job_description: str) -> Dict:
        """Analyze job description and extract key information"""
        text_lower = job_description.lower()
        
        # Detect job category
        category = self._detect_category(text_lower)
        
        # Detect experience level
        experience_level = self._detect_experience_level(text_lower)
        
        # Extract required skills
        skills = self.skill_extractor.extract_skills(job_description)
        
        # Extract key responsibilities
        responsibilities = self._extract_responsibilities(job_description)
        
        # Extract qualifications
        qualifications = self._extract_qualifications(job_description)
        
        # Detect action verbs mentioned
        action_verbs = self._extract_action_verbs(text_lower)
        
        return {
            'category': category,
            'experience_level': experience_level,
            'required_skills': skills,
            'responsibilities': responsibilities,
            'qualifications': qualifications,
            'action_verbs': action_verbs
        }
    
    def generate_resume_template(self, job_description: str) -> Dict:
        """Generate customized resume template based on job description"""
        analysis = self.analyze_job_description(job_description)
        
        # Generate template structure
        template = {
            'analysis': analysis,
            'recommended_sections': self._get_recommended_sections(analysis),
            'skills_to_highlight': analysis['required_skills'][:15],  # Top 15 skills
            'suggested_action_verbs': self._get_suggested_action_verbs(analysis['category']),
            'experience_tips': self._get_experience_tips(analysis),
            'summary_template': self._generate_summary_template(analysis),
            'skills_section': self._generate_skills_section(analysis),
            'experience_template': self._generate_experience_template(analysis),
            'projects_tips': self._get_projects_tips(analysis),
            'keywords_to_include': self._get_keywords(analysis),
            'complete_resume': self._generate_complete_resume(analysis, job_description)
        }
        
        return template
    
    def _detect_category(self, text: str) -> str:
        """Detect job category from description"""
        for category, keywords in self.job_categories.items():
            if any(keyword in text for keyword in keywords):
                return category
        return 'general'
    
    def _detect_experience_level(self, text: str) -> str:
        """Detect required experience level"""
        for level, keywords in self.experience_levels.items():
            if any(keyword in text for keyword in keywords):
                return level
        return 'mid'
    
    def _extract_responsibilities(self, text: str) -> List[str]:
        """Extract key responsibilities from job description"""
        responsibilities = []
        
        # Look for bullet points or numbered lists
        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith(('•', '-', '*', '●')) or re.match(r'^\d+\.', line):
                clean_line = re.sub(r'^[•\-*●\d\.]\s*', '', line).strip()
                if len(clean_line) > 20:
                    responsibilities.append(clean_line)
        
        return responsibilities[:8]  # Return top 8
    
    def _extract_qualifications(self, text: str) -> List[str]:
        """Extract qualifications from job description"""
        qualifications = []
        
        # Look for common qualification patterns
        patterns = [
            r'bachelor[\'s]*\s+degree',
            r'master[\'s]*\s+degree',
            r'\d+\+?\s+years?\s+(?:of\s+)?experience',
            r'certification\s+in',
            r'degree\s+in\s+[\w\s]+',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            qualifications.extend(matches)
        
        return qualifications[:5]
    
    def _extract_action_verbs(self, text: str) -> List[str]:
        """Extract action verbs used in job description"""
        common_verbs = [
            'develop', 'create', 'manage', 'lead', 'implement', 'design', 'build',
            'analyze', 'improve', 'optimize', 'collaborate', 'coordinate', 'execute',
            'maintain', 'support', 'troubleshoot', 'deliver', 'drive', 'establish'
        ]
        
        found_verbs = [verb for verb in common_verbs if verb in text]
        return found_verbs[:10]
    
    def _get_recommended_sections(self, analysis: Dict) -> List[Dict]:
        """Get recommended resume sections based on job"""
        sections = [
            {
                'name': 'Professional Summary',
                'description': 'A brief 3-4 line summary highlighting your expertise',
                'priority': 'required'
            },
            {
                'name': 'Technical Skills',
                'description': f'List your skills matching the job: {", ".join(analysis["required_skills"][:8])}',
                'priority': 'required'
            },
            {
                'name': 'Work Experience',
                'description': 'List your relevant work experience with quantifiable achievements',
                'priority': 'required'
            },
            {
                'name': 'Education',
                'description': 'Your academic qualifications',
                'priority': 'required'
            }
        ]
        
        # Add optional sections based on category
        if analysis['category'] in ['software', 'data']:
            sections.append({
                'name': 'Projects',
                'description': 'Showcase 2-3 relevant technical projects',
                'priority': 'recommended'
            })
            sections.append({
                'name': 'Certifications',
                'description': 'Relevant technical certifications',
                'priority': 'optional'
            })
        
        if analysis['experience_level'] == 'entry':
            sections.append({
                'name': 'Academic Projects',
                'description': 'Your college/university projects',
                'priority': 'recommended'
            })
        
        sections.append({
            'name': 'Achievements',
            'description': 'Awards, recognitions, or notable accomplishments',
            'priority': 'optional'
        })
        
        return sections
    
    def _get_suggested_action_verbs(self, category: str) -> List[str]:
        """Get action verbs based on job category"""
        verbs_by_category = {
            'software': ['Developed', 'Engineered', 'Implemented', 'Designed', 'Built', 
                        'Optimized', 'Debugged', 'Deployed', 'Integrated', 'Programmed'],
            'data': ['Analyzed', 'Modeled', 'Predicted', 'Visualized', 'Processed',
                    'Extracted', 'Cleaned', 'Optimized', 'Evaluated', 'Interpreted'],
            'design': ['Designed', 'Created', 'Conceptualized', 'Prototyped', 'Illustrated',
                      'Branded', 'Refined', 'Collaborated', 'Developed', 'Crafted'],
            'management': ['Led', 'Managed', 'Directed', 'Coordinated', 'Supervised',
                          'Strategized', 'Executed', 'Mentored', 'Delegated', 'Organized'],
            'marketing': ['Launched', 'Promoted', 'Grew', 'Increased', 'Executed',
                         'Developed', 'Managed', 'Analyzed', 'Optimized', 'Created'],
            'sales': ['Achieved', 'Exceeded', 'Generated', 'Closed', 'Negotiated',
                     'Developed', 'Managed', 'Grew', 'Secured', 'Converted'],
            'general': ['Developed', 'Managed', 'Led', 'Improved', 'Created',
                       'Implemented', 'Achieved', 'Collaborated', 'Executed', 'Delivered']
        }
        
        return verbs_by_category.get(category, verbs_by_category['general'])
    
    def _get_experience_tips(self, analysis: Dict) -> List[str]:
        """Get tips for writing experience section"""
        tips = [
            'Use bullet points to describe your responsibilities and achievements',
            f'Start each point with strong action verbs: {", ".join(analysis["action_verbs"][:5])}',
            'Include quantifiable metrics (numbers, percentages, dollar amounts)',
            'Focus on achievements rather than just duties',
            'Tailor experiences to match the job requirements'
        ]
        
        if analysis['experience_level'] == 'entry':
            tips.append('Include internships, volunteer work, and relevant coursework')
            tips.append('Emphasize transferable skills and academic projects')
        
        return tips
    
    def _generate_summary_template(self, analysis: Dict) -> str:
        """Generate a summary template"""
        category = analysis['category'].title()
        level = analysis['experience_level'].title()
        skills = ', '.join(analysis['required_skills'][:5])
        
        template = f"""[{level}-Level] {category} professional with expertise in {skills}. 
Proven track record in [mention key achievement or responsibility]. 
Passionate about [mention relevant area] with strong skills in [mention 2-3 key skills]. 
Seeking to leverage my experience to contribute to [company/role goals]."""
        
        return template.strip()
    
    def _generate_skills_section(self, analysis: Dict) -> Dict:
        """Generate skills section recommendations"""
        skills = analysis['required_skills']
        
        # Categorize skills
        technical_skills = [s for s in skills if any(tech in s.lower() for tech in 
                           ['python', 'java', 'sql', 'javascript', 'react', 'aws', 'docker'])]
        
        other_skills = [s for s in skills if s not in technical_skills]
        
        return {
            'format': 'organized',
            'categories': {
                'Technical Skills': technical_skills[:10] if technical_skills else skills[:10],
                'Tools & Technologies': other_skills[:8] if other_skills else [],
            },
            'tip': 'List skills in order of relevance to the job posting'
        }
    
    def _generate_experience_template(self, analysis: Dict) -> str:
        """Generate experience bullet point template"""
        verbs = analysis['action_verbs'][:3] if analysis['action_verbs'] else ['Developed', 'Managed', 'Improved']
        
        template = f"""Job Title | Company Name | Date Range
• {verbs[0] if len(verbs) > 0 else 'Developed'} [specific project/feature] resulting in [quantifiable outcome]
• {verbs[1] if len(verbs) > 1 else 'Managed'} [responsibility] for [scope] leading to [result with numbers]
• {verbs[2] if len(verbs) > 2 else 'Improved'} [process/system] by [percentage/amount], improving [metric]
• Collaborated with [team size] team members to deliver [outcome]"""
        
        return template
    
    def _get_projects_tips(self, analysis: Dict) -> List[str]:
        """Get tips for projects section"""
        skills = ', '.join(analysis['required_skills'][:3])
        
        return [
            f'Include 2-3 projects that demonstrate your skills in {skills}',
            'For each project, mention: Title, Technologies used, Your role, Key outcomes',
            'Add links to GitHub, live demos, or portfolios if available',
            'Quantify impact: users reached, performance improvements, etc.',
            'Focus on projects that align with the job requirements'
        ]
    
    def _get_keywords(self, analysis: Dict) -> List[str]:
        """Get keywords to include in resume"""
        keywords = set(analysis['required_skills'])
        
        # Add category-specific keywords
        if analysis['responsibilities']:
            for resp in analysis['responsibilities']:
                words = resp.split()
                keywords.update([w.lower() for w in words if len(w) > 5])
        
        return list(keywords)[:20]
    
    def _generate_complete_resume(self, analysis: Dict, job_description: str) -> Dict:
        """Generate a complete, industry-level resume based on job description"""
        category = analysis['category']
        level = analysis['experience_level']
        skills = analysis['required_skills']
        
        # Extract job title from description
        job_title = self._extract_job_title(job_description, category)
        
        resume = {
            'header': self._generate_header(job_title, category),
            'professional_summary': self._generate_professional_summary_complete(analysis, job_title),
            'core_competencies': skills[:12],
            'work_experience': self._generate_work_experience_complete(analysis, job_title),
            'technical_skills': self._generate_technical_skills_complete(analysis),
            'projects': self._generate_projects_complete(analysis) if category in ['software', 'data'] else None,
            'education': self._generate_education_complete(analysis),
            'certifications': self._generate_certifications_complete(category),
            'achievements': self._generate_achievements_complete(category, level)
        }
        
        return resume
    
    def _extract_job_title(self, job_description: str, category: str) -> str:
        """Extract job title from description"""
        lines = job_description.split('\n')
        for line in lines[:5]:
            line = line.strip()
            if line and len(line) < 100 and len(line) > 5:
                title_keywords = ['engineer', 'developer', 'analyst', 'manager', 'designer', 
                                'scientist', 'consultant', 'specialist', 'lead', 'coordinator']
                if any(keyword in line.lower() for keyword in title_keywords):
                    return line
        defaults = {
            'software': 'Software Engineer',
            'data': 'Data Scientist',
            'design': 'UX/UI Designer',
            'management': 'Project Manager',
            'marketing': 'Marketing Manager',
            'sales': 'Sales Executive',
            'hr': 'HR Specialist',
            'finance': 'Financial Analyst'
        }
        return defaults.get(category, 'Professional')
    
    def _generate_header(self, job_title: str, category: str) -> Dict:
        """Generate professional resume header"""
        return {
            'name': '[YOUR FULL NAME]',
            'title': job_title,
            'phone': '+1 (555) 123-4567',
            'email': 'yourname@email.com',
            'linkedin': 'linkedin.com/in/yourprofile',
            'github': 'github.com/yourusername' if category in ['software', 'data'] else None,
            'portfolio': 'yourportfolio.com' if category in ['design', 'software'] else None,
            'location': 'City, State'
        }
    
    def _generate_professional_summary_complete(self, analysis: Dict, job_title: str) -> str:
        """Generate complete professional summary"""
        category = analysis['category']
        level = analysis['experience_level']
        skills = analysis['required_skills'][:4]
        
        years_map = {'entry': '2+', 'mid': '5+', 'senior': '8+'}
        years = years_map.get(level, '5+')
        
        summaries = {
            'software': f"Results-driven Software Engineer with {years} years of experience developing scalable applications. Expert in {', '.join(skills[:3])} with proven track record of improving system performance by 40%. Passionate about clean code, agile methodologies, and solving complex business challenges through innovative technology solutions.",
            'data': f"Analytical Data Scientist with {years} years of experience extracting insights from complex datasets. Proficient in {', '.join(skills[:3])} and advanced statistical modeling. Successfully implemented ML models increasing prediction accuracy by 35% and driving data-driven decisions across cross-functional teams.",
            'design': f"Creative UX/UI Designer with {years} years of experience crafting user-centered digital experiences. Skilled in {', '.join(skills[:3])} and design thinking. Led projects improving user engagement by 50% and reducing churn by 25% through intuitive, accessible interfaces.",
            'management': f"Strategic Project Manager with {years} years leading cross-functional teams and delivering complex projects. Expert in {', '.join(skills[:3])} and agile methodologies. Successfully managed $5M+ projects with 98% on-time delivery rate while aligning stakeholder expectations.",
            'marketing': f"Dynamic Marketing Professional with {years} years developing data-driven campaigns. Proficient in {', '.join(skills[:3])} and growth strategies. Increased brand awareness by 60% and generated 150% ROI on digital campaigns through analytics optimization.",
            'sales': f"High-performing Sales Professional with {years} years exceeding quotas and building client relationships. Expert in {', '.join(skills[:3])} and consultative selling. Consistently achieved 125%+ targets, closed $10M+ deals annually, maintaining 92% client retention.",
            'hr': f"Strategic HR Professional with {years} years in talent acquisition and organizational development. Skilled in {', '.join(skills[:3])} and HR analytics. Reduced time-to-hire by 30%, improved retention by 25%, and implemented programs enhancing productivity by 20%.",
            'finance': f"Detail-oriented Financial Analyst with {years} years in financial modeling and strategic planning. Proficient in {', '.join(skills[:3])} and advanced Excel/SQL. Identified $2M+ cost savings annually and improved forecast accuracy by 40%."
        }
        return summaries.get(category, f"Accomplished professional with {years} years in {category}. Expert in {', '.join(skills[:3])} with demonstrated success delivering results and driving organizational growth.")
    
    def _generate_work_experience_complete(self, analysis: Dict, job_title: str) -> List[Dict]:
        """Generate complete work experience"""
        category = analysis['category']
        level = analysis['experience_level']
        verbs = analysis.get('action_verbs', ['Developed', 'Managed', 'Led'])[:4]
        skills = analysis['required_skills'][:5]
        
        experiences = []
        experiences.append({
            'title': job_title,
            'company': '[Current/Recent Company Name]',
            'location': 'City, State',
            'dates': '2022 - Present' if level != 'entry' else '2024 - Present',
            'achievements': self._get_achievements_by_category(category, verbs, skills)[:5]
        })
        
        if level in ['mid', 'senior']:
            prev_title = job_title.replace('Senior', '').replace('Lead', '').strip() or f"{category.title()} Professional"
            experiences.append({
                'title': prev_title,
                'company': '[Previous Company Name]',
                'location': 'City, State',
                'dates': '2019 - 2022' if level == 'senior' else '2021 - 2024',
                'achievements': self._get_achievements_by_category(category, verbs, skills)[:4]
            })
        
        if level == 'senior':
            experiences.append({
                'title': f"Junior {category.title()} Professional",
                'company': '[Earlier Company Name]',
                'location': 'City, State',
                'dates': '2016 - 2019',
                'achievements': self._get_achievements_by_category(category, verbs, skills)[:3]
            })
        
        return experiences
    
    def _get_achievements_by_category(self, category: str, verbs: List[str], skills: List[str]) -> List[str]:
        """Get achievements by job category"""
        v = (verbs + ['Developed', 'Managed', 'Led', 'Implemented'])[:4]
        s = (skills + ['technologies', 'tools'])[:3]
        
        achievements = {
            'software': [
                f"{v[0]} scalable {s[0]} applications serving 100K+ users with 99.9% uptime",
                f"{v[1]} codebase refactoring reducing technical debt by 35% and improving performance by 50%",
                f"{v[2]} team of 5 engineers delivering 15+ features per quarter using agile methodologies",
                f"{v[3]} CI/CD pipeline with automated testing, reducing deployment time by 60%",
                "Optimized database queries and APIs, resulting in 40% faster load times"
            ],
            'data': [
                f"{v[0]} ML models using {s[0]} improving prediction accuracy by 35%",
                f"{v[1]} ETL pipelines processing 10M+ records daily, reducing processing time by 50%",
                "Created interactive dashboards enabling data-driven decisions, increasing revenue by $2M",
                f"{v[2]} A/B testing framework optimizing UX and increasing conversion rates by 25%",
                "Collaborated with stakeholders identifying key metrics, improving efficiency by 30%"
            ],
            'design': [
                f"{v[0]} user-centered designs for 20+ features, increasing engagement by 50%",
                f"{v[1]} complete design system ensuring brand consistency across all platforms",
                "Conducted research with 500+ users, improving satisfaction scores by 40%",
                f"{v[2]} mobile app redesign achieving 4.8-star rating and 60% increase in DAU",
                "Collaborated with developers shipping designs 30% faster through improved workflow"
            ],
            'management': [
                f"{v[0]} 15+ projects worth $5M+ with 98% on-time delivery rate",
                f"{v[1]} cross-functional teams of 20+ members across multiple departments",
                f"{v[2]} process improvements reducing costs by 25% and increasing productivity by 40%",
                "Mentored 10+ team members with 80% receiving promotions within 2 years",
                "Maintained 95% client satisfaction through effective stakeholder management"
            ],
            'marketing': [
                f"{v[0]} multi-channel campaigns generating 150% ROI and acquiring 50K+ customers",
                f"{v[1]} content strategy increasing organic traffic by 200% and engagement by 120%",
                f"{v[2]} email campaigns with 35% open rate and 8% CTR, exceeding benchmarks",
                "Analyzed metrics optimizing campaigns and reducing CAC by 30%",
                "Aligned marketing with sales, contributing to 40% increase in qualified leads"
            ],
            'sales': [
                f"{v[0]} deals worth $10M+ annually, achieving 125% of quota for 3 consecutive years",
                f"{v[1]} relationships with C-level executives at 50+ clients, maintaining 92% retention",
                f"{v[2]} presentations converting 35% of prospects into customers",
                "Identified upselling opportunities increasing account values by 45% average",
                "Mentored 5 junior reps who collectively exceeded targets by 110%"
            ],
            'hr': [
                f"{v[0]} talent acquisition strategy reducing time-to-hire by 30%",
                f"{v[1]} onboarding program increasing new hire retention by 25%",
                f"{v[2]} performance management for 500+ employees, improving engagement by 35%",
                "Implemented D&I initiatives increasing workforce diversity by 40%",
                "Conducted training for 200+ employees, improving productivity by 20%"
            ],
            'finance': [
                f"{v[0]} financial models with 95% accuracy enabling strategic decisions",
                f"{v[1]} monthly reporting and variance analysis for $50M+ budget",
                "Identified cost optimization saving $2M+ annually across operations",
                f"{v[2]} due diligence for M&A activities worth $20M+",
                "Automated processes reducing reporting time by 50%"
            ]
        }
        return achievements.get(category, [f"{v[0]} key initiatives improving efficiency by 35%", f"{v[1]} team to achieve goals", f"{v[2]} processes increasing productivity by 40%"])
    
    def _generate_technical_skills_complete(self, analysis: Dict) -> Dict:
        """Generate organized technical skills"""
        skills = analysis['required_skills']
        category = analysis['category']
        
        if category in ['software', 'data']:
            return {
                'Programming Languages': [s for s in skills if any(lang in s.lower() for lang in ['python', 'java', 'javascript', 'sql', 'r'])][:6] or ['Python', 'Java', 'JavaScript', 'SQL'],
                'Frameworks & Libraries': [s for s in skills if any(fw in s.lower() for fw in ['react', 'django', 'flask', 'node'])][:5] or ['React', 'Node.js', 'Django'],
                'Tools & Technologies': [s for s in skills if s not in skills[:11]][:6] or ['Git', 'Docker', 'AWS', 'Agile']
            }
        return {'Core Skills': skills[:12]}
    
    def _generate_projects_complete(self, analysis: Dict) -> List[Dict]:
        """Generate project examples"""
        category = analysis['category']
        skills = (analysis['required_skills'] + ['Technology', 'Framework'])[:4]
        
        projects = {
            'software': [
                {'name': 'E-Commerce Platform', 'tech': f"{skills[0]}, {skills[1]}, Docker, AWS", 'desc': 'Scalable platform handling 50K+ daily transactions', 'achievements': ['Implemented APIs serving 100K+ requests/day', 'Reduced load time by 60%', '100% payment success rate']},
                {'name': 'Real-Time Analytics Dashboard', 'tech': f"{skills[2]}, {skills[3]}, WebSocket", 'desc': 'Real-time dashboard processing live data', 'achievements': ['Processed 1M+ events/hour', 'Created visualizations for 500+ users', 'Reduced incident response by 70%']}
            ],
            'data': [
                {'name': 'Customer Churn Prediction', 'tech': f"{skills[0]}, ML, TensorFlow", 'desc': 'ML model predicting churn with 92% accuracy', 'achievements': ['Analyzed 500K+ customer records', 'Improved accuracy by 15%', 'Saved $1.5M annually']},
                {'name': 'Automated Data Pipeline', 'tech': f"{skills[1]}, Airflow, SQL", 'desc': 'End-to-end pipeline automating reports', 'achievements': ['Processed 10M+ records daily', 'Reduced manual work by 80%', 'Created 25+ dashboards']}
            ]
        }
        return projects.get(category, [])
    
    def _generate_education_complete(self, analysis: Dict) -> List[Dict]:
        """Generate education section"""
        category = analysis['category']
        level = analysis['experience_level']
        
        degrees = {
            'software': 'Computer Science',
            'data': 'Data Science',
            'design': 'Design',
            'management': 'Business Administration',
            'marketing': 'Marketing',
            'sales': 'Business',
            'hr': 'Human Resources',
            'finance': 'Finance'
        }
        
        major = degrees.get(category, 'Business Administration')
        degree_type = "Master of Science" if level == 'senior' else "Bachelor of Science"
        
        return [{
            'degree': f"{degree_type} in {major}",
            'university': '[University Name]',
            'location': 'City, State',
            'graduation': '2020' if level == 'senior' else '2022',
            'gpa': '3.8/4.0',
            'honors': 'Magna Cum Laude' if level != 'entry' else None
        }]
    
    def _generate_certifications_complete(self, category: str) -> List[Dict]:
        """Generate certifications"""
        certs = {
            'software': [{'name': 'AWS Certified Solutions Architect', 'issuer': 'AWS', 'year': '2023'}],
            'data': [{'name': 'Google Professional Data Engineer', 'issuer': 'Google', 'year': '2023'}],
            'design': [{'name': 'Google UX Design Certificate', 'issuer': 'Google', 'year': '2023'}],
            'management': [{'name': 'PMP', 'issuer': 'PMI', 'year': '2023'}],
            'marketing': [{'name': 'Google Analytics Certification', 'issuer': 'Google', 'year': '2023'}],
            'finance': [{'name': 'CFA Level II', 'issuer': 'CFA Institute', 'year': '2023'}]
        }
        return certs.get(category, [])
    
    def _generate_achievements_complete(self, category: str, level: str) -> List[str]:
        """Generate achievements"""
        achievements = {
            'software': ['Received "Excellence in Engineering" award (2023)', 'Contributed to 5+ open-source projects with 1000+ GitHub stars'],
            'data': ['Awarded "Data Scientist of the Year" (2023)', 'Published research in IEEE conference'],
            'design': ['Awwwards Site of the Day winner (2023)', 'Featured in Design Week Magazine'],
            'management': ['Manager of the Year award (2023)', 'Led $100K innovation grant initiative'],
            'marketing': ['Campaign of the Year award (2023)', 'Grew social media from 10K to 500K'],
            'sales': ['President\'s Club member 3 consecutive years', 'Highest quarterly revenue: $3.5M']
        }
        return achievements.get(category, ['Top performer with excellence awards'])[:2 if level != 'senior' else 3]
