#!/bin/bash

# Crisis Communications Desktop Launcher
# This creates a .app bundle for easy double-click launching

APP_NAME="Crisis Communications"
BUNDLE_DIR="$APP_NAME.app"
CONTENTS_DIR="$BUNDLE_DIR/Contents"
MACOS_DIR="$CONTENTS_DIR/MacOS"
RESOURCES_DIR="$CONTENTS_DIR/Resources"

# Clean up existing bundle
rm -rf "$BUNDLE_DIR"

# Create bundle structure
mkdir -p "$MACOS_DIR"
mkdir -p "$RESOURCES_DIR"

# Create Info.plist
cat > "$CONTENTS_DIR/Info.plist" << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleExecutable</key>
    <string>crisis-communications-launcher</string>
    <key>CFBundleIdentifier</key>
    <string>com.crisis.communications.generator</string>
    <key>CFBundleName</key>
    <string>Crisis Communications</string>
    <key>CFBundleVersion</key>
    <string>1.0</string>
    <key>CFBundleShortVersionString</key>
    <string>1.0</string>
    <key>CFBundleInfoDictionaryVersion</key>
    <string>6.0</string>
    <key>CFBundlePackageType</key>
    <string>APPL</string>
    <key>NSHighResolutionCapable</key>
    <true/>
</dict>
</plist>
EOF

# Create executable launcher script
cat > "$MACOS_DIR/crisis-communications-launcher" << 'EOF'
#!/bin/bash

# Get the directory of this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/../../../" && pwd)"

# Change to project directory
cd "$PROJECT_DIR"

# Run the quick launcher
exec ./quick-launch.sh
EOF

# Make executable
chmod +x "$MACOS_DIR/crisis-communications-launcher"

echo "✅ Created $BUNDLE_DIR - you can now double-click to launch the app!"
