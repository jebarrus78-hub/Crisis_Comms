#!/bin/bash

# Crisis Communications Generator - Security Bypass Helper
# This script helps bypass macOS Gatekeeper warnings for the unsigned app

APP_NAME="Crisis Communications Generator"
APP_PATH="./electron-dist/mac-arm64/Crisis Communications Generator.app"

echo "🚀 Crisis Communications Generator - Security Helper"
echo "=================================================="
echo ""
echo "This script will help you run the Crisis Communications Generator"
echo "app by removing macOS quarantine attributes that cause security warnings."
echo ""

if [ ! -d "$APP_PATH" ]; then
    echo "❌ App not found at: $APP_PATH"
    echo "Please make sure you've built the app first with: npm run dist"
    exit 1
fi

echo "📍 Found app at: $APP_PATH"
echo ""

# Remove quarantine attribute
echo "🔓 Removing quarantine attributes..."
sudo xattr -dr com.apple.quarantine "$APP_PATH"

# Allow execution
echo "✅ Setting execution permissions..."
chmod +x "$APP_PATH/Contents/MacOS/$APP_NAME"

echo ""
echo "🎉 Security attributes updated!"
echo ""
echo "You can now run the app by:"
echo "1. Double-clicking the app in Finder"
echo "2. Or running: open '$APP_PATH'"
echo ""
echo "Note: You may still see a security dialog the first time."
echo "If so, click 'Open' or go to System Preferences > Security & Privacy"
echo "and click 'Open Anyway' next to the Crisis Communications Generator entry."
echo ""
