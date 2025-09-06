#!/bin/bash

# Crisis Communications Generator - Emergency Recovery Script
# Use this if you only have this single file to recreate the entire app

echo "🚨 Crisis Communications Generator - Emergency Recovery"
echo "====================================================="
echo ""

# Check if we're in an empty directory or should create one
if [ "$(ls -A . 2>/dev/null)" ]; then
    echo "📁 Current directory is not empty. Create new directory?"
    read -p "Enter new directory name (or press Enter for 'Crisis-Communications'): " DIR_NAME
    DIR_NAME="${DIR_NAME:-Crisis-Communications}"
    mkdir -p "$DIR_NAME"
    cd "$DIR_NAME"
fi

echo "📁 Working in: $(pwd)"
echo ""

# Create package.json
echo "📦 Creating package.json..."
cat > package.json << 'EOF'
{
  "name": "crisis-communications-generator",
  "private": true,
  "version": "1.0.0",
  "description": "A user-friendly web application for generating professional crisis communications templates",
  "type": "module",
  "homepage": "./",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "lint": "eslint .",
    "preview": "vite preview",
    "start": "npm run dev",
    "setup-python": "python setup-python-deps.py",
    "browser": "./run-browser.sh",
    "production": "./run-production.sh",
    "desktop": "./run-desktop.sh"
  },
  "dependencies": {
    "@emotion/react": "^11.14.0",
    "@emotion/styled": "^11.14.1",
    "@mui/icons-material": "^7.2.0",
    "@mui/material": "^7.2.0",
    "axios": "^1.10.0",
    "react": "^19.1.0",
    "react-dom": "^19.1.0"
  },
  "devDependencies": {
    "@eslint/js": "^9.30.1",
    "@types/react": "^19.1.8",
    "@types/react-dom": "^19.1.6",
    "@vitejs/plugin-react": "^4.6.0",
    "eslint": "^9.30.1",
    "eslint-plugin-react-hooks": "^5.2.0",
    "eslint-plugin-react-refresh": "^0.4.20",
    "globals": "^16.3.0",
    "typescript": "~5.8.3",
    "typescript-eslint": "^8.35.1",
    "vite": "^7.0.4",
    "vite-plugin-pwa": "^1.0.1"
  }
}
EOF

# Create requirements.txt
echo "🐍 Creating requirements.txt..."
cat > requirements.txt << 'EOF'
# Core ML/AI Dependencies
torch>=2.0.0
transformers>=4.30.0
spacy>=3.6.0
textstat>=0.7.3

# Web Framework
flask>=2.3.0
flask-cors>=4.0.0

# Data Processing
numpy>=1.24.0
pandas>=2.0.0

# Production
gunicorn>=21.0.0
prometheus-client>=0.17.0
EOF

# Create main directories
echo "📁 Creating directories..."
mkdir -p src public

# Create main React component
echo "⚛️  Creating React app..."
cat > src/main.tsx << 'EOF'
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.tsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
EOF

# Create basic App component
cat > src/App.tsx << 'EOF'
import React, { useState } from 'react';
import {
  Container,
  Paper,
  Typography,
  TextField,
  Button,
  Box,
  Alert,
  ThemeProvider,
  createTheme,
} from '@mui/material';

const theme = createTheme({
  palette: {
    primary: { main: '#1976d2' },
    secondary: { main: '#dc004e' },
  },
});

