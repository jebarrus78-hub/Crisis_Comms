#!/bin/bash

# Crisis Communications Generator - Enhanced Browser Launcher
# Creates desktop shortcuts and provides multiple launch options

APP_NAME="Crisis Communications Generator"
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DESKTOP_DIR="$HOME/Desktop"
APPLICATIONS_DIR="/Applications"

echo "🚀 $APP_NAME"
echo "=================================="
echo "📁 Project: $PROJECT_DIR"
echo ""

# Function to create desktop shortcut
create_desktop_shortcut() {
    local shortcut_path="$DESKTOP_DIR/$APP_NAME.command"
    
    cat > "$shortcut_path" << 'EOF'
#!/bin/bash
# Auto-generated shortcut for Crisis Communications Generator

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && dirname "$(readlink "${BASH_SOURCE[0]}" 2>/dev/null || echo "${BASH_SOURCE[0]}")")"
cd "$PROJECT_DIR"

echo "🚀 Starting Crisis Communications Generator..."
echo "📁 Working directory: $(pwd)"

# Start the application
./run-browser.sh
EOF

    chmod +x "$shortcut_path"
    echo "   ✅ Desktop shortcut created: $shortcut_path"
}

# Function to create Applications folder shortcut (Mac)
create_applications_shortcut() {
    if [[ "$OSTYPE" == "darwin"* ]]; then
        local app_dir="$APPLICATIONS_DIR/$APP_NAME.app"
        
        if [ ! -d "$app_dir" ]; then
            mkdir -p "$app_dir/Contents/MacOS"
            mkdir -p "$app_dir/Contents/Resources"
            
            # Create Info.plist
            cat > "$app_dir/Contents/Info.plist" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleExecutable</key>
    <string>$APP_NAME</string>
    <key>CFBundleIdentifier</key>
    <string>com.crisis-communications.generator</string>
    <key>CFBundleName</key>
    <string>$APP_NAME</string>
    <key>CFBundleVersion</key>
    <string>1.0.0</string>
    <key>CFBundleShortVersionString</key>
    <string>1.0.0</string>
    <key>CFBundleInfoDictionaryVersion</key>
    <string>6.0</string>
    <key>CFBundlePackageType</key>
    <string>APPL</string>
    <key>CFBundleIconFile</key>
    <string>icon</string>
</dict>
</plist>
EOF

            # Create executable
            cat > "$app_dir/Contents/MacOS/$APP_NAME" << EOF
#!/bin/bash
cd "$PROJECT_DIR"
./run-browser.sh
EOF
            chmod +x "$app_dir/Contents/MacOS/$APP_NAME"
            
            # Copy icon if it exists
            if [ -f "$PROJECT_DIR/public/icon-512x512.png" ]; then
                cp "$PROJECT_DIR/public/icon-512x512.png" "$app_dir/Contents/Resources/icon.png"
            fi
            
            echo "   ✅ Applications shortcut created: $app_dir"
        else
            echo "   ℹ️  Applications shortcut already exists"
        fi
    fi
}

# Function to check prerequisites
check_prerequisites() {
    echo "🔍 Checking prerequisites..."
    
    # Check if we're in the right directory
    if [ ! -f "package.json" ]; then
        echo "❌ Error: package.json not found. Please run from project root."
        exit 1
    fi
    
    # Check Node.js
    if ! command -v node &> /dev/null; then
        echo "❌ Error: Node.js is required but not installed."
        echo "   Please install Node.js from https://nodejs.org/"
        exit 1
    fi
    
    # Check npm
    if ! command -v npm &> /dev/null; then
        echo "❌ Error: npm is required but not installed."
        exit 1
    fi
    
    # Check Python
    if ! command -v python &> /dev/null && ! command -v python3 &> /dev/null; then
        echo "⚠️  Warning: Python not found. AI features will be disabled."
        echo "   Install Python from https://python.org/ for full functionality."
    fi
    
    echo "   ✅ Prerequisites check passed"
}

# Function to install dependencies
install_dependencies() {
    echo "📦 Installing dependencies..."
    npm install
    
    if [ $? -eq 0 ]; then
        echo "   ✅ Node.js dependencies installed"
    else
        echo "   ❌ Failed to install Node.js dependencies"
        exit 1
    fi
    
    # Install Python dependencies if possible
    if command -v python &> /dev/null || command -v python3 &> /dev/null; then
        echo "🐍 Installing Python dependencies..."
        python setup-python-deps.py 2>/dev/null || python3 setup-python-deps.py 2>/dev/null || echo "   ⚠️  Python setup skipped"
    fi
}

# Main menu
show_menu() {
    echo "Please choose an option:"
    echo "1) 🚀 Launch app now"
    echo "2) 🖥️  Create desktop shortcut"
    echo "3) 📱 Create Applications shortcut (Mac)"
    echo "4) 📦 Install/update dependencies"
    echo "5) 🔧 Setup everything (install deps + shortcuts)"
    echo "6) ❌ Exit"
    echo ""
    read -p "Enter your choice (1-6): " choice
    
    case $choice in
        1)
            echo ""
            echo "🚀 Launching Crisis Communications Generator..."
            ./run-browser.sh
            ;;
        2)
            echo ""
            echo "🖥️  Creating desktop shortcut..."
            create_desktop_shortcut
            echo ""
            echo "✅ Desktop shortcut created! You can now double-click the shortcut on your desktop."
            ;;
        3)
            echo ""
            echo "📱 Creating Applications shortcut..."
            create_applications_shortcut
            echo ""
            echo "✅ Applications shortcut created! Look for '$APP_NAME' in your Applications folder."
            ;;
        4)
            echo ""
            install_dependencies
            echo ""
            echo "✅ Dependencies updated!"
            ;;
        5)
            echo ""
            echo "🔧 Setting up everything..."
            check_prerequisites
            install_dependencies
            create_desktop_shortcut
            create_applications_shortcut
            echo ""
            echo "✅ Complete setup finished!"
            echo "   - Desktop shortcut: $DESKTOP_DIR/$APP_NAME.command"
            if [[ "$OSTYPE" == "darwin"* ]]; then
                echo "   - Applications shortcut: $APPLICATIONS_DIR/$APP_NAME.app"
            fi
            echo ""
            echo "🚀 Ready to launch? (y/N)"
            read -r launch_now
            if [[ $launch_now =~ ^[Yy]$ ]]; then
                ./run-browser.sh
            fi
            ;;
        6)
            echo "👋 Goodbye!"
            exit 0
            ;;
        *)
            echo "❌ Invalid option. Please try again."
            echo ""
            show_menu
            ;;
    esac
}

# Run prerequisite check
check_prerequisites

# Show menu
show_menu
