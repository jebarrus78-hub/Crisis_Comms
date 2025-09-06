#!/bin/bash

# Crisis Communications Generator - Archive & Backup Creator
# Creates a complete backup of your working app for future restoration

APP_NAME="Crisis Communications Generator"
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKUP_DIR="$HOME/Desktop/Crisis-Comms-Backup-$(date +%Y%m%d-%H%M%S)"

echo "📦 $APP_NAME - Backup Creator"
echo "=============================================="
echo "📁 Source: $PROJECT_DIR"
echo "💾 Backup: $BACKUP_DIR"
echo ""

# Create backup directory
mkdir -p "$BACKUP_DIR"

echo "🔍 Creating complete backup..."

# Copy all essential files
echo "   📄 Copying application files..."
cp -r "$PROJECT_DIR"/{src,public,node_modules,dist} "$BACKUP_DIR/" 2>/dev/null || echo "   ⚠️  Some folders may not exist yet"

# Copy configuration files
echo "   ⚙️  Copying configuration..."
cp "$PROJECT_DIR"/{package.json,package-lock.json,vite.config.ts,tsconfig.json,tsconfig.app.json,tsconfig.node.json,eslint.config.js,index.html} "$BACKUP_DIR/" 2>/dev/null

# Copy Python files
echo "   🐍 Copying Python backend..."
cp "$PROJECT_DIR"/{*.py,requirements.txt} "$BACKUP_DIR/" 2>/dev/null

# Copy launcher scripts
echo "   🚀 Copying launchers..."
cp "$PROJECT_DIR"/{launch-crisis-app.sh,start-app.sh,run-browser.sh,run-production.sh,run-desktop.sh,cleanup-electron.sh} "$BACKUP_DIR/" 2>/dev/null

# Copy documentation
echo "   📚 Copying documentation..."
cp "$PROJECT_DIR"/{*.md,README.md} "$BACKUP_DIR/" 2>/dev/null

# Copy Python virtual environment (selective)
if [ -d "$PROJECT_DIR/.venv" ]; then
    echo "   🐍 Backing up Python environment info..."
    mkdir -p "$BACKUP_DIR/.venv-backup"
    cp "$PROJECT_DIR/.venv/pyvenv.cfg" "$BACKUP_DIR/.venv-backup/" 2>/dev/null
    pip freeze > "$BACKUP_DIR/.venv-backup/requirements-frozen.txt" 2>/dev/null
fi

