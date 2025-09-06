import { app, BrowserWindow, Menu, shell, dialog, ipcMain, Notification } from 'electron';
import { fileURLToPath } from 'url';
import path from 'path';
import { spawn } from 'child_process';
import { existsSync, writeFile, mkdir } from 'fs';
import { promisify } from 'util';
import os from 'os';
import axios from 'axios';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const writeFileAsync = promisify(writeFile);
const mkdirAsync = promisify(mkdir);

let mainWindow;
let pythonProcess;
let backendReady = false;
let backendPort = 5000;

// Platform-specific configurations
const isWindows = process.platform === 'win32';
const isMac = process.platform === 'darwin';
const isLinux = process.platform === 'linux';

// App configuration
const APP_CONFIG = {
  name: 'Crisis Communications Generator',
  version: '2.0.0',
  description: 'AI-Enhanced Crisis Communication Platform',
  author: 'Crisis Communications Team',
  backend: {
    host: 'localhost',
    port: 5000,
    timeout: 30000
  },
  window: {
    width: 1400,
    height: 900,
    minWidth: 1000,
    minHeight: 700
  }
};

const createWindow = () => {
  // Create the browser window
  mainWindow = new BrowserWindow({
    width: APP_CONFIG.window.width,
    height: APP_CONFIG.window.height,
    minWidth: APP_CONFIG.window.minWidth,
    minHeight: APP_CONFIG.window.minHeight,
    icon: getAppIcon(),
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true,
      enableRemoteModule: false,
      webSecurity: true,
      allowRunningInsecureContent: false,
      preload: path.join(__dirname, 'preload-enhanced.js')
    },
    titleBarStyle: isMac ? 'hiddenInset' : 'default',
    show: false,
    backgroundColor: '#ffffff',
    title: APP_CONFIG.name,
    vibrancy: isMac ? 'under-window' : undefined,
    webPreferences: {
      ...mainWindow?.webPreferences,
      backgroundThrottling: false // Keep app responsive
    }
  });

  // Set up IPC handlers
  setupIpcHandlers();

  // Start loading screen
  showLoadingScreen();

  // Start Python backend
  startPythonBackend()
    .then(() => {
      console.log('Backend started successfully');
      loadMainApplication();
    })
    .catch((error) => {
      console.error('Failed to start backend:', error);
      showErrorDialog('Backend Startup Failed', error.message);
    });

  // Show window when ready to prevent visual flash
  mainWindow.once('ready-to-show', () => {
    mainWindow.show();
    
    // Focus on app launch
    if (isMac) {
      app.focus();
    }
    
    // Show notification that app is ready
    if (Notification.isSupported()) {
      new Notification({
        title: APP_CONFIG.name,
        body: 'AI-Enhanced Crisis Communications ready!',
        icon: getAppIcon()
      }).show();
    }
  });

  // Handle external links
  mainWindow.webContents.setWindowOpenHandler(({ url }) => {
    shell.openExternal(url);
    return { action: 'deny' };
  });

  // Handle window closed
  mainWindow.on('closed', () => {
    mainWindow = null;
  });

  // Handle window events
  mainWindow.on('minimize', () => {
    if (isMac) {
      // On macOS, keep app running when minimized
      return false;
    }
  });

  // Handle network changes
  mainWindow.webContents.on('did-fail-load', (event, errorCode, errorDescription) => {
    console.error('Failed to load:', errorCode, errorDescription);
    showNetworkErrorPage();
  });
};

const getAppIcon = () => {
  const iconPaths = [
    path.join(__dirname, 'public', 'icon-512x512.png'),
    path.join(__dirname, 'dist', 'icon-512x512.png'),
    path.join(__dirname, 'assets', 'icon.png')
  ];
  
  for (const iconPath of iconPaths) {
    if (existsSync(iconPath)) {
      return iconPath;
    }
  }
  
  return undefined;
};

