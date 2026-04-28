"""
Job Database
Contains job postings with required skills and preferences
"""

# Job postings database
JOB_DATABASE = [
    {
        'id': 1,
        'title': 'Senior Python Developer',
        'company': 'Tech Corp',
        'location': 'San Francisco, CA',
        'description': 'Looking for an experienced Python developer to join our backend team.',
        'required_skills': ['python', 'django', 'postgresql', 'rest api', 'git'],
        'preferred_skills': ['aws', 'docker', 'redis', 'react'],
        'experience_years': 5,
        'salary_range': '₹99 LPA - ₹1.32 Cr'
    },
    {
        'id': 2,
        'title': 'Full Stack Web Developer',
        'company': 'StartUp Inc',
        'location': 'New York, NY',
        'description': 'Join our team to build innovative web applications.',
        'required_skills': ['javascript', 'react', 'node.js', 'mongodb', 'html', 'css'],
        'preferred_skills': ['typescript', 'next.js', 'aws', 'docker'],
        'experience_years': 3,
        'salary_range': '₹7.5 LPA - ₹10.8 LPA'
    },
    {
        'id': 3,
        'title': 'Data Scientist',
        'company': 'AI Solutions',
        'location': 'Boston, MA',
        'description': 'Apply machine learning to solve real-world problems.',
        'required_skills': ['python', 'machine learning', 'pandas', 'scikit-learn', 'sql'],
        'preferred_skills': ['tensorflow', 'pytorch', 'deep learning', 'nlp', 'aws'],
        'experience_years': 4,
        'salary_range': '₹9.1 LPA - ₹12.5 LPA'
    },
    {
        'id': 4,
        'title': 'DevOps Engineer',
        'company': 'Cloud Systems',
        'location': 'Seattle, WA',
        'description': 'Manage and optimize our cloud infrastructure.',
        'required_skills': ['aws', 'docker', 'kubernetes', 'linux', 'ci/cd'],
        'preferred_skills': ['terraform', 'ansible', 'python', 'monitoring'],
        'experience_years': 4,
        'salary_range': '₹9.5 LPA - ₹12.9 LPA'
    },
    {
        'id': 5,
        'title': 'Frontend Developer',
        'company': 'Design Studio',
        'location': 'Los Angeles, CA',
        'description': 'Create beautiful and responsive user interfaces.',
        'required_skills': ['javascript', 'react', 'html', 'css', 'typescript'],
        'preferred_skills': ['vue', 'angular', 'tailwind', 'figma'],
        'experience_years': 2,
        'salary_range': '₹6.6 LPA - ₹9.1 LPA'
    },
    {
        'id': 6,
        'title': 'Mobile App Developer',
        'company': 'Mobile First',
        'location': 'Austin, TX',
        'description': 'Build cross-platform mobile applications.',
        'required_skills': ['react native', 'javascript', 'ios', 'android'],
        'preferred_skills': ['flutter', 'typescript', 'firebase', 'redux'],
        'experience_years': 3,
        'salary_range': '₹7.9 LPA - ₹10.4 LPA'
    },
    {
        'id': 7,
        'title': 'Database Administrator',
        'company': 'Data Corp',
        'location': 'Chicago, IL',
        'description': 'Manage and optimize database systems.',
        'required_skills': ['sql', 'postgresql', 'mysql', 'database design', 'performance tuning'],
        'preferred_skills': ['mongodb', 'redis', 'oracle', 'backup strategies'],
        'experience_years': 5,
        'salary_range': '₹8.3 LPA - ₹11.6 LPA'
    },
    {
        'id': 8,
        'title': 'Machine Learning Engineer',
        'company': 'AI Labs',
        'location': 'San Jose, CA',
        'description': 'Develop and deploy ML models at scale.',
        'required_skills': ['python', 'machine learning', 'tensorflow', 'deep learning', 'pytorch'],
        'preferred_skills': ['nlp', 'computer vision', 'kubernetes', 'mlops'],
        'experience_years': 4,
        'salary_range': '₹10.8 LPA - ₹15 LPA'
    },
    {
        'id': 9,
        'title': 'Backend Engineer',
        'company': 'Enterprise Solutions',
        'location': 'Denver, CO',
        'description': 'Build scalable backend systems.',
        'required_skills': ['java', 'spring', 'microservices', 'sql', 'rest api'],
        'preferred_skills': ['kafka', 'redis', 'docker', 'aws'],
        'experience_years': 4,
        'salary_range': '₹8.7 LPA - ₹12 LPA'
    },
    {
        'id': 10,
        'title': 'Cloud Architect',
        'company': 'Cloud Innovations',
        'location': 'Remote',
        'description': 'Design cloud infrastructure solutions.',
        'required_skills': ['aws', 'azure', 'cloud architecture', 'terraform', 'kubernetes'],
        'preferred_skills': ['gcp', 'security', 'cost optimization', 'serverless'],
        'experience_years': 7,
        'salary_range': '₹11.6 LPA - ₹15.8 LPA'
    },
    {
        'id': 11,
        'title': 'React Developer',
        'company': 'Web Solutions',
        'location': 'Miami, FL',
        'description': 'Build modern web applications with React.',
        'required_skills': ['react', 'javascript', 'html', 'css', 'redux'],
        'preferred_skills': ['typescript', 'next.js', 'testing', 'graphql'],
        'experience_years': 3,
        'salary_range': '₹7 LPA - ₹10 LPA'
    },
    {
        'id': 12,
        'title': 'QA Automation Engineer',
        'company': 'Quality First',
        'location': 'Atlanta, GA',
        'description': 'Automate testing processes and ensure quality.',
        'required_skills': ['selenium', 'python', 'testing', 'automation', 'ci/cd'],
        'preferred_skills': ['pytest', 'jenkins', 'docker', 'api testing'],
        'experience_years': 3,
        'salary_range': '₹7 LPA - ₹9.5 LPA'
    },
    {
        'id': 13,
        'title': 'Data Engineer',
        'company': 'Big Data Corp',
        'location': 'San Francisco, CA',
        'description': 'Build data pipelines and infrastructure.',
        'required_skills': ['python', 'sql', 'data pipelines', 'spark', 'etl'],
        'preferred_skills': ['airflow', 'kafka', 'aws', 'snowflake'],
        'experience_years': 4,
        'salary_range': '₹9.5 LPA - ₹12.9 LPA'
    },
    {
        'id': 14,
        'title': 'UI/UX Developer',
        'company': 'Design Tech',
        'location': 'Portland, OR',
        'description': 'Create user-centered designs and implementations.',
        'required_skills': ['html', 'css', 'javascript', 'responsive design', 'figma'],
        'preferred_skills': ['react', 'vue', 'animation', 'accessibility'],
        'experience_years': 2,
        'salary_range': '₹6.2 LPA - ₹8.7 LPA'
    },
    {
        'id': 15,
        'title': 'Security Engineer',
        'company': 'SecureNet',
        'location': 'Washington, DC',
        'description': 'Protect systems and data from security threats.',
        'required_skills': ['security', 'penetration testing', 'linux', 'networking', 'python'],
        'preferred_skills': ['aws security', 'compliance', 'incident response', 'cryptography'],
        'experience_years': 5,
        'salary_range': '₹9.1 LPA - ₹12.5 LPA'
    },
    # Healthcare Jobs
    {
        'id': 16,
        'title': 'Registered Nurse',
        'company': 'City Hospital',
        'location': 'Chicago, IL',
        'description': 'Provide patient care in medical-surgical unit.',
        'required_skills': ['nursing', 'patient care', 'medical terminology', 'emr', 'clinical assessment'],
        'preferred_skills': ['critical care', 'icu', 'epic', 'bls', 'acls'],
        'experience_years': 2,
        'salary_range': '₹5.4 LPA - ₹7 LPA'
    },
    {
        'id': 17,
        'title': 'Medical Coder',
        'company': 'Healthcare Solutions',
        'location': 'Remote',
        'description': 'Assign medical codes for billing and records.',
        'required_skills': ['medical coding', 'icd-10', 'medical terminology', 'hipaa', 'attention to detail'],
        'preferred_skills': ['cpc certification', 'epic', 'cerner', 'anatomy knowledge'],
        'experience_years': 3,
        'salary_range': '₹3.7 LPA - ₹5 LPA'
    },
    # Finance Jobs
    {
        'id': 18,
        'title': 'Financial Analyst',
        'company': 'Investment Group',
        'location': 'New York, NY',
        'description': 'Analyze financial data and create forecasts.',
        'required_skills': ['financial analysis', 'financial modeling', 'excel', 'financial reporting', 'budgeting'],
        'preferred_skills': ['bloomberg', 'sql', 'power bi', 'valuation', 'cfa'],
        'experience_years': 3,
        'salary_range': '₹5.8 LPA - ₹7.9 LPA'
    },
    {
        'id': 19,
        'title': 'Accountant',
        'company': 'ABC Accounting Firm',
        'location': 'Houston, TX',
        'description': 'Manage accounts and prepare financial statements.',
        'required_skills': ['accounting', 'gaap', 'financial reporting', 'auditing', 'excel'],
        'preferred_skills': ['quickbooks', 'tax', 'cpa', 'sap', 'financial analysis'],
        'experience_years': 4,
        'salary_range': '₹5 LPA - ₹6.6 LPA'
    },
    # Marketing Jobs
    {
        'id': 20,
        'title': 'Digital Marketing Manager',
        'company': 'Growth Marketing Co',
        'location': 'San Diego, CA',
        'description': 'Lead digital marketing campaigns and strategy.',
        'required_skills': ['digital marketing', 'seo', 'google analytics', 'content marketing', 'social media marketing'],
        'preferred_skills': ['google ads', 'facebook ads', 'marketing automation', 'hubspot', 'sem'],
        'experience_years': 5,
        'salary_range': '₹6.6 LPA - ₹9.1 LPA'
    },
    {
        'id': 21,
        'title': 'Sales Representative',
        'company': 'Tech Sales Inc',
        'location': 'Dallas, TX',
        'description': 'Drive sales and build client relationships.',
        'required_skills': ['b2b sales', 'sales strategy', 'negotiation', 'crm', 'lead generation'],
        'preferred_skills': ['salesforce', 'account management', 'cold calling', 'presentation skills'],
        'experience_years': 2,
        'salary_range': '₹4.1 LPA - ₹5.8 LPA + Commission'
    },
    # HR Jobs
    {
        'id': 22,
        'title': 'HR Manager',
        'company': 'Corporate Solutions',
        'location': 'Philadelphia, PA',
        'description': 'Oversee HR operations and employee relations.',
        'required_skills': ['hr management', 'recruitment', 'employee relations', 'hr policies', 'performance management'],
        'preferred_skills': ['workday', 'hris', 'compensation', 'labor law', 'training'],
        'experience_years': 6,
        'salary_range': '₹6.2 LPA - ₹8.3 LPA'
    },
    {
        'id': 23,
        'title': 'Recruiter',
        'company': 'Talent Finders',
        'location': 'Remote',
        'description': 'Source and recruit top talent.',
        'required_skills': ['recruitment', 'talent acquisition', 'interviewing', 'applicant tracking', 'sourcing'],
        'preferred_skills': ['linkedin recruiter', 'ats', 'boolean search', 'employer branding'],
        'experience_years': 2,
        'salary_range': '₹4.5 LPA - ₹6.2 LPA'
    },
    # Legal Jobs
    {
        'id': 24,
        'title': 'Paralegal',
        'company': 'Law Firm LLP',
        'location': 'Boston, MA',
        'description': 'Assist attorneys with legal research and documentation.',
        'required_skills': ['legal research', 'legal writing', 'case management', 'litigation support', 'document review'],
        'preferred_skills': ['contract law', 'discovery', 'trial preparation', 'legal software'],
        'experience_years': 3,
        'salary_range': '₹4.1 LPA - ₹5.8 LPA'
    },
    # Engineering Jobs
    {
        'id': 25,
        'title': 'Mechanical Engineer',
        'company': 'Engineering Solutions',
        'location': 'Detroit, MI',
        'description': 'Design and develop mechanical systems.',
        'required_skills': ['mechanical engineering', 'autocad', 'solidworks', 'cad', 'manufacturing'],
        'preferred_skills': ['ansys', 'catia', 'thermodynamics', 'fluid mechanics', 'finite element analysis'],
        'experience_years': 4,
        'salary_range': '₹5.8 LPA - ₹7.9 LPA'
    },
    {
        'id': 26,
        'title': 'Quality Engineer',
        'company': 'Manufacturing Corp',
        'location': 'Cleveland, OH',
        'description': 'Ensure product quality and process improvement.',
        'required_skills': ['quality control', 'six sigma', 'lean manufacturing', 'process improvement', 'auditing'],
        'preferred_skills': ['statistical analysis', 'root cause analysis', 'iso standards', 'quality assurance'],
        'experience_years': 3,
        'salary_range': '₹5.4 LPA - ₹7 LPA'
    },
    # Hospitality Jobs
    {
        'id': 27,
        'title': 'Hotel Manager',
        'company': 'Grand Hotel',
        'location': 'Las Vegas, NV',
        'description': 'Oversee hotel operations and guest services.',
        'required_skills': ['hotel management', 'customer service', 'hospitality', 'guest relations', 'operations management'],
        'preferred_skills': ['event planning', 'budget management', 'staff management', 'pos systems'],
        'experience_years': 5,
        'salary_range': '₹5 LPA - ₹7 LPA'
    },
    # Creative Jobs
    {
        'id': 28,
        'title': 'Graphic Designer',
        'company': 'Creative Agency',
        'location': 'Portland, OR',
        'description': 'Create visual designs for digital and print media.',
        'required_skills': ['graphic design', 'adobe photoshop', 'adobe illustrator', 'typography', 'branding'],
        'preferred_skills': ['adobe indesign', 'figma', 'ui/ux design', 'video editing', 'web design'],
        'experience_years': 3,
        'salary_range': '₹4.5 LPA - ₹6.2 LPA'
    },
    {
        'id': 29,
        'title': 'UX Designer',
        'company': 'Digital Products Inc',
        'location': 'San Francisco, CA',
        'description': 'Design user experiences for web and mobile apps.',
        'required_skills': ['ui/ux design', 'figma', 'prototyping', 'user research', 'wireframing'],
        'preferred_skills': ['sketch', 'adobe xd', 'user testing', 'information architecture', 'interaction design'],
        'experience_years': 4,
        'salary_range': '₹7 LPA - ₹10 LPA'
    },
    # Operations Jobs
    {
        'id': 30,
        'title': 'Supply Chain Manager',
        'company': 'Logistics Pro',
        'location': 'Memphis, TN',
        'description': 'Manage end-to-end supply chain operations.',
        'required_skills': ['supply chain', 'logistics', 'inventory management', 'procurement', 'vendor management'],
        'preferred_skills': ['sap', 'demand planning', 'warehouse management', 'erp', 'lean'],
        'experience_years': 6,
        'salary_range': '₹6.6 LPA - ₹9.1 LPA'
    },
    {
        'id': 31,
        'title': 'Operations Analyst',
        'company': 'Business Analytics',
        'location': 'Charlotte, NC',
        'description': 'Analyze and optimize business operations.',
        'required_skills': ['data analysis', 'excel', 'process optimization', 'reporting', 'sql'],
        'preferred_skills': ['power bi', 'tableau', 'process improvement', 'project management', 'python'],
        'experience_years': 3,
        'salary_range': '₹5 LPA - ₹6.6 LPA'
    },
    # Education Jobs
    {
        'id': 32,
        'title': 'Instructional Designer',
        'company': 'E-Learning Solutions',
        'location': 'Remote',
        'description': 'Design and develop online learning courses.',
        'required_skills': ['instructional design', 'e-learning', 'lms', 'curriculum development', 'educational technology'],
        'preferred_skills': ['articulate storyline', 'adobe captivate', 'video production', 'adult learning'],
        'experience_years': 3,
        'salary_range': '₹5 LPA - ₹6.6 LPA'
    },
    # Administrative Jobs
    {
        'id': 33,
        'title': 'Administrative Assistant',
        'company': 'Corporate Office',
        'location': 'Phoenix, AZ',
        'description': 'Provide administrative support to executives.',
        'required_skills': ['administrative support', 'microsoft office', 'scheduling', 'data entry', 'communication'],
        'preferred_skills': ['calendar management', 'travel arrangements', 'office management', 'proofreading'],
        'experience_years': 2,
        'salary_range': '₹3.3 LPA - ₹4.5 LPA'
    },
    {
        'id': 34,
        'title': 'Executive Assistant',
        'company': 'Tech Executive Office',
        'location': 'Seattle, WA',
        'description': 'Support C-level executives with complex tasks.',
        'required_skills': ['executive support', 'calendar management', 'travel arrangements', 'microsoft office', 'communication'],
        'preferred_skills': ['project coordination', 'event planning', 'expense reporting', 'confidentiality'],
        'experience_years': 5,
        'salary_range': '₹5.4 LPA - ₹7 LPA'
    },
    # Customer Service Jobs
    {
        'id': 35,
        'title': 'Customer Success Manager',
        'company': 'SaaS Company',
        'location': 'Austin, TX',
        'description': 'Ensure customer satisfaction and retention.',
        'required_skills': ['customer service', 'account management', 'crm', 'communication', 'problem solving'],
        'preferred_skills': ['salesforce', 'customer onboarding', 'product training', 'data analysis'],
        'experience_years': 3,
        'salary_range': '₹5 LPA - ₹7 LPA'
    },
    # Architecture Jobs
    {
        'id': 36,
        'title': 'Architect',
        'company': 'Design Build Firm',
        'location': 'Miami, FL',
        'description': 'Design commercial and residential buildings.',
        'required_skills': ['architecture', 'architectural design', 'autocad', 'revit', 'building codes'],
        'preferred_skills': ['sketchup', '3d modeling', 'construction management', 'interior design', 'sustainable design'],
        'experience_years': 5,
        'salary_range': '₹5.8 LPA - ₹8.3 LPA'
    }
]


def get_all_jobs():
    """
    Get all job postings
    
    Returns:
        List of all job postings
    """
    return JOB_DATABASE


def get_job_by_id(job_id):
    """
    Get a specific job by ID
    
    Args:
        job_id: Job ID
        
    Returns:
        Job posting or None if not found
    """
    for job in JOB_DATABASE:
        if job['id'] == job_id:
            return job
    return None


def search_jobs_by_title(query):
    """
    Search jobs by title
    
    Args:
        query: Search query
        
    Returns:
        List of matching jobs
    """
    query_lower = query.lower()
    results = []
    
    for job in JOB_DATABASE:
        if query_lower in job['title'].lower():
            results.append(job)
    
    return results


def get_jobs_by_location(location):
    """
    Filter jobs by location
    
    Args:
        location: Location to filter by
        
    Returns:
        List of jobs in that location
    """
    results = []
    
    for job in JOB_DATABASE:
        if location.lower() in job['location'].lower():
            results.append(job)
    
    return results
