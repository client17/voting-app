@echo off
cd /d "c:\Users\Administrator\.cursor\voting-app"

set PYEXE=
py --version >nul 2>&1 && set PYEXE=py
if "%PYEXE%"=="" python --version >nul 2>&1 && set PYEXE=python
if "%PYEXE%"=="" (
    echo ERROR: Python not found.
    echo Install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo ========================================
echo   Voting App - Starting...
echo ========================================
echo.

if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
)

echo Installing dependencies...
%PYEXE% -m pip install -r requirements.txt -q
if errorlevel 1 (
    echo.
    echo ERROR: Failed to install packages.
    pause
    exit /b 1
)

echo.
echo Browser will open in 5 seconds.
echo URL: http://localhost:8501
echo Press Ctrl+C to stop.
echo ========================================
echo.

start /b cmd /c "timeout /t 5 /nobreak > nul && start http://localhost:8501"
%PYEXE% -m streamlit run app.py

pause
