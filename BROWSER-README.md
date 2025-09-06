# Crisis Communications Generator - Browser Edition

**Reliable, Cross-Platform Crisis Communications App**

No more blank screens! This browser-based version eliminates all the Electron compatibility issues and provides a clean, reliable experience on Mac, Windows, and Linux.

## 🚀 Quick Start

### Option 1: One-Click Setup & Launch
```bash
./launch-crisis-app.sh
```
This interactive script will:
- Check prerequisites 
- Install dependencies
- Create desktop shortcuts
- Launch the app

### Option 2: Direct Launch
```bash
./run-browser.sh
```
Starts both the Python AI backend and React frontend, then opens your browser.

### Option 3: Production Mode
```bash
./run-production.sh
```
Builds and serves a production-optimized version.
- Lightweight

## 🔧 What Each Script Does

### `run-browser.sh` (Development)
1. Checks for Python backend and starts it
2. Runs `npm run dev` (Vite development server)
3. Opens browser automatically
4. Enables hot reload
5. Handles cleanup on Ctrl+C

### `run-production.sh` (Production)
1. Builds React app with `npm run build`
2. Starts Python backend
3. Runs `npm run preview` (production server)
4. Opens optimized app in browser

### `run-desktop.sh` (Desktop-like)
1. Builds React app
2. Starts Python backend
3. Runs production server
4. Opens Chrome/Chromium in app mode (no browser UI)
5. Looks like a native desktop app

## 📱 User Experience

All three options give you:
- ✅ **Full React Interface** - Complete Material UI experience
- ✅ **Python AI Backend** - All AI features work perfectly
- ✅ **No Electron Issues** - Reliable, no white screens
- ✅ **Fast Startup** - Instant loading
- ✅ **Easy Debugging** - Standard browser dev tools
- ✅ **Auto-reload** - Development features work perfectly

## 📱 Features

### ✅ What Works Perfectly
- **AI-Enhanced Crisis Communications** - Advanced NLP analysis and suggestions
- **Multi-Stakeholder Templates** - Tailored messages for different audiences
- **Compliance Checking** - Industry-standard compliance validation
- **Real-time Preview** - See your communications as you type
- **Responsive Design** - Works on desktop, tablet, and mobile
- **PWA Support** - Install as a native-like app
- **Hot Reload** - Changes update instantly during development
- **Cross-Platform** - Works on Mac, Windows, Linux

### 🛠️ Technical Stack
- **Frontend**: React 19 + TypeScript + Material UI + Vite
- **Backend**: Python Flask + spaCy + scikit-learn + transformers
- **AI/ML**: Advanced NLP models for text analysis and generation
- **Development**: Hot reload, ESLint, TypeScript checking

## 📋 Prerequisites

### Required
- **Node.js 18+** - [Download here](https://nodejs.org/)
- **npm** (comes with Node.js)

### Optional (for AI features)
- **Python 3.8+** - [Download here](https://python.org/)
- **pip** (comes with Python)

## 🔧 Setup Instructions

### 1. Clone or Download
Make sure you have all the project files in one folder.

### 2. Install Dependencies

**Node.js dependencies:**
```bash
npm install
```

**Python dependencies (for AI features):**
```bash
python setup-python-deps.py
```
*or*
```bash
python3 setup-python-deps.py
```

### 3. Launch the App

**Interactive launcher (recommended):**
```bash
./launch-crisis-app.sh
```

**Direct launch:**
```bash
./run-browser.sh
```

The app will automatically:
- Start the Python AI backend (if available)
- Start the React development server
- Open your default browser to http://localhost:5173

## 🖥️ Creating Desktop Shortcuts

### Automatic (Recommended)
Run the interactive launcher and choose option 5 "Setup everything":
```bash
./launch-crisis-app.sh
```

### Manual Desktop Shortcut
Create a file called `Crisis Communications Generator.command` on your desktop:
```bash
#!/bin/bash
cd "path/to/your/project"
./run-browser.sh
```
Make it executable: `chmod +x "Crisis Communications Generator.command"`

### Mac Applications Folder
The launcher can create a native Mac app shortcut in your Applications folder.

## 🌐 Browser Compatibility

### Fully Supported
- **Chrome/Chromium** - Best performance
- **Safari** - Full compatibility
- **Firefox** - Full compatibility  
- **Edge** - Full compatibility

### Mobile Browsers
- **iOS Safari** - Full compatibility
- **Chrome Mobile** - Full compatibility
- **Samsung Internet** - Full compatibility

## 🐍 Python Backend Features

The Python backend provides advanced AI capabilities:

### AI Analysis Features
- **Sentiment Analysis** - Emotional tone detection
- **Clarity Scoring** - Readability assessment  
- **Professional Tone** - Corporate communication standards
- **Stakeholder Matching** - Audience-appropriate messaging
- **Compliance Checking** - Industry regulation validation

### Multi-Stakeholder Support
- **Employees** - Internal communications
- **Customers** - Public-facing messages
- **Media** - Press release optimization
- **Regulators** - Compliance-focused content
- **Investors** - Financial communication standards

### Backend-Only Mode
If Python isn't available, the app runs in frontend-only mode with:
- Basic crisis communication templates
- Form validation and formatting
- Manual template customization
- All UI features intact

## 🎯 Why Browser-Based?

### ✅ Advantages over Electron
- **No blank screens** - Direct browser rendering
- **Better performance** - Native browser optimizations
- **Smaller download** - No bundled Chromium
- **Better security** - Browser sandbox protection
- **Auto-updates** - Always latest version
- **Cross-platform** - Works everywhere
- **No installation** - Just bookmark it!

## 🎉 Success!

You now have a **reliable, cross-platform crisis communications app** that:
- ✅ **Always works** - No more blank screens
- 🚀 **Launches fast** - Direct browser access
- 🤖 **AI-powered** - Advanced NLP analysis
- 📱 **Mobile-friendly** - Responsive design
- 🔄 **Auto-updates** - Always current
- 🛡️ **Secure** - Browser sandbox protection

**No Electron, No Problems!** 🎊
