"""
Resume Parser Module
Extracts text content and key information from PDF resumes
Enhanced with experience detection, education parsing, and better extraction
"""
import PyPDF2
import re
from typing import Dict, List, Optional


class ResumeParser:
    """Parse resume PDF files and extract text content"""
    
    def __init__(self):
        pass
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """
        Extract text from PDF file
        
        Args:
            pdf_path: Path to PDF file
            
        Returns:
            Extracted text as string
        """
        try:
            text = ""
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
            return text
        except Exception as e:
            raise Exception(f"Error parsing PDF: {str(e)}")
    
    def extract_email(self, text: str) -> str:
        """Extract email from resume text"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        match = re.search(email_pattern, text)
        return match.group(0) if match else "Not found"
    
    def extract_phone(self, text: str) -> str:
        """Extract phone number from resume text"""
        phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        match = re.search(phone_pattern, text)
        return match.group(0) if match else "Not found"
    
    def extract_name(self, text: str) -> str:
        """Extract name (first non-empty line or pattern matching)"""
        lines = text.split('\n')
        
        # Try to find name in first few lines
        for line in lines[:5]:
            line = line.strip()
            # Name should be 2-50 chars, not all caps, not email/phone
            if 2 < len(line) < 50 and not re.search(r'[@\d]', line):
                # Avoid common header words
                if not re.search(r'resume|cv|curriculum|vitae', line, re.I):
                    return line
        
        return "Not found"
    
    def extract_experience_years(self, text: str) -> Optional[int]:
        """
        Extract years of experience from resume
        
        Returns:
            Estimated years of experience or None
        """
        # Pattern for explicit experience mentions
        exp_patterns = [
            r'(\d+)\+?\s*years?\s+(?:of\s+)?experience',
            r'experience[:\s]+(\d+)\+?\s*years?',
            r'(\d+)\+?\s*yrs?\s+(?:of\s+)?experience',
        ]
        
        for pattern in exp_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return int(match.group(1))
        
        # Try to extract from work history dates
        # Look for date ranges like "2018-2023" or "Jan 2018 - Present"
        date_patterns = [
            r'(\d{4})\s*[-–]\s*(?:present|current|\d{4})',
            r'(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\s+\d{4}\s*[-–]\s*(?:present|current|\w+\s+\d{4})',
        ]
        
        years_found = []
        for pattern in date_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                try:
                    if match.isdigit():
                        years_found.append(int(match))
                except:
                    pass
        
        if years_found:
            from datetime import datetime
            current_year = datetime.now().year
            # Calculate approximate experience from earliest job
            min_year = min(years_found)
            estimated_exp = current_year - min_year
            return min(estimated_exp, 50)  # Cap at 50 years
        
        return None
    
    def extract_education(self, text: str) -> List[str]:
        """
        Extract education qualifications
        
        Returns:
            List of degrees/qualifications found
        """
        degrees = []
        
        # Common degree patterns
        degree_patterns = [
            r"\b(phd|ph\.d\.|doctorate)\b",
            r"\b(master(?:'s)?|m\.s\.|m\.sc\.|mba|m\.tech|m\.e\.)\b",
            r"\b(bachelor(?:'s)?|b\.s\.|b\.sc\.|b\.tech|b\.e\.|bba)\b",
            r"\b(associate(?:'s)?|a\.s\.|diploma)\b",
            r"\b(high school|secondary|12th|ssc|hsc)\b"
        ]
        
        text_lower = text.lower()
        for pattern in degree_patterns:
            if re.search(pattern, text_lower, re.IGNORECASE):
                match = re.search(pattern, text_lower, re.IGNORECASE)
                if match:
                    degrees.append(match.group(0))
        
        return list(set(degrees))  # Remove duplicates
    
    def parse_resume(self, pdf_path: str) -> Dict:
        """
        Parse complete resume and extract all information
        
        Args:
            pdf_path: Path to PDF file
            
        Returns:
            Dictionary with extracted information including experience and education
        """
        text = self.extract_text_from_pdf(pdf_path)
        
        # Extract all information
        experience_years = self.extract_experience_years(text)
        education = self.extract_education(text)
        
        return {
            'raw_text': text,
            'name': self.extract_name(text),
            'email': self.extract_email(text),
            'phone': self.extract_phone(text),
            'experience_years': experience_years,
            'education': education,
            'word_count': len(text.split())
        }
