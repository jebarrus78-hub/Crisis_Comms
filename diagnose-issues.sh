#!/bin/bash

# Crisis Communications Diagnostic Script
# Use this to diagnose launch issues

echo "🔍 Crisis Communications Diagnostic Report"
echo "=========================================="
echo ""

echo "📍 Current Directory:"
echo "$(pwd)"
echo ""

echo "📁 Files in Current Directory:"
ls -la | head -10
echo "..."
echo ""

echo "📦 Node.js & NPM Status:"
if command -v node >/dev/null 2>&1; then
    echo "✅ Node.js: $(node --version)"
else
    echo "❌ Node.js: NOT FOUND"
fi

if command -v npm >/dev/null 2>&1; then
    echo "✅ NPM: $(npm --version)"
else
    echo "❌ NPM: NOT FOUND"
fi
echo ""

echo "📄 Package.json Status:"
if [[ -f "package.json" ]]; then
    echo "✅ package.json exists"
    echo "Project name: $(jq -r '.name // "N/A"' package.json 2>/dev/null || echo "Could not parse")"
else
    echo "❌ package.json NOT FOUND"
fi
echo ""

echo "🚀 Launch Scripts Status:"
scripts=("quick-launch.sh" "auto-load-app.sh" "Crisis Communications.app" "CrisisCommunications.app")
for script in "${scripts[@]}"; do
    if [[ -f "$script" ]] || [[ -d "$script" ]]; then
        echo "✅ $script exists"
        if [[ -f "$script" ]]; then
            if [[ -x "$script" ]]; then
                echo "   └─ Executable: ✅"
            else
                echo "   └─ Executable: ❌"
            fi
        fi
    else
        echo "❌ $script NOT FOUND"
    fi
done
echo ""

echo "🌐 Port Status:"
if lsof -i :5173 >/dev/null 2>&1; then
    echo "✅ Port 5173 is in use (server likely running)"
    echo "Process on port 5173:"
    lsof -i :5173 | grep LISTEN || echo "No LISTEN process found"
else
    echo "⚪ Port 5173 is free"
fi
echo ""

echo "📝 Recent Log Files:"
if [[ -f "crisis_app.log" ]]; then
    echo "✅ crisis_app.log exists ($(wc -l < crisis_app.log) lines)"
    echo "Last 3 lines:"
    tail -3 crisis_app.log
else
    echo "⚪ No crisis_app.log found"
fi

if [[ -f "$HOME/Desktop/CrisisCommsLauncher.log" ]]; then
    echo "✅ Desktop launcher log exists"
    echo "Last 3 lines:"
    tail -3 "$HOME/Desktop/CrisisCommsLauncher.log"
else
    echo "⚪ No desktop launcher log found"
fi
echo ""

echo "🧪 Quick Test:"
echo "Testing server connectivity..."
if curl -s --connect-timeout 3 http://localhost:5173 >/dev/null 2>&1; then
    echo "✅ Server responds to HTTP requests"
else
    echo "❌ Server does not respond (may be normal if not running)"
fi
echo ""

echo "💡 Troubleshooting Suggestions:"
echo "1. If Node.js/NPM missing: Install from https://nodejs.org"
echo "2. If scripts not executable: Run 'chmod +x *.sh'"
echo "3. If wrong directory: Navigate to project root"
echo "4. If port issues: Run 'npm run dev' manually first"
echo "5. Check desktop launcher log at: ~/Desktop/CrisisCommsLauncher.log"
echo ""

echo "🔧 Quick Fixes:"
echo "Run these commands to fix common issues:"
echo "chmod +x *.sh                    # Fix permissions"
echo "npm install                      # Install dependencies"  
echo "npm run dev                      # Start manually"
echo ""

echo "=========================================="
echo "Diagnostic complete! Share this output if you need help."
