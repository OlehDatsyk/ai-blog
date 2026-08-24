#!/bin/bash
# ==================================================================
#  AI Blog - macOS Startup Script
# ==================================================================
#  Double-click this file in Finder to set up (if needed) and
#  launch AI Blog. Safe to run repeatedly.
#
#  If macOS blocks this the first time ("unidentified developer"),
#  right-click the file, choose "Open", then confirm "Open" again.
#  See INSTRUCTION.md for full setup help.
# ==================================================================

set -u

# --- Move to the folder this script lives in --------------------------------
cd "$(dirname "$0")"

echo ""
echo "==================================================="
echo "  AI Blog - Starting Up (Was made by Oleh Datsyk)"
echo "==================================================="
echo ""

# --- Step 1: Check Python is installed ---------------------------------------
echo "[1/6] Checking for Python..."
if command -v python3 >/dev/null 2>&1; then
    PYTHON_BIN="python3"
else
    echo ""
    echo "[ERROR] Python 3 was not found on your system."
    echo "Please install Python 3.11 or newer from https://www.python.org/downloads/"
    echo "See INSTRUCTION.md, Section 2, for a full walkthrough."
    echo ""
    read -n 1 -s -r -p "Press any key to close this window..."
    echo ""
    exit 1
fi
"$PYTHON_BIN" --version
echo "  Python found."
echo ""

# --- Step 2: Create virtual environment if missing -----------------------------
echo "[2/6] Checking for virtual environment..."
if [ ! -f ".venv/bin/activate" ]; then
    echo "  No virtual environment found. Creating one now..."
    "$PYTHON_BIN" -m venv .venv
    if [ $? -ne 0 ]; then
        echo ""
        echo "[ERROR] Failed to create the virtual environment."
        echo "See INSTRUCTION.md, Troubleshooting section, for help."
        echo ""
        read -n 1 -s -r -p "Press any key to close this window..."
        echo ""
        exit 1
    fi
    echo "  Virtual environment created."
else
    echo "  Virtual environment already exists."
fi
echo ""

# --- Step 3: Activate the virtual environment -----------------------------------
echo "[3/6] Activating virtual environment..."
# shellcheck disable=SC1091
source ".venv/bin/activate"
if [ $? -ne 0 ]; then
    echo ""
    echo "[ERROR] Failed to activate the virtual environment."
    echo "Try deleting the .venv folder and running this script again."
    echo ""
    read -n 1 -s -r -p "Press any key to close this window..."
    echo ""
    exit 1
fi
echo "  Virtual environment activated."
echo ""

# --- Step 4: Install dependencies if needed ---------------------------------------
echo "[4/6] Checking dependencies..."
if ! python -c "import fastapi" >/dev/null 2>&1; then
    echo "  Installing dependencies from requirements.txt - this may take a minute..."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo ""
        echo "[ERROR] Failed to install dependencies."
        echo "Check your internet connection and see INSTRUCTION.md, Troubleshooting."
        echo ""
        read -n 1 -s -r -p "Press any key to close this window..."
        echo ""
        exit 1
    fi
    echo "  Dependencies installed."
else
    echo "  Dependencies already installed."
fi
echo ""

# --- Step 5: Check for folders and .env configuration -------------------------------
echo "[5/6] Checking folders and configuration..."
if [ ! -d "data" ]; then
    mkdir -p "data"
    echo "  Created missing 'data' folder."
fi

if [ ! -f ".env" ]; then
    echo ""
    echo "================================================"
    echo "  [NOTICE] No .env file found."
    echo "================================================"
    echo "  The app can still start, but AI features will"
    echo "  not work until you create a .env file."
    echo ""
    echo "  See INSTRUCTION.md, Section 11, to create one"
    echo "  and add your OPENAI_API_KEY."
    echo "================================================"
    echo ""
else
    echo "  .env file found."
fi
echo ""

# --- Step 6: Start the application ---------------------------------------------------
echo "[6/6] Starting AI Blog..."
echo ""
echo "================================================"
echo "  The app will open at: http://127.0.0.1:8000"
echo "  Press CTRL+C in this window to stop the server."
echo "================================================"
echo ""

python run.py
EXIT_CODE=$?

if [ $EXIT_CODE -ne 0 ]; then
    echo ""
    echo "================================================"
    echo "  [ERROR] The application exited with an error."
    echo "  Scroll up to see the full error message, or"
    echo "  check INSTRUCTION.md, Troubleshooting section."
    echo "================================================"
    echo ""
    read -n 1 -s -r -p "Press any key to close this window..."
    echo ""
else
    echo ""
    echo "AI Blog stopped. You can close this window."
    echo ""
fi
