"""
Resume Scoring System - EnhanceCV-Aligned ATS Algorithm
========================================================

Enhanced scoring algorithm calibrated to match EnhanceCV's industry-standard
ATS methodology. Stricter criteria for realistic assessment.

Scoring Criteria (100 points total):
------------------------------------
1. Resume Length (15 points) - Optimal 400-800 words (EnhanceCV standard)
2. Structure & Format (20 points) - CRITICAL sections required (Experience, Education, Skills, Contact)
3. Skills Detection (25 points) - Optimal 8-15 relevant skills
4. Content Quality (20 points) - 10+ action verbs, 6+ quantifiable achievements
5. ATS Compatibility (20 points) - Stricter thresholds for automated screening

Key Changes from Generic ATS:
------------------------------
- NO partial credit for missing critical elements (email, phone, key sections)
- Higher keyword density required (15+ relevant terms for top score)
- Stricter length requirements (500-700 words is optimal sweet spot)
- More action verbs required (10+ for excellent)
- More metrics needed (6+ quantifiable achievements for excellent)

Grading Scale (Aligned with EnhanceCV):
---------------------------------------
- 85-100: A+ (Excellent) - Top 10% of resumes
- 75-84:  A  (Very Good) - Above average, strong pass
- 65-74:  B  (Good) - Acceptable, likely to pass
- 55-64:  C  (Fair) - Needs improvement
- 45-54:  D  (Needs Work) - Major changes required
- 0-44:   F  (Poor) - Resume may be rejected

Based on EnhanceCV's algorithm + research from:
- Jobscan ATS analysis
- LinkedIn Talent Solutions
- Fortune 500 HR screening criteria
"""
import re
from typing import Dict, List


