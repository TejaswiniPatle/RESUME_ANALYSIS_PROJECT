@echo off
title AI Resume Screening System - Server
color 0A
cls
echo ================================================================
echo         AI RESUME SCREENING ^& JOB RECOMMENDATION SYSTEM
echo ================================================================
echo.
echo [*] Starting server with error logging...
echo [*] Check error_log.txt for any errors
echo.

cd /d "C:\Users\hp\OneDrive\Desktop\jasmine"

C:\Users\hp\OneDrive\Desktop\jasmine\.venv\Scripts\python.exe run_server.py 2>&1 | tee error_log.txt

pause
