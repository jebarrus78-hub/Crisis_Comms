@echo off
REM Crisis Communications Generator - Windows Launcher
REM This batch file launches the standalone Crisis Communications Generator

echo 🚀 Launching Crisis Communications Generator...

REM Get the directory of this batch file
set SCRIPT_DIR=%~dp0

REM Define the HTML file path
set HTML_FILE=%SCRIPT_DIR%Crisis-Communications-Standalone.html

REM Check if the HTML file exists
if not exist "%HTML_FILE%" (
    echo ❌ Error: Crisis-Communications-Standalone.html not found!
    echo Please ensure the file is in the same directory as this launcher.
    pause
    exit /b 1
)

REM Try to open with default browser
echo 🪟 Opening on Windows with default browser...
start "" "%HTML_FILE%"

echo ✅ Crisis Communications Generator should now be open in your browser!
echo.
echo 📋 Instructions:
echo • Fill out the required fields (marked with *)
echo • Click 'Generate' to create your communication
echo • Use the copy button to copy to clipboard
echo • Use the download button to save as a file
echo.
echo 🔧 This is a standalone application that runs entirely in your browser.
echo    No internet connection or server required after opening!
echo.
pause
