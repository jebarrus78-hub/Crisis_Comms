import { app, BrowserWindow, Menu, shell, dialog, ipcMain } from 'electron';
import { fileURLToPath } from 'url';
import path from 'path';
import { spawn } from 'child_process';
import { existsSync } from 'fs';
import os from 'os';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

let mainWindow;
let pythonProcess;
let backendReady = false;

// Platform-specific configurations
const isWindows = process.platform === 'win32';
const isMac = process.platform === 'darwin';
const isLinux = process.platform === 'linux';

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
      webSecurity: true,
      preload: path.join(__dirname, 'preload.js')
    },
    titleBarStyle: isMac ? 'hiddenInset' : 'default',
    show: false,
    backgroundColor: '#ffffff',
    title: 'Crisis Communications Generator - AI Enhanced'
  });

  // Start loading screen
  showLoadingScreen();

  // Load React app immediately (no need to wait for backend)
  setTimeout(() => {
    console.log('Loading React app...');
    loadReactApp();
  }, 2000); // Give loading screen a moment to show

  // Start Python backend in parallel (doesn't block UI)
  startPythonBackend().then(() => {
    console.log('Backend ready and available for AI features');
  }).catch((error) => {
    console.error('Backend failed, AI features will be unavailable:', error);
  });

  // Show window when ready to prevent visual flash
  mainWindow.once('ready-to-show', () => {
    mainWindow.show();
    
    // Focus on app launch
    if (isMac) {
      app.focus();
    }
  });

  // Handle external links
  mainWindow.webContents.setWindowOpenHandler(({ url }) => {
    shell.openExternal(url);
    return { action: 'deny' };
  });

  // Add web contents event handlers for debugging
  mainWindow.webContents.on('did-start-loading', () => {
    console.log('Web contents started loading');
  });

  mainWindow.webContents.on('did-finish-load', () => {
    console.log('Web contents finished loading');
    console.log('Current URL:', mainWindow.webContents.getURL());
  });

  mainWindow.webContents.on('did-fail-load', (event, errorCode, errorDescription, validatedURL) => {
    console.error('Web contents failed to load:', errorCode, errorDescription, validatedURL);
    if (!validatedURL.includes('data:text/html')) {
      console.log('Loading failed, falling back to standalone app');
      setTimeout(() => {
        showStandaloneApp();
      }, 1000);
    }
  });

  mainWindow.webContents.on('crashed', () => {
    console.error('Web contents crashed');
    setTimeout(() => {
      showStandaloneApp();
    }, 1000);
  });

  // Handle window closed
  mainWindow.on('closed', () => {
    mainWindow = null;
  });
};

const showLoadingScreen = () => {
  const loadingHTML = `
    <!DOCTYPE html>
    <html>
    <head>
      <title>Loading Crisis Communications Generator</title>
      <style>
        body {
          margin: 0;
          padding: 0;
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          color: white;
          font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
          display: flex;
          justify-content: center;
          align-items: center;
          height: 100vh;
          overflow: hidden;
        }
        .loading-container {
          text-align: center;
          max-width: 400px;
          padding: 40px;
        }
        .logo {
          font-size: 48px;
          margin-bottom: 20px;
        }
        .title {
          font-size: 28px;
          font-weight: 300;
          margin-bottom: 10px;
        }
        .subtitle {
          font-size: 16px;
          opacity: 0.8;
          margin-bottom: 40px;
        }
        .spinner {
          border: 3px solid rgba(255,255,255,0.3);
          border-radius: 50%;
          border-top: 3px solid white;
          width: 40px;
          height: 40px;
          animation: spin 1s linear infinite;
          margin: 0 auto 20px;
        }
        @keyframes spin {
          0% { transform: rotate(0deg); }
          100% { transform: rotate(360deg); }
        }
        .status {
          font-size: 14px;
          opacity: 0.9;
          margin-top: 20px;
        }
        .features {
          margin-top: 30px;
          font-size: 12px;
          opacity: 0.7;
          line-height: 1.5;
        }
      </style>
    </head>
    <body>
      <div class="loading-container">
        <div class="logo">🚀</div>
        <h1 class="title">Crisis Communications Generator</h1>
        <p class="subtitle">AI-Enhanced Crisis Communication Platform</p>
        <div class="spinner"></div>
        <div class="status" id="status">Initializing application...</div>
        <div class="features">
          ✨ Professional Templates<br>
          📝 Crisis Communication Tools<br>
          📊 Multi-Stakeholder Support<br>
          🎯 Export & Formatting
        </div>
      </div>
      <script>
        const statuses = [
          'Initializing application...',
          'Loading interface...',
          'Preparing templates...',
          'Almost ready...'
        ];
        let currentStatus = 0;
        setInterval(() => {
          document.getElementById('status').textContent = statuses[currentStatus];
          currentStatus = (currentStatus + 1) % statuses.length;
        }, 1500);
      </script>
    </body>
    </html>
  `;
  
  mainWindow.loadURL(`data:text/html;charset=utf-8,${encodeURIComponent(loadingHTML)}`);
};

