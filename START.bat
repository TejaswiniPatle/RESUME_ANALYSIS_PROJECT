@echo off
REM ========================================
REM AI Resume Screening System - Launcher
REM ========================================

echo.
echo ================================================
echo  AI Resume Screening System - Starting...
echo ================================================
echo.

REM Check if virtual environment exists
if not exist ".venv\Scripts\activate.bat" (
    echo [!] Virtual environment not found!
    echo [*] Creating virtual environment...
    python -m venv .venv
    echo [OK] Virtual environment created
    echo.
)

REM Activate virtual environment
echo [*] Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check if dependencies are installed
echo [*] Checking dependencies...
pip show Flask >nul 2>&1
if errorlevel 1 (
    echo [!] Dependencies not installed
    echo [*] Installing required packages...
    pip install -r requirements.txt
    echo [OK] Dependencies installed
) else (
    echo [OK] Dependencies already installed
)

echo.
echo ================================================
echo  Starting Development Server...
echo ================================================
echo.

REM Run the application
python run_dev.py

pause
