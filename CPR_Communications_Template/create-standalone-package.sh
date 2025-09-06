#!/bin/bash

# Crisis Communications Generator - Standalone Package Creator
# This script creates a distributable package of the standalone application

echo "📦 Creating Standalone Package..."

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PACKAGE_NAME="Crisis-Communications-Standalone-Package"
PACKAGE_DIR="$SCRIPT_DIR/$PACKAGE_NAME"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
ZIP_NAME="${PACKAGE_NAME}_${TIMESTAMP}.zip"

# Create package directory
echo "📁 Creating package directory..."
rm -rf "$PACKAGE_DIR"
mkdir -p "$PACKAGE_DIR"

# Copy standalone files
echo "📋 Copying files..."

# Main application
if [ -f "$SCRIPT_DIR/Crisis-Communications-Standalone.html" ]; then
    cp "$SCRIPT_DIR/Crisis-Communications-Standalone.html" "$PACKAGE_DIR/"
    echo "   ✅ Crisis-Communications-Standalone.html"
else
    echo "   ❌ Crisis-Communications-Standalone.html not found!"
    exit 1
fi

# Launchers
if [ -f "$SCRIPT_DIR/Launch-Standalone.sh" ]; then
    cp "$SCRIPT_DIR/Launch-Standalone.sh" "$PACKAGE_DIR/"
    chmod +x "$PACKAGE_DIR/Launch-Standalone.sh"
    echo "   ✅ Launch-Standalone.sh"
fi

if [ -f "$SCRIPT_DIR/Launch-Standalone.bat" ]; then
    cp "$SCRIPT_DIR/Launch-Standalone.bat" "$PACKAGE_DIR/"
    echo "   ✅ Launch-Standalone.bat"
fi

if [ -f "$SCRIPT_DIR/Launch-Standalone.ps1" ]; then
    cp "$SCRIPT_DIR/Launch-Standalone.ps1" "$PACKAGE_DIR/"
    echo "   ✅ Launch-Standalone.ps1"
fi

# Documentation
if [ -f "$SCRIPT_DIR/README-Standalone.md" ]; then
    cp "$SCRIPT_DIR/README-Standalone.md" "$PACKAGE_DIR/"
    echo "   ✅ README-Standalone.md"
fi

# Create a quick start guide
cat > "$PACKAGE_DIR/QUICK-START.txt" << 'EOF'
CRISIS COMMUNICATIONS GENERATOR - QUICK START
============================================

🚀 FASTEST WAY TO GET STARTED:

1. Windows Users:
   - Double-click "Launch-Standalone.bat"

2. Mac/Linux Users:
   - Double-click "Launch-Standalone.sh"

3. Alternative (Any OS):
   - Double-click "Crisis-Communications-Standalone.html"

📋 WHAT THIS DOES:
- Opens the Crisis Communications Generator in your web browser
- No installation required
- Works completely offline
- Generates professional crisis communication templates

🎯 HOW TO USE:
1. Fill out the required fields (marked with *)
2. Click "Generate" 
3. Copy the result to clipboard or download as file

💡 TIPS:
- All required fields must be completed
- Press Enter within text areas to create multiple bullet points
- Your last submission is automatically saved locally
- No internet connection needed after opening

For detailed instructions, see README-Standalone.md

🔧 SYSTEM REQUIREMENTS:
- Any modern web browser (Chrome, Firefox, Safari, Edge)
- No additional software needed
- Works on Windows, Mac, Linux
- Runs on desktop, tablet, or mobile

EOF

echo "   ✅ QUICK-START.txt created"

# Create version info
cat > "$PACKAGE_DIR/VERSION.txt" << EOF
Crisis Communications Generator - Standalone Package
==================================================

Version: 1.0
Build Date: $(date)
Package Created: $(date)

Files Included:
- Crisis-Communications-Standalone.html (Main Application)
- Launch-Standalone.sh (Mac/Linux Launcher)
- Launch-Standalone.bat (Windows Launcher)
- Launch-Standalone.ps1 (PowerShell Launcher)
- README-Standalone.md (Detailed Documentation)
- QUICK-START.txt (Quick Start Guide)
- VERSION.txt (This File)

Features:
✅ Fully standalone - no server required
✅ Works offline - no internet needed
✅ Cross-platform compatible
✅ Professional template generation
✅ Form validation and error handling
✅ Copy to clipboard functionality
✅ Export to file capability
✅ Responsive design for all devices

This package contains everything needed to run the Crisis Communications 
Generator on any computer with a modern web browser.
EOF

echo "   ✅ VERSION.txt created"

# Create ZIP package
echo "🗜️  Creating ZIP archive..."
cd "$SCRIPT_DIR"
if command -v zip >/dev/null 2>&1; then
    zip -r "$ZIP_NAME" "$PACKAGE_NAME/"
    echo "   ✅ ZIP created: $ZIP_NAME"
else
    echo "   ⚠️  ZIP command not available, package created as folder only"
fi

# Show summary
echo ""
echo "🎉 Package Creation Complete!"
echo "================================"
echo "📦 Package folder: $PACKAGE_DIR"
if [ -f "$SCRIPT_DIR/$ZIP_NAME" ]; then
    echo "📦 ZIP archive: $SCRIPT_DIR/$ZIP_NAME"
fi
echo ""
echo "📋 Package Contents:"
echo "   • Crisis-Communications-Standalone.html (Main app)"
echo "   • Launch scripts for Windows, Mac, Linux"
echo "   • Documentation and quick start guide"
echo "   • Version information"
echo ""
echo "🚀 Distribution Ready!"
echo "   • Share the ZIP file or package folder"
echo "   • Recipients can run immediately"
echo "   • No installation or setup required"
echo "   • Works on any computer with a web browser"
echo ""

# Test the package
echo "🧪 Testing package..."
if [ -f "$PACKAGE_DIR/Crisis-Communications-Standalone.html" ]; then
    echo "   ✅ Main application file present"
    
    # Basic file size check
    FILE_SIZE=$(wc -c < "$PACKAGE_DIR/Crisis-Communications-Standalone.html")
    if [ "$FILE_SIZE" -gt 10000 ]; then
        echo "   ✅ Application file size looks good ($FILE_SIZE bytes)"
    else
        echo "   ⚠️  Application file seems small ($FILE_SIZE bytes)"
    fi
else
    echo "   ❌ Main application file missing!"
    exit 1
fi

echo ""
echo "✨ Your standalone Crisis Communications Generator is ready!"
echo "   Package location: $PACKAGE_DIR"
echo "   Ready for distribution and immediate use!"
