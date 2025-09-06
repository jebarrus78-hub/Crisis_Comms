#!/bin/bash

# Crisis Communications Generator - Mac Quick Launcher
# Double-click this file to launch the app instantly

# Set the script to be executable
chmod +x "$0"

echo "🚀 Launching Crisis Communications Generator..."

# Get the directory of this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Define the HTML file path (use the enhanced version)
HTML_FILE="$SCRIPT_DIR/Crisis-Communications-Enhanced-Standalone.html"

# Check if the enhanced file exists, fallback to regular standalone
if [ ! -f "$HTML_FILE" ]; then
    HTML_FILE="$SCRIPT_DIR/Crisis-Communications-Standalone.html"
fi

# Check if any HTML file exists
if [ ! -f "$HTML_FILE" ]; then
    echo "❌ Error: No standalone HTML file found!"
    echo "Please ensure Crisis-Communications-Enhanced-Standalone.html is in this folder."
    read -p "Press Enter to exit..."
    exit 1
fi

# Open with macOS default browser
echo "🍎 Opening Crisis Communications Generator..."
open "$HTML_FILE"

echo "✅ App launched successfully!"
echo ""
echo "📋 Quick Guide:"
echo "• Fill required fields (marked with *)"
echo "• Click 'Generate' to create communication"
echo "• Use 'AI Analyze' for professional suggestions"
echo "• Copy or export your final communication"
echo ""
echo "🔧 This app runs entirely in your browser - no internet needed!"

# Keep the terminal open for 5 seconds to show the message
sleep 5
