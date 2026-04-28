# 🚀 DEPLOYMENT GUIDE - AI Resume Screening System

## Complete Backend & Deployment Guide

### ✅ What We've Built:

#### 1. **Complete Backend Features**
- ✅ User Authentication (Register/Login/Logout)
- ✅ Admin Panel (Manage Jobs, Users, Applications)
- ✅ Advanced API Endpoints (Jobs, Resumes, Skills)
- ✅ Email Notifications
- ✅ Analytics & Reports
- ✅ Resume Analysis & Scoring
- ✅ Job Matching Algorithm
- ✅ Cover Letter Generation
- ✅ Application Tracking

#### 2. **Production-Ready Setup**
- ✅ Environment Configuration
- ✅ Database Models
- ✅ Security Settings
- ✅ Error Handling
- ✅ Production Server Config

---

## 📋 DEPLOYMENT OPTIONS

### **Option 1: Render.com (RECOMMENDED - Free)**

Render is free, easy, and supports Python apps with PostgreSQL.

#### Steps:

1. **Create a Render Account**
   - Go to https://render.com
   - Sign up for free

2. **Prepare Your Code**
   ```bash
   # Create a GitHub repository (if not already)
   git init
   git add .
   git commit -m "Ready for deployment"
   git remote add origin <your-github-url>
   git push -u origin main
   ```

3. **Create PostgreSQL Database on Render**
   - Go to Render Dashboard
   - Click "New +" → "PostgreSQL"
   - Name: `resume-screening-db`
   - Select Free tier
   - Click "Create Database"
   - Copy the "Internal Database URL"

4. **Create Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Settings:
     - **Name:** `ai-resume-screening`
     - **Environment:** Python 3
     - **Build Command:** `pip install -r requirements.txt && python -m spacy download en_core_web_sm`
     - **Start Command:** `gunicorn app_advanced:app`
     - **Instance Type:** Free

5. **Set Environment Variables**
   - In Render Dashboard → Environment
   - Add these variables:
   ```
   SECRET_KEY=<generate-a-random-secret-key>
   DATABASE_URL=<paste-database-url-from-step-3>
   FLASK_ENV=production
   APP_URL=https://ai-resume-screening.onrender.com
   MAIL_SERVER=smtp.gmail.com
   MAIL_PORT=587
   MAIL_USERNAME=<your-email@gmail.com>
   MAIL_PASSWORD=<your-app-password>
   ```

6. **Deploy**
   - Click "Create Web Service"
   - Wait 5-10 minutes for deployment
   - You'll get a URL like: `https://ai-resume-screening.onrender.com`

---

### **Option 2: Railway.app (Easy - Free Trial)**

1. **Create Railway Account**
   - Go to https://railway.app
   - Sign up with GitHub

2. **Deploy from GitHub**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Add PostgreSQL**
   - Click "+ New" → "Database" → "PostgreSQL"
   - Railway auto-configures DATABASE_URL

4. **Set Environment Variables**
   - Go to Variables tab
   - Add same variables as Render

5. **Deploy**
   - Railway auto-deploys
   - Get your URL from "Settings" → "Domains"

---

### **Option 3: PythonAnywhere (Good for Beginners)**

1. **Create Account**
   - Go to https://www.pythonanywhere.com
   - Sign up for free account

2. **Upload Your Code**
   - Use "Files" tab to upload
   - Or use GitHub integration

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

4. **Configure Web App**
   - Go to "Web" tab → "Add a new web app"
   - Select Flask
   - Point to `app_advanced.py`

5. **Set Environment Variables**
   - In Web app settings
   - Add to WSGI configuration file

6. **Your URL**
   - `https://yourusername.pythonanywhere.com`

---

### **Option 4: Heroku (Popular - Free Tier)**

1. **Install Heroku CLI**
   ```bash
   # Download from https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login & Create App**
   ```bash
   heroku login
   heroku create ai-resume-screening
   ```

3. **Add PostgreSQL**
   ```bash
   heroku addons:create heroku-postgresql:mini
   ```

4. **Set Environment Variables**
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set FLASK_ENV=production
   heroku config:set MAIL_SERVER=smtp.gmail.com
   heroku config:set MAIL_USERNAME=your-email
   heroku config:set MAIL_PASSWORD=your-password
   ```

5. **Deploy**
   ```bash
   git push heroku main
   heroku run python
   >>> from app_advanced import app, db
   >>> app.app_context().push()
   >>> db.create_all()
   >>> exit()
   ```

6. **Your URL**
   - `https://ai-resume-screening.herokuapp.com`

