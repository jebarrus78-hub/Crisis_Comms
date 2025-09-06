import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Read the built files
const htmlPath = path.join(__dirname, 'dist', 'index.html');
const cssPath = path.join(__dirname, 'dist', 'assets', 'index-CtnnyFcO.css');
const jsPath = path.join(__dirname, 'dist', 'assets', 'index-7dilp6nQ.js');

// Read icon as base64
const iconPath = path.join(__dirname, 'public', 'icon.svg');
const iconContent = fs.readFileSync(iconPath, 'utf8');
const iconBase64 = `data:image/svg+xml;base64,${Buffer.from(iconContent).toString('base64')}`;

// Read the CSS and JS content
const cssContent = fs.readFileSync(cssPath, 'utf8');
const jsContent = fs.readFileSync(jsPath, 'utf8');

// Create standalone HTML
const standaloneHtml = `<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Crisis Communications Generator - Offline</title>
    <link rel="icon" href="${iconBase64}">
    
    <!-- Embedded CSS -->
    <style>
${cssContent}
    </style>
    
    <style>
        /* Additional offline styles */
        body {
            margin: 0;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', sans-serif;
            background-color: #f5f5f5;
        }
        
        .offline-notice {
            background: linear-gradient(135deg, #1976d2, #42a5f5);
            color: white;
            padding: 8px 16px;
            text-align: center;
            font-size: 14px;
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            z-index: 10000;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        #root {
            margin-top: 40px;
        }
    </style>
</head>
<body>
    <div class="offline-notice">
        📱 Crisis Communications Generator - Offline Version
    </div>
    <div id="root"></div>
    
    <!-- Embedded JavaScript -->
    <script>
        // Set up global variables for standalone mode
        window.__STANDALONE_MODE__ = true;
        
        // Polyfill for module loading
        window.process = { env: { NODE_ENV: 'production' } };
        
${jsContent}
    </script>
</body>
</html>`;

// Write standalone file
const outputPath = path.join(__dirname, 'Crisis-Communications-Generator-Offline.html');
fs.writeFileSync(outputPath, standaloneHtml);

console.log('✅ Standalone HTML file created: Crisis-Communications-Generator-Offline.html');
console.log('📁 File size:', Math.round(fs.statSync(outputPath).size / 1024), 'KB');
console.log('🌐 This file can be opened directly in any web browser offline!');
