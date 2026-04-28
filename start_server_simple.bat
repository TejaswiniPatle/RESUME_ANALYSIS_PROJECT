@echo off
echo Starting AI Resume Screening System...
echo.
cd /d "%~dp0"
.venv\Scripts\python.exe -u app_advanced.py
pause
