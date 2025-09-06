import { contextBridge, ipcRenderer } from 'electron';

// Expose protected methods that allow the renderer process to use
// the ipcRenderer without exposing the entire object
contextBridge.exposeInMainWorld('electronAPI', {
  // Communication management
  newCommunication: () => ipcRenderer.invoke('new-communication'),
  saveCommunication: (data) => ipcRenderer.invoke('save-communication', data),
  
  // AI Tools
  analyzeCommunication: (data) => ipcRenderer.invoke('analyze-communication', data),
  generateMultiStakeholder: (data) => ipcRenderer.invoke('generate-multi-stakeholder', data),
  complianceCheck: (data) => ipcRenderer.invoke('compliance-check', data),
  
  // App info
  getAppVersion: () => ipcRenderer.invoke('get-app-version'),
  getPlatform: () => process.platform,
  
  // Event listeners
  onMenuAction: (callback) => {
    ipcRenderer.on('new-communication', callback);
    ipcRenderer.on('save-communication', callback);
    ipcRenderer.on('analyze-communication', callback);
    ipcRenderer.on('generate-multi-stakeholder', callback);
    ipcRenderer.on('compliance-check', callback);
  },
  
  // Remove listeners
  removeAllListeners: (channel) => ipcRenderer.removeAllListeners(channel)
});

// Platform-specific styling
contextBridge.exposeInMainWorld('platform', {
  isMac: process.platform === 'darwin',
  isWindows: process.platform === 'win32',
  isLinux: process.platform === 'linux'
});
