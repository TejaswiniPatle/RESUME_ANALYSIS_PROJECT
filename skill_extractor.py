"""
Skill Extractor Module
Uses NLP to extract skills from resume text
"""
import re
from typing import List, Set
from collections import Counter

# Try to import spacy, but make it optional
try:
    import spacy
    SPACY_AVAILABLE = True
except (ImportError, OSError, KeyboardInterrupt, Exception):
    SPACY_AVAILABLE = False
    spacy = None


class SkillExtractor:
    """Extract skills from resume text using NLP and keyword matching"""
    
    # Comprehensive Multi-Industry Skill Database - 500+ Skills
    SKILLS_DATABASE = {
        # Programming Languages
        'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'golang',
        'swift', 'kotlin', 'typescript', 'r', 'matlab', 'scala', 'perl', 'rust',
        'objective-c', 'dart', 'elixir', 'haskell', 'clojure', 'erlang', 'f#',
        'cobol', 'fortran', 'assembly', 'vb.net', 'groovy', 'lua',
        
        # Web Technologies
        'html', 'css', 'react', 'angular', 'vue', 'vue.js', 'node.js', 'nodejs',
        'express', 'django', 'flask', 'spring', 'asp.net', 'laravel', 'jquery',
        'bootstrap', 'tailwind', 'next.js', 'nuxt.js', 'gatsby', 'svelte',
        'ember.js', 'backbone.js', 'meteor', 'webpack', 'vite', 'sass', 'less',
        'redux', 'mobx', 'rxjs', 'web components', 'pwa', 'responsive design',
        
        # Mobile Development
        'android', 'ios', 'react native', 'flutter', 'xamarin', 'ionic',
        'cordova', 'phonegap', 'swift ui', 'jetpack compose', 'kotlin multiplatform',
        
        # Databases & Data Storage
        'sql', 'mysql', 'postgresql', 'mongodb', 'oracle', 'redis', 'cassandra',
        'dynamodb', 'sqlite', 'mariadb', 'firebase', 'elasticsearch', 'neo4j',
        'couchdb', 'influxdb', 'snowflake', 'bigquery', 'redshift', 'memcached',
        'database design', 'data modeling', 'nosql', 'graph databases',
        
        # Cloud & DevOps
        'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'ci/cd',
        'terraform', 'ansible', 'git', 'github', 'gitlab', 'bitbucket',
        'linux', 'unix', 'bash', 'shell scripting', 'powershell', 'vagrant',
        'cloudformation', 'helm', 'prometheus', 'grafana', 'elk stack', 'splunk',
        'nagios', 'datadog', 'new relic', 'cloud architecture', 'serverless',
        
        # Data Science & AI
        'machine learning', 'deep learning', 'nlp', 'computer vision',
        'tensorflow', 'pytorch', 'keras', 'scikit-learn', 'pandas', 'numpy',
        'matplotlib', 'seaborn', 'data analysis', 'data visualization',
        'power bi', 'tableau', 'excel', 'statistics', 'opencv', 'spark',
        'hadoop', 'data mining', 'predictive analytics', 'ai', 'neural networks',
        'reinforcement learning', 'feature engineering', 'model deployment',
        
        # Testing & QA
        'testing', 'unit testing', 'selenium', 'pytest', 'junit', 'tdd',
        'integration testing', 'regression testing', 'automation testing',
        'performance testing', 'load testing', 'jmeter', 'postman', 'cypress',
        'test automation', 'quality assurance', 'manual testing', 'bug tracking',
        
        # Healthcare & Medical
        'healthcare', 'medical terminology', 'patient care', 'nursing',
        'clinical research', 'emr', 'ehr', 'epic', 'cerner', 'medical coding',
        'icd-10', 'hipaa', 'medical devices', 'pharmacology', 'radiology',
        'laboratory', 'diagnostic', 'surgical', 'therapy', 'rehabilitation',
        'mental health', 'pediatrics', 'geriatrics', 'emergency care', 'icu',
        
        # Finance & Accounting
        'accounting', 'financial analysis', 'financial reporting', 'budgeting',
        'forecasting', 'auditing', 'tax', 'gaap', 'ifrs', 'quickbooks', 'sap',
        'oracle financials', 'accounts payable', 'accounts receivable', 'payroll',
        'cost accounting', 'financial modeling', 'valuation', 'investment banking',
        'portfolio management', 'risk management', 'compliance', 'bloomberg',
        'trading', 'equity research', 'fixed income', 'derivatives', 'wealth management',
        
        # Marketing & Sales
        'digital marketing', 'seo', 'sem', 'social media marketing', 'content marketing',
        'email marketing', 'marketing automation', 'google analytics', 'google ads',
        'facebook ads', 'hubspot', 'salesforce', 'crm', 'lead generation',
        'brand management', 'market research', 'customer acquisition', 'b2b sales',
        'b2c sales', 'sales strategy', 'negotiation', 'account management',
        'copywriting', 'campaign management', 'conversion optimization', 'ppc',
        
        # HR & Recruitment
        'recruitment', 'talent acquisition', 'hr management', 'onboarding',
        'employee relations', 'performance management', 'compensation', 'benefits',
        'hris', 'workday', 'adp', 'hr policies', 'labor law', 'training',
        'succession planning', 'organizational development', 'employee engagement',
        
        # Legal
        'legal research', 'contract law', 'corporate law', 'litigation',
        'compliance', 'regulatory', 'intellectual property', 'patents', 'trademarks',
        'legal writing', 'case management', 'discovery', 'due diligence',
        'employment law', 'real estate law', 'mergers and acquisitions',
        
        # Engineering (Non-Software)
        'mechanical engineering', 'electrical engineering', 'civil engineering',
        'chemical engineering', 'autocad', 'solidworks', 'catia', 'ansys',
        'matlab simulink', 'plc programming', 'scada', 'cad', 'cam', 'cae',
        'structural analysis', 'thermodynamics', 'fluid mechanics', 'manufacturing',
        'quality control', 'six sigma', 'lean manufacturing', 'process improvement',
        
        # Design & Creative
        'graphic design', 'ui/ux design', 'adobe photoshop', 'adobe illustrator',
        'adobe indesign', 'figma', 'sketch', 'adobe xd', 'invision', 'zeplin',
        'video editing', 'adobe premiere', 'after effects', 'final cut pro',
        '3d modeling', 'blender', 'maya', 'cinema 4d', 'animation', 'typography',
        'branding', 'visual design', 'prototyping', 'wireframing', 'user research',
        
        # Hospitality & Customer Service
        'customer service', 'hospitality', 'hotel management', 'front desk',
        'guest relations', 'event planning', 'catering', 'food service',
        'restaurant management', 'housekeeping', 'reservation systems', 'pos systems',
        'conflict resolution', 'customer satisfaction', 'call center',
        
        # Education & Training
        'teaching', 'curriculum development', 'instructional design', 'e-learning',
        'lms', 'classroom management', 'student assessment', 'educational technology',
        'tutoring', 'training delivery', 'adult learning', 'special education',
        
        # Operations & Logistics
        'supply chain', 'logistics', 'inventory management', 'procurement',
        'vendor management', 'operations management', 'warehouse management',
        'distribution', 'transportation', 'demand planning', 'erp', 'sap',
        'forecasting', 'process optimization', 'lean', 'kaizen',
        
        # Administrative & Office
        'microsoft office', 'word', 'powerpoint', 'outlook', 'administrative support',
        'data entry', 'scheduling', 'calendar management', 'travel arrangements',
        'office management', 'documentation', 'filing', 'reception',
        'typing', 'transcription', 'proofreading', 'minute taking',
        
        # Architecture & Construction
        'architecture', 'architectural design', 'revit', 'sketchup', 'construction',
        'project estimation', 'building codes', 'site supervision', 'blueprints',
        'interior design', 'landscape design', 'construction management',
        
        # Other Technical Skills
        'rest api', 'graphql', 'microservices', 'agile', 'scrum', 'jira',
        'api development', 'oop', 'data structures', 'algorithms', 'blockchain',
        'cybersecurity', 'penetration testing', 'network security', 'firewalls',
        'encryption', 'vulnerability assessment', 'incident response',
        'networking', 'cisco', 'routing', 'switching', 'tcp/ip', 'dns', 'vpn',
        
        # Soft Skills & Management
        'communication', 'leadership', 'teamwork', 'problem solving',
        'project management', 'time management', 'analytical', 'critical thinking',
        'decision making', 'strategic planning', 'stakeholder management',
        'change management', 'risk management', 'conflict management',
        'presentation skills', 'public speaking', 'emotional intelligence',
        'adaptability', 'creativity', 'innovation', 'collaboration', 'mentoring',
        'coaching', 'delegation', 'prioritization', 'multitasking', 'attention to detail',
        
        # Certifications & Methodologies
        'pmp', 'prince2', 'itil', 'cpa', 'cfa', 'aws certified', 'azure certified',
        'google certified', 'cisco certified', 'comptia', 'certified scrum master',
        'safe', 'kanban', 'waterfall', 'devops', 'mlops', 'devsecops'
    }
    
    def __init__(self):
        """Initialize the skill extractor"""
        self.nlp = None
        if SPACY_AVAILABLE:
            try:
                # Try to load spaCy model
                self.nlp = spacy.load('en_core_web_sm')
            except:
                # If model not found, use basic extraction
                self.nlp = None
                print("Warning: spaCy model not found. Using keyword-based extraction only.")
        else:
            print("Warning: spaCy not available. Using keyword-based extraction only.")
    
    def extract_skills_keyword(self, text: str) -> Set[str]:
        """
        Extract skills using advanced keyword matching with context awareness
        
        Args:
            text: Resume text
            
        Returns:
            Set of found skills
        """
        text_lower = text.lower()
        found_skills = set()
        
        # Common skill section headers
        skill_section_patterns = [
            r'skills?[:\s]+([^\n]+(?:\n[^\n]+)*?)(?:\n\n|\n[A-Z]|$)',
            r'technical skills?[:\s]+([^\n]+(?:\n[^\n]+)*?)(?:\n\n|\n[A-Z]|$)',
            r'core competencies[:\s]+([^\n]+(?:\n[^\n]+)*?)(?:\n\n|\n[A-Z]|$)',
            r'technologies[:\s]+([^\n]+(?:\n[^\n]+)*?)(?:\n\n|\n[A-Z]|$)',
        ]
        
        # First, try to extract from dedicated skills sections (higher priority)
        skill_section_text = ""
        for pattern in skill_section_patterns:
            matches = re.findall(pattern, text_lower, re.IGNORECASE | re.MULTILINE)
            if matches:
                skill_section_text += " ".join(matches) + " "
        
        # Extract from skills section with higher confidence
        if skill_section_text:
            for skill in self.SKILLS_DATABASE:
                pattern = r'\b' + re.escape(skill) + r'\b'
                if re.search(pattern, skill_section_text):
                    found_skills.add(skill)
        
        # Then search entire document for remaining skills
        for skill in self.SKILLS_DATABASE:
            if skill not in found_skills:
                # Use word boundaries for better matching
                pattern = r'\b' + re.escape(skill) + r'\b'
                if re.search(pattern, text_lower):
                    # Additional context check - avoid false positives
                    if self._validate_skill_context(text_lower, skill):
                        found_skills.add(skill)
        
        return found_skills
    
    def _validate_skill_context(self, text: str, skill: str) -> bool:
        """
        Validate that a skill mention is in proper context
        
        Args:
            text: Full text
            skill: Skill to validate
            
        Returns:
            True if skill is valid in context
        """
        # Find the position of the skill
        pattern = r'\b' + re.escape(skill) + r'\b'
        match = re.search(pattern, text)
        
        if not match:
            return False
        
        # Get context around the skill (100 chars before and after)
        start = max(0, match.start() - 100)
        end = min(len(text), match.end() + 100)
        context = text[start:end].lower()
        
        # Negative indicators (avoid these contexts)
        negative_indicators = ['not proficient', 'learning', 'beginner', 'no experience']
        
        # Check for negative context
        for indicator in negative_indicators:
            if indicator in context:
                return False
        
        # If in a list or bullet point context, it's more likely valid
        if re.search(r'[•·\-\*]', context) or ',' in context:
            return True
        
        return True
    
    def extract_skills_nlp(self, text: str) -> Set[str]:
        """
        Extract skills using NLP (Named Entity Recognition)
        
        Args:
            text: Resume text
            
        Returns:
            Set of extracted skills
        """
        if not self.nlp:
            return set()
        
        doc = self.nlp(text)
        skills = set()
        
        # Extract technical terms and proper nouns
        for token in doc:
            if token.pos_ in ['PROPN', 'NOUN']:
                token_text = token.text.lower()
                if token_text in self.SKILLS_DATABASE:
                    skills.add(token_text)
        
        # Extract noun chunks that might be skills
        for chunk in doc.noun_chunks:
            chunk_text = chunk.text.lower()
            if chunk_text in self.SKILLS_DATABASE:
                skills.add(chunk_text)
        
        return skills
    
    def extract_skills(self, text: str) -> List[str]:
        """
        Main method to extract all skills from resume text with enhanced detection
        
        Args:
            text: Resume text
            
        Returns:
            List of extracted skills sorted by relevance
        """
        # Combine keyword and NLP extraction
        keyword_skills = self.extract_skills_keyword(text)
        nlp_skills = self.extract_skills_nlp(text) if self.nlp else set()
        
        # Merge both sets
        all_skills = keyword_skills.union(nlp_skills)
        
        # Sort skills by importance/frequency in job market
        # Put more common/important skills first
        priority_skills = {
            'python', 'java', 'javascript', 'react', 'node.js', 'sql',
            'aws', 'docker', 'kubernetes', 'machine learning', 'data analysis',
            'project management', 'leadership', 'communication'
        }
        
        # Sort: priority skills first, then alphabetically
        sorted_skills = sorted(all_skills, key=lambda x: (
            x.lower() not in priority_skills,  # Priority skills first
            x.lower()  # Then alphabetically
        ))
        
        return sorted_skills
    
    def categorize_skills(self, skills: List[str]) -> dict:
        """
        Categorize extracted skills across all industries
        
        Args:
            skills: List of skills
            
        Returns:
            Dictionary with categorized skills
        """
        categories = {
            'Programming Languages': [],
            'Web & Mobile Development': [],
            'Database & Data Storage': [],
            'Cloud & DevOps': [],
            'Data Science & AI': [],
            'Healthcare & Medical': [],
            'Finance & Accounting': [],
            'Marketing & Sales': [],
            'Design & Creative': [],
            'Engineering': [],
            'Management & Leadership': [],
            'Administrative & Office': [],
            'Other Skills': []
        }
        
        # Define category mappings
        prog_langs = {'python', 'java', 'javascript', 'c++', 'c#', 'php', 'ruby', 'go', 'swift', 'kotlin', 
                     'typescript', 'r', 'scala', 'rust', 'dart', 'golang'}
        
        web_mobile = {'html', 'css', 'react', 'angular', 'vue', 'node.js', 'django', 'flask', 'express',
                     'android', 'ios', 'react native', 'flutter', 'bootstrap', 'tailwind', 'next.js'}
        
        databases = {'sql', 'mysql', 'postgresql', 'mongodb', 'oracle', 'redis', 'cassandra', 'dynamodb',
                    'elasticsearch', 'firebase', 'snowflake', 'bigquery', 'database design'}
        
        cloud_devops = {'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'ci/cd', 'terraform',
                       'ansible', 'git', 'linux', 'devops', 'cloud architecture'}
        
        data_ai = {'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'pandas', 'numpy',
                  'data analysis', 'data visualization', 'power bi', 'tableau', 'nlp', 'ai', 'spark'}
        
        healthcare = {'healthcare', 'medical terminology', 'patient care', 'nursing', 'clinical research',
                     'emr', 'ehr', 'epic', 'cerner', 'medical coding', 'hipaa', 'pharmacology', 'radiology'}
        
        finance = {'accounting', 'financial analysis', 'auditing', 'tax', 'gaap', 'quickbooks', 'sap',
                  'financial modeling', 'investment banking', 'portfolio management', 'trading', 'bloomberg'}
        
        marketing = {'digital marketing', 'seo', 'sem', 'social media marketing', 'content marketing',
                    'google analytics', 'salesforce', 'crm', 'lead generation', 'brand management'}
        
        design = {'graphic design', 'ui/ux design', 'adobe photoshop', 'adobe illustrator', 'figma',
                 'sketch', 'video editing', '3d modeling', 'animation', 'prototyping'}
        
        engineering = {'mechanical engineering', 'electrical engineering', 'civil engineering',
                      'autocad', 'solidworks', 'catia', 'six sigma', 'lean manufacturing'}
        
        management = {'project management', 'leadership', 'strategic planning', 'agile', 'scrum',
                     'change management', 'risk management', 'pmp', 'team management'}
        
        administrative = {'microsoft office', 'word', 'excel', 'powerpoint', 'data entry',
                         'administrative support', 'office management', 'scheduling'}
        
        for skill in skills:
            skill_lower = skill.lower()
            if skill_lower in prog_langs:
                categories['Programming Languages'].append(skill)
            elif skill_lower in web_mobile:
                categories['Web & Mobile Development'].append(skill)
            elif skill_lower in databases:
                categories['Database & Data Storage'].append(skill)
            elif skill_lower in cloud_devops:
                categories['Cloud & DevOps'].append(skill)
            elif skill_lower in data_ai:
                categories['Data Science & AI'].append(skill)
            elif skill_lower in healthcare:
                categories['Healthcare & Medical'].append(skill)
            elif skill_lower in finance:
                categories['Finance & Accounting'].append(skill)
            elif skill_lower in marketing:
                categories['Marketing & Sales'].append(skill)
            elif skill_lower in design:
                categories['Design & Creative'].append(skill)
            elif skill_lower in engineering:
                categories['Engineering'].append(skill)
            elif skill_lower in management:
                categories['Management & Leadership'].append(skill)
            elif skill_lower in administrative:
                categories['Administrative & Office'].append(skill)
            else:
                categories['Other Skills'].append(skill)
        
        # Remove empty categories
        return {k: v for k, v in categories.items() if v}
