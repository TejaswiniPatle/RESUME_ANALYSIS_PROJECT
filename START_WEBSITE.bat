@echo off
title AI Resume Screening System
color 0A
cls
echo ================================================================
echo         AI RESUME SCREENING SYSTEM
echo ================================================================
echo.
echo Starting server...
echo.
echo The website will be available at:
echo   http://127.0.0.1:8080
echo   http://localhost:8080
echo.
echo Press CTRL+C to stop the server
echo ================================================================
echo.

cd /d "%~dp0"
"%~dp0.venv\Scripts\python.exe" simple_server.py

pause
