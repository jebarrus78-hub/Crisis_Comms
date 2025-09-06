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
    <title>Crisis Communications Generator - AI Enhanced</title>
    <link rel="icon" href="${iconBase64}">
    
    <!-- PWA Manifest -->
    <link rel="manifest" href="data:application/json;base64,${Buffer.from(JSON.stringify({
        "name": "Crisis Communications Generator - AI Enhanced",
        "short_name": "Crisis Comm AI",
        "description": "Generate professional crisis communications with AI enhancement - Professional & Concise",
        "start_url": "./",
        "display": "standalone",
        "background_color": "#ffffff",
        "theme_color": "#1976d2",
        "icons": [
            {
                "src": iconBase64,
                "sizes": "any",
                "type": "image/svg+xml"
            }
        ]
    })).toString('base64')}">
    
    <!-- PWA Meta Tags -->
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="default">
    <meta name="apple-mobile-web-app-title" content="Crisis Comm AI">
    <link rel="apple-touch-icon" href="${iconBase64}">
    
    <!-- Embedded CSS -->
    <style>
        ${cssContent}
    </style>
    
    <style>
        /* AI Enhanced version styles */
        body {
            margin: 0;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', sans-serif;
            background-color: #f5f5f5;
        }
        
        .ai-enhanced-notice {
            background: linear-gradient(135deg, #1976d2, #42a5f5, #66bb6a);
            color: white;
            padding: 12px 20px;
            text-align: center;
            font-weight: 600;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        .ai-enhanced-notice .ai-badge {
            display: inline-block;
            background: rgba(255,255,255,0.2);
            padding: 4px 8px;
            border-radius: 12px;
            margin-left: 8px;
            font-size: 0.8em;
        }
        
        #root {
            margin: 0;
            padding: 0;
            min-height: 100vh;
            background: linear-gradient(135deg, #667eea, #764ba2);
            font-family: Roboto, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        }
    </style>
</head>
<body>
    <div class="ai-enhanced-notice">
        🤖 Crisis Communications Generator - AI Enhanced Edition
        <span class="ai-badge">Professional & Concise</span>
    </div>
    <div id="root"></div>
    
    <!-- Service Worker Registration -->
    <script>
        // Enhanced service worker for AI version
        if ('serviceWorker' in navigator) {
            const swCode = \`
                const CACHE_NAME = 'crisis-comm-ai-enhanced-v1';
                const urlsToCache = ['/'];

                self.addEventListener('install', event => {
                    event.waitUntil(
                        caches.open(CACHE_NAME)
                            .then(cache => cache.addAll(urlsToCache))
                    );
                });

                self.addEventListener('fetch', event => {
                    event.respondWith(
                        caches.match(event.request)
                            .then(response => {
                                if (response) {
                                    return response;
                                }
                                return fetch(event.request);
                            })
                    );
                });
            \`;
            
            const blob = new Blob([swCode], { type: 'application/javascript' });
            const swUrl = URL.createObjectURL(blob);
            
            navigator.serviceWorker.register(swUrl)
                .then(registration => console.log('SW registered:', registration))
                .catch(error => console.log('SW registration failed:', error));
        }
    </script>
    
    <!-- Embedded JavaScript -->
    <script>
        ${jsContent}
    </script>
</body>
</html>`;

// Write the standalone file
const outputPath = path.join(__dirname, 'Crisis-Communications-Generator-AI-Enhanced.html');
fs.writeFileSync(outputPath, standaloneHtml, 'utf8');

console.log('✅ AI Enhanced standalone HTML file created: Crisis-Communications-Generator-AI-Enhanced.html');
console.log(`📁 File size: ${Math.round(fs.statSync(outputPath).size / 1024)} KB`);
console.log('🌐 This AI enhanced version can be opened directly in any web browser offline!');
console.log('🤖 Features: Advanced AI suggestions, Professional tone, Concise writing, PWA support');
console.log('📊 AI Capabilities: Word reduction, Executive language, Context-aware improvements');
