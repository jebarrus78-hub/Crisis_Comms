#!/bin/bash

# Crisis Communications Generator - Simple Launcher
# This script builds and runs the Crisis Communications Generator in a desktop window

echo "🚀 Crisis Communications Generator - Launcher"
echo "=============================================="
echo ""

# Check if we're in the right directory
if [ ! -f "package.json" ]; then
    echo "❌ Error: Please run this script from the project root directory"
    echo "   (where package.json is located)"
    exit 1
fi

echo "📦 Building React frontend..."
npm run build

echo ""
echo "🖥️  Launching desktop app..."
echo "   • React interface will load in an Electron window"
echo "   • Python backend will start automatically if available"
echo "   • Press Ctrl+C to stop when done"
echo ""

# Run the electron app
npm run electron-simple
