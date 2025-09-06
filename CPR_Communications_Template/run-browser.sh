#!/bin/bash

# Crisis Communications Generator - Browser Launcher
# Simple script to run your React app in the browser

echo "🚀 Crisis Communications Generator"
echo "=================================="
echo ""

# Check if we're in the right directory
if [ ! -f "package.json" ]; then
    echo "❌ Error: Please run this script from the project root directory"
    echo "   (where package.json is located)"
    exit 1
fi

echo "🔧 Setting up environment..."

# Check if Python backend should be started
if [ -f "ai_web_interface.py" ]; then
    echo "🐍 Starting Python AI backend..."
    
    # Try to use virtual environment if it exists
    if [ -d ".venv" ]; then
        source .venv/bin/activate
        echo "   ✅ Using virtual environment"
    fi
    
    # Start Python backend in background
    python ai_web_interface.py &
    PYTHON_PID=$!
    echo "   ✅ Python backend started (PID: $PYTHON_PID)"
    
    # Give it a moment to start
    sleep 3
else
    echo "   ⚠️  Python backend not found - running frontend only"
fi

echo ""
echo "⚛️  Starting React development server..."
echo "   📱 Your app will open automatically in your default browser"
echo "   🔄 Hot reload enabled - changes will update automatically"
echo "   🛑 Press Ctrl+C to stop both servers"
echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Shutting down..."
    if [ ! -z "$PYTHON_PID" ]; then
        kill $PYTHON_PID 2>/dev/null
        echo "   ✅ Python backend stopped"
    fi
    echo "   ✅ React server stopped"
    echo "   👋 Goodbye!"
    exit 0
}

# Set up cleanup on script exit
trap cleanup INT TERM

# Start the React development server (this will open browser automatically)
npm run dev

# If we get here, npm run dev exited, so cleanup
cleanup
