#!/bin/bash

# Crisis Communications Auto-Loader
# This script automatically starts the development server and opens the app

echo "🚀 Starting Crisis Communications App Auto-Loader..."

# Check if we're in the right directory
if [[ ! -f "package.json" ]]; then
    echo "❌ Error: Not in a Node.js project directory"
    echo "Current directory: $(pwd)"
    echo "Please run this script from the Crisis Communications project root"
    exit 1
fi

# Check if npm is available
if ! command -v npm >/dev/null 2>&1; then
    echo "❌ Error: npm not found. Please install Node.js"
    exit 1
fi

# Function to check if port is in use
check_port() {
    lsof -i :$1 > /dev/null 2>&1
    return $?
}

# Function to wait for server to be ready
wait_for_server() {
    local port=$1
    local max_attempts=30
    local attempt=0
    
    echo "⏳ Waiting for server to start on port $port..."
    
    while [ $attempt -lt $max_attempts ]; do
        if check_port $port; then
            echo "✅ Server is ready on port $port"
            return 0
        fi
        
        attempt=$((attempt + 1))
        sleep 1
        echo "   Attempt $attempt/$max_attempts..."
    done
    
    echo "❌ Server failed to start after $max_attempts seconds"
    return 1
}

# Check if server is already running
if check_port 5173; then
    echo "✅ Development server already running on port 5173"
    echo "🌐 Opening Crisis Communications App..."
    open "http://localhost:5173"
else
    echo "🔧 Starting development server..."
    
    # Start the development server in background
    npm run dev > crisis_app.log 2>&1 &
    DEV_SERVER_PID=$!
    
    # Wait for server to be ready
    if wait_for_server 5173; then
        echo "🌐 Opening Crisis Communications App..."
        sleep 2  # Give it an extra moment to fully initialize
        open "http://localhost:5173"
        
        echo ""
        echo "✨ Crisis Communications App is now running!"
        echo "📍 URL: http://localhost:5173"
        echo "📝 Log file: crisis_app.log"
        echo "🆔 Process ID: $DEV_SERVER_PID"
        echo ""
        echo "To stop the server later, run:"
        echo "   kill $DEV_SERVER_PID"
        echo "   or use Ctrl+C in the terminal where it's running"
    else
        echo "❌ Failed to start the development server"
        echo "📋 Check crisis_app.log for details"
        exit 1
    fi
fi

echo ""
echo "🎉 Auto-loader complete! Your Crisis Communications App should now be open."
