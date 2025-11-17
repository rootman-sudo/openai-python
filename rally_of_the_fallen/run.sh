#!/bin/bash

echo "=========================================="
echo "  Rally of the Fallen - Launcher"
echo "=========================================="
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed!"
    exit 1
fi

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    echo "Installing pip..."
    python3 -m ensurepip --default-pip
fi

# Install dependencies
echo "Installing dependencies..."
pip3 install -r requirements.txt

echo ""
echo "Starting Rally of the Fallen..."
echo ""

# Run the game
python3 game.py

echo ""
echo "Game closed. Thanks for playing!"
