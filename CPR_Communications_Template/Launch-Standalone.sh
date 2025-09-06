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
    exit 1
fi

# Try to open with different browsers (prioritize default browser)
if command -v open >/dev/null 2>&1; then
    # macOS
    echo "🍎 Opening on macOS with default browser..."
    open "$HTML_FILE"
elif command -v xdg-open >/dev/null 2>&1; then
    # Linux
    echo "🐧 Opening on Linux with default browser..."
    xdg-open "$HTML_FILE"
else
    # Try common browsers
    for browser in google-chrome chromium firefox safari; do
        if command -v $browser >/dev/null 2>&1; then
            echo "🌐 Opening with $browser..."
            $browser "$HTML_FILE" &
            break
        fi
    done
fi

echo "✅ Crisis Communications Generator should now be open in your browser!"
echo ""
echo "📋 Instructions:"
echo "• Fill out the required fields (marked with *)"
echo "• Click 'Generate' to create your communication"
echo "• Use the copy button to copy to clipboard"
echo "• Use the download button to save as a file"
echo ""
echo "🔧 This is a standalone application that runs entirely in your browser."
echo "   No internet connection or server required after opening!"
