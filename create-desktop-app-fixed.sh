#!/bin/bash

# Crisis Communications Desktop Launcher (No Spaces Version)
# This creates a .app bundle for easy double-click launching

APP_NAME="CrisisCommunications"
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
    <string>launcher</string>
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
    <key>LSMinimumSystemVersion</key>
    <string>10.15</string>
</dict>
</plist>
EOF

# Create enhanced launcher script with error logging
cat > "$MACOS_DIR/launcher" << 'EOF'
#!/bin/bash

# Crisis Communications Launcher with Error Handling
LOG_FILE="$HOME/Desktop/CrisisCommsLauncher.log"

# Function to log messages
log_msg() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

log_msg "=== Crisis Communications Launcher Started ==="

# Get the directory of this script
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
log_msg "Script directory: $SCRIPT_DIR"

# Calculate project directory
PROJECT_DIR="$(cd "$SCRIPT_DIR/../../../" && pwd)"
log_msg "Project directory: $PROJECT_DIR"

# Verify project directory exists
if [[ ! -d "$PROJECT_DIR" ]]; then
    log_msg "ERROR: Project directory not found: $PROJECT_DIR"
    osascript -e 'display alert "Crisis Communications Error" message "Project directory not found. Check the log file on your Desktop." as critical'
    exit 1
fi

# Change to project directory
cd "$PROJECT_DIR" || {
    log_msg "ERROR: Could not change to project directory: $PROJECT_DIR"
    osascript -e 'display alert "Crisis Communications Error" message "Could not access project directory. Check the log file on your Desktop." as critical'
    exit 1
}

log_msg "Changed to: $(pwd)"

# Check if launch script exists
if [[ ! -f "./quick-launch.sh" ]]; then
    log_msg "ERROR: quick-launch.sh not found in $(pwd)"
    osascript -e 'display alert "Crisis Communications Error" message "Launch script not found. Check the log file on your Desktop." as critical'
    exit 1
fi

# Make sure script is executable
chmod +x ./quick-launch.sh

log_msg "Executing quick-launch.sh..."

# Run the quick launcher
./quick-launch.sh 2>&1 | tee -a "$LOG_FILE"
LAUNCH_STATUS=$?

if [[ $LAUNCH_STATUS -eq 0 ]]; then
    log_msg "Launch completed successfully"
else
    log_msg "ERROR: Launch failed with status $LAUNCH_STATUS"
    osascript -e 'display alert "Crisis Communications Error" message "Launch failed. Check the log file on your Desktop for details." as critical'
fi

log_msg "=== Crisis Communications Launcher Finished ==="
EOF

# Make executable
chmod +x "$MACOS_DIR/launcher"

echo "✅ Created $BUNDLE_DIR (no spaces in filename)"
echo "📝 Enhanced logging - check ~/Desktop/CrisisCommsLauncher.log for issues"
