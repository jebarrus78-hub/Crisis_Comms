#!/bin/bash

# Crisis Communications Generator - Production Browser Server
# Serves the built React app in browser (production mode)

echo "🚀 Crisis Communications Generator - Production Mode"
echo "=================================================="
echo ""

# Check if we're in the right directory
if [ ! -f "package.json" ]; then
    echo "❌ Error: Please run this script from the project root directory"
    exit 1
fi

echo "📦 Building React app for production..."
npm run build

if [ $? -ne 0 ]; then
    echo "❌ Build failed!"
    exit 1
fi

echo "   ✅ React app built successfully"
echo ""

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
echo "🌐 Starting production server..."
echo "   📱 Your app will open automatically in your default browser"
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
    echo "   ✅ Production server stopped"
    echo "   👋 Goodbye!"
    exit 0
}

# Set up cleanup on script exit
trap cleanup INT TERM

# Start the React production server
npm run preview

# If we get here, npm run preview exited, so cleanup
cleanup
