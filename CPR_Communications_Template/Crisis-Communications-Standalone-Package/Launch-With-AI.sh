#!/bin/bash

# Crisis Communications Generator - Full Stack Launcher
# Starts the AI backend service and launches the application

echo "🚀 Starting Crisis Communications Generator with AI Service..."
echo "=" * 60

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Check if Python is available
PYTHON_CMD=""
for cmd in python3 python; do
    if command -v "$cmd" >/dev/null 2>&1; then
        PYTHON_VERSION=$($cmd -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')" 2>/dev/null)
        if [ $? -eq 0 ]; then
            MAJOR=$(echo $PYTHON_VERSION | cut -d'.' -f1)
            MINOR=$(echo $PYTHON_VERSION | cut -d'.' -f2)
            if [ "$MAJOR" -ge 3 ] && [ "$MINOR" -ge 6 ]; then
                PYTHON_CMD="$cmd"
                break
            fi
        fi
    fi
done

if [ -z "$PYTHON_CMD" ]; then
    echo "❌ Python 3.6+ is required but not found!"
    echo "Please install Python 3.6+ to use AI features."
    echo ""
    echo "Alternative: Open Crisis-Communications-Enhanced-Standalone.html directly"
    echo "             (AI features will use fallback processing)"
    read -p "Press Enter to continue..."
    exit 1
fi

echo "🐍 Using Python: $PYTHON_CMD ($PYTHON_VERSION)"

# Check for required Python packages and setup virtual environment
echo "📦 Setting up Python environment..."

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "🔧 Creating virtual environment..."
    if ! $PYTHON_CMD -m venv .venv; then
        echo "❌ Failed to create virtual environment!"
        echo "Please run: $PYTHON_CMD -m venv .venv"
        read -p "Press Enter to continue..."
        exit 1
    fi
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo "� Activating virtual environment..."
source .venv/bin/activate

# Install required packages
echo "📦 Installing Python dependencies..."
if ! pip install flask flask-cors; then
    echo "❌ Failed to install packages!"
    echo "Please run: source .venv/bin/activate && pip install flask flask-cors"
    read -p "Press Enter to continue..."
    exit 1
fi
echo "✅ Dependencies installed"

# Check for BridgeIT service
if [ -f "bridgeit_service.py" ]; then
    echo "✅ BridgeIT AI service available"
else
    echo "⚠️  BridgeIT service not found - will use fallback AI"
fi

# Check for application files
if [ ! -f "Crisis-Communications-Enhanced-Standalone.html" ]; then
    echo "❌ Application file not found!"
    echo "Please ensure Crisis-Communications-Enhanced-Standalone.html is in the same directory."
    read -p "Press Enter to exit..."
    exit 1
fi

if [ ! -f "ai_backend_service.py" ]; then
    echo "❌ AI backend service not found!"
    echo "Please ensure ai_backend_service.py is in the same directory."
    read -p "Press Enter to exit..."
    exit 1
fi

echo "✅ All components ready"
echo ""

# Function to cleanup background processes
cleanup() {
    echo ""
    echo "🛑 Shutting down services..."
    if [ -n "$BACKEND_PID" ] && kill -0 "$BACKEND_PID" 2>/dev/null; then
        kill "$BACKEND_PID"
        echo "   ✅ Backend service stopped"
    fi
    echo "👋 Goodbye!"
    exit 0
}

# Set up signal handlers
trap cleanup SIGINT SIGTERM

# Start the backend service in background
echo "🔧 Starting AI backend service..."
$PYTHON_CMD ai_backend_service.py &
BACKEND_PID=$!

# Wait a moment for the server to start
sleep 3

# Check if the backend started successfully
if ! kill -0 "$BACKEND_PID" 2>/dev/null; then
    echo "❌ Failed to start backend service!"
    read -p "Press Enter to exit..."
    exit 1
fi

echo "✅ Backend service running (PID: $BACKEND_PID)"

# Open the application in browser
echo "🌐 Opening application in browser..."
APP_URL="http://localhost:5001"

if command -v open >/dev/null 2>&1; then
    # macOS
    open "$APP_URL"
elif command -v xdg-open >/dev/null 2>&1; then
    # Linux
    xdg-open "$APP_URL"
else
    # Try common browsers
    for browser in google-chrome chromium firefox; do
        if command -v $browser >/dev/null 2>&1; then
            $browser "$APP_URL" >/dev/null 2>&1 &
            break
        fi
    done
fi

echo ""
echo "🎉 Crisis Communications Generator is now running!"
echo "=" * 60
echo "🌐 Application URL: $APP_URL"
echo "🤖 AI Features: Enabled (BridgeIT + Fallback)"
echo "📋 Features Available:"
echo "   • Professional template generation"
echo "   • Real-time AI analysis and suggestions"
echo "   • Copy to clipboard functionality"
echo "   • Export to file capability"
echo "   • Form validation and error handling"
echo ""
echo "💡 Usage Tips:"
echo "   • Fill out all required fields (marked with *)"
echo "   • Click 'Generate' to create your communication"
echo "   • Click 'AI Analyze' to get professional suggestions"
echo "   • Apply or dismiss suggestions individually"
echo ""
echo "🛑 Press Ctrl+C to stop the service and close the application"
echo "=" * 60

# Keep the script running and monitor the background process
while kill -0 "$BACKEND_PID" 2>/dev/null; do
    sleep 5
done

echo "❌ Backend service stopped unexpectedly"
read -p "Press Enter to exit..."
