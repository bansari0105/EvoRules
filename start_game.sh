#!/bin/bash

# EvoRules Quick Start Script
# This script sets up and runs the game

echo "🎮 EvoRules - Quick Start"
echo "=========================="
echo ""

# Check Python version
echo "Checking Python installation..."
if ! command -v python &> /dev/null; then
    if ! command -v python3 &> /dev/null; then
        echo "❌ Python not found. Please install Python 3.7+"
        exit 1
    else
        PYTHON_CMD="python3"
    fi
else
    PYTHON_CMD="python"
fi

echo "✅ Python found: $PYTHON_CMD"
echo ""

# Check numpy
echo "Checking numpy installation..."
$PYTHON_CMD -c "import numpy" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  numpy not found. Installing..."
    $PYTHON_CMD -m pip install numpy --break-system-packages
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install numpy"
        echo "Try manually: pip install numpy --break-system-packages"
        exit 1
    fi
    echo "✅ numpy installed"
else
    echo "✅ numpy already installed"
fi
echo ""

# Run tests
echo "Running tests..."
$PYTHON_CMD test_game.py
if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Tests failed. Please check the error messages above."
    exit 1
fi
echo ""

# Start game
echo "🚀 Starting EvoRules..."
echo ""
$PYTHON_CMD main.py