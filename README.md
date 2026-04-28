# AI-Based Resume Screening & Job Recommendation System 🤖

## 🎓 ADVANCED FINAL YEAR PROJECT VERSION

A powerful AI-driven application that analyzes resumes, extracts skills using NLP, provides personalized job recommendations using Machine Learning, and includes **User Authentication, Database Integration, Resume Scoring, Cover Letter Generation, and Application Tracking**.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 🆕 ADVANCED FEATURES (NEW!)

### ✅ Version 2.0 Enhancements:
1. **User Authentication** - Register, Login, Multi-user support
2. **Database Integration** - SQLite with SQLAlchemy ORM
3. **Resume Scoring** - 0-100 scoring with detailed feedback
4. **Cover Letter Generator** - Auto-generate personalized cover letters
5. **Application Tracking** - Track all job applications
6. **Dashboard** - View statistics, history, and analytics
7. **Enhanced UI** - Modern, professional design with new pages

**Perfect for Final Year Projects!** 🎓

## 🎯 Features

- **Resume Parsing**: Extract text and contact information from PDF resumes
- **NLP Skill Extraction**: Automatically detect technical and soft skills using spaCy
- **Smart Job Matching**: ML-powered matching using TF-IDF and cosine similarity
- **Skill Gap Analysis**: Identify missing skills and learning recommendations
- **Beautiful UI**: Modern, responsive interface with real-time feedback
- **RESTful API**: JSON API for integration with other systems

## 🛠️ Technologies Used

- **Python 3.8+**: Core programming language
- **Flask**: Web framework
- **spaCy**: Natural Language Processing
- **scikit-learn**: Machine Learning (TF-IDF, cosine similarity)
- **PyPDF2**: PDF text extraction
- **HTML/CSS/JavaScript**: Frontend interface

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

## 🚀 Installation & Setup

### 1. Clone or Download the Project

```bash
cd jasmine
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download spaCy Language Model

```bash
python -m spacy download en_core_web_sm
```

### 5. Run the Application

```bash
python app.py
```

The application will start at `http://localhost:5000`

## 📁 Project Structure

```
jasmine/
│
├── app.py                  # Main Flask application
├── resume_parser.py        # PDF parsing module
├── skill_extractor.py      # NLP skill extraction
├── job_matcher.py          # ML job matching algorithm
├── job_data.py            # Job database
├── requirements.txt        # Python dependencies
│
├── templates/             # HTML templates
│   ├── index.html        # Upload page
│   ├── results.html      # Results page
│   └── about.html        # About page
│
├── static/               # Static files
│   └── style.css        # CSS styles
│
└── uploads/             # Temporary upload folder (auto-created)
```

## 💡 How It Works

1. **Upload**: User uploads a resume in PDF format
2. **Parse**: System extracts text using PyPDF2
3. **Extract**: NLP algorithms identify skills from resume text
4. **Match**: ML algorithms compare skills with job requirements using:
   - Direct skill matching
   - TF-IDF vectorization
   - Cosine similarity calculation
5. **Rank**: Jobs are scored with weighted formula:
   - 60% required skills match
   - 20% preferred skills match
   - 20% TF-IDF similarity
6. **Display**: Results shown with match scores and recommendations

## 🎨 Screenshots

### Upload Page
- Clean, modern interface for resume upload
- Drag-and-drop support
- Real-time file validation

### Results Page
- Candidate information display
- Categorized skills extraction
- Top job recommendations with match scores
- Skill gap analysis
- Missing skills suggestions

## 🔌 API Usage

### Analyze Resume Endpoint

**Endpoint:** `POST /api/analyze`

**Request:**
```bash
curl -X POST http://localhost:5000/api/analyze \
  -F "resume=@path/to/resume.pdf"
```

**Response:**
```json
{
  "candidate_info": {
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "123-456-7890"
  },
  "skills": ["python", "machine learning", "flask", ...],
  "recommendations": [
    {
      "job_title": "Python Developer",
      "company": "Tech Corp",
      "location": "Remote",
      "match_score": 85.5,
      "matched_skills": ["python", "flask", ...],
      "missing_skills": ["docker", ...]
    }
  ]
}
```

## 🎓 Interview Advantages

This project demonstrates:

- ✅ **Real-world Use Case**: ATS and HR technology application
- ✅ **AI/ML Knowledge**: NLP, TF-IDF, similarity algorithms
- ✅ **Full-Stack Skills**: Backend Python, Frontend HTML/CSS/JS
- ✅ **Problem Solving**: Resume parsing, skill extraction challenges
- ✅ **Best Practices**: Clean code, modular architecture, error handling
- ✅ **Scalability**: RESTful API design for integration

## 🔧 Customization

### Add More Jobs

Edit `job_data.py` to add new job listings:

```python
{
    'id': 16,
    'title': 'Your Job Title',
    'company': 'Company Name',
    'location': 'Location',
    'experience': '2-4 years',
    'salary': '$80,000 - $120,000',
    'required_skills': ['skill1', 'skill2'],
    'preferred_skills': ['skill3', 'skill4'],
    'description': 'Job description here'
}
```

### Add More Skills

Edit the `SKILLS_DATABASE` set in `skill_extractor.py`:

```python
SKILLS_DATABASE = {
    'python', 'java', 'your-new-skill', ...
}
```

## 📊 Algorithm Details

### Skill Extraction
- **Keyword Matching**: Regex-based pattern matching
- **NLP Processing**: spaCy for entity recognition
- **Part-of-Speech Tagging**: Identify technical terms

### Job Matching
- **Direct Matching**: Calculate percentage of matched skills
- **TF-IDF Vectorization**: Convert skills to numerical vectors
- **Cosine Similarity**: Measure similarity between candidate and job
- **Weighted Scoring**: Combine multiple metrics for final score

## 🐛 Troubleshooting

### spaCy Model Not Found
```bash
python -m spacy download en_core_web_sm
```

### Port Already in Use
Change port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### PDF Parsing Errors
Ensure PDF is text-based (not scanned image). Use OCR for image-based PDFs.

## 🚀 Future Enhancements

- [ ] Add OCR support for scanned PDFs
- [ ] Integrate with real job APIs (LinkedIn, Indeed)
- [ ] Add user authentication and resume history
- [ ] Implement deep learning models for better skill extraction
- [ ] Add resume scoring and improvement suggestions
- [ ] Support multiple file formats (DOCX, TXT)
- [ ] Add company-specific ATS simulation

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 👨‍💻 Author

Built as a demonstration of AI/ML capabilities in HR technology.

## 🙏 Acknowledgments

- spaCy for NLP capabilities
- scikit-learn for ML algorithms
- Flask for web framework
- All open-source contributors

---

**Made with ❤️ using Python, Flask, and Machine Learning**
