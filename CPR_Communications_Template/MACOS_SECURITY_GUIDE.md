# Crisis Communications Generator - macOS Security Setup

## The Issue
You might see what appears to be a "Java error" when trying to open the Crisis Communications Generator app on macOS. This is actually a **macOS Gatekeeper security warning**, not a Java issue.

## Why This Happens
- The app is unsigned (we don't have an Apple Developer Certificate)
- macOS treats unsigned apps as potentially unsafe
- The error message can be confusing and may appear as a generic "damaged" or "Java" error

## Solution Options

### Option 1: Quick Fix Script (Recommended)
Run our security fix script:
```bash
./fix-security.sh
```

### Option 2: Manual Fix
1. Remove quarantine attributes:
   ```bash
   sudo xattr -dr com.apple.quarantine "electron-dist/mac-arm64/Crisis Communications Generator.app"
   ```

2. Set proper permissions:
   ```bash
   chmod +x "electron-dist/mac-arm64/Crisis Communications Generator.app/Contents/MacOS/Crisis Communications Generator"
   ```

### Option 3: System Preferences
1. Try to open the app - you'll get a security warning
2. Go to **System Preferences** > **Security & Privacy**
3. On the **General** tab, you'll see a message about Crisis Communications Generator
4. Click **Open Anyway**

### Option 4: Right-Click Method
1. Right-click on the app in Finder
2. Select **Open**
3. In the security dialog, click **Open**

## Features Available in Standalone Mode

The app works in two modes:

### With Python Backend (Full Features)
- AI-powered crisis communication analysis
- Multi-stakeholder communication generation
- Compliance checking
- Sentiment analysis
- Industry-specific templates

### Standalone Mode (Core Features)
- Manual crisis communication templates
- Basic formatting and structure
- Export and copy functionality
- Professional templates

## Troubleshooting

### "App is damaged" error
This is a false positive from Gatekeeper. Use the fix script or manual steps above.

### App opens but shows loading screen forever
The app is trying to start the Python backend but it's not available in standalone mode. This is normal - just wait a moment and it should continue.

### No AI features available
In standalone builds without Python dependencies, AI features won't be available. The app will still provide excellent crisis communication templates.

## Building Your Own

To build a version with full AI features:
1. Install Python dependencies: `pip install -r requirements.txt`
2. Build the app: `npm run dist`
3. The resulting app will include the Python backend

## Support

If you continue to have issues:
1. Check the Console app for detailed error messages
2. Try running from terminal: `open "electron-dist/mac-arm64/Crisis Communications Generator.app"`
3. Ensure you're using macOS 11.0 or later
