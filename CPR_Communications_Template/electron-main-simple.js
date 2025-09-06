import { app, BrowserWindow, Menu, shell, dialog } from 'electron';
import { fileURLToPath } from 'url';
import path from 'path';
import { spawn } from 'child_process';
import { existsSync } from 'fs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

let mainWindow;
let pythonProcess;

// Platform-specific configurations
const isMac = process.platform === 'darwin';

const createWindow = () => {
  // Create the browser window
  mainWindow = new BrowserWindow({
    width: 1400,
    height: 900,
    minWidth: 1000,
    minHeight: 700,
    icon: path.join(__dirname, 'public', 'icon-512x512.png'),
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true,
      enableRemoteModule: false,
      webSecurity: false, // Allow loading local files
    },
    titleBarStyle: isMac ? 'hiddenInset' : 'default',
    show: false,
    backgroundColor: '#ffffff',
    title: 'Crisis Communications Generator'
  });

  // Start Python backend
  startPythonBackend();

  // Load the React app directly from dist
  const indexPath = path.join(__dirname, 'dist', 'index.html');
  
  if (existsSync(indexPath)) {
    console.log('Loading React app from:', indexPath);
    mainWindow.loadFile(indexPath);
  } else {
    console.log('React build not found, showing simple page');
    showSimplePage();
  }

  // Show window when ready
  mainWindow.once('ready-to-show', () => {
    mainWindow.show();
    if (isMac) {
      app.focus();
    }
  });

  // Handle external links
  mainWindow.webContents.setWindowOpenHandler(({ url }) => {
    shell.openExternal(url);
    return { action: 'deny' };
  });

  // Open dev tools in development
  if (process.env.NODE_ENV === 'development') {
    mainWindow.webContents.openDevTools();
  }

  mainWindow.on('closed', () => {
    mainWindow = null;
  });
};

const startPythonBackend = () => {
  const backendScript = path.join(__dirname, 'ai_web_interface.py');
  
  if (!existsSync(backendScript)) {
    console.log('Python backend script not found, running frontend only');
    return;
  }

  // Try to find Python executable
  const venvPaths = [
    path.join(__dirname, '.venv', 'bin', 'python'),
    path.join(__dirname, '.venv', 'Scripts', 'python.exe'),
  ];
  
  let pythonPath = 'python3';
  for (const venvPath of venvPaths) {
    if (existsSync(venvPath)) {
      pythonPath = venvPath;
      break;
    }
  }

  try {
    console.log('Starting Python backend...');
    pythonProcess = spawn(pythonPath, [backendScript], {
      cwd: __dirname,
      env: { ...process.env, FLASK_ENV: 'production' }
    });

    pythonProcess.stdout.on('data', (data) => {
      console.log('Python Backend:', data.toString());
    });

    pythonProcess.stderr.on('data', (data) => {
      console.error('Python Backend Error:', data.toString());
    });

    pythonProcess.on('error', (error) => {
      console.error('Failed to start Python backend:', error);
    });
  } catch (error) {
    console.error('Could not start Python backend:', error);
  }
};

const showSimplePage = () => {
  const simpleHTML = `
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>Crisis Communications Generator</title>
      <style>
        body {
          font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          color: white;
          display: flex;
          justify-content: center;
          align-items: center;
          height: 100vh;
          margin: 0;
          text-align: center;
        }
        .container {
          max-width: 600px;
          padding: 40px;
        }
        h1 {
          font-size: 48px;
          margin-bottom: 20px;
        }
        p {
          font-size: 18px;
          line-height: 1.6;
          margin-bottom: 30px;
        }
        .button {
          background: white;
          color: #667eea;
          padding: 15px 30px;
          border: none;
          border-radius: 8px;
          font-size: 16px;
          font-weight: 600;
          cursor: pointer;
          text-decoration: none;
          display: inline-block;
          margin: 10px;
          transition: transform 0.2s;
        }
        .button:hover {
          transform: translateY(-2px);
        }
      </style>
    </head>
    <body>
      <div class="container">
        <h1>🚀 Crisis Communications Generator</h1>
        <p>To use the full application, please build the React frontend first:</p>
        <p><strong>npm run build</strong></p>
        <p>Then restart this application.</p>
        <a href="#" onclick="location.reload()" class="button">🔄 Reload</a>
        <a href="https://github.com" class="button">📖 Documentation</a>
      </div>
    </body>
    </html>
  `;
  
  mainWindow.loadURL(`data:text/html;charset=utf-8,${encodeURIComponent(simpleHTML)}`);
};

// Create application menu
const createMenu = () => {
  const template = [
    ...(isMac ? [{
      label: app.getName(),
      submenu: [
        { role: 'about' },
        { type: 'separator' },
        { role: 'quit' }
      ]
    }] : []),
    {
      label: 'File',
      submenu: [
        {
          label: 'Reload',
          accelerator: 'CmdOrCtrl+R',
          click: () => {
            mainWindow.reload();
          }
        },
        { type: 'separator' },
        ...(isMac ? [] : [{ role: 'quit' }])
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
          { role: 'front' }
        ] : [])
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
  // Kill Python backend
  if (pythonProcess) {
    pythonProcess.kill();
  }
  
  if (!isMac) {
    app.quit();
  }
});

app.on('before-quit', () => {
  // Clean shutdown of Python backend
  if (pythonProcess) {
    pythonProcess.kill('SIGTERM');
    setTimeout(() => {
      if (pythonProcess) {
        pythonProcess.kill('SIGKILL');
      }
    }, 5000);
  }
});

export { mainWindow };
