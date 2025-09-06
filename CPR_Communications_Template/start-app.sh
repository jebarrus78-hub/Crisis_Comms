#!/bin/bash

# Crisis Communications Generator - Working Browser Launcher
# Fixed version that properly starts both frontend and backend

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

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Shutting down..."
    if [ ! -z "$PYTHON_PID" ]; then
        kill $PYTHON_PID 2>/dev/null
        echo "   ✅ Python backend stopped"
    fi
    if [ ! -z "$NODE_PID" ]; then
        kill $NODE_PID 2>/dev/null
        echo "   ✅ React server stopped"
    fi
    echo "   👋 Goodbye!"
    exit 0
}

# Set up cleanup on script exit
trap cleanup INT TERM

# Start Python backend if available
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

# Start the React development server in background
npm run dev &
NODE_PID=$!

# Wait a moment for the server to start
sleep 5

# Open browser
if command -v open &> /dev/null; then
    # macOS
    open http://localhost:5173
elif command -v xdg-open &> /dev/null; then
    # Linux
    xdg-open http://localhost:5173
elif command -v start &> /dev/null; then
    # Windows
    start http://localhost:5173
else
    echo "   🌐 Open your browser manually to: http://localhost:5173"
fi

echo ""
echo "✅ App is running!"
echo "   📱 Frontend: http://localhost:5173"
if [ ! -z "$PYTHON_PID" ]; then
    echo "   🤖 AI Backend: http://localhost:5000"
fi
echo ""
echo "   Press Ctrl+C to stop all servers"

# Wait for user to stop the servers
while true; do
    sleep 1
done
