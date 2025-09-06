import { app, BrowserWindow } from 'electron';
import { fileURLToPath } from 'url';
import path from 'path';
import { existsSync } from 'fs';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

let mainWindow;

const createWindow = () => {
  // Create the browser window
  mainWindow = new BrowserWindow({
    width: 1400,
    height: 900,
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true,
      enableRemoteModule: false,
      webSecurity: true,
    },
    show: true,  // Show immediately for testing
    backgroundColor: '#ffffff',
    title: 'Crisis Communications Generator - Test'
  });

  // Load the React app directly
  const indexPath = path.join(__dirname, 'dist', 'index.html');
  console.log('Testing React app load from:', indexPath);
  console.log('File exists:', existsSync(indexPath));
  
  if (existsSync(indexPath)) {
    console.log('Loading React app...');
    mainWindow.loadFile(indexPath).then(() => {
      console.log('✅ React app loaded successfully!');
    }).catch((error) => {
      console.error('❌ Failed to load React app:', error);
    });
  } else {
    console.error('❌ dist/index.html not found');
  }

  // Open dev tools to see what's happening
  mainWindow.webContents.openDevTools();

  // Add event handlers for debugging
  mainWindow.webContents.on('did-start-loading', () => {
    console.log('🔄 Web contents started loading');
  });

  mainWindow.webContents.on('did-finish-load', () => {
    console.log('✅ Web contents finished loading');
    console.log('Current URL:', mainWindow.webContents.getURL());
  });

  mainWindow.webContents.on('did-fail-load', (event, errorCode, errorDescription, validatedURL) => {
    console.error('❌ Web contents failed to load:', errorCode, errorDescription, validatedURL);
  });

  mainWindow.webContents.on('dom-ready', () => {
    console.log('✅ DOM ready');
  });
};

app.whenReady().then(() => {
  console.log('🚀 App ready, creating window...');
  createWindow();
});

app.on('window-all-closed', () => {
  app.quit();
});
