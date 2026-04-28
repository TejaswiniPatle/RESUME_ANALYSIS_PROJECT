@echo off
title AI Resume Screening System
color 0A
cls
echo ================================================================
echo         AI RESUME SCREENING SYSTEM - SIMPLE VERSION
echo ================================================================
echo.
echo Starting server...
echo.

cd /d "%~dp0"

echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo.
echo Server will be available at:
echo   - http://127.0.0.1:5000
echo   - http://localhost:5000
echo.
echo Press CTRL+C to stop the server
echo ================================================================
echo.

python -u app.py 2>&1

echo.
echo.
echo Server stopped or error occurred.
echo Check output above for any errors.
echo.
pause
