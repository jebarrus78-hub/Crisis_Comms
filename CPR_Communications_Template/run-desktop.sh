#!/bin/bash

# Crisis Communications Generator - Desktop App (Browser-based)
# Opens your React app in a browser window that looks like a desktop app

echo "🚀 Crisis Communications Generator - Desktop Mode"
echo "==============================================="
echo ""

# Check if we're in the right directory
if [ ! -f "package.json" ]; then
    echo "❌ Error: Please run this script from the project root directory"
    exit 1
fi

# Build the app first
echo "📦 Building React app..."
npm run build > /dev/null 2>&1

# Check if Python backend should be started
if [ -f "ai_web_interface.py" ]; then
    echo "🐍 Starting Python AI backend..."
    
    # Try to use virtual environment if it exists
    if [ -d ".venv" ]; then
        source .venv/bin/activate
    fi
    
    # Start Python backend in background
    python ai_web_interface.py > /dev/null 2>&1 &
    PYTHON_PID=$!
    
    # Give it a moment to start
    sleep 3
fi

echo "🌐 Starting local server..."

# Start preview server in background
npm run preview > /dev/null 2>&1 &
SERVER_PID=$!

# Give server time to start
sleep 3

echo "🖥️  Opening Crisis Communications Generator..."

# Open in browser with app-like appearance (no toolbar, etc.)
if command -v open >/dev/null 2>&1; then
    # macOS
    open -na "Google Chrome" --args --new-window --app="http://localhost:4173" --disable-web-security --disable-features=TranslateUI --disable-extensions --disable-plugins --disable-sync --disable-background-timer-throttling
elif command -v google-chrome >/dev/null 2>&1; then
    # Linux with Chrome
    google-chrome --new-window --app="http://localhost:4173" --disable-web-security --disable-features=TranslateUI --disable-extensions --disable-plugins &
elif command -v chromium >/dev/null 2>&1; then
    # Linux with Chromium
    chromium --new-window --app="http://localhost:4173" --disable-web-security --disable-features=TranslateUI --disable-extensions --disable-plugins &
else
    # Fallback - open in default browser
    if command -v xdg-open >/dev/null 2>&1; then
        xdg-open "http://localhost:4173"
    elif command -v open >/dev/null 2>&1; then
        open "http://localhost:4173"
    else
        echo "Please open http://localhost:4173 in your browser"
    fi
fi

echo ""
echo "✅ Crisis Communications Generator is now running!"
echo "   📱 Access your app at: http://localhost:4173"
echo "   🛑 Press Ctrl+C to stop all servers"
echo ""

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Shutting down..."
    if [ ! -z "$PYTHON_PID" ]; then
        kill $PYTHON_PID 2>/dev/null
        echo "   ✅ Python backend stopped"
    fi
    if [ ! -z "$SERVER_PID" ]; then
        kill $SERVER_PID 2>/dev/null
        echo "   ✅ Server stopped"
    fi
    echo "   👋 Goodbye!"
    exit 0
}

# Set up cleanup on script exit
trap cleanup INT TERM

# Wait for user to press Ctrl+C
echo "Press Ctrl+C to stop..."
while true; do
    sleep 1
done
