import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

// Read the built files
const htmlPath = path.join(__dirname, 'dist', 'index.html');
const cssPath = path.join(__dirname, 'dist', 'assets', 'index-CtnnyFcO.css');
const jsPath = path.join(__dirname, 'dist', 'assets', 'index-BIv5Nt6A.js');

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
    <title>Crisis Communications Generator - Clean Version</title>
    <link rel="icon" href="${iconBase64}">
    
    <!-- PWA Manifest -->
    <link rel="manifest" href="data:application/json;base64,${Buffer.from(JSON.stringify({
        "name": "Crisis Communications Generator - Clean",
        "short_name": "Crisis Comm Clean",
        "description": "Generate professional crisis communications quickly and efficiently - Clean Version",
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
    <meta name="apple-mobile-web-app-title" content="Crisis Comm Clean">
    <link rel="apple-touch-icon" href="${iconBase64}">
    
    <!-- Embedded CSS -->
    <style>
        ${cssContent}
    </style>
</head>
<body>
    <div id="root"></div>
    
    <!-- Service Worker Registration -->
    <script>
        // Simple service worker for offline capability
        if ('serviceWorker' in navigator) {
            const swCode = \`
                const CACHE_NAME = 'crisis-comm-clean-v1';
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
const outputPath = path.join(__dirname, 'Crisis-Communications-Generator-Clean.html');
fs.writeFileSync(outputPath, standaloneHtml, 'utf8');

console.log('✅ Clean standalone HTML file created: Crisis-Communications-Generator-Clean.html');
console.log(`📁 File size: ${Math.round(fs.statSync(outputPath).size / 1024)} KB`);
console.log('🌐 This clean version can be opened directly in any web browser offline!');
console.log('🧹 Features: Clean UI, no AI components, smooth typing, PWA support');
