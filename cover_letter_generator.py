"""
Cover Letter Generator
Generate personalized cover letters based on resume and job
"""
from datetime import datetime
from typing import Dict, List


class CoverLetterGenerator:
    """Generate professional cover letters"""
    
    def generate(self, candidate_info: Dict, job: Dict, skills: List[str]) -> str:
        """
        Generate a personalized cover letter
        
        Args:
            candidate_info: Dictionary with name, email, phone
            job: Job dictionary with title, company, etc.
            skills: List of candidate's skills
            
        Returns:
            Formatted cover letter text
        """
        # Get candidate name or use placeholder
        name = candidate_info.get('name', 'Your Name')
        if name == 'Not found':
            name = '[Your Name]'
        
        # Match skills with job requirements
        matched_skills = self._match_skills(skills, job)
        
        # Generate cover letter
        cover_letter = self._format_cover_letter(
            name=name,
            email=candidate_info.get('email', '[Your Email]'),
            phone=candidate_info.get('phone', '[Your Phone]'),
            job_title=job.get('title', 'the position'),
            company=job.get('company', 'your company'),
            matched_skills=matched_skills,
            job_description=job.get('description', '')
        )
        
        return cover_letter
    
    def _match_skills(self, candidate_skills: List[str], job: Dict) -> List[str]:
        """Find skills that match job requirements"""
        required_skills = job.get('required_skills', [])
        preferred_skills = job.get('preferred_skills', [])
        
        all_job_skills = set([s.lower() for s in required_skills + preferred_skills])
        candidate_skills_lower = set([s.lower() for s in candidate_skills])
        
        matched = list(candidate_skills_lower.intersection(all_job_skills))
        return matched[:5]  # Top 5 matched skills
    
    def _format_cover_letter(self, name: str, email: str, phone: str,
                            job_title: str, company: str, 
                            matched_skills: List[str], 
                            job_description: str) -> str:
        """Format the cover letter template"""
        
        current_date = datetime.now().strftime("%B %d, %Y")
        
        # Create skills paragraph
        if matched_skills:
            skills_text = ', '.join(matched_skills[:3])
            skills_paragraph = f"I have hands-on experience with {skills_text}"
            if len(matched_skills) > 3:
                skills_paragraph += f", among other technologies"
            skills_paragraph += ", which aligns perfectly with your requirements."
        else:
            skills_paragraph = "My diverse skill set and experience align well with the requirements of this role."
        
        cover_letter = f"""
{name}
{email}
{phone}

{current_date}

Hiring Manager
{company}

Dear Hiring Manager,

I am writing to express my strong interest in the {job_title} position at {company}. With my background in technology and proven track record of delivering results, I am confident that I would be a valuable addition to your team.

{skills_paragraph} Throughout my career, I have consistently demonstrated my ability to learn quickly, adapt to new technologies, and contribute to team success.

What particularly attracts me to {company} is your commitment to innovation and excellence. I am excited about the opportunity to contribute to your organization's continued growth and success. I am particularly drawn to this role because it offers the chance to work on challenging projects while continuing to develop my professional skills.

Key strengths I would bring to this position include:

• Strong technical proficiency in modern development practices
• Proven ability to work effectively in team environments
• Excellent problem-solving and analytical skills
• Track record of delivering projects on time and within scope
• Passion for continuous learning and professional development

I am enthusiastic about the possibility of joining {company} and contributing to your team's success. I would welcome the opportunity to discuss how my skills and experience align with your needs in more detail.

Thank you for considering my application. I look forward to the opportunity to discuss this position further.

Sincerely,
{name}
"""
        
        return cover_letter.strip()
    
    def generate_short_version(self, candidate_info: Dict, job: Dict, 
                              matched_skills: List[str]) -> str:
        """Generate a shorter, email-friendly cover letter"""
        
        name = candidate_info.get('name', '[Your Name]')
        if name == 'Not found':
            name = '[Your Name]'
        
        skills_text = ', '.join(matched_skills[:3]) if matched_skills else 'relevant technologies'
        
        short_letter = f"""
Dear Hiring Manager,

I am excited to apply for the {job.get('title', 'position')} role at {job.get('company', 'your company')}. 

With expertise in {skills_text}, I am confident I can contribute effectively to your team. My background includes successfully delivering projects and collaborating with cross-functional teams to achieve business objectives.

I would love the opportunity to discuss how my skills and experience align with your needs.

Best regards,
{name}
{candidate_info.get('email', '')}
{candidate_info.get('phone', '')}
"""
        
        return short_letter.strip()
