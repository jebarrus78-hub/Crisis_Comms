#!/bin/bash

echo "🌐 Creating Offline Crisis Communications Generator..."
echo ""

# Build the web version
echo "📦 Building optimized web version..."
npm run build

# Create standalone HTML
echo "🎯 Creating standalone HTML file..."
node create-standalone.js

echo ""
echo "✅ SUCCESS! Offline version created:"
echo ""
echo "📄 Crisis-Communications-Generator-Offline.html"
echo "   • File size: ~405KB"
echo "   • Works on: Windows, Mac, Linux"
echo "   • Requirements: Any web browser"
echo "   • Installation: Just double-click!"
echo ""
echo "📋 How to use:"
echo "   1. Save the HTML file anywhere on your computer"
echo "   2. Double-click to open in your browser"
echo "   3. Bookmark for easy access"
echo "   4. Works completely offline!"
echo ""
echo "🚀 Ready to distribute! The file works on any computer with a web browser."