function App() {
  const [formData, setFormData] = useState({
    companyName: '',
    incidentType: '',
    description: '',
  });
  const [output, setOutput] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    const template = `
Subject: Important Notice from ${formData.companyName}

Dear Valued Customers,

We are writing to inform you of a recent ${formData.incidentType} that may affect our services.

Incident Details:
${formData.description}

What We Are Doing:
• We have immediately investigated the incident
• We are working with relevant authorities
• We are implementing additional security measures

We sincerely apologize for any inconvenience and appreciate your patience.

Sincerely,
${formData.companyName} Team
    `;
    setOutput(template);
  };

  return (
    <ThemeProvider theme={theme}>
      <Container maxWidth="md" sx={{ py: 4 }}>
        <Paper elevation={3} sx={{ p: 4 }}>
          <Typography variant="h4" gutterBottom color="primary">
            🚀 Crisis Communications Generator
          </Typography>
          <Typography variant="subtitle1" gutterBottom>
            Emergency Recovery Version - Create professional crisis communications
          </Typography>

          <Box component="form" onSubmit={handleSubmit} sx={{ mt: 3 }}>
            <TextField
              fullWidth
              label="Company Name"
              value={formData.companyName}
              onChange={(e) => setFormData({...formData, companyName: e.target.value})}
              margin="normal"
              required
            />
            <TextField
              fullWidth
              label="Incident Type"
              value={formData.incidentType}
              onChange={(e) => setFormData({...formData, incidentType: e.target.value})}
              margin="normal"
              placeholder="e.g., data breach, service outage, product recall"
              required
            />
            <TextField
              fullWidth
              multiline
              rows={4}
              label="Incident Description"
              value={formData.description}
              onChange={(e) => setFormData({...formData, description: e.target.value})}
              margin="normal"
              required
            />
            <Button
              type="submit"
              variant="contained"
              size="large"
              sx={{ mt: 3, mb: 2 }}
            >
              Generate Communication
            </Button>
          </Box>

          {output && (
            <Box sx={{ mt: 3 }}>
              <Typography variant="h6" gutterBottom>
                Generated Communication:
              </Typography>
              <Paper variant="outlined" sx={{ p: 2, bgcolor: 'grey.50' }}>
                <Typography component="pre" sx={{ whiteSpace: 'pre-wrap', fontFamily: 'monospace' }}>
                  {output}
                </Typography>
              </Paper>
              <Button
                variant="outlined"
                onClick={() => navigator.clipboard.writeText(output)}
                sx={{ mt: 2 }}
              >
                Copy to Clipboard
              </Button>
            </Box>
          )}

          <Alert severity="info" sx={{ mt: 3 }}>
            This is the emergency recovery version. For full AI features, restore from your backup!
          </Alert>
        </Paper>
      </Container>
    </ThemeProvider>
  );
}

export default App;
EOF

# Create CSS
cat > src/index.css << 'EOF'
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  background-color: #f5f5f5;
}

* {
  box-sizing: border-box;
}
EOF

# Create index.html
cat > index.html << 'EOF'
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Crisis Communications Generator</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
EOF

# Create Vite config
cat > vite.config.ts << 'EOF'
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
})
EOF

# Create tsconfig.json
cat > tsconfig.json << 'EOF'
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "isolatedModules": true,
    "moduleDetection": "force",
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "noUncheckedIndexedAccess": true
  },
  "include": ["src"]
}
EOF

# Create launcher script
cat > launch-app.sh << 'EOF'
#!/bin/bash
echo "🚀 Starting Crisis Communications Generator (Emergency Version)"
echo "=============================================================="
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
npm install

echo ""
echo "🚀 Starting development server..."
echo "   📱 App will open at: http://localhost:5173"
echo "   🛑 Press Ctrl+C to stop"

npm run dev
EOF

chmod +x launch-app.sh

echo ""
echo "✅ Emergency recovery complete!"
echo ""
echo "📋 Created:"
echo "   ✅ Basic React application"
echo "   ✅ Crisis communication templates"
echo "   ✅ Material UI interface"
echo "   ✅ Package configuration"
echo "   ✅ Launch script"
echo ""
echo "🚀 To start:"
echo "   ./launch-app.sh"
echo ""
echo "📝 Note: This is a basic version. For full AI features,"
echo "   restore from your complete backup!"
echo ""

# Auto-install and launch
echo "🎯 Install dependencies and launch now? (y/N)"
read -r launch_now
if [[ $launch_now =~ ^[Yy]$ ]]; then
    echo ""
    echo "📦 Installing..."
    npm install
    echo ""
    echo "🚀 Launching..."
    npm run dev
fi
