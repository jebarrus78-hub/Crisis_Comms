#!/bin/bash

# Simple Test Script for Crisis Communications Auto-Loading
# Run this to test each method and see which ones work

echo "🧪 Testing Crisis Communications Auto-Loading Methods"
echo "====================================================="
echo ""

echo "Test 1: Basic Script Test"
echo "-------------------------"
if [[ -x "./quick-launch.sh" ]]; then
    echo "✅ quick-launch.sh is executable"
else
    echo "❌ quick-launch.sh is not executable or missing"
    echo "Fix: chmod +x ./quick-launch.sh"
fi

if [[ -x "./auto-load-app.sh" ]]; then
    echo "✅ auto-load-app.sh is executable"
else
    echo "❌ auto-load-app.sh is not executable or missing"
    echo "Fix: chmod +x ./auto-load-app.sh"
fi
echo ""

echo "Test 2: Desktop Apps"
echo "-------------------"
if [[ -d "./CrisisCommunications.app" ]]; then
    echo "✅ CrisisCommunications.app exists"
    if [[ -x "./CrisisCommunications.app/Contents/MacOS/launcher" ]]; then
        echo "✅ CrisisCommunications.app launcher is executable"
    else
        echo "❌ CrisisCommunications.app launcher is not executable"
    fi
else
    echo "❌ CrisisCommunications.app not found"
    echo "Fix: Run ./create-desktop-app-fixed.sh"
fi

if [[ -d "./Crisis Communications.app" ]]; then
    echo "✅ Crisis Communications.app exists (legacy)"
else
    echo "⚪ Crisis Communications.app not found (this is ok)"
fi
echo ""

echo "Test 3: Environment Check"
echo "-------------------------"
if command -v npm >/dev/null 2>&1; then
    echo "✅ npm available: $(npm --version)"
else
    echo "❌ npm not found - install Node.js first"
fi

if [[ -f "./package.json" ]]; then
    echo "✅ package.json exists"
else
    echo "❌ package.json missing - are you in the right directory?"
fi
echo ""

echo "Test 4: Port Check"
echo "-----------------"
if lsof -i :5173 >/dev/null 2>&1; then
    echo "✅ Port 5173 in use (server running)"
else
    echo "⚪ Port 5173 free (server not running)"
fi
echo ""

echo "🎯 Recommended Test Order:"
echo "1. Run: ./diagnose-issues.sh (full diagnostic)"
echo "2. Try: ./quick-launch.sh"
echo "3. Try: Double-click CrisisCommunications.app"
echo "4. Check: ~/Desktop/CrisisCommsLauncher.log if app fails"
echo ""

echo "✨ If all tests pass, your auto-loading should work!"
