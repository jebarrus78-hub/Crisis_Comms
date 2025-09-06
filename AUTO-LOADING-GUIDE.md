# Crisis Communications Auto-Loading Guide

## 🚀 Quick Launch Options

Your Crisis Communications app now supports multiple auto-loading methods to help you open many apps simultaneously without VS Code limitations.

### Method 1: Quick Launch Script (Recommended)
```bash
./quick-launch.sh
```
- ⚡ **Fastest startup** with health checks
- 🎨 **Colored output** for better visibility  
- 🔧 **Smart detection** of running servers
- 🌐 **Auto browser opening**

### Method 2: NPM Commands
```bash
npm run launch          # Same as quick-launch.sh
npm run auto-load       # Basic auto-loader
```

### Method 3: Desktop App (macOS)
Double-click one of the desktop app bundles:
- **`CrisisCommunications.app`** (Recommended - no spaces in filename)
- **`Crisis Communications.app`** (Legacy - may have issues with spaces)

Features:
- 🖱️ **No terminal needed**
- 📱 **Native app experience**
- ⚡ **One-click startup**
- 📝 **Error logging** to Desktop (CrisisCommunications.app only)

### Method 4: Direct Scripts
- **macOS/Linux**: `./auto-load-app.sh`
- **Windows**: `auto-load-app.bat`

## 🔧 Features

### Smart Server Detection
- ✅ Detects if server is already running
- 🚫 Won't start duplicate servers
- ⚡ Instant browser opening if server exists

### Multi-Platform Support
- 🍎 **macOS**: Uses `open` command
- 🐧 **Linux**: Uses `xdg-open`
- 🪟 **Windows**: Uses `start` command and batch scripts

### Background Process Management
- 📝 **Log files**: `crisis_app.log` for debugging
- 🆔 **Process tracking**: Shows PID for easy termination
- 🛑 **Clean shutdown**: Proper signal handling

## 🎯 Multiple App Workflow

To open multiple apps simultaneously:

1. **Terminal Method**:
   ```bash
   cd "App1 Directory" && ./quick-launch.sh &
   cd "App2 Directory" && ./quick-launch.sh &
   cd "App3 Directory" && ./quick-launch.sh &
   ```

2. **Desktop Method**:
   - Double-click multiple `.app` bundles
   - Each opens in separate browser tab/window

3. **VS Code Alternative**:
   - Use terminal instead of VS Code tasks
   - Bypass VS Code's single-app limitation

## 📋 Usage Examples

### Basic Launch
```bash
./quick-launch.sh
```

### Launch with Custom Browser
```bash
BROWSER="/Applications/Google Chrome.app" ./quick-launch.sh
```

### Background Launch (no terminal output)
```bash
nohup ./quick-launch.sh > /dev/null 2>&1 &
```

## 🛠️ Troubleshooting

### 🚨 If Scripts Fail to Launch

**Step 1: Run Diagnostics**
```bash
./diagnose-issues.sh
```
This will show you exactly what's wrong and how to fix it.

**Step 2: Check Common Issues**

### Port Already in Use
- Script automatically detects and connects to existing server
- Check `crisis_app.log` for server details

### Browser Not Opening
- Manually visit `http://localhost:5173`
- Check browser settings and permissions

### Permission Errors
```bash
chmod +x *.sh  # Make scripts executable
```

### Desktop App Won't Start
1. Try `CrisisCommunications.app` (no spaces) instead
2. Check the log file: `~/Desktop/CrisisCommsLauncher.log`
3. Run from terminal first: `./CrisisCommunications.app/Contents/MacOS/launcher`

### Scripts Say "Not in Node.js project"
- Make sure you're in the correct directory
- Look for `package.json` file
- Navigate to the project root folder

### Server Won't Start
- Check Node.js installation: `node --version`
- Verify dependencies: `npm install`
- Check logs: `cat crisis_app.log`
- Try manual start: `npm run dev`

## 🔥 Pro Tips

1. **Bookmark**: Save `http://localhost:5173` for instant access
2. **Aliases**: Add to your shell profile:
   ```bash
   alias crisis="cd '/path/to/crisis-app' && ./quick-launch.sh"
   ```
3. **Desktop Shortcut**: Drag `Crisis Communications.app` to Dock
4. **Batch Launch**: Create scripts to launch multiple apps at once

## 📊 Performance

- **Startup Time**: ~2-5 seconds (vs 15-30s with VS Code)
- **Memory Usage**: Minimal overhead
- **Browser Opening**: ~1-2 seconds after server ready

---

🎉 **You're all set!** Your Crisis Communications app can now auto-load independently of VS Code, letting you open multiple apps efficiently.
