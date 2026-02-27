#!/usr/bin/env bash
# setup.sh orchestrates environment creation, dependency installation, and launches the automation script.

echo "Creating virtual environment..."
# Creating the virtual environment if it doesn't already exist
# AI helped with this
[ ! -d "finalprojectVENV" ] && python3 -m venv finalprojectVENV

# Activating the environment
# AI helped with this
# This will attempt to activate the Windows version (and fail silently using `2>/dev/null`) before trying the Mac/Linux version
source finalprojectVENV/Scripts/activate 2>/dev/null || source finalprojectVENV/bin/activate

# Installing dependencies
pip install -r requirements.txt

# Running the scripts
echo "Running Site Monitor..."
python src/automation.py

echo "Running Link 404 Detector..."
python src/linkValidator.py

echo "-----------------------------------------------------------------"
echo "All tasks completed. Output is located in the 'output' directory"
echo "-----------------------------------------------------------------"