const showLoadingScreen = () => {
  const loadingHTML = `
    <!DOCTYPE html>
    <html>
    <head>
      <title>Loading ${APP_CONFIG.name}</title>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <style>
        * {
          margin: 0;
          padding: 0;
          box-sizing: border-box;
        }
        
        body {
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          color: white;
          font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
          display: flex;
          justify-content: center;
          align-items: center;
          height: 100vh;
          overflow: hidden;
          animation: gradientShift 10s ease infinite;
        }
        
        @keyframes gradientShift {
          0%, 100% { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
          50% { background: linear-gradient(135deg, #764ba2 0%, #667eea 100%); }
        }
        
        .loading-container {
          text-align: center;
          max-width: 500px;
          padding: 60px 40px;
          backdrop-filter: blur(10px);
          background: rgba(255, 255, 255, 0.1);
          border-radius: 20px;
          border: 1px solid rgba(255, 255, 255, 0.2);
          box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }
        
        .logo {
          font-size: 64px;
          margin-bottom: 20px;
          animation: bounce 2s ease-in-out infinite;
        }
        
        @keyframes bounce {
          0%, 20%, 50%, 80%, 100% { transform: translateY(0); }
          40% { transform: translateY(-10px); }
          60% { transform: translateY(-5px); }
        }
        
        .title {
          font-size: 32px;
          font-weight: 300;
          margin-bottom: 10px;
          letter-spacing: -0.5px;
        }
        
        .subtitle {
          font-size: 18px;
          opacity: 0.9;
          margin-bottom: 40px;
          font-weight: 400;
        }
        
        .spinner {
          border: 4px solid rgba(255,255,255,0.3);
          border-radius: 50%;
          border-top: 4px solid white;
          width: 50px;
          height: 50px;
          animation: spin 1s linear infinite;
          margin: 0 auto 30px;
        }
        
        @keyframes spin {
          0% { transform: rotate(0deg); }
          100% { transform: rotate(360deg); }
        }
        
        .status {
          font-size: 16px;
          opacity: 0.9;
          margin-bottom: 30px;
          min-height: 24px;
          font-weight: 500;
        }
        
        .features {
          margin-top: 30px;
          font-size: 14px;
          opacity: 0.8;
          line-height: 1.8;
          background: rgba(255, 255, 255, 0.1);
          padding: 20px;
          border-radius: 10px;
          border: 1px solid rgba(255, 255, 255, 0.2);
        }
        
        .feature-item {
          margin: 8px 0;
          display: flex;
          align-items: center;
          justify-content: flex-start;
          text-align: left;
        }
        
        .feature-icon {
          margin-right: 12px;
          font-size: 16px;
        }
        
        .progress-bar {
          width: 100%;
          height: 4px;
          background: rgba(255, 255, 255, 0.2);
          border-radius: 2px;
          overflow: hidden;
          margin: 20px 0;
        }
        
        .progress-fill {
          height: 100%;
          background: linear-gradient(90deg, #fff, rgba(255,255,255,0.8));
          border-radius: 2px;
          width: 0%;
          animation: progress 8s ease-in-out infinite;
        }
        
        @keyframes progress {
          0% { width: 0%; }
          50% { width: 70%; }
          100% { width: 100%; }
        }
      </style>
    </head>
    <body>
      <div class="loading-container">
        <div class="logo">🚀</div>
        <h1 class="title">${APP_CONFIG.name}</h1>
        <p class="subtitle">${APP_CONFIG.description}</p>
        <div class="spinner"></div>
        <div class="status" id="status">Initializing AI systems...</div>
        <div class="progress-bar">
          <div class="progress-fill"></div>
        </div>
        <div class="features">
          <div class="feature-item">
            <span class="feature-icon">✨</span>
            Multi-Stakeholder Communications
          </div>
          <div class="feature-item">
            <span class="feature-icon">🤖</span>
            AI Analysis & Compliance Check
          </div>
          <div class="feature-item">
            <span class="feature-icon">📊</span>
            Real-time Sentiment Analysis
          </div>
          <div class="feature-item">
            <span class="feature-icon">🎯</span>
            Industry-Specific Templates
          </div>
          <div class="feature-item">
            <span class="feature-icon">🌐</span>
            Internet-Connected AI Services
          </div>
          <div class="feature-item">
            <span class="feature-icon">💾</span>
            Standalone Desktop Application
          </div>
        </div>
      </div>
      <script>
        const statuses = [
          'Initializing AI systems...',
          'Loading natural language models...',
          'Setting up compliance frameworks...',
          'Preparing sentiment analysis...',
          'Connecting to AI services...',
          'Starting backend services...',
          'Optimizing performance...',
          'Almost ready...'
        ];
        
        let currentStatus = 0;
        const statusElement = document.getElementById('status');
        
        const updateStatus = () => {
          statusElement.textContent = statuses[currentStatus];
          currentStatus = (currentStatus + 1) % statuses.length;
        };
        
        // Initial update
        updateStatus();
        
        // Update every 2 seconds
        setInterval(updateStatus, 2000);
        
        // Listen for backend ready event
        window.addEventListener('backend-ready', () => {
          statusElement.textContent = 'Loading application...';
        });
      </script>
    </body>
    </html>
  `;
  
  mainWindow.loadURL(`data:text/html;charset=utf-8,${encodeURIComponent(loadingHTML)}`);
};

