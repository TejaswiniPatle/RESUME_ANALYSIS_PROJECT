"""
Job Matcher Module
Matches candidate skills with job requirements using ML techniques
Enhanced with skill synonyms, fuzzy matching, and intelligent scoring
"""
from typing import List, Dict, Tuple, Set
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from job_data import get_all_jobs


class JobMatcher:
    """Match candidate skills with job requirements with enhanced AI matching"""
    
    # Skill synonyms and related technologies
    SKILL_SYNONYMS = {
        'javascript': ['js', 'ecmascript', 'es6', 'es2015'],
        'typescript': ['ts'],
        'python': ['py'],
        'node.js': ['nodejs', 'node'],
        'react': ['reactjs', 'react.js'],
        'vue': ['vue.js', 'vuejs'],
        'angular': ['angularjs', 'angular.js'],
        'mongodb': ['mongo'],
        'postgresql': ['postgres', 'psql'],
        'mysql': ['my sql'],
        'docker': ['containerization'],
        'kubernetes': ['k8s', 'container orchestration'],
        'ci/cd': ['continuous integration', 'continuous deployment', 'cicd'],
        'aws': ['amazon web services'],
        'gcp': ['google cloud platform', 'google cloud'],
        'azure': ['microsoft azure'],
        'machine learning': ['ml'],
        'deep learning': ['dl', 'neural networks'],
        'artificial intelligence': ['ai'],
        'natural language processing': ['nlp'],
    }
    
    # Related skill groups (if candidate has one, likely knows related ones)
    RELATED_SKILLS = {
        'react': ['javascript', 'html', 'css', 'jsx'],
        'angular': ['typescript', 'javascript', 'html', 'css'],
        'vue': ['javascript', 'html', 'css'],
        'django': ['python'],
        'flask': ['python'],
        'express': ['node.js', 'javascript'],
        'tensorflow': ['python', 'machine learning', 'deep learning'],
        'pytorch': ['python', 'machine learning', 'deep learning'],
        'docker': ['linux', 'devops'],
        'kubernetes': ['docker', 'linux', 'devops'],
        'aws': ['cloud architecture', 'devops'],
        'azure': ['cloud architecture', 'devops'],
        'gcp': ['cloud architecture', 'devops'],
    }
    
    def __init__(self):
        self.jobs = get_all_jobs()
        self._build_skill_index()
        self._build_skill_index()
    
    def _build_skill_index(self):
        """Build reverse index for faster skill matching"""
        self.skill_to_jobs = {}
        for job in self.jobs:
            for skill in job['required_skills'] + job['preferred_skills']:
                skill_lower = skill.lower()
                if skill_lower not in self.skill_to_jobs:
                    self.skill_to_jobs[skill_lower] = []
                self.skill_to_jobs[skill_lower].append(job['id'])
    
    def _normalize_skill(self, skill: str) -> Set[str]:
        """
        Normalize skill and return all possible variations
        
        Args:
            skill: Original skill name
            
        Returns:
            Set of normalized skill variations
        """
        skill_lower = skill.lower().strip()
        variations = {skill_lower}
        
        # Add synonyms
        for main_skill, synonyms in self.SKILL_SYNONYMS.items():
            if skill_lower in synonyms or skill_lower == main_skill:
                variations.add(main_skill)
                variations.update(synonyms)
        
        return variations
    
    def _get_related_skills(self, skill: str) -> Set[str]:
        """Get related skills for a given skill"""
        skill_lower = skill.lower()
        related = set()
        
        if skill_lower in self.RELATED_SKILLS:
            related.update(self.RELATED_SKILLS[skill_lower])
        
        return related
    
    def calculate_skill_match(self, candidate_skills: List[str], job_skills: List[str]) -> float:
        """
        Calculate percentage match between candidate skills and job requirements
        Now with fuzzy matching and synonym detection
        
        Args:
            candidate_skills: List of candidate's skills
            job_skills: List of job's required skills
            
        Returns:
            Match percentage (0-100)
        """
        if not job_skills:
            return 0.0
        
        # Normalize all candidate skills
        normalized_candidate = set()
        for skill in candidate_skills:
            normalized_candidate.update(self._normalize_skill(skill))
        
        # Count matches with normalization
        matched_count = 0
        for job_skill in job_skills:
            job_variations = self._normalize_skill(job_skill)
            if normalized_candidate.intersection(job_variations):
                matched_count += 1
            else:
                # Check for related skills (partial credit)
                related = self._get_related_skills(job_skill)
                if normalized_candidate.intersection(related):
                    matched_count += 0.5  # Half credit for related skills
        
        match_percentage = (matched_count / len(job_skills)) * 100
        return round(match_percentage, 2)
    
    def get_matched_and_missing_skills(self, candidate_skills: List[str], 
                                       job_skills: List[str]) -> Tuple[List[str], List[str]]:
        """
        Get matched and missing skills with fuzzy matching
        
        Args:
            candidate_skills: Candidate's skills
            job_skills: Job's required skills
            
        Returns:
            Tuple of (matched_skills, missing_skills)
        """
        # Normalize candidate skills
        normalized_candidate = {}
        for skill in candidate_skills:
            skill_lower = skill.lower()
            for variation in self._normalize_skill(skill):
                normalized_candidate[variation] = skill_lower
        
        matched = []
        missing = []
        
        for job_skill in job_skills:
            job_variations = self._normalize_skill(job_skill)
            found = False
            
            # Check for exact or synonym match
            for variation in job_variations:
                if variation in normalized_candidate:
                    matched.append(job_skill)
                    found = True
                    break
            
            if not found:
                # Check for related skills
                related = self._get_related_skills(job_skill)
                if any(r in normalized_candidate for r in related):
                    matched.append(f"{job_skill} (related)")
                    found = True
            
            if not found:
                missing.append(job_skill)
        
        return matched, missing
    
    def calculate_tfidf_similarity(self, candidate_skills: List[str], 
                                   job: Dict) -> float:
        """
        Calculate similarity using TF-IDF vectorization
        
        Args:
            candidate_skills: Candidate's skills
            job: Job dictionary
            
        Returns:
            Similarity score (0-1)
        """
        # Combine required and preferred skills
        job_skills = job['required_skills'] + job['preferred_skills']
        
        # Create text documents
        candidate_text = ' '.join(candidate_skills)
        job_text = ' '.join(job_skills)
        
        if not candidate_text or not job_text:
            return 0.0
        
        # Vectorize and calculate similarity
        vectorizer = TfidfVectorizer()
        try:
            tfidf_matrix = vectorizer.fit_transform([candidate_text, job_text])
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            return round(similarity * 100, 2)
        except:
            return 0.0
    
    def recommend_jobs(self, candidate_skills: List[str], top_n: int = 10, jobs: List[Dict] = None) -> List[Dict]:
        """
        Recommend top matching jobs for candidate with enhanced AI matching
        
        Args:
            candidate_skills: List of candidate's skills
            top_n: Number of top jobs to return
            jobs: Optional list of jobs to filter
            
        Returns:
            List of job recommendations with detailed match scores and analysis
        """
        if not candidate_skills:
            return []
        
        if jobs is None:
            jobs = self.jobs
        
        recommendations = []
        
        for job in jobs:
            # Calculate match with required skills (most important)
            required_match = self.calculate_skill_match(
                candidate_skills, 
                job['required_skills']
            )
            
            # Calculate match with preferred skills
            preferred_match = self.calculate_skill_match(
                candidate_skills, 
                job['preferred_skills']
            )
            
            # Calculate TF-IDF similarity for semantic matching
            tfidf_score = self.calculate_tfidf_similarity(candidate_skills, job)
            
            # Get matched and missing skills with detailed analysis
            matched_required, missing_required = self.get_matched_and_missing_skills(
                candidate_skills, 
                job['required_skills']
            )
            
            matched_preferred, missing_preferred = self.get_matched_and_missing_skills(
                candidate_skills, 
                job['preferred_skills']
            )
            
            # Enhanced scoring algorithm
            # 70% required skills (critical), 15% preferred skills, 15% semantic similarity
            overall_score = (
                required_match * 0.70 + 
                preferred_match * 0.15 + 
                tfidf_score * 0.15
            )
            
            # Bonus points for having all required skills
            if required_match == 100:
                overall_score = min(100, overall_score + 5)
            
            # Calculate fit level
            fit_level = self._calculate_fit_level(required_match, preferred_match)
            
            # Calculate confidence score
            confidence = self._calculate_confidence(
                len(matched_required),
                len(missing_required),
                len(matched_preferred)
            )
            
            recommendations.append({
                'job': job,
                'overall_score': round(overall_score, 2),
                'required_match': required_match,
                'preferred_match': preferred_match,
                'tfidf_score': tfidf_score,
                'matched_required_skills': matched_required,
                'missing_required_skills': missing_required,
                'matched_preferred_skills': matched_preferred,
                'missing_preferred_skills': missing_preferred,
                'fit_level': fit_level,
                'confidence': confidence,
                'recommendation_reason': self._generate_recommendation_reason(
                    required_match, preferred_match, len(matched_required), len(matched_preferred)
                )
            })
        
        # Sort by overall score (descending)
        recommendations.sort(key=lambda x: x['overall_score'], reverse=True)
        
        # Filter out very low matches (less than 5% required skills)
        # Lower threshold to show more recommendations
        recommendations = [r for r in recommendations if r['required_match'] >= 5]
        
        return recommendations[:top_n]
    
    def _calculate_fit_level(self, required_match: float, preferred_match: float) -> str:
        """Determine fit level based on skill matches"""
        if required_match >= 80 and preferred_match >= 60:
            return "Excellent Fit"
        elif required_match >= 70 and preferred_match >= 40:
            return "Strong Fit"
        elif required_match >= 50:
            return "Good Fit"
        elif required_match >= 30:
            return "Moderate Fit"
        else:
            return "Limited Fit"
    
    def _calculate_confidence(self, matched_req: int, missing_req: int, matched_pref: int) -> str:
        """Calculate recommendation confidence"""
        total_req = matched_req + missing_req
        if total_req == 0:
            return "Low"
        
        match_ratio = matched_req / total_req
        
        if match_ratio >= 0.8 and matched_pref >= 2:
            return "Very High"
        elif match_ratio >= 0.6:
            return "High"
        elif match_ratio >= 0.4:
            return "Medium"
        else:
            return "Low"
    
    def _generate_recommendation_reason(self, required_match: float, preferred_match: float, 
                                       matched_req_count: int, matched_pref_count: int) -> str:
        """Generate human-readable recommendation reason"""
        reasons = []
        
        if required_match >= 80:
            reasons.append(f"Strong match on required skills ({required_match}%)"  )
        elif required_match >= 50:
            reasons.append(f"Good match on required skills ({required_match}%)")
        
        if matched_pref_count > 0:
            reasons.append(f"Matches {matched_pref_count} preferred skill(s)")
        
        if not reasons:
            reasons.append(f"{matched_req_count} matching skill(s) found")
        
        return "; ".join(reasons)
    
    def get_skill_gap_analysis(self, candidate_skills: List[str]) -> Dict:
        """
        Analyze skill gaps across all jobs
        
        Args:
            candidate_skills: Candidate's skills
            
        Returns:
            Dictionary with skill gap analysis
        """
        all_required_skills = set()
        all_preferred_skills = set()
        
        for job in self.jobs:
            all_required_skills.update([s.lower() for s in job['required_skills']])
            all_preferred_skills.update([s.lower() for s in job['preferred_skills']])
        
        candidate_skills_set = set([s.lower() for s in candidate_skills])
        
        missing_required = list(all_required_skills.difference(candidate_skills_set))
        missing_preferred = list(all_preferred_skills.difference(candidate_skills_set))
        
        # Find most common missing skills
        skill_frequency = {}
        for job in self.jobs:
            for skill in job['required_skills']:
                skill_lower = skill.lower()
                if skill_lower not in candidate_skills_set:
                    skill_frequency[skill_lower] = skill_frequency.get(skill_lower, 0) + 1
        
        # Sort by frequency
        top_missing_skills = sorted(
            skill_frequency.items(), 
            key=lambda x: x[1], 
            reverse=True
        )[:10]
        
        return {
            'total_missing_required': len(missing_required),
            'total_missing_preferred': len(missing_preferred),
            'top_missing_skills': [skill for skill, freq in top_missing_skills],
            'skill_frequency': dict(top_missing_skills)
        }
