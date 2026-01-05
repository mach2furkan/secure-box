#!/bin/bash
set -e

# Create venv if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv
source venv/bin/activate

# Install dependencies if not already installed (simple check)
if ! pip show PySide6 > /dev/null; then
    echo "Installing PySide6..."
    pip install PySide6
fi

# Run application
echo "Starting SecureBox..."
export PYTHONPATH=$PYTHONPATH:.
python3 -m securebox_gui.main