const showNetworkErrorPage = () => {
  const errorHTML = `
    <!DOCTYPE html>
    <html>
    <head>
      <title>Connection Error - ${APP_CONFIG.name}</title>
      <meta charset="UTF-8">
      <style>
        body {
          font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
          background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
          color: white;
          display: flex;
          justify-content: center;
          align-items: center;
          height: 100vh;
          margin: 0;
        }
        .error-container {
          text-align: center;
          max-width: 500px;
          padding: 40px;
          background: rgba(255, 255, 255, 0.1);
          border-radius: 20px;
          backdrop-filter: blur(10px);
        }
        .error-icon { font-size: 48px; margin-bottom: 20px; }
        .error-title { font-size: 24px; margin-bottom: 15px; }
        .error-message { font-size: 16px; opacity: 0.9; margin-bottom: 30px; }
        .retry-button {
          background: white;
          color: #ff6b6b;
          border: none;
          padding: 12px 24px;
          border-radius: 8px;
          font-size: 16px;
          cursor: pointer;
          font-weight: 600;
        }
        .retry-button:hover {
          background: #f8f9fa;
        }
      </style>
    </head>
    <body>
      <div class="error-container">
        <div class="error-icon">⚠️</div>
        <h1 class="error-title">Connection Error</h1>
        <p class="error-message">
          Unable to connect to the AI backend. Please check your internet connection and try again.
        </p>
        <button class="retry-button" onclick="location.reload()">
          Retry Connection
        </button>
      </div>
    </body>
    </html>
  `;
  
  mainWindow.loadURL(`data:text/html;charset=utf-8,${encodeURIComponent(errorHTML)}`);
};

const findPythonExecutable = () => {
  const possiblePaths = [
    // Virtual environment paths
    path.join(__dirname, '.venv', 'bin', 'python'),
    path.join(__dirname, '.venv', 'Scripts', 'python.exe'),
    path.join(__dirname, 'venv', 'bin', 'python'),
    path.join(__dirname, 'venv', 'Scripts', 'python.exe'),
    
    // System Python paths
    '/usr/bin/python3',
    '/usr/local/bin/python3',
    'python3',
    'python'
  ];
  
  // On Windows, prioritize python over python3
  if (isWindows) {
    possiblePaths.splice(-2, 2, 'python', 'python3');
  }
  
  for (const pythonPath of possiblePaths) {
    if (existsSync(pythonPath)) {
      return pythonPath;
    }
  }
  
  return isWindows ? 'python' : 'python3';
};

