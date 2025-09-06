import { exec } from 'child_process';
import { promisify } from 'util';
import { existsSync, copyFileSync, mkdirSync, rmSync, readFileSync, writeFileSync } from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const execAsync = promisify(exec);
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const CONFIG = {
  appName: 'Crisis Communications Generator',
  appId: 'com.crisis-communications.generator',
  version: '2.0.0',
  description: 'AI-Enhanced Crisis Communication Platform - Standalone Desktop App',
  author: 'Crisis Communications Team',
  platforms: ['win32', 'darwin', 'linux'],
  architectures: {
    win32: ['x64', 'ia32'],
    darwin: ['x64', 'arm64'],
    linux: ['x64']
  }
};

class StandaloneBuilder {
  constructor() {
    this.projectRoot = __dirname;
    this.distDir = path.join(this.projectRoot, 'electron-dist');
    this.buildDir = path.join(this.projectRoot, 'dist');
  }

  async build() {
    console.log(`🚀 Building ${CONFIG.appName} v${CONFIG.version}`);
    console.log('====================================');

    try {
      await this.validateEnvironment();
      await this.prepareEnvironment();
      await this.buildReactApp();
      await this.preparePythonEnvironment();
      await this.packageApplication();
      await this.createInstallers();
      
      console.log('✅ Build completed successfully!');
      console.log(`📦 Packages available in: ${this.distDir}`);
      this.showBuildSummary();
      
    } catch (error) {
      console.error('❌ Build failed:', error.message);
      process.exit(1);
    }
  }

  async validateEnvironment() {
    console.log('🔍 Validating build environment...');
    
    // Check Node.js version
    const nodeVersion = process.version;
    const majorVersion = parseInt(nodeVersion.split('.')[0].substring(1));
    if (majorVersion < 16) {
      throw new Error(`Node.js 16+ required, found ${nodeVersion}`);
    }
    
    // Check if package.json exists
    if (!existsSync(path.join(this.projectRoot, 'package.json'))) {
      throw new Error('package.json not found');
    }
    
    // Check Python
    try {
      await execAsync('python --version');
    } catch {
      try {
        await execAsync('python3 --version');
      } catch {
        throw new Error('Python not found. Please install Python 3.8+');
      }
    }
    
    console.log('✅ Environment validation passed');
  }

  async prepareEnvironment() {
    console.log('🧹 Preparing build environment...');
    
    // Clean previous builds
    if (existsSync(this.distDir)) {
      rmSync(this.distDir, { recursive: true, force: true });
    }
    mkdirSync(this.distDir, { recursive: true });
    
    // Update package.json for standalone build
    this.updatePackageJson();
    
    console.log('✅ Environment prepared');
  }

