@echo off
REM Crisis Communications Generator - Windows Quick Launcher
REM Double-click this file to launch the app instantly

title Crisis Communications Generator Launcher

echo 🚀 Launching Crisis Communications Generator...
echo.

REM Get the directory of this batch file
set SCRIPT_DIR=%~dp0

REM Define the HTML file path (use the enhanced version)
set HTML_FILE=%SCRIPT_DIR%Crisis-Communications-Enhanced-Standalone.html

REM Check if the enhanced file exists, fallback to regular standalone
if not exist "%HTML_FILE%" (
    set HTML_FILE=%SCRIPT_DIR%Crisis-Communications-Standalone.html
)

REM Check if any HTML file exists
if not exist "%HTML_FILE%" (
    echo ❌ Error: No standalone HTML file found!
    echo Please ensure Crisis-Communications-Enhanced-Standalone.html is in this folder.
    echo.
    pause
    exit /b 1
)

REM Open with Windows default browser
echo 🪟 Opening Crisis Communications Generator...
start "" "%HTML_FILE%"

echo ✅ App launched successfully!
echo.
echo 📋 Quick Guide:
echo • Fill required fields (marked with *)
echo • Click 'Generate' to create communication
echo • Use 'AI Analyze' for professional suggestions
echo • Copy or export your final communication
echo.
echo 🔧 This app runs entirely in your browser - no internet needed!
echo.

REM Keep the window open for 8 seconds to show the message
timeout /t 8 /nobreak >nul
