#!/bin/bash

# Crisis Communications Quick Launcher
# Ultra-fast auto-loading script for multiple app instances

set -e

# Check if we're in the right directory
if [[ ! -f "package.json" ]]; then
    echo "❌ Error: Not in a Node.js project directory"
    echo "Current directory: $(pwd)"
    echo "Expected files: package.json"
    exit 1
fi

# Check if npm is available
if ! command -v npm >/dev/null 2>&1; then
    echo "❌ Error: npm not found. Please install Node.js"
    exit 1
fi

# Configuration
PORT=5173
APP_NAME="Crisis Communications Generator"
LOG_FILE="crisis_app.log"
BROWSER_DELAY=2

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Print colored output
print_status() {
    echo -e "${BLUE}🚀 $1${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Quick port check
is_server_running() {
    curl -s http://localhost:$PORT > /dev/null 2>&1
    return $?
}

# Fast server startup
start_server_fast() {
    print_status "Starting $APP_NAME server..."
    
    # Use nohup for true background execution
    nohup npm run dev > "$LOG_FILE" 2>&1 &
    SERVER_PID=$!
    
    # Quick health check loop
    for i in {1..15}; do
        if is_server_running; then
            print_success "Server ready in ${i}s (PID: $SERVER_PID)"
            return 0
        fi
        sleep 1
    done
    
    print_error "Server startup timeout"
    return 1
}

# Main execution
main() {
    clear
    print_status "Crisis Communications Auto-Loader v2.0"
    echo ""
    
    # Check if already running
    if is_server_running; then
        print_success "Server already running at http://localhost:$PORT"
    else
        if ! start_server_fast; then
            print_error "Failed to start server. Check $LOG_FILE"
            exit 1
        fi
    fi
    
    # Open browser
    print_status "Opening app in browser..."
    sleep $BROWSER_DELAY
    
    # Try different browser opening methods
    if command -v open >/dev/null 2>&1; then
        open "http://localhost:$PORT"
    elif command -v xdg-open >/dev/null 2>&1; then
        xdg-open "http://localhost:$PORT"
    elif command -v start >/dev/null 2>&1; then
        start "http://localhost:$PORT"
    else
        print_warning "Could not detect browser opener. Manual URL: http://localhost:$PORT"
    fi
    
    print_success "$APP_NAME is now running!"
    echo ""
    echo "📍 URL: http://localhost:$PORT"
    echo "📝 Logs: $LOG_FILE"
    echo "🛑 Stop: Ctrl+C or kill $SERVER_PID"
    echo ""
}

# Handle interruption
trap 'print_warning "Auto-loader interrupted"; exit 130' INT

# Run main function
main "$@"
