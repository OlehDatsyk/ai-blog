@echo off
REM ==================================================================
REM  AI Blog - Windows Startup Script
REM ==================================================================
REM  Double-click this file to set up (if needed) and launch AI Blog.
REM  Safe to run repeatedly - it skips any step already completed.
REM  If something goes wrong, this window stays open so you can read
REM  the error message. See INSTRUCTION.md for full setup help.
REM ==================================================================

title AI Blog - Startup
setlocal enabledelayedexpansion

echo.
echo ===================================================
echo   AI Blog - Starting Up (Was made by Oleh Datsyk)
echo ===================================================
echo.

REM --- Move to the folder this script lives in -----------------------
cd /d "%~dp0"

REM --- Step 1: Check Python is installed -------------------------------
echo [1/6] Checking for Python...
where python >nul 2>nul
if errorlevel 1 (
    echo.
    echo [ERROR] Python was not found on your system.
    echo Please install Python 3.11 or newer from https://www.python.org/downloads/
    echo IMPORTANT: check "Add python.exe to PATH" during installation.
    echo See INSTRUCTION.md, Section 2, for a full walkthrough.
    echo.
    pause
    exit /b 1
)
python --version
echo   Python found.
echo.

REM --- Step 2: Create virtual environment if missing --------------------
echo [2/6] Checking for virtual environment...
if not exist ".venv\Scripts\activate.bat" (
    echo   No virtual environment found. Creating one now...
    python -m venv .venv
    if errorlevel 1 (
        echo.
        echo [ERROR] Failed to create the virtual environment.
        echo See INSTRUCTION.md, Troubleshooting section, for help.
        echo.
        pause
        exit /b 1
    )
    echo   Virtual environment created.
) else (
    echo   Virtual environment already exists.
)
echo.

REM --- Step 3: Activate the virtual environment ---------------------------
echo [3/6] Activating virtual environment...
call ".venv\Scripts\activate.bat"
if errorlevel 1 (
    echo.
    echo [ERROR] Failed to activate the virtual environment.
    echo Try deleting the ".venv" folder and running this script again.
    echo.
    pause
    exit /b 1
)
echo   Virtual environment activated.
echo.

REM --- Step 4: Install dependencies if needed ------------------------------
echo [4/6] Checking dependencies...
python -c "import fastapi" >nul 2>nul
if errorlevel 1 (
    echo   Installing dependencies from requirements.txt - this may take a minute...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo.
        echo [ERROR] Failed to install dependencies.
        echo Check your internet connection and see INSTRUCTION.md, Troubleshooting.
        echo.
        pause
        exit /b 1
    )
    echo   Dependencies installed.
) else (
    echo   Dependencies already installed.
)
echo.

REM --- Step 5: Check for folders and .env configuration -----------------------
echo [5/6] Checking folders and configuration...
if not exist "data" (
    mkdir "data"
    echo   Created missing "data" folder.
)

if not exist ".env" (
    echo.
    echo ================================================
    echo   [NOTICE] No .env file found.
    echo ================================================
    echo   The app can still start, but AI features will
    echo   not work until you create a .env file.
    echo.
    echo   See INSTRUCTION.md, Section 11, to create one
    echo   and add your OPENAI_API_KEY.
    echo ================================================
    echo.
) else (
    echo   .env file found.
)
echo.

REM --- Step 6: Start the application -----------------------------------------
echo [6/6] Starting AI Blog...
echo.
echo ================================================
echo   The app will open at: http://127.0.0.1:8000
echo   Press CTRL+C in this window to stop the server.
echo ================================================
echo.

python run.py

REM --- Keep window open if the app exits with an error -------------------------
if errorlevel 1 (
    echo.
    echo ================================================
    echo   [ERROR] The application exited with an error.
    echo   Scroll up to see the full error message, or
    echo   check INSTRUCTION.md, Troubleshooting section.
    echo ================================================
    echo.
    pause
)

endlocal