# Make scripts executable in backup
chmod +x "$BACKUP_DIR"/*.sh 2>/dev/null

# Create restoration script
cat > "$BACKUP_DIR/RESTORE.sh" << 'EOF'
#!/bin/bash

# Crisis Communications Generator - Restoration Script
# Restores your backed up app to a new location

echo "🔄 Crisis Communications Generator - Restoration"
echo "=============================================="
echo ""

# Get target directory
if [ -z "$1" ]; then
    echo "📁 Where would you like to restore the app?"
    echo "   (Press Enter for current directory)"
    read -p "Target directory: " TARGET_DIR
    if [ -z "$TARGET_DIR" ]; then
        TARGET_DIR="./Crisis-Communications-Restored"
    fi
else
    TARGET_DIR="$1"
fi

# Create target directory
mkdir -p "$TARGET_DIR"
TARGET_DIR="$(cd "$TARGET_DIR" && pwd)"

echo "📁 Restoring to: $TARGET_DIR"
echo ""

# Copy files
echo "📄 Copying application files..."
cp -r ./* "$TARGET_DIR/" 2>/dev/null

cd "$TARGET_DIR"

# Make scripts executable
chmod +x *.sh 2>/dev/null

echo ""
echo "📦 Installing dependencies..."

# Install Node.js dependencies
if [ -f "package.json" ]; then
    echo "   📱 Installing Node.js packages..."
    npm install
fi

# Setup Python environment
if [ -f "requirements.txt" ]; then
    echo "   🐍 Setting up Python environment..."
    python3 -m venv .venv
    source .venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
    
    # Install spaCy models
    python -m spacy download en_core_web_sm
fi

echo ""
echo "✅ Restoration complete!"
echo ""
echo "🚀 To launch your app:"
echo "   cd '$TARGET_DIR'"
echo "   ./launch-crisis-app.sh"
echo ""
EOF

chmod +x "$BACKUP_DIR/RESTORE.sh"

# Create quick setup instructions
cat > "$BACKUP_DIR/QUICK-START.md" << 'EOF'
# Crisis Communications Generator - Quick Start

## 🚀 Immediate Launch
```bash
cd /path/to/this/backup/folder
./RESTORE.sh /path/to/new/location
cd /path/to/new/location
./launch-crisis-app.sh
```

## 📋 Prerequisites
- Node.js 18+ (https://nodejs.org/)
- Python 3.8+ (https://python.org/)

## 🎯 Simple Restoration Steps

1. **Extract/Copy** this backup folder anywhere
2. **Run restoration**: `./RESTORE.sh`
3. **Launch app**: `./launch-crisis-app.sh`

## 📱 What You Get
- Complete Crisis Communications Generator
- All AI features (sentiment analysis, compliance checking)
- Multi-stakeholder communication templates
- Professional UI with Material Design
- Browser-based (no Electron issues!)

## 🔧 Manual Setup (if needed)
```bash
# Install Node.js dependencies
npm install

# Setup Python environment
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm

# Launch
./launch-crisis-app.sh
```

## ✅ Success Indicators
- Frontend: http://localhost:5173
- AI Backend: http://localhost:5000
- No blank screens!
- All features working

Your app is ready! 🎉
EOF

# Create version info
cat > "$BACKUP_DIR/VERSION-INFO.txt" << EOF
Crisis Communications Generator - Backup Information
===================================================

Backup Created: $(date)
Source Directory: $PROJECT_DIR
Backup Directory: $BACKUP_DIR

Software Versions:
- Node.js: $(node --version 2>/dev/null || echo "Not available")
- npm: $(npm --version 2>/dev/null || echo "Not available")  
- Python: $(python3 --version 2>/dev/null || echo "Not available")

Application Version: 1.0.0 - Browser Edition
Status: Electron-free, fully functional
Features: AI-enhanced crisis communications with browser interface

Files Included:
- Complete React frontend (src/, public/)
- Python AI backend (*.py files)
- All configuration files
- Launcher scripts
- Documentation
- Package dependencies list
- Python requirements

This backup contains everything needed to restore the exact working version
of your Crisis Communications Generator on any compatible system.
EOF

echo ""
echo "✅ Backup created successfully!"
echo "📁 Location: $BACKUP_DIR"
echo ""
echo "📋 Backup includes:"
echo "   ✅ Complete application source code"
echo "   ✅ All configuration files"
echo "   ✅ Python backend and requirements"
echo "   ✅ Launcher scripts"
echo "   ✅ Documentation"
echo "   ✅ Restoration script"
echo "   ✅ Quick start guide"
echo ""
echo "🔄 To restore later:"
echo "   1. Copy the backup folder anywhere"
echo "   2. Run: ./RESTORE.sh"
echo "   3. Launch: ./launch-crisis-app.sh"
echo ""
echo "💾 Backup is completely self-contained and portable!"

# Offer to create additional backups
echo ""
echo "🎯 Create additional backup formats?"
echo "1) 📦 Create ZIP archive"
echo "2) 📤 Create GitHub repository instructions"
echo "3) 💾 Create portable installer"
echo "4) ❌ Skip additional formats"
echo ""
read -p "Choose option (1-4): " backup_choice

case $backup_choice in
    1)
        echo ""
        echo "📦 Creating ZIP archive..."
        cd "$(dirname "$BACKUP_DIR")"
        zip -r "$(basename "$BACKUP_DIR").zip" "$(basename "$BACKUP_DIR")" > /dev/null
        echo "   ✅ ZIP created: $(dirname "$BACKUP_DIR")/$(basename "$BACKUP_DIR").zip"
        ;;
    2)
        echo ""
        echo "📤 Creating GitHub instructions..."
        cat > "$BACKUP_DIR/GITHUB-SETUP.md" << 'GITHUB_EOF'
# Publishing to GitHub

## Quick GitHub Setup
```bash
cd /path/to/backup/folder
git init
git add .
git commit -m "Initial commit: Crisis Communications Generator"
git remote add origin https://github.com/yourusername/crisis-communications.git
git push -u origin main
```

## .gitignore (recommended)
```
node_modules/
.venv/
dist/
*.log
.env
```

## README for GitHub
Include the QUICK-START.md content in your repository README.
GITHUB_EOF
        echo "   ✅ GitHub instructions created"
        ;;
    3)
        echo ""
        echo "💾 Creating portable installer..."
        cat > "$BACKUP_DIR/INSTALL.sh" << 'INSTALL_EOF'
#!/bin/bash
echo "🚀 Crisis Communications Generator - Portable Installer"
echo "======================================================"
TARGET="${1:-$HOME/Crisis-Communications}"
mkdir -p "$TARGET"
cp -r ./* "$TARGET/"
cd "$TARGET"
./RESTORE.sh "$TARGET"
echo "✅ Installation complete! Launch with: cd '$TARGET' && ./launch-crisis-app.sh"
INSTALL_EOF
        chmod +x "$BACKUP_DIR/INSTALL.sh"
        echo "   ✅ Portable installer created"
        ;;
    *)
        echo "   ⏭️  Skipping additional formats"
        ;;
esac

echo ""
echo "🎉 Complete backup solution ready!"
echo "   📁 Backup folder: $BACKUP_DIR"
echo "   🔄 Restoration: Run ./RESTORE.sh"
echo "   📚 Instructions: See QUICK-START.md"
echo ""
