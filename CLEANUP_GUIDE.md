# FILES TO DELETE - OLD/DUPLICATE ENTRY POINTS

## ❌ DELETE THESE FILES (Duplicates/Old versions):

### Old Application Files:
- app_advanced.py  (replaced by main_app.py with blueprints)
- run_app.py
- run.py
- launch.py
- start.py
- start_app.py
- server.py
- run_server.py
- start_server.py
- simple_run.py
- simple_server.py
- debug_server.py
- run_flask_simple.py
- test_run.py
- run_waitress.py
- start_waitress.py
- werkzeug_server.py
- wsgi_server.py
- wsgi.py (old version - use wsgi_app.py)
- server_keepalive.py
- minimal_test.py
- test_app.py
- test_app_error.py
- test_live_server.py
- test_server.py

### Old Batch Files:
- start_server_simple.bat
- START_SERVER.bat
- START_WEBSITE.bat
- RUN_WSGI.bat
- RUN_SIMPLE.bat
- RUN_SERVER.bat

KEEP ONLY: START.bat (the new launcher)

## ✅ KEEP THESE FILES:

### Core Application:
- main_app.py (NEW - main application)
- wsgi_app.py (NEW - production WSGI)
- run_dev.py (NEW - development runner)
- config.py (NEW - configuration)
- extensions.py (NEW - Flask extensions)
- app.py (legacy simple version - optional, can delete if not needed)

### Core Modules:
- models.py
- resume_parser.py
- skill_extractor.py
- job_matcher.py
- resume_scorer.py
- cover_letter_generator.py
- resume_template_generator.py
- job_data.py

### Configuration:
- requirements.txt
- .env.example
- .gitignore
- README.md
- ENHANCEMENTS.md
- PROJECT_SUMMARY.md
- QUICKSTART.md

### Directories:
- routes/ (NEW - blueprint routes)
- templates/
- static/
- uploads/
- instance/
- __pycache__/ (auto-generated)
- .venv/ (virtual environment)

### Startup:
- START.bat (NEW)

## 🗑️ HOW TO CLEAN UP:

### Option 1: Manual (Recommended to review first)
Review and delete files one by one

### Option 2: PowerShell Script
Run these commands from the project directory:

```powershell
# Delete old app files
Remove-Item app_advanced.py, run_app.py, run.py, launch.py, start.py -ErrorAction SilentlyContinue
Remove-Item start_app.py, server.py, run_server.py, start_server.py -ErrorAction SilentlyContinue
Remove-Item simple_run.py, simple_server.py, debug_server.py -ErrorAction SilentlyContinue 
Remove-Item run_flask_simple.py, test_run.py, run_waitress.py, start_waitress.py -ErrorAction SilentlyContinue
Remove-Item werkzeug_server.py, wsgi_server.py, wsgi.py -ErrorAction SilentlyContinue
Remove-Item server_keepalive.py, minimal_test.py -ErrorAction SilentlyContinue
Remove-Item test_app.py, test_app_error.py, test_live_server.py, test_server.py -ErrorAction SilentlyContinue

# Delete old batch files
Remove-Item start_server_simple.bat, START_SERVER.bat, START_WEBSITE.bat -ErrorAction SilentlyContinue
Remove-Item RUN_WSGI.bat, RUN_SIMPLE.bat, RUN_SERVER.bat -ErrorAction SilentlyContinue
```

After cleanup, you should have a clean, professional project structure!