const startPythonBackend = async () => {
  return new Promise((resolve, reject) => {
    // Check if this is a standalone app (no Python backend)
    const backendScript = path.join(__dirname, 'ai_web_interface.py');
    const isStandalone = !existsSync(backendScript);
    
    if (isStandalone) {
      console.log('Running in standalone mode - no Python backend required');
      backendReady = true;
      setTimeout(() => resolve(), 1000);
      return;
    }
    
    // Find Python executable
    let pythonCmd = 'python3';
    
    if (isWindows) {
      pythonCmd = 'python';
    }
    
    // Try to find virtual environment
    const venvPaths = [
      path.join(__dirname, '.venv', 'bin', 'python'),
      path.join(__dirname, '.venv', 'Scripts', 'python.exe'),
      path.join(__dirname, 'venv', 'bin', 'python'),
      path.join(__dirname, 'venv', 'Scripts', 'python.exe')
    ];
    
    let pythonPath = pythonCmd;
    for (const venvPath of venvPaths) {
      if (existsSync(venvPath)) {
        pythonPath = venvPath;
        break;
      }
    }
    
    console.log('Starting Python backend with:', pythonPath);
    
    try {
      pythonProcess = spawn(pythonPath, [backendScript], {
        cwd: __dirname,
        env: { ...process.env, FLASK_ENV: 'production' }
      });
      
      pythonProcess.stdout.on('data', (data) => {
        const output = data.toString();
        console.log('Python Backend:', output);
        
        // Check if backend is ready
        if (output.includes('Serving Flask app') || output.includes('AI System Ready')) {
          // Wait a bit more for full initialization
          setTimeout(() => {
            backendReady = true;
            resolve();
          }, 3000);
        }
      });
      
      pythonProcess.stderr.on('data', (data) => {
        const error = data.toString();
        console.error('Python Backend Error:', error);
        
        // Don't reject on warnings, only on actual startup failures
        if (error.includes('Address already in use') || 
            error.includes('Permission denied') ||
            error.includes('ModuleNotFoundError')) {
          console.warn('Python backend failed, falling back to standalone mode');
          backendReady = true;
          resolve();
        }
      });
      
      pythonProcess.on('close', (code) => {
        console.log(`Python backend process exited with code ${code}`);
        if (code !== 0 && !backendReady) {
          console.warn('Python backend failed, falling back to standalone mode');
          backendReady = true;
          resolve();
        }
      });
      
      pythonProcess.on('error', (error) => {
        console.error('Failed to start Python backend:', error);
        console.warn('Falling back to standalone mode');
        backendReady = true;
        resolve();
      });
      
      // Timeout after 10 seconds for standalone apps
      setTimeout(() => {
        if (!backendReady) {
          console.warn('Backend startup timeout, falling back to standalone mode');
          backendReady = true;
          resolve();
        }
      }, 10000);
      
    } catch (error) {
      console.warn('Could not start Python backend, running in standalone mode:', error);
      backendReady = true;
      resolve();
    }
  });
};

const loadReactApp = () => {
  // Load the main application
  const isDev = process.env.NODE_ENV === 'development';
  
  if (isDev) {
    console.log('Development mode: loading from localhost:5173');
    mainWindow.loadURL('http://localhost:5173');
    mainWindow.webContents.openDevTools();
  } else {
    // In production, serve from the built files
    const indexPath = path.join(__dirname, 'dist', 'index.html');
    console.log('Production mode: loading from', indexPath);
    console.log('File exists:', existsSync(indexPath));
    
    if (existsSync(indexPath)) {
      console.log('Loading React app from dist/index.html');
      
      // Load the React app
      mainWindow.loadFile(indexPath).then(() => {
        console.log('React app loaded successfully');
      }).catch((error) => {
        console.error('Failed to load React app:', error);
        console.log('Falling back to standalone app due to React load error');
        setTimeout(() => {
          showStandaloneApp();
        }, 1000);
      });
      
    } else {
      console.log('dist/index.html not found, showing standalone app immediately');
      showStandaloneApp();
    }
  }
};