const startPythonBackend = async () => {
  return new Promise((resolve, reject) => {
    const pythonPath = findPythonExecutable();
    const backendScript = path.join(__dirname, 'ai_web_interface.py');
    
    console.log('Starting Python backend:', {
      python: pythonPath,
      script: backendScript,
      cwd: __dirname
    });
    
    if (!existsSync(backendScript)) {
      reject(new Error(`Backend script not found: ${backendScript}`));
      return;
    }
    
    pythonProcess = spawn(pythonPath, [backendScript, '--port', backendPort.toString()], {
      cwd: __dirname,
      env: { 
        ...process.env, 
        FLASK_ENV: 'production',
        PYTHONUNBUFFERED: '1',
        FLASK_APP: 'ai_web_interface.py'
      },
      stdio: ['pipe', 'pipe', 'pipe']
    });
    
    let startupComplete = false;
    
    pythonProcess.stdout.on('data', (data) => {
      const output = data.toString();
      console.log('Python Backend:', output);
      
      // Check if backend is ready
      if ((output.includes('Serving Flask app') || 
           output.includes('Running on') ||
           output.includes('AI System Ready') ||
           output.includes('* Debug mode:')) && !startupComplete) {
        
        // Wait a bit more for full initialization
        setTimeout(async () => {
          try {
            // Test backend connectivity
            const response = await axios.get(`http://localhost:${backendPort}/health`, {
              timeout: 5000
            });
            
            if (response.status === 200) {
              backendReady = true;
              startupComplete = true;
              
              // Notify frontend
              mainWindow.webContents.executeJavaScript(`
                window.dispatchEvent(new CustomEvent('backend-ready'));
              `);
              
              resolve();
            } else {
              throw new Error('Backend health check failed');
            }
          } catch (error) {
            console.error('Backend health check failed:', error.message);
            // Try again in case it's still starting up
            setTimeout(() => resolve(), 2000);
          }
        }, 3000);
      }
    });
    
    pythonProcess.stderr.on('data', (data) => {
      const error = data.toString();
      console.error('Python Backend Error:', error);
      
      // Don't reject on warnings, only on actual startup failures
      if (error.includes('Address already in use')) {
        backendPort = backendPort + 1;
        console.log(`Port ${backendPort - 1} in use, trying ${backendPort}`);
        
        // Kill current process and try new port
        pythonProcess.kill();
        setTimeout(() => {
          startPythonBackend().then(resolve).catch(reject);
        }, 1000);
      } else if (error.includes('Permission denied') ||
                 error.includes('ModuleNotFoundError') ||
                 error.includes('ImportError')) {
        reject(new Error(error));
      }
    });
    
    pythonProcess.on('close', (code) => {
      console.log(`Python backend process exited with code ${code}`);
      if (code !== 0 && !backendReady) {
        reject(new Error(`Python backend failed to start (exit code: ${code})`));
      }
    });
    
    pythonProcess.on('error', (error) => {
      console.error('Failed to start Python backend:', error);
      reject(error);
    });
    
    // Timeout after 30 seconds
    setTimeout(() => {
      if (!backendReady && !startupComplete) {
        reject(new Error('Backend startup timeout'));
      }
    }, APP_CONFIG.backend.timeout);
  });
};

const loadMainApplication = () => {
  const isDev = process.env.NODE_ENV === 'development';
  
  if (isDev) {
    mainWindow.loadURL('http://localhost:5173');
    mainWindow.webContents.openDevTools();
  } else {
    // In production, serve from the built files
    const indexPath = path.join(__dirname, 'dist', 'index.html');
    
    if (existsSync(indexPath)) {
      mainWindow.loadFile(indexPath);
    } else {
      console.error('Built application not found. Run npm run build first.');
      showErrorDialog(
        'Application Not Built',
        'The application needs to be built first. Please run "npm run build" and try again.'
      );
    }
  }
};

const setupIpcHandlers = () => {
  // App information
  ipcMain.handle('get-app-version', () => APP_CONFIG.version);
  ipcMain.handle('get-system-info', () => ({
    platform: process.platform,
    arch: process.arch,
    version: process.version,
    appVersion: APP_CONFIG.version
  }));
  
  // External links
  ipcMain.handle('open-external', (event, url) => {
    shell.openExternal(url);
  });
  
  // Backend communication
  ipcMain.handle('check-backend-status', async () => {
    try {
      const response = await axios.get(`http://localhost:${backendPort}/health`, {
        timeout: 5000
      });
      return { status: 'running', port: backendPort, health: response.data };
    } catch (error) {
      return { status: 'error', error: error.message };
    }
  });
  
  ipcMain.handle('restart-backend', async () => {
    if (pythonProcess) {
      pythonProcess.kill();
    }
    backendReady = false;
    
    try {
      await startPythonBackend();
      return { success: true };
    } catch (error) {
      return { success: false, error: error.message };
    }
  });
  
  // API proxy for secure communication
  ipcMain.handle('api-request', async (event, endpoint, options = {}) => {
    try {
      const url = `http://localhost:${backendPort}${endpoint}`;
      const config = {
        timeout: options.timeout || 30000,
        ...options
      };
      
      const response = await axios(url, config);
      return { success: true, data: response.data };
    } catch (error) {
      console.error('API request failed:', error);
      return { 
        success: false, 
        error: error.message,
        status: error.response?.status
      };
    }
  });
  
  // File operations
  ipcMain.handle('show-save-dialog', async (event, options) => {
    const result = await dialog.showSaveDialog(mainWindow, options);
    return result;
  });
  
  ipcMain.handle('write-file', async (event, filePath, content) => {
    try {
      // Ensure directory exists
      const dir = path.dirname(filePath);
      await mkdirAsync(dir, { recursive: true });
      
      await writeFileAsync(filePath, content, 'utf8');
      return { success: true };
    } catch (error) {
      return { success: false, error: error.message };
    }
  });
  
  // Notifications
  ipcMain.handle('show-notification', (event, title, body) => {
    if (Notification.isSupported()) {
      new Notification({ title, body, icon: getAppIcon() }).show();
      return true;
    }
    return false;
  });
  
  // Window controls
  ipcMain.handle('window-minimize', () => {
    mainWindow.minimize();
  });
  
  ipcMain.handle('window-maximize', () => {
    if (mainWindow.isMaximized()) {
      mainWindow.unmaximize();
    } else {
      mainWindow.maximize();
    }
  });
  
  ipcMain.handle('window-close', () => {
    mainWindow.close();
  });
  
  // Development tools
  ipcMain.handle('open-dev-tools', () => {
    mainWindow.webContents.openDevTools();
  });
};

