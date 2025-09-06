#!/bin/bash

# Crisis Communications Generator - Standalone Launcher
# This script launches the standalone HTML version

echo "🚀 Launching Crisis Communications Generator (Standalone)..."

# Get the directory of this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Define the HTML file path
HTML_FILE="$SCRIPT_DIR/Crisis-Communications-Standalone.html"

# Check if the HTML file exists
if [ ! -f "$HTML_FILE" ]; then
    echo "❌ Error: Crisis-Communications-Standalone.html not found!"
    echo "Please ensure the file is in the same directory as this launcher."
    read -p "Press Enter to exit..."
    exit 1
fi

# Function to open URL
open_url() {
    local file_path="$1"
    local file_url="file://$(echo "$file_path" | sed 's/ /%20/g')"
    
    if command -v open >/dev/null 2>&1; then
        # macOS
        echo "🍎 Opening on macOS with default browser..."
        open "$file_url"
        return 0
    elif command -v xdg-open >/dev/null 2>&1; then
        # Linux
        echo "🐧 Opening on Linux with default browser..."
        xdg-open "$file_url"
        return 0
    else
        # Try common browsers directly
        local browsers=("google-chrome" "chromium" "firefox" "safari" "microsoft-edge")
        for browser in "${browsers[@]}"; do
            if command -v "$browser" >/dev/null 2>&1; then
                echo "🌐 Opening with $browser..."
                "$browser" "$file_url" >/dev/null 2>&1 &
                return 0
            fi
        done
        return 1
    fi
}

# Try to open the file
if open_url "$HTML_FILE"; then
    echo "✅ Crisis Communications Generator should now be open in your browser!"
    echo ""
    echo "📋 Instructions:"
    echo "• Fill out the required fields (marked with *)"
    echo "• Click 'Generate' to create your communication"
    echo "• Click 'AI Analyze' to get professional suggestions"
    echo "• Use the copy button to copy to clipboard"
    echo "• Use the download button to save as a file"
    echo ""
    echo "🔧 This application includes AI analytics and runs in your browser."
    echo "   Internet connection required for AI features and Material-UI components."
else
    echo "❌ Could not open the application automatically."
    echo "Please manually open the file in your browser:"
    echo "   $HTML_FILE"
fi

echo ""
echo "Press Enter to close this window..."
read