const showStandaloneApp = () => {
  const standaloneHTML = `
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>Crisis Communications Generator</title>
      <style>
        * {
          margin: 0;
          padding: 0;
          box-sizing: border-box;
        }
        
        body {
          font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          color: #333;
          min-height: 100vh;
          display: flex;
          flex-direction: column;
        }
        
        .header {
          background: rgba(255, 255, 255, 0.95);
          backdrop-filter: blur(10px);
          padding: 20px;
          box-shadow: 0 2px 20px rgba(0, 0, 0, 0.1);
        }
        
        .header h1 {
          color: #667eea;
          font-size: 28px;
          font-weight: 600;
        }
        
        .header p {
          color: #666;
          margin-top: 5px;
        }
        
        .container {
          flex: 1;
          max-width: 1200px;
          margin: 0 auto;
          padding: 40px 20px;
          width: 100%;
        }
        
        .card {
          background: white;
          border-radius: 12px;
          padding: 30px;
          box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
          margin-bottom: 30px;
        }
        
        .form-group {
          margin-bottom: 20px;
        }
        
        label {
          display: block;
          margin-bottom: 8px;
          font-weight: 600;
          color: #333;
        }
        
        input, textarea, select {
          width: 100%;
          padding: 12px;
          border: 2px solid #e1e5e9;
          border-radius: 8px;
          font-size: 16px;
          transition: border-color 0.3s;
        }
        
        input:focus, textarea:focus, select:focus {
          outline: none;
          border-color: #667eea;
        }
        
        textarea {
          min-height: 120px;
          resize: vertical;
        }
        
        .btn {
          background: #667eea;
          color: white;
          border: none;
          padding: 12px 24px;
          border-radius: 8px;
          font-size: 16px;
          font-weight: 600;
          cursor: pointer;
          transition: background 0.3s;
          margin-right: 10px;
        }
        
        .btn:hover {
          background: #5a67d8;
        }
        
        .btn-secondary {
          background: #e2e8f0;
          color: #4a5568;
        }
        
        .btn-secondary:hover {
          background: #cbd5e0;
        }
        
        .output {
          background: #f7fafc;
          border: 2px solid #e2e8f0;
          border-radius: 8px;
          padding: 20px;
          white-space: pre-wrap;
          font-family: 'Courier New', monospace;
          min-height: 200px;
          margin-top: 20px;
        }
        
        .grid {
          display: grid;
          grid-template-columns: 1fr 1fr;
          gap: 20px;
        }
        
        @media (max-width: 768px) {
          .grid {
            grid-template-columns: 1fr;
          }
        }
        
        .status-banner {
          background: #fef5e7;
          border: 1px solid #f6ad55;
          border-radius: 8px;
          padding: 15px;
          margin-bottom: 20px;
          color: #744210;
        }
        
        .feature-list {
          list-style: none;
          padding: 0;
        }
        
        .feature-list li {
          padding: 8px 0;
          border-bottom: 1px solid #e2e8f0;
        }
        
        .feature-list li:last-child {
          border-bottom: none;
        }
      </style>
    </head>
    <body>
      <div class="header">
        <h1>🚀 Crisis Communications Generator</h1>
        <p>Professional Crisis Communication Templates</p>
      </div>
      
      <div class="container">
        <div class="status-banner">
          <strong>Standalone Mode:</strong> Running with core features. AI-powered analysis requires the full installation with Python backend.
        </div>
        
        <div class="card">
          <h2>Generate Crisis Communication</h2>
          <form id="crisis-form">
            <div class="grid">
              <div class="form-group">
                <label for="incident-type">Incident Type</label>
                <select id="incident-type">
                  <option value="data-breach">Data Breach</option>
                  <option value="product-recall">Product Recall</option>
                  <option value="service-outage">Service Outage</option>
                  <option value="financial-issue">Financial Issue</option>
                  <option value="environmental">Environmental Issue</option>
                  <option value="safety-incident">Safety Incident</option>
                  <option value="pr-crisis">PR Crisis</option>
                  <option value="other">Other</option>
                </select>
              </div>
              
              <div class="form-group">
                <label for="severity">Severity Level</label>
                <select id="severity">
                  <option value="low">Low</option>
                  <option value="medium">Medium</option>
                  <option value="high">High</option>
                  <option value="critical">Critical</option>
                </select>
              </div>
            </div>
            
            <div class="form-group">
              <label for="company-name">Company Name</label>
              <input type="text" id="company-name" placeholder="Enter company name" required>
            </div>
            
            <div class="form-group">
              <label for="incident-description">Incident Description</label>
              <textarea id="incident-description" placeholder="Describe the incident briefly..." required></textarea>
            </div>
            
            <div class="form-group">
              <label for="audience">Primary Audience</label>
              <select id="audience">
                <option value="customers">Customers</option>
                <option value="employees">Employees</option>
                <option value="investors">Investors</option>
                <option value="media">Media</option>
                <option value="regulators">Regulators</option>
                <option value="general-public">General Public</option>
              </select>
            </div>
            
            <button type="submit" class="btn">Generate Communication</button>
            <button type="button" class="btn btn-secondary" onclick="clearForm()">Clear</button>
          </form>
          
          <div id="output" class="output" style="display: none;"></div>
          
          <div style="margin-top: 20px; display: none;" id="actions">
            <button type="button" class="btn btn-secondary" onclick="copyToClipboard()">Copy to Clipboard</button>
            <button type="button" class="btn btn-secondary" onclick="downloadText()">Download</button>
          </div>
        </div>
        
        <div class="card">
          <h3>Available Features (Standalone Mode)</h3>
          <ul class="feature-list">
            <li>✅ Professional crisis communication templates</li>
            <li>✅ Multiple incident types and severity levels</li>
            <li>✅ Audience-specific messaging</li>
            <li>✅ Export and copy functionality</li>
            <li>❌ AI-powered analysis (requires full installation)</li>
            <li>❌ Multi-stakeholder generation (requires full installation)</li>
            <li>❌ Compliance checking (requires full installation)</li>
          </ul>
        </div>
      </div>
      
      <script>
        const templates = {
          'data-breach': {
            low: 'We are writing to inform you of a minor security incident that may have affected some of your account information...',
            medium: 'We are contacting you regarding a security incident that has potentially compromised some of your personal information...',
            high: 'We are writing to inform you of a serious security breach that has affected your personal information...',
            critical: 'We are urgently contacting you regarding a significant data breach that has compromised your personal information...'
          },
          'product-recall': {
            low: 'As part of our ongoing commitment to safety, we are voluntarily recalling certain products...',
            medium: 'We are issuing a recall for specific products due to a potential safety concern...',
            high: 'We are immediately recalling products due to a serious safety issue...',
            critical: 'URGENT RECALL: We are issuing an immediate recall of products due to serious safety risks...'
          },
          'service-outage': {
            low: 'We are experiencing minor service disruptions that may affect some users...',
            medium: 'We are currently experiencing service outages affecting multiple users...',
            high: 'We are experiencing significant service disruptions affecting our platform...',
            critical: 'We are experiencing a major service outage affecting all users...'
          }
          // Add more templates as needed
        };
        
        document.getElementById('crisis-form').addEventListener('submit', function(e) {
          e.preventDefault();
          generateCommunication();
        });
        
        function generateCommunication() {
          const incidentType = document.getElementById('incident-type').value;
          const severity = document.getElementById('severity').value;
          const companyName = document.getElementById('company-name').value;
          const description = document.getElementById('incident-description').value;
          const audience = document.getElementById('audience').value;
          
          if (!companyName || !description) {
            alert('Please fill in all required fields.');
            return;
          }
          
          const template = templates[incidentType]?.[severity] || 'We are writing to address a recent incident affecting our services...';
          
          const communication = generateTemplate(template, {
            companyName,
            description,
            audience,
            incidentType,
            severity
          });
          
          document.getElementById('output').style.display = 'block';
          document.getElementById('output').textContent = communication;
          document.getElementById('actions').style.display = 'block';
        }
        
        function generateTemplate(template, data) {
          const now = new Date();
          const dateStr = now.toLocaleDateString('en-US', { 
            year: 'numeric', 
            month: 'long', 
            day: 'numeric' 
          });
          
          const incidentTypeFormatted = data.incidentType.replace('-', ' ').replace(/\b\w/g, l => l.toUpperCase());
          const audienceFormatted = data.audience.charAt(0).toUpperCase() + data.audience.slice(1);
          const severityFormatted = data.severity.charAt(0).toUpperCase() + data.severity.slice(1);
          
          return 'Subject: Important Notice from ' + data.companyName + '\n\n' +
                 'Dear Valued ' + audienceFormatted + ',\n\n' +
                 template + '\n\n' +
                 'Incident Details:\n' +
                 '- Type: ' + incidentTypeFormatted + '\n' +
                 '- Severity: ' + severityFormatted + '\n' +
                 '- Description: ' + data.description + '\n' +
                 '- Date: ' + dateStr + '\n\n' +
                 'What We Are Doing:\n' +
                 '• We have immediately investigated the incident\n' +
                 '• We are working with relevant authorities and experts\n' +
                 '• We are implementing additional security measures\n' +
                 '• We are monitoring the situation closely\n\n' +
                 'What You Should Do:\n' +
                 '• Stay informed through our official channels\n' +
                 '• Follow any specific instructions provided\n' +
                 '• Contact us if you have questions or concerns\n\n' +
                 'We sincerely apologize for any inconvenience this may cause and appreciate your patience as we work to resolve this matter.\n\n' +
                 'For questions or concerns, please contact us at [Contact Information].\n\n' +
                 'Sincerely,\n' +
                 data.companyName + ' Team\n\n' +
                 '---\n' +
                 'This communication was generated on ' + now.toLocaleString();
        }
        
        function clearForm() {
          document.getElementById('crisis-form').reset();
          document.getElementById('output').style.display = 'none';
          document.getElementById('actions').style.display = 'none';
        }
        
        function copyToClipboard() {
          const output = document.getElementById('output').textContent;
          navigator.clipboard.writeText(output).then(() => {
            alert('Communication copied to clipboard!');
          });
        }
        
        function downloadText() {
          const output = document.getElementById('output').textContent;
          const blob = new Blob([output], { type: 'text/plain' });
          const url = URL.createObjectURL(blob);
          const a = document.createElement('a');
          a.href = url;
          a.download = 'crisis-communication.txt';
          a.click();
          URL.revokeObjectURL(url);
        }
      </script>
    </body>
    </html>
  `;
  
  mainWindow.loadURL(`data:text/html;charset=utf-8,${encodeURIComponent(standaloneHTML)}`);
};