  updatePackageJson() {
    const packageJsonPath = path.join(this.projectRoot, 'package.json');
    const packageJson = JSON.parse(readFileSync(packageJsonPath, 'utf8'));
    
    // Update for standalone build
    packageJson.main = 'electron-main-standalone.js';
    packageJson.version = CONFIG.version;
    packageJson.description = CONFIG.description;
    
    // Update build configuration
    packageJson.build = {
      ...packageJson.build,
      appId: CONFIG.appId,
      productName: CONFIG.appName,
      copyright: `Copyright © ${new Date().getFullYear()} ${CONFIG.author}`,
      directories: {
        output: 'electron-dist'
      },
      files: [
        'dist/**/*',
        'electron-main-standalone.js',
        'preload-enhanced.js',
        'package.json',
        'ai_web_interface.py',
        'advanced_python_concept.py',
        'full_ai_crisis_demo.py',
        'ultra_advanced_working_demo.py',
        'requirements.txt',
        '.venv/**/*',
        '!.venv/lib/python*/site-packages/*/tests/**/*',
        '!.venv/lib/python*/site-packages/*/test/**/*',
        '!.venv/share/**/*',
        '!.venv/pyvenv.cfg',
        '!.venv/bin/pip*',
        '!.venv/bin/wheel*'
      ],
      extraResources: [
        {
          from: 'ai_web_interface.py',
          to: 'ai_web_interface.py'
        },
        {
          from: 'advanced_python_concept.py',
          to: 'advanced_python_concept.py'
        },
        {
          from: 'full_ai_crisis_demo.py',
          to: 'full_ai_crisis_demo.py'
        },
        {
          from: 'requirements.txt',
          to: 'requirements.txt'
        }
      ],
      mac: {
        icon: 'public/icon-512x512.png',
        category: 'public.app-category.productivity',
        hardenedRuntime: false,
        gatekeeperAssess: false,
        identity: null,
        signIgnore: [
          'node_modules',
          '.venv',
          '*.py',
          '*.txt',
          'dist'
        ],
        target: [
          {
            target: 'dmg',
            arch: ['x64', 'arm64']
          },
          {
            target: 'zip',
            arch: ['x64', 'arm64']
          }
        ],
        extendInfo: {
          CFBundleURLTypes: [
            {
              CFBundleURLName: CONFIG.appId,
              CFBundleURLSchemes: ['crisis-comms']
            }
          ],
          NSAppTransportSecurity: {
            NSAllowsArbitraryLoads: true,
            NSExceptionDomains: {
              'localhost': {
                NSExceptionAllowsInsecureHTTPLoads: true,
                NSExceptionMinimumTLSVersion: '1.0'
              }
            }
          }
        }
      },
      win: {
        icon: 'public/icon-512x512.png',
        target: [
          {
            target: 'nsis',
            arch: ['x64', 'ia32']
          },
          {
            target: 'portable',
            arch: ['x64', 'ia32']
          },
          {
            target: 'zip',
            arch: ['x64', 'ia32']
          }
        ],
        publisherName: CONFIG.author,
        verifyUpdateCodeSignature: false
      },
      linux: {
        icon: 'public/icon-512x512.png',
        category: 'Office',
        target: [
          {
            target: 'AppImage',
            arch: ['x64']
          },
          {
            target: 'deb',
            arch: ['x64']
          },
          {
            target: 'rpm',
            arch: ['x64']
          },
          {
            target: 'tar.gz',
            arch: ['x64']
          }
        ]
      },
      nsis: {
        oneClick: false,
        allowToChangeInstallationDirectory: true,
        createDesktopShortcut: true,
        createStartMenuShortcut: true,
        displayLanguageSelector: true,
        installerIcon: 'public/icon-512x512.png',
        uninstallerIcon: 'public/icon-512x512.png',
        installerHeaderIcon: 'public/icon-512x512.png',
        deleteAppDataOnUninstall: false,
        runAfterFinish: true
      },
      dmg: {
        title: `${CONFIG.appName} v${CONFIG.version}`,
        icon: 'public/icon-512x512.png',
        background: 'public/dmg-background.png',
        iconSize: 80,
        window: {
          width: 540,
          height: 380
        },
        contents: [
          {
            x: 130,
            y: 220,
            type: 'file'
          },
          {
            x: 410,
            y: 220,
            type: 'link',
            path: '/Applications'
          }
        ]
      }
    };
    
    writeFileSync(packageJsonPath, JSON.stringify(packageJson, null, 2));
    console.log('📝 Updated package.json for standalone build');
  }

  async buildReactApp() {
    console.log('⚛️  Building React application...');
    
    try {
      // Install dependencies if needed
      if (!existsSync(path.join(this.projectRoot, 'node_modules'))) {
        console.log('📦 Installing Node.js dependencies...');
        await execAsync('npm install', { cwd: this.projectRoot });
      }
      
      // Build React app
      console.log('🔨 Building frontend...');
      await execAsync('npm run build', { cwd: this.projectRoot });
      
      if (!existsSync(this.buildDir)) {
        throw new Error('React build failed - dist directory not found');
      }
      
      console.log('✅ React application built successfully');
      
    } catch (error) {
      throw new Error(`React build failed: ${error.message}`);
    }
  }