---

## 🔧 QUICK LOCAL SETUP

### 1. Update app_advanced.py

Add this code to register admin routes (around line 50):

```python
# Import admin routes
from routes import admin

# Register admin blueprint
app.register_blueprint(admin.bp)
```

### 2. Create Admin User

Run this script to create admin:

```python
python
>>> from app_advanced import app, db
>>> from models import User
>>> app.app_context().push()
>>> admin = User(username='admin', email='admin@example.com', full_name='Admin User', is_admin=True)
>>> admin.set_password('admin123')
>>> db.session.add(admin)
>>> db.session.commit()
>>> exit()
```

### 3. Test Locally

```bash
python app_advanced.py
```

Visit: http://localhost:5000

---

## 📧 EMAIL SETUP (Gmail)

1. **Enable 2-Factor Authentication**
   - Go to Google Account settings
   - Security → 2-Step Verification → Turn On

2. **Generate App Password**
   - Security → App passwords
   - Select "Mail" and "Windows Computer"
   - Copy the 16-character password

3. **Use in Environment Variables**
   ```
   MAIL_USERNAME=your.email@gmail.com
   MAIL_PASSWORD=<16-char-app-password>
   ```

---

## 🎯 API ENDPOINTS

### Public Endpoints:
- `POST /api/analyze` - Analyze resume
- `GET /api/jobs` - List all jobs
- `GET /api/jobs/<id>` - Get job details
- `POST /api/jobs/search` - Search jobs by skills
- `POST /api/skills/extract` - Extract skills from text
- `GET /api/health` - Health check

### Admin Endpoints:
- `GET /admin/` - Admin dashboard
- `GET /admin/jobs` - Manage jobs
- `POST /admin/jobs/create` - Create job
- `GET /admin/users` - Manage users
- `GET /admin/applications` - Manage applications
- `GET /admin/analytics` - View analytics

---

## 🔒 SECURITY CHECKLIST

- [ ] Change SECRET_KEY in production
- [ ] Use strong admin password
- [ ] Enable HTTPS (auto on Render/Railway)
- [ ] Set secure session cookies
- [ ] Use PostgreSQL in production (not SQLite)
- [ ] Enable email verification
- [ ] Add rate limiting
- [ ] Backup database regularly

---

## 🐛 TROUBLESHOOTING

### "Application error" on deployment:
- Check logs: `heroku logs --tail` or Render logs
- Verify all environment variables are set
- Make sure DATABASE_URL is correct

### Database errors:
- Run migrations: `flask db upgrade`
- Or recreate: `db.create_all()`

### Email not sending:
- Check Gmail app password is correct
- Verify MAIL_USERNAME and MAIL_PASSWORD
- Check spam folder

### Import errors on deployment:
- Make sure all dependencies in requirements.txt
- Verify spaCy model is downloaded in build command

---

## 📱 MAKING IT OFFICIAL

### 1. Custom Domain
- Buy domain from Namecheap/GoDaddy
- Point to your deployment URL
- Example: `airesume.com` → Render URL

### 2. Professional Email
- Use Google Workspace ($6/month)
- Or Zoho Mail (free)
- Setup: `noreply@yourdomain.com`

### 3. SSL Certificate
- Automatically included on Render/Railway/Heroku
- Shows 🔒 in browser

---

## 🎓 FINAL YEAR PROJECT PRESENTATION

### Features to Highlight:
1. **AI/ML Components**
   - NLP with spaCy
   - TF-IDF vectorization
   - Cosine similarity matching
   - Resume scoring algorithm

2. **Full Stack Development**
   - Python/Flask backend
   - SQLAlchemy ORM
   - RESTful API
   - Responsive frontend

3. **Real-World Application**
   - User authentication
   - Admin panel
   - Email notifications
   - Production deployment

4. **Database Design**
   - User management
   - Resume storage
   - Job tracking
   - Application workflow

---

## 🌟 NEXT STEPS

1. ✅ Register admin blueprint in app_advanced.py
2. ✅ Test locally
3. ✅ Push to GitHub
4. ✅ Deploy to Render (recommended)
5. ✅ Create admin account
6. ✅ Add sample jobs
7. ✅ Test all features
8. ✅ Share the link!

---

**Your app will be live at:**
- `https://your-app-name.onrender.com` (Render)
- `https://your-app-name.up.railway.app` (Railway)
- `https://username.pythonanywhere.com` (PythonAnywhere)
- `https://your-app-name.herokuapp.com` (Heroku)

**Good luck with your project! 🚀**