const showErrorDialog = (title, message) => {
  dialog.showErrorBox(
    title,
    `${message}\n\nTroubleshooting:\n1. Ensure Python is installed\n2. Run: pip install -r requirements.txt\n3. Check internet connection\n4. Restart the application`
  );
};

// Create application menu
const createMenu = () => {
  const template = [
    ...(isMac ? [{
      label: app.getName(),
      submenu: [
        { 
          label: `About ${APP_CONFIG.name}`,
          click: () => {
            dialog.showMessageBox(mainWindow, {
              type: 'info',
              title: `About ${APP_CONFIG.name}`,
              message: APP_CONFIG.name,
              detail: `Version: ${APP_CONFIG.version}\n${APP_CONFIG.description}\n\nBuilt with Electron, React, and Python Flask.\nInternet-connected AI services for crisis communications.`
            });
          }
        },
        { type: 'separator' },
        { 
          label: 'Preferences',
          accelerator: 'CmdOrCtrl+,',
          click: () => {
            // TODO: Open preferences window
            mainWindow.webContents.send('menu-action', 'preferences');
          }
        },
        { type: 'separator' },
        { role: 'services' },
        { type: 'separator' },
        { role: 'hide' },
        { role: 'hideothers' },
        { role: 'unhide' },
        { type: 'separator' },
        { role: 'quit' }
      ]
    }] : []),
    {
      label: 'File',
      submenu: [
        {
          label: 'New Communication',
          accelerator: 'CmdOrCtrl+N',
          click: () => {
            mainWindow.webContents.send('menu-action', 'new-communication');
          }
        },
        {
          label: 'Save Communication',
          accelerator: 'CmdOrCtrl+S',
          click: () => {
            mainWindow.webContents.send('menu-action', 'save-communication');
          }
        },
        { type: 'separator' },
        {
          label: 'Export as PDF',
          accelerator: 'CmdOrCtrl+E',
          click: () => {
            mainWindow.webContents.send('menu-action', 'export-pdf');
          }
        },
        { type: 'separator' },
        ...(isMac ? [] : [{ role: 'quit' }])
      ]
    },
    {
      label: 'Edit',
      submenu: [
        { role: 'undo' },
        { role: 'redo' },
        { type: 'separator' },
        { role: 'cut' },
        { role: 'copy' },
        { role: 'paste' },
        { role: 'selectall' }
      ]
    },
    {
      label: 'AI Tools',
      submenu: [
        {
          label: 'Quick Analysis',
          accelerator: 'CmdOrCtrl+Q',
          click: () => {
            mainWindow.webContents.send('menu-action', 'quick-analysis');
          }
        },
        {
          label: 'Compliance Check',
          accelerator: 'CmdOrCtrl+K',
          click: () => {
            mainWindow.webContents.send('menu-action', 'compliance-check');
          }
        },
        {
          label: 'Multi-Stakeholder Generation',
          accelerator: 'CmdOrCtrl+M',
          click: () => {
            mainWindow.webContents.send('menu-action', 'multi-stakeholder');
          }
        },
        { type: 'separator' },
        {
          label: 'Restart AI Backend',
          click: async () => {
            const result = await dialog.showMessageBox(mainWindow, {
              type: 'question',
              buttons: ['Cancel', 'Restart'],
              defaultId: 1,
              message: 'Restart AI Backend?',
              detail: 'This will restart the Python AI backend. Any ongoing operations will be cancelled.'
            });
            
            if (result.response === 1) {
              // Restart backend
              if (pythonProcess) {
                pythonProcess.kill();
              }
              showLoadingScreen();
              try {
                await startPythonBackend();
                loadMainApplication();
              } catch (error) {
                showErrorDialog('Restart Failed', error.message);
              }
            }
          }
        }
      ]
    },
    {
      label: 'View',
      submenu: [
        { role: 'reload' },
        { role: 'forceReload' },
        { role: 'toggleDevTools' },
        { type: 'separator' },
        { role: 'resetZoom' },
        { role: 'zoomIn' },
        { role: 'zoomOut' },
        { type: 'separator' },
        { role: 'togglefullscreen' }
      ]
    },
    {
      label: 'Window',
      submenu: [
        { role: 'minimize' },
        { role: 'close' },
        ...(isMac ? [
          { type: 'separator' },
          { role: 'front' },
          { type: 'separator' },
          { role: 'window' }
        ] : [])
      ]
    },
    {
      label: 'Help',
      submenu: [
        {
          label: 'User Guide',
          click: () => {
            shell.openExternal('https://github.com/crisis-communications/generator/wiki');
          }
        },
        {
          label: 'Keyboard Shortcuts',
          click: () => {
            dialog.showMessageBox(mainWindow, {
              type: 'info',
              title: 'Keyboard Shortcuts',
              message: 'Keyboard Shortcuts',
              detail: `Ctrl/Cmd + N: New Communication
Ctrl/Cmd + S: Save Communication
Ctrl/Cmd + E: Export as PDF
Ctrl/Cmd + Q: Quick Analysis
Ctrl/Cmd + K: Compliance Check
Ctrl/Cmd + M: Multi-Stakeholder Generation`
            });
          }
        },
        { type: 'separator' },
        {
          label: 'Check for Updates',
          click: () => {
            // TODO: Implement update checking
            dialog.showMessageBox(mainWindow, {
              type: 'info',
              title: 'Updates',
              message: 'You have the latest version!',
              detail: `Current version: ${APP_CONFIG.version}`
            });
          }
        },
        {
          label: 'Report Issue',
          click: () => {
            shell.openExternal('https://github.com/crisis-communications/generator/issues');
          }
        },
        ...(!isMac ? [{
          type: 'separator'
        }, {
          label: `About ${APP_CONFIG.name}`,
          click: () => {
            dialog.showMessageBox(mainWindow, {
              type: 'info',
              title: `About ${APP_CONFIG.name}`,
              message: APP_CONFIG.name,
              detail: `Version: ${APP_CONFIG.version}\n${APP_CONFIG.description}\n\nBuilt with Electron, React, and Python Flask.\nInternet-connected AI services for crisis communications.`
            });
          }
        }] : [])
      ]
    }
  ];

  const menu = Menu.buildFromTemplate(template);
  Menu.setApplicationMenu(menu);
};

// App event handlers
app.whenReady().then(() => {
  createWindow();
  createMenu();

  app.on('activate', () => {
    if (BrowserWindow.getAllWindows().length === 0) {
      createWindow();
    }
  });
});

app.on('window-all-closed', () => {
  // Kill Python process
  if (pythonProcess) {
    pythonProcess.kill();
  }
  
  if (!isMac) {
    app.quit();
  }
});

app.on('before-quit', () => {
  // Clean shutdown
  if (pythonProcess) {
    pythonProcess.kill();
  }
});

// Security: Prevent new window creation
app.on('web-contents-created', (event, contents) => {
  contents.on('new-window', (navigationEvent, navigationUrl) => {
    navigationEvent.preventDefault();
    shell.openExternal(navigationUrl);
  });
});

// Handle certificate errors (for development)
app.on('certificate-error', (event, webContents, url, error, certificate, callback) => {
  if (url.startsWith('http://localhost')) {
    // In development, ignore certificate errors for localhost
    event.preventDefault();
    callback(true);
  } else {
    callback(false);
  }
});

console.log(`${APP_CONFIG.name} v${APP_CONFIG.version} starting...`);
