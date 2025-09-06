# Crisis Communications Generator - Simple Desktop App

## 🎯 Simple & Reliable Solution

This is a streamlined version of the Crisis Communications Generator that runs your React app in a clean Electron window - essentially giving you a "browser shortcut" to your web application.

## 🚀 Quick Start

### Option 1: Use the Launcher Script
```bash
./launch-app.sh
```

### Option 2: Manual Commands
```bash
# Build the React app
npm run build

# Run in desktop window
npm run start
```

### Option 3: Development Mode
```bash
# Run with dev tools open
npm run electron-dev
```

## 📱 What You Get

✅ **React App in Desktop Window** - Your full Material UI interface  
✅ **Python Backend** - Automatically starts if available  
✅ **No Complex Fallbacks** - Simple and reliable  
✅ **Standard Browser Features** - Reload, dev tools, etc.  
✅ **Clean Interface** - No browser chrome, just your app  

## 🔧 How It Works

1. **Builds** your React app to `dist/` folder
2. **Starts** Python backend in background (if available)
3. **Opens** Electron window loading your React app
4. **Fallback** shows simple message if React build missing

## 📁 File Structure

```
electron-main-simple.js    # Clean Electron main process
launch-app.sh             # Simple launcher script
dist/                     # React build output (auto-generated)
```

## ⚙️ Available Commands

```bash
npm run build            # Build React frontend
npm run start            # Build + run desktop app
npm run electron-simple  # Run desktop app (requires build)
npm run electron-dev     # Run with dev tools
npm run dist             # Build distributable app
```

## 🎉 Benefits of This Approach

- **No white screens** - Direct file loading
- **No complex fallbacks** - Simple error handling  
- **No template literals** - No syntax issues
- **Standard Electron** - Well-tested patterns
- **Easy debugging** - Clear logs and dev tools
- **Reliable** - Minimal moving parts

## 🔍 Troubleshooting

**App doesn't load?**
```bash
# Check if React build exists
ls dist/index.html

# Rebuild if missing
npm run build
```

**Want to see what's happening?**
```bash
# Run with console output
npm run electron-dev
```

**Need to restart Python backend?**
- Just reload the app (Ctrl+R or Cmd+R)

## 🎯 Distribution

The built app is in `electron-dist/` and can be distributed as:
- **macOS**: `.dmg` installer or `.app` bundle
- **Windows**: `.exe` installer (when built on Windows)
- **Linux**: `.AppImage` (when built on Linux)

This approach gives you exactly what you wanted: a clean way to use your React app in a desktop window without all the complexity!