  async preparePythonEnvironment() {
    console.log('🐍 Preparing Python environment...');
    
    try {
      // Setup virtual environment if it doesn't exist
      const venvDir = path.join(this.projectRoot, '.venv');
      if (!existsSync(venvDir)) {
        console.log('📦 Creating Python virtual environment...');
        await execAsync('python -m venv .venv', { cwd: this.projectRoot });
      }
      
      // Install dependencies
      console.log('📦 Installing Python dependencies...');
      const pythonExec = process.platform === 'win32' 
        ? path.join(venvDir, 'Scripts', 'python.exe')
        : path.join(venvDir, 'bin', 'python');
      
      const pipExec = process.platform === 'win32'
        ? path.join(venvDir, 'Scripts', 'pip.exe')
        : path.join(venvDir, 'bin', 'pip');
      
      // Upgrade pip first
      await execAsync(`"${pipExec}" install --upgrade pip`, { cwd: this.projectRoot });
      
      // Install requirements
      await execAsync(`"${pipExec}" install -r requirements.txt`, { cwd: this.projectRoot });
      
      // Download spaCy models
      console.log('📚 Downloading NLP models...');
      await execAsync(`"${pythonExec}" -m spacy download en_core_web_sm`, { cwd: this.projectRoot });
      
      console.log('✅ Python environment prepared');
      
    } catch (error) {
      throw new Error(`Python environment setup failed: ${error.message}`);
    }
  }

  async packageApplication() {
    console.log('📦 Packaging Electron application...');
    
    try {
      // Install electron-builder if not present
      await execAsync('npm install --save-dev electron-builder', { cwd: this.projectRoot });
      
      // Build for current platform first
      console.log(`🔨 Building for ${process.platform}...`);
      await execAsync('npm run dist', { cwd: this.projectRoot });
      
      console.log('✅ Application packaged successfully');
      
    } catch (error) {
      throw new Error(`Packaging failed: ${error.message}`);
    }
  }

  async createInstallers() {
    console.log('💿 Creating platform-specific installers...');
    
    try {
      // Build for all platforms
      if (process.platform === 'darwin') {
        // On macOS, can build for macOS and Linux
        console.log('🍎 Building macOS packages...');
        await execAsync('npx electron-builder --mac --x64 --arm64', { cwd: this.projectRoot });
        
        console.log('🐧 Building Linux packages...');
        await execAsync('npx electron-builder --linux --x64', { cwd: this.projectRoot });
      }
      
      if (process.platform === 'win32') {
        // On Windows, build Windows packages
        console.log('🪟 Building Windows packages...');
        await execAsync('npx electron-builder --win --x64 --ia32', { cwd: this.projectRoot });
      }
      
      console.log('✅ Platform installers created');
      
    } catch (error) {
      console.warn(`⚠️  Some platform builds may have failed: ${error.message}`);
      // Don't throw here as partial builds are still useful
    }
  }

  showBuildSummary() {
    console.log('\n🎉 Build Summary');
    console.log('================');
    console.log(`App Name: ${CONFIG.appName}`);
    console.log(`Version: ${CONFIG.version}`);
    console.log(`Build Date: ${new Date().toISOString()}`);
    console.log(`Output Directory: ${this.distDir}`);
    
    console.log('\n📱 Platform Support:');
    console.log('- ✅ Standalone desktop application');
    console.log('- ✅ No browser required');
    console.log('- ✅ Internet connectivity for AI services');
    console.log('- ✅ Offline frontend functionality');
    console.log('- ✅ Cross-platform (Windows, macOS, Linux)');
    
    console.log('\n🔧 Features Included:');
    console.log('- ✅ AI-powered crisis communication analysis');
    console.log('- ✅ Multi-stakeholder communication generation');
    console.log('- ✅ Compliance checking and scoring');
    console.log('- ✅ Real-time sentiment analysis');
    console.log('- ✅ Industry-specific templates');
    console.log('- ✅ Professional formatting and export');
    
    console.log('\n🚀 Installation:');
    console.log('1. Navigate to the electron-dist folder');
    console.log('2. Install the appropriate package for your platform');
    console.log('3. Launch the application');
    console.log('4. Enjoy AI-enhanced crisis communications!');
    
    console.log('\n📝 Note: The application requires internet connectivity for AI services');
    console.log('but the frontend interface works offline.');
  }
}

// Run the build if called directly
if (import.meta.url === `file://${process.argv[1]}`) {
  const builder = new StandaloneBuilder();
  builder.build();
}

export default StandaloneBuilder;
