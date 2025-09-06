#!/bin/bash

echo "🏗️  Building Crisis Communications Generator for offline distribution..."
echo ""

# Build the web version
echo "📦 Building web version..."
npm run build

# Create standalone HTML
echo "🌐 Creating standalone HTML file..."
node create-standalone.js

# Build desktop versions
echo "🖥️  Building desktop applications..."
npm run dist-all

echo ""
echo "✅ Build complete! Available downloads:"
echo ""
echo "📱 Standalone HTML (works on any computer):"
echo "   📄 Crisis-Communications-Generator-Offline.html (405KB)"
echo "   👉 Double-click to open in any web browser"
echo ""
echo "🖥️  Desktop Applications:"
echo "   📁 Check the 'electron-dist' folder for:"
echo "   🍎 macOS: .dmg and .zip files"
echo "   🪟 Windows: .exe installer and .zip files"
echo ""
echo "📋 Installation Instructions:"
echo "   • HTML file: Just double-click to open in browser"
echo "   • macOS: Open .dmg file and drag app to Applications"
echo "   • Windows: Run .exe installer or extract .zip file"
echo ""
echo "🌐 All versions work completely offline!"
