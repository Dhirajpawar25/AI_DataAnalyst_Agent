@echo off
REM Automated startup script for AI Analytics application
REM This script starts Flask and Ollama, then runs tests

setlocal enabledelayedexpansion

cd /d "%~dp0"

echo.
echo ========================================================
echo   AI Analytics Application - Automated Startup
echo ========================================================
echo.

REM Check if virtual environment exists
if not exist "LLmPro\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found!
    echo Please run: python -m venv LLmPro
    pause
    exit /b 1
)

REM Activate virtual environment
echo [1/4] Activating virtual environment...
call LLmPro\Scripts\activate.bat

REM Check if dependencies are installed
echo [2/4] Checking dependencies...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Start Ollama in background
echo [3/4] Starting Ollama service...
REM Check if Ollama is already running
netstat -ano | findstr ":11434" >nul
if not errorlevel 1 (
    echo Ollama is already running on port 11434
) else (
    echo Starting Ollama... (requires Ollama to be installed)
    REM Note: Ollama must be installed separately
    start /min cmd /c "ollama serve"
    timeout /t 3 /nobreak
)

REM Start Flask in background
echo [4/4] Starting Flask application...
netstat -ano | findstr ":5000" >nul
if not errorlevel 1 (
    echo Flask is already running on port 5000
) else (
    start "Flask Server" cmd /k "python app_flask.py"
    timeout /t 3 /nobreak
)

echo.
echo ========================================================
echo   Services Started!
echo ========================================================
echo.
echo Flask Application: http://localhost:5000
echo Ollama Service: http://localhost:11434
echo.
echo [OPTIONS]
echo   1 - Run automated tests
echo   2 - Open application in browser
echo   3 - View Flask logs
echo   4 - Exit
echo.

:menu
set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" (
    echo.
    echo Running automated tests...
    echo.
    python test_application.py
    goto menu
)

if "%choice%"=="2" (
    echo Opening application in browser...
    start http://localhost:5000
    goto menu
)

if "%choice%"=="3" (
    echo Showing Flask logs...
    if exist "app.log" (
        type app.log
    ) else (
        echo No log file found.
    )
    goto menu
)

if "%choice%"=="4" (
    echo Exiting...
    exit /b 0
)

echo Invalid choice. Please try again.
goto menu
