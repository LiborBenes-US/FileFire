@echo off
title FileFire Server Launcher
echo ==========================================
echo           LAUNCHING FILEFIRE...
echo ==========================================
echo Checking for Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in system PATH!
    echo Please install Python 3 and check "Add Python to PATH".
    pause
    exit /b
)

echo Checking Flask dependency...
python -c "import flask" >nul 2>&1
if %errorlevel% neq 0 (
    echo Flask not found. Installing Flask automatically...
    pip install flask
)

echo.
echo ------------------------------------------
echo SUCCESS: FileFire server is starting up!
echo Keep this window open while transferring files.
echo ------------------------------------------
echo.
start http://localhost:5000
python app.py
pause