const showErrorDialog = (title, message) => {
  dialog.showErrorBox(title, 
    message + "\n\nThe application will continue in standalone mode with core features available."
  );
};

// Create application menu
const createMenu = () => {
  const template = [
    ...(isMac ? [{
      label: app.getName(),
      submenu: [
        { role: 'about' },
        { type: 'separator' },
        { 
          label: 'Preferences',
          accelerator: 'CmdOrCtrl+,',
          click: () => {
            // Open preferences window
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
            mainWindow.webContents.send('new-communication');
          }
        },
        {
          label: 'Save Communication',
          accelerator: 'CmdOrCtrl+S',
          click: () => {
            mainWindow.webContents.send('save-communication');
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
          label: 'Analyze Communication',
          accelerator: 'CmdOrCtrl+Shift+A',
          click: () => {
            mainWindow.webContents.send('analyze-communication');
          }
        },
        {
          label: 'Generate Multi-Stakeholder',
          accelerator: 'CmdOrCtrl+Shift+M',
          click: () => {
            mainWindow.webContents.send('generate-multi-stakeholder');
          }
        },
        { type: 'separator' },
        {
          label: 'Compliance Check',
          accelerator: 'CmdOrCtrl+Shift+C',
          click: () => {
            mainWindow.webContents.send('compliance-check');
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
          label: 'About Crisis Communications Generator',
          click: () => {
            dialog.showMessageBox(mainWindow, {
              type: 'info',
              title: 'About',
              message: 'Crisis Communications Generator',
              detail: 'AI-Enhanced Crisis Communication Platform\n\nVersion 1.0.0\n\nFeatures:\n• Multi-Stakeholder Communications\n• AI Analysis & Compliance Check\n• Real-time Sentiment Analysis\n• Industry-Specific Templates'
            });
          }
        },
        {
          label: 'User Guide',
          click: () => {
            shell.openExternal('https://github.com/crisis-communications/guide');
          }
        },
        { type: 'separator' },
        {
          label: 'Report Issue',
          click: () => {
            shell.openExternal('https://github.com/crisis-communications/issues');
          }
        }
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
    
    // Force kill after timeout
    setTimeout(() => {
      if (pythonProcess) {
        pythonProcess.kill('SIGKILL');
      }
    }, 5000);
  }
});

// Handle app protocol for deep linking
if (!app.isDefaultProtocolClient('crisis-comm')) {
  app.setAsDefaultProtocolClient('crisis-comm');
}

export { mainWindow };
