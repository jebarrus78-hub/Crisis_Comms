#!/bin/bash

# Crisis Communications Generator - Electron Cleanup Script
# Removes all Electron-related files and dependencies

echo "🧹 Crisis Communications Generator - Electron Cleanup"
echo "=================================================="
echo ""

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$PROJECT_DIR"

echo "📁 Working in: $PROJECT_DIR"
echo ""

# Function to safely remove files/folders
safe_remove() {
    local item="$1"
    if [ -e "$item" ]; then
        echo "   🗑️  Removing: $item"
        rm -rf "$item"
    else
        echo "   ➖ Already gone: $item"
    fi
}

echo "🔍 Removing Electron files..."

# Remove Electron main files
safe_remove "electron-main.js"
safe_remove "electron-main-simple.js"
safe_remove "electron-main-enhanced.js"
safe_remove "electron-main-standalone.js"

# Remove Electron preload files
safe_remove "preload.js"
safe_remove "preload-enhanced.js"

# Remove Electron build scripts
safe_remove "build-standalone.js"
safe_remove "build-standalone-enhanced.js"
safe_remove "create-standalone.js"
safe_remove "create-ai-enhanced-standalone.js"
safe_remove "create-clean-standalone.js"

# Remove Electron build outputs
safe_remove "electron-dist"

# Remove Electron-specific scripts
safe_remove "build-standalone-app.sh"
safe_remove "build-standalone-app.bat"

# Remove old launcher (we have a new one)
safe_remove "launch-app.sh"

# Remove icon generation script (not needed for browser)
safe_remove "generate-icons.js"

# Remove entitlements file
safe_remove "build/entitlements.mac.plist"

# Remove standalone HTML files (obsolete)
safe_remove "Crisis-Communications-Generator-AI-Enhanced.html"
safe_remove "Crisis-Communications-Generator-Clean.html"
safe_remove "Crisis-Communications-Generator-Offline.html"

echo ""
echo "📦 Cleaning npm packages..."

# Remove Electron packages from node_modules and package-lock.json
if [ -f "package.json" ]; then
    echo "   🔧 Removing Electron dependencies..."
    npm uninstall electron electron-builder sharp 2>/dev/null || echo "   ➖ Electron packages already removed"
fi

echo ""
echo "🧹 Cleaning temporary files..."

# Remove temporary files
safe_remove ".nyc_output"
safe_remove "coverage"
safe_remove "*.log"

# Remove any remaining build artifacts
safe_remove "dist-electron"
safe_remove "release"

echo ""
echo "✅ Cleanup Summary"
echo "=================="
echo ""
echo "🗑️  Removed all Electron-related files:"
echo "   - Electron main process files"
echo "   - Electron preload scripts"
echo "   - Desktop build scripts"
echo "   - Electron distribution files"
echo "   - Standalone HTML files"
echo "   - npm packages: electron, electron-builder"
echo ""
echo "✅ Kept all browser-based files:"
echo "   - React frontend (src/)"
echo "   - Python backend (*.py)"
echo "   - Browser launcher scripts (run-*.sh)"
echo "   - Enhanced launcher (launch-crisis-app.sh)"
echo "   - Documentation (BROWSER-README.md)"
echo ""
echo "🚀 Your app is now 100% browser-based!"
echo "   Run: ./launch-crisis-app.sh"
echo ""

# Check if we should run the app
echo "🎯 Would you like to test the cleaned app? (y/N)"
read -r test_app
if [[ $test_app =~ ^[Yy]$ ]]; then
    echo ""
    echo "🚀 Testing the browser-based app..."
    if [ -f "launch-crisis-app.sh" ]; then
        ./launch-crisis-app.sh
    else
        echo "   Using fallback launcher..."
        ./run-browser.sh
    fi
fi

echo ""
echo "🎉 Cleanup complete! Enjoy your Electron-free app! 🎊"