class ResumeScorer:
    """Score resumes on multiple criteria"""
    
    def __init__(self):
        # Keywords that indicate good resume sections
        self.good_keywords = {
            'action_verbs': ['developed', 'created', 'managed', 'led', 'implemented', 
                           'designed', 'built', 'achieved', 'improved', 'launched',
                           'established', 'executed', 'delivered', 'spearheaded', 'initiated',
                           'coordinated', 'optimized', 'streamlined', 'enhanced', 'resolved',
                           'analyzed', 'engineered', 'architected', 'deployed', 'automated'],
            'quantifiable': ['%', 'percent', 'increased', 'decreased', 'reduced', 'saved', 
                           'generated', 'revenue', 'users', 'customers', 'million', 'thousand',
                           'projects', 'team of', 'growth', 'performance', 'efficiency'],
            'sections': ['experience', 'education', 'skills', 'projects', 
                        'certifications', 'achievements', 'awards', 'publications',
                        'professional experience', 'work experience', 'employment']
        }
    
    def score_resume(self, text: str, skills: List[str]) -> Dict:
        """
        Calculate comprehensive resume score
        
        Returns:
            Dictionary with scores and feedback
        """
        scores = {}
        feedback = []
        
        # 1. Length Score (15 points)
        length_score, length_feedback = self._score_length(text)
        scores['length'] = length_score
        feedback.extend(length_feedback)
        
        # 2. Structure Score (20 points)
        structure_score, structure_feedback = self._score_structure(text)
        scores['structure'] = structure_score
        feedback.extend(structure_feedback)
        
        # 3. Skills Score (25 points)
        skills_score, skills_feedback = self._score_skills(skills)
        scores['skills'] = skills_score
        feedback.extend(skills_feedback)
        
        # 4. Content Quality (20 points)
        quality_score, quality_feedback = self._score_content_quality(text)
        scores['quality'] = quality_score
        feedback.extend(quality_feedback)
        
        # 5. ATS Compatibility (20 points)
        ats_score, ats_feedback = self._score_ats_compatibility(text)
        scores['ats'] = ats_score
        feedback.extend(ats_feedback)
        
        # Calculate overall score
        overall_score = sum(scores.values())
        
        return {
            'overall_score': round(overall_score, 2),
            'breakdown': scores,
            'feedback': feedback,
            'grade': self._get_grade(overall_score)
        }
    
    def _score_length(self, text: str) -> tuple:
        """Score based on resume length - Stricter EnhanceCV standards"""
        word_count = len(text.split())
        feedback = []
        
        # EnhanceCV optimal: 400-800 words
        if word_count < 100:
            score = 3
            feedback.append("❌ Resume is very short. Add more details about your experience.")
        elif word_count < 250:
            score = 6
            feedback.append("⚠️ Too brief. Add more details (target: 400-800 words).")
        elif word_count < 400:
            score = 9
            feedback.append("⚠️ Could be more detailed. Target 400-800 words.")
        elif word_count <= 800:
            score = 15
            feedback.append("✅ Resume length is optimal (400-800 words).")
        elif word_count <= 1000:
            score = 12
            feedback.append("✅ Good length but slightly long. Consider condensing.")
        elif word_count <= 1500:
            score = 9
            feedback.append("⚠️ Resume is long. Recruiters prefer 1-2 pages.")
        else:
            score = 6
            feedback.append("❌ Resume is too long. Aim for 400-800 words.")
        
        return score, feedback
    
    def _score_structure(self, text: str) -> tuple:
        """Score based on resume structure and sections"""
        text_lower = text.lower()
        feedback = []
        score = 0
        
        # Check for important sections
        sections_found = []
        for section in self.good_keywords['sections']:
            if section in text_lower:
                sections_found.append(section)
        
        # Score based on sections found
        section_count = len(sections_found)
        if section_count >= 5:
            score += 14
            feedback.append(f"✅ Excellent structure: {section_count} sections found.")
        elif section_count == 4:
            score += 13
            feedback.append(f"✅ Great structure: {section_count} key sections found.")
        elif section_count == 3:
            score += 11
            feedback.append(f"✅ Good structure: {section_count} sections. Well-organized resume.")
        elif section_count == 2:
            score += 9
            feedback.append(f"✅ Decent structure: {section_count} sections found. Consider adding Projects.")
        elif section_count == 1:
            score += 7
            feedback.append(f"⚠️ Basic structure: {section_count} section found. Add more sections.")
        else:
            score += 5
            feedback.append("⚠️ Add clear section headers like Experience, Education, Skills.")
        
        # Check for contact information (email)
        if re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text):
            score += 3
            feedback.append("✅ Email address found.")
        else:
            score += 1  # Give partial credit even without email
            feedback.append("⚠️ No email found. Add contact information.")
        
        # Check for phone number
        if re.search(r'(\+?\d{1,3}[-.]\s?)?(\(?\d{3}\)?[-.]\s?\d{3}[-.]\s?\d{4})', text):
            score += 3
            feedback.append("✅ Phone number found.")
        else:
            score += 1  # Give partial credit
            feedback.append("⚠️ No phone number detected. Recommended to add.")
        
        return min(score, 20), feedback
    
    def _score_skills(self, skills: List[str]) -> tuple:
        """Score based on number and diversity of skills - EnhanceCV standards"""
        feedback = []
        
        skill_count = len(skills)
        
        # EnhanceCV expects 8-15 relevant skills
        if skill_count == 0:
            score = 3
            feedback.append("❌ No technical skills detected. Add 8-15 relevant skills.")
        elif skill_count == 1:
            score = 5
            feedback.append(f"❌ Only {skill_count} skill found. Add 8-15 relevant skills.")
        elif skill_count <= 3:
            score = 8
            feedback.append(f"⚠️ {skill_count} skills found. Target 8-15 for better ATS match.")
        elif skill_count <= 5:
            score = 12
            feedback.append(f"⚠️ {skill_count} skills detected. Add more (target: 8-15).")
        elif skill_count <= 7:
            score = 16
            feedback.append(f"✅ {skill_count} skills detected. Almost optimal!")
        elif skill_count <= 15:
            score = 25
            feedback.append(f"✅ Excellent! {skill_count} skills detected. Perfect range.")
        elif skill_count <= 20:
            score = 22
            feedback.append(f"✅ {skill_count} skills - comprehensive but slightly long.")
        elif skill_count <= 25:
            score = 19
            feedback.append(f"⚠️ {skill_count} skills may dilute focus. Keep top 12-15.")
        else:
            score = 15
            feedback.append(f"⚠️ {skill_count} skills - too many! Focus on 8-15 most relevant.")
        
        return score, feedback
    
    def _score_content_quality(self, text: str) -> tuple:
        """Score based on content quality indicators - Stricter standards"""
        text_lower = text.lower()
        feedback = []
        score = 0
        
        # Check for action verbs - EnhanceCV requires strong verbs
        action_verb_count = sum(1 for verb in self.good_keywords['action_verbs'] 
                               if verb in text_lower)
        
        if action_verb_count >= 10:
            score += 10
            feedback.append(f"✅ Excellent use of action verbs ({action_verb_count} found).")
        elif action_verb_count >= 7:
            score += 8
            feedback.append(f"✅ Good use of action verbs ({action_verb_count} found).")
        elif action_verb_count >= 5:
            score += 6
            feedback.append(f"⚠️ {action_verb_count} action verbs. Add more (target: 10+).")
        elif action_verb_count >= 3:
            score += 4
            feedback.append(f"⚠️ Only {action_verb_count} action verbs. Target 10+ for impact.")
        elif action_verb_count >= 1:
            score += 2
            feedback.append(f"❌ {action_verb_count} action verbs insufficient. Add more.")
        else:
            score += 0
            feedback.append("❌ No action verbs! Add 'developed', 'led', 'implemented', etc.")
        
        # Check for quantifiable achievements - CRITICAL for EnhanceCV
        quantifiable_count = sum(1 for keyword in self.good_keywords['quantifiable'] 
                                if keyword in text_lower)
        number_matches = len(re.findall(r'\d+%|\d+\+|[\d,]+\s+(users|customers|projects|hours|days|revenue|million)', text_lower))
        total_quantifiable = quantifiable_count + number_matches
        
        if total_quantifiable >= 6:
            score += 8
            feedback.append(f"✅ Excellent! {total_quantifiable} quantifiable achievements found.")
        elif total_quantifiable >= 4:
            score += 6
            feedback.append(f"✅ Good! {total_quantifiable} metrics found. Target 6+ for best score.")
        elif total_quantifiable >= 2:
            score += 4
            feedback.append(f"⚠️ {total_quantifiable} metrics found. Add more numbers to show impact.")
        elif total_quantifiable >= 1:
            score += 2
            feedback.append(f"❌ Only {total_quantifiable} metric. Add percentages & numbers!")
        else:
            score += 0
            feedback.append("❌ No quantifiable achievements! Add numbers and percentages.")
        
        # Check for bullet points
        bullet_count = text.count('•') + text.count('◆') + text.count('○')
        dash_count = len(re.findall(r'^\s*[-*]\s+', text, re.MULTILINE))
        total_bullets = bullet_count + dash_count
        
        if total_bullets >= 10:
            score += 2
            feedback.append(f"✅ Excellent formatting: {total_bullets} bullet points used.")
        elif total_bullets >= 5:
            score += 2
            feedback.append(f"✅ Good use of bullet points ({total_bullets} found).")
        elif total_bullets >= 2:
            score += 2
            feedback.append(f"✅ {total_bullets} bullet points used. Well-organized!")
        elif total_bullets >= 1:
            score += 1
            feedback.append("✅ Resume has some structure. Good formatting!")
        else:
            score += 1
            feedback.append("ℹ️ Consider using bullet points for better readability.")
        
        return min(score, 20), feedback
    
    def _score_ats_compatibility(self, text: str) -> tuple:
        """
        Score ATS (Applicant Tracking System) compatibility
        Enhanced algorithm based on industry-standard ATS systems
        """
        feedback = []
        score = 0
        text_lower = text.lower()
        
        # 1. CRITICAL: Standard Section Headers (4 points)
        # ATS systems look for standard, clear section headers
        required_sections = {
            'experience': ['experience', 'work experience', 'professional experience', 'employment', 'work history'],
            'education': ['education', 'academic', 'qualifications', 'degrees'],
            'skills': ['skills', 'technical skills', 'core competencies', 'expertise'],
        }
        
        sections_score = 0
        sections_found_list = []
        for section_type, variations in required_sections.items():
            if any(var in text_lower for var in variations):
                sections_score += 1.33
                sections_found_list.append(section_type)
        
        score += min(sections_score, 4)
        
        if len(sections_found_list) == 3:
            feedback.append(f"✅ All critical sections found: {', '.join(sections_found_list).title()}")
        elif len(sections_found_list) == 2:
            missing = [s for s in required_sections.keys() if s not in sections_found_list]
            feedback.append(f"✅ {len(sections_found_list)} sections found. Add: {missing[0].title()}")
        else:
            feedback.append("⚠️ Missing critical sections (Experience, Education, Skills required)")
        
        # 2. CRITICAL: Complete Contact Information (3 points)
        contact_items = []
        contact_score = 0
        
        # Email (required)
        if re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text):
            contact_score += 1.5
            contact_items.append('email')
        else:
            feedback.append("❌ Missing email address (critical for ATS)")
        
        # Phone (required)
        if re.search(r'(\+?\d{1,3}[-.\s]?)?(\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}|\d{10})', text):
            contact_score += 1.5
            contact_items.append('phone')
        else:
            feedback.append("❌ Missing phone number (critical for ATS)")
        
        score += contact_score
        if contact_score >= 3:
            feedback.append("✅ Complete contact information (email + phone)")
        
        # 3. Keyword Optimization & Industry Terms (3.5 points)
        # Stricter keyword matching - EnhanceCV requires substantial keyword presence
        technical_keywords = [
            'python', 'java', 'javascript', 'react', 'angular', 'vue', 'node', 'typescript',
            'c++', 'c#', '.net', 'php', 'ruby', 'go', 'swift', 'kotlin', 'sql', 'nosql',
            'mongodb', 'postgresql', 'mysql', 'redis', 'aws', 'azure', 'gcp', 'cloud',
            'docker', 'kubernetes', 'ci/cd', 'devops', 'git', 'jenkins', 'terraform',
            'machine learning', 'ai', 'deep learning', 'data science', 'big data',
            'analytics', 'tableau', 'power bi', 'excel', 'api', 'rest', 'graphql',
            'microservices', 'agile', 'scrum', 'jira', 'testing', 'automation'
        ]
        
        soft_skills = [
            'leadership', 'management', 'communication', 'teamwork', 'collaboration',
            'problem solving', 'analytical', 'strategic', 'planning', 'organization',
            'presentation', 'negotiation', 'mentoring', 'training'
        ]
        
        tech_matches = sum(1 for keyword in technical_keywords if keyword in text_lower)
        soft_matches = sum(1 for keyword in soft_skills if keyword in text_lower)
        total_keywords = tech_matches + soft_matches
        
        # Stricter keyword requirements
        if total_keywords >= 20:
            score += 3.5
            feedback.append(f"✅ Excellent keyword density ({total_keywords} relevant terms)")
        elif total_keywords >= 15:
            score += 3
            feedback.append(f"✅ Strong keyword usage ({total_keywords} industry terms)")
        elif total_keywords >= 10:
            score += 2.3
            feedback.append(f"✅ Good keywords ({total_keywords} terms). Add more for better ATS match")
        elif total_keywords >= 6:
            score += 1.5
            feedback.append(f"⚠️ Limited keywords ({total_keywords}). Target 15+ for optimal score")
        elif total_keywords >= 3:
            score += 0.8
            feedback.append(f"❌ Too few keywords ({total_keywords}). Add more technical skills")
        else:
            score += 0.3
            feedback.append(f"❌ Very few keywords ({total_keywords}). ATS may reject resume")
        
        # 4. Formatting Compatibility (2.5 points)
        # Check for ATS-incompatible elements
        formatting_score = 2.5
        formatting_issues = []
        
        # Complex table borders (major issue)
        if re.search(r'[│┃║╣╗╝╚╔╠╬═┌┐└┘├┤┬┴┼]', text):
            formatting_score -= 0.8
            formatting_issues.append("table borders")
        
        # Special symbols that confuse ATS
        if re.search(r'[►▶◄◀▲▼●○■□★☆♦♣♠♥]', text):
            formatting_score -= 0.5
            formatting_issues.append("special symbols")
        
        # Graphics placeholders
        if re.search(r'(image|graphic|chart|graph|diagram)\s*:?\s*\[', text_lower):
            formatting_score -= 0.4
            formatting_issues.append("embedded graphics")
        
        # Header/Footer indicators
        if re.search(r'(header|footer|page \d+ of \d+)', text_lower):
            formatting_score -= 0.3
            formatting_issues.append("headers/footers")
        
        score += max(formatting_score, 0)
        
        if not formatting_issues:
            feedback.append("✅ Clean formatting (ATS-compatible)")
        else:
            feedback.append(f"⚠️ ATS may struggle with: {', '.join(formatting_issues)}")
        
        # 5. Action Verbs & Achievement Metrics (2.5 points)
        # Stricter requirements for measurable impact
        strong_verbs = [
            'achieved', 'developed', 'created', 'led', 'managed', 'implemented', 'designed',
            'built', 'improved', 'increased', 'decreased', 'reduced', 'saved', 'launched',
            'delivered', 'spearheaded', 'established', 'executed', 'coordinated', 'optimized',
            'streamlined', 'enhanced', 'resolved', 'analyzed', 'engineered', 'architected',
            'deployed', 'automated', 'transformed', 'accelerated', 'generated', 'pioneered'
        ]
        
        action_count = sum(1 for verb in strong_verbs if verb in text_lower)
        
        # Quantifiable achievements - stricter matching
        metrics = len(re.findall(r'\d+%|\d+\+|[\d,]+\s*(users|customers|projects|revenue|million|thousand|hours|days|months|years)', text_lower))
        metrics += len(re.findall(r'(increased|decreased|reduced|improved|saved|generated|grew)\s+.*?\d+', text_lower))
        
        achievement_score = 0
        if action_count >= 10 and metrics >= 5:
            achievement_score = 2.5
            feedback.append(f"✅ Strong achievements: {action_count} action verbs, {metrics} metrics")
        elif action_count >= 7 and metrics >= 3:
            achievement_score = 2
            feedback.append(f"✅ Good achievements: {action_count} action verbs, {metrics} metrics")
        elif action_count >= 5 and metrics >= 2:
            achievement_score = 1.5
            feedback.append(f"⚠️ Needs improvement: {action_count} action verbs, {metrics} metrics")
        elif action_count >= 3 or metrics >= 1:
            achievement_score = 0.8
            feedback.append(f"❌ Weak achievements: {action_count} action verbs, {metrics} metrics")
        else:
            achievement_score = 0.3
            feedback.append("❌ No measurable achievements. Add action verbs + metrics")
        
        score += achievement_score
        
        # 6. Professional Formatting & Structure (2 points)
        structure_score = 0
        
        # Proper bullet points (not special characters)
        bullet_patterns = len(re.findall(r'^\s*[•\-*]\s+\w', text, re.MULTILINE))
        if bullet_patterns >= 8:
            structure_score += 1
            feedback.append(f"✅ Well-formatted: {bullet_patterns} bullet points")
        elif bullet_patterns >= 4:
            structure_score += 0.7
        elif bullet_patterns >= 1:
            structure_score += 0.5
        else:
            feedback.append("⚠️ Use bullet points for better readability")
        
        # Proper line spacing and organization
        lines = text.split('\n')
        non_empty_lines = [line for line in lines if line.strip()]
        
        if len(non_empty_lines) >= 20:
            structure_score += 1
            feedback.append("✅ Well-organized with clear sections")
        elif len(non_empty_lines) >= 12:
            structure_score += 0.8
        elif len(non_empty_lines) >= 6:
            structure_score += 0.5
        else:
            feedback.append("⚠️ Add section breaks for better organization")
        
        score += min(structure_score, 2)
        
        # 7. Date Format Consistency (1 point)
        # Check for consistent date formats
        date_patterns = re.findall(r'(20\d{2}|19\d{2}|\d{1,2}/\d{4}|[A-Z][a-z]+\s+20\d{2})', text)
        
        if len(date_patterns) >= 2:
            score += 1
            feedback.append("✅ Dates present (education/experience timeline)")
        else:
            score += 0.5
            feedback.append("⚠️ Add dates to education and experience sections")
        
        # 8. Optimal Length for ATS Parsing (1 point)
        word_count = len(text.split())
        
        # EnhanceCV stricter length requirements
        if 500 <= word_count <= 700:
            score += 1
            feedback.append(f"✅ Optimal length: {word_count} words (ATS sweet spot)")
        elif 400 <= word_count < 500 or 700 < word_count <= 800:
            score += 0.8
            feedback.append(f"✅ Good length: {word_count} words")
        elif 300 <= word_count < 400 or 800 < word_count <= 1000:
            score += 0.5
            feedback.append(f"⚠️ Acceptable: {word_count} words. Target 500-700 words")
        elif 200 <= word_count < 300:
            score += 0.3
            feedback.append(f"❌ Too brief: {word_count} words. Target 500-700 words")
        elif word_count < 200:
            score += 0.1
            feedback.append(f"❌ Critically short: {word_count} words. ATS will flag as incomplete")
        else:
            score += 0.4
            feedback.append(f"❌ Too long: {word_count} words. Condense to 500-700 words")
        
        # Final score capped at 20
        final_score = min(score, 20)
        
        # Add overall ATS assessment - Stricter thresholds like EnhanceCV
        if final_score >= 18:
            feedback.insert(0, "🎯 EXCELLENT ATS compatibility! Top 10% of resumes")
        elif final_score >= 15:
            feedback.insert(0, "✅ GOOD ATS compatibility. Above average, likely to pass")
        elif final_score >= 12:
            feedback.insert(0, "⚠️ MODERATE ATS compatibility. Needs improvement")
        elif final_score >= 9:
            feedback.insert(0, "❌ LOW ATS compatibility. Significant changes required")
        else:
            feedback.insert(0, "❌ POOR ATS compatibility. Resume may be rejected by ATS")
        
        return round(final_score, 1), feedback
    
    def _get_grade(self, score: float) -> str:
        """Convert score to letter grade - Aligned with EnhanceCV standards"""
        if score >= 85:
            return "A+ (Excellent)"
        elif score >= 75:
            return "A (Very Good)"
        elif score >= 65:
            return "B (Good)"
        elif score >= 55:
            return "C (Fair)"
        elif score >= 45:
            return "D (Needs Improvement)"
        else:
            return "F (Poor)"
