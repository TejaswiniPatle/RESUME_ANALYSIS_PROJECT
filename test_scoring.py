from resume_scorer import ResumeScorer
from skill_extractor import SkillExtractor

# Test with basic resume
basic_text = """John Doe
Email: john.doe@email.com
Phone: +1-555-1234

EXPERIENCE
Software Developer - ABC Company
Worked as developer for 2 years
Developed web applications

EDUCATION
Bachelor of Computer Science
University, 2022

SKILLS
Python, Java, JavaScript
"""

# Test with medium resume
medium_text = """John Doe
john.doe@email.com | +1-555-1234 | LinkedIn: linkedin.com/in/johndoe

SUMMARY
Experienced Software Engineer with 5 years in full-stack development.

EXPERIENCE
Senior Software Engineer - Tech Corp (2020-2025)
- Developed scalable web applications using Python and React
- Led team of 5 engineers in implementing microservices
- Improved system performance by 40% through optimization
- Reduced bug count by 60% with automated testing

Junior Developer - StartupXYZ (2018-2020)  
- Created REST APIs using Flask and Django
- Worked with PostgreSQL and MongoDB databases
- Collaborated with teams on agile projects

EDUCATION
Bachelor of Science in Computer Science
Tech University, 2018
GPA: 3.8/4.0

SKILLS
Python, Java, JavaScript, React, Node.js, SQL, PostgreSQL, MongoDB, 
AWS, Docker, Git, Flask, Django, REST APIs, Microservices, Agile

PROJECTS
E-commerce Platform - Built full-stack app with React and Node.js
Analytics Dashboard - Created Python-based data visualization tool

CERTIFICATIONS
AWS Certified Solutions Architect
Python Professional Certification
"""

scorer = ResumeScorer()
extractor = SkillExtractor()

print("\n" + "="*60)
print("BASIC RESUME TEST (Similar to what user might have)")
print("="*60)
skills1 = extractor.extract_skills(basic_text)
result1 = scorer.score_resume(basic_text, skills1)
print(f"Overall Score: {result1['overall_score']}/100")
print(f"Grade: {result1['grade']}")
print(f"\nBreakdown:")
print(f"  Length: {result1['breakdown']['length']}/15")
print(f"  Structure: {result1['breakdown']['structure']}/20")
print(f"  Skills: {result1['breakdown']['skills']}/25")
print(f"  Quality: {result1['breakdown']['quality']}/20")
print(f"  ATS: {result1['breakdown']['ats']}/20")
print(f"\nSkills Detected: {len(skills1)} - {skills1}")

print("\n" + "="*60)
print("PROFESSIONAL RESUME TEST")
print("="*60)
skills2 = extractor.extract_skills(medium_text)
result2 = scorer.score_resume(medium_text, skills2)
print(f"Overall Score: {result2['overall_score']}/100")
print(f"Grade: {result2['grade']}")
print(f"\nBreakdown:")
print(f"  Length: {result2['breakdown']['length']}/15")
print(f"  Structure: {result2['breakdown']['structure']}/20")
print(f"  Skills: {result2['breakdown']['skills']}/25")
print(f"  Quality: {result2['breakdown']['quality']}/20")
print(f"  ATS: {result2['breakdown']['ats']}/20")
print(f"\nSkills Detected: {len(skills2)}")

print("\n" + "="*60)
print("BEFORE vs AFTER COMPARISON")
print("="*60)
print("OLD SYSTEM: Basic resume would score ~25/100")
print(f"NEW SYSTEM: Basic resume scores {result1['overall_score']}/100")
print(f"IMPROVEMENT: +{result1['overall_score'] - 25} points!")
