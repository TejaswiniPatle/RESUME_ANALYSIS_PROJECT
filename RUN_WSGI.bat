@echo off
title AI Resume Screening System - WSGI Server
color 0A
cls

echo ================================================================
echo         AI RESUME SCREENING SYSTEM
echo ================================================================
echo.
echo Starting WSGI server...
echo.

cd /d "%~dp0"
"%~dp0.venv\Scripts\python.exe" wsgi_server.py

echo.
echo.
echo Server has stopped or encountered an error.
echo.
pause
