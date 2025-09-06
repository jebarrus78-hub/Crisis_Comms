import { contextBridge, ipcRenderer } from 'electron';

// Expose protected methods that allow the renderer process to use
// the ipcRenderer without exposing the entire object
contextBridge.exposeInMainWorld('electronAPI', {
  // App control
  openExternal: (url) => ipcRenderer.invoke('open-external', url),
  getAppVersion: () => ipcRenderer.invoke('get-app-version'),
  
  // Python backend communication
  checkBackendStatus: () => ipcRenderer.invoke('check-backend-status'),
  restartBackend: () => ipcRenderer.invoke('restart-backend'),
  
  // File operations
  showSaveDialog: (options) => ipcRenderer.invoke('show-save-dialog', options),
  writeFile: (filePath, content) => ipcRenderer.invoke('write-file', filePath, content),
  
  // Notifications
  showNotification: (title, body) => ipcRenderer.invoke('show-notification', title, body),
  
  // Menu actions
  onMenuAction: (callback) => ipcRenderer.on('menu-action', callback),
  
  // Window controls
  minimize: () => ipcRenderer.invoke('window-minimize'),
  maximize: () => ipcRenderer.invoke('window-maximize'),
  close: () => ipcRenderer.invoke('window-close'),
  
  // System info
  getSystemInfo: () => ipcRenderer.invoke('get-system-info'),
  
  // Development helpers
  openDevTools: () => ipcRenderer.invoke('open-dev-tools'),
  
  // Backend API proxy (for secure communication)
  apiRequest: (endpoint, options) => ipcRenderer.invoke('api-request', endpoint, options)
});

// Expose some safe Node.js APIs
contextBridge.exposeInMainWorld('nodeAPI', {
  platform: process.platform,
  version: process.version,
  versions: process.versions
});

// Listen for backend status updates
ipcRenderer.on('backend-status-changed', (event, status) => {
  window.dispatchEvent(new CustomEvent('backend-status-changed', { detail: status }));
});

// Listen for app updates
ipcRenderer.on('app-update-available', (event, updateInfo) => {
  window.dispatchEvent(new CustomEvent('app-update-available', { detail: updateInfo }));
});

console.log('Preload script loaded successfully');
