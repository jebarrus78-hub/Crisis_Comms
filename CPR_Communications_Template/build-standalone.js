#!/usr/bin/env node
/**
 * Build script for standalone Crisis Communications Generator
 * Creates a complete package with Python backend and React frontend
 */

import { execSync } from 'child_process';
import { existsSync, mkdirSync, copyFileSync, writeFileSync } from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

console.log('🚀 Building Crisis Communications Generator - Standalone Version');
console.log('=' * 60);

function runCommand(command, description) {
  console.log(`📦 ${description}...`);
  try {
    execSync(command, { stdio: 'inherit', cwd: __dirname });
    console.log(`✅ ${description} completed`);
  } catch (error) {
    console.error(`❌ ${description} failed:`, error.message);
    process.exit(1);
  }
}

function checkPrerequisites() {
  console.log('🔍 Checking prerequisites...');
  
  // Check Node.js
  try {
    execSync('node --version', { stdio: 'pipe' });
    console.log('✅ Node.js found');
  } catch {
    console.error('❌ Node.js not found');
    process.exit(1);
  }
  
  // Check Python
  try {
    execSync('python --version', { stdio: 'pipe' });
    console.log('✅ Python found');
  } catch {
    try {
      execSync('python3 --version', { stdio: 'pipe' });
      console.log('✅ Python3 found');
    } catch {
      console.error('❌ Python not found');
      process.exit(1);
    }
  }
  
  // Check if virtual environment exists
  if (!existsSync('.venv')) {
    console.log('⚠️  Virtual environment not found, creating...');
    runCommand('python setup-python-deps.py', 'Setting up Python environment');
  } else {
    console.log('✅ Python virtual environment found');
  }
}

function buildReactApp() {
  console.log('⚛️  Building React application...');
  runCommand('npm run build', 'Building React frontend');
}

function buildElectronApp() {
  console.log('⚡ Building Electron application...');
  
  // Create build directory if it doesn't exist
  if (!existsSync('build')) {
    mkdirSync('build', { recursive: true });
  }
  
  // Create macOS entitlements file
  const entitlements = `<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>com.apple.security.cs.allow-jit</key>
  <true/>
  <key>com.apple.security.cs.allow-unsigned-executable-memory</key>
  <true/>
  <key>com.apple.security.cs.allow-dyld-environment-variables</key>
  <true/>
  <key>com.apple.security.cs.disable-library-validation</key>
  <true/>
  <key>com.apple.security.network.client</key>
  <true/>
  <key>com.apple.security.network.server</key>
  <true/>
</dict>
</plist>`;
  
  writeFileSync('build/entitlements.mac.plist', entitlements);
  
  // Build for current platform
  const platform = process.platform;
  
  if (platform === 'darwin') {
    runCommand('npm run dist-enhanced -- --mac', 'Building macOS application');
  } else if (platform === 'win32') {
    runCommand('npm run dist-enhanced -- --win', 'Building Windows application');
  } else {
    runCommand('npm run dist-enhanced -- --linux', 'Building Linux application');
  }
}

function createReadme() {
  const readme = `# Crisis Communications Generator - Standalone Application

## 🚀 AI-Enhanced Crisis Communication Platform

This standalone application includes all the advanced AI capabilities without requiring a web browser.

### ✨ Features

- **🎯 Multi-Stakeholder Communications**: Generate customized communications for different audiences
- **🤖 AI Analysis**: Advanced sentiment analysis and compliance checking
- **📊 Real-time Compliance**: Industry-specific regulatory compliance checking
- **🔍 Smart Templates**: Industry-specific crisis communication templates
- **💾 Offline Capable**: Works without internet connection for core features

### 🎛️ What's Included

- **React Frontend**: Modern, responsive user interface
- **Python AI Backend**: Advanced NLP and ML capabilities
- **Electron App**: Cross-platform desktop application
- **All Dependencies**: No additional setup required

### 🚀 How to Use

1. **Launch the Application**
   - Double-click the application icon
   - The app will automatically start the AI backend
   - No browser required!

2. **Create Crisis Communications**
   - Fill out the crisis communication form
   - Choose your industry and context
   - Generate professional communications

3. **Use AI Features**
   - Get AI analysis of your communications
   - Check compliance against regulations
   - Generate multi-stakeholder versions

### 🔧 Technical Details

- **Frontend**: React 19 + TypeScript + Material UI
- **Backend**: Python Flask with ML/NLP libraries
- **AI Models**: Transformers, spaCy, scikit-learn
- **Platform**: Electron for cross-platform compatibility

### 📋 System Requirements

- **Windows**: Windows 10 or later
- **macOS**: macOS 10.14 or later
- **Linux**: Ubuntu 18.04 or equivalent
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 2GB free space

### 🆘 Troubleshooting

If the app doesn't start:
1. Make sure Python is installed on your system
2. Check that no other application is using port 5001
3. Try running as administrator (Windows) or with sudo (Linux/Mac)

### 📞 Support

For issues or questions:
- Check the built-in help menu
- Report issues on GitHub
- Email support team

---

**Built with ❤️ using modern web technologies and AI**`;

  writeFileSync('electron-dist/README.md', readme);
  console.log('✅ README created');
}

function main() {
  try {
    checkPrerequisites();
    buildReactApp();
    buildElectronApp();
    createReadme();
    
    console.log('\n🎉 Build completed successfully!');
    console.log('📁 Built files are in: electron-dist/');
    console.log('\n🚀 Your standalone Crisis Communications Generator is ready!');
    console.log('\n💡 Features included:');
    console.log('   • Multi-stakeholder communications');
    console.log('   • AI analysis and compliance checking');
    console.log('   • Real-time sentiment analysis');
    console.log('   • Cross-platform compatibility');
    console.log('   • No browser required!');
    
  } catch (error) {
    console.error('❌ Build failed:', error.message);
    process.exit(1);
  }
}

main();
