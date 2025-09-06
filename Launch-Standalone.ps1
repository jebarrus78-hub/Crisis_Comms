# Crisis Communications Generator - PowerShell Launcher
# This script launches the standalone Crisis Communications Generator

Write-Host "🚀 Launching Crisis Communications Generator..." -ForegroundColor Green

# Get the directory of this script
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Define the HTML file path
$HtmlFile = Join-Path $ScriptDir "Crisis-Communications-Standalone.html"

# Check if the HTML file exists
if (-not (Test-Path $HtmlFile)) {
    Write-Host "❌ Error: Crisis-Communications-Standalone.html not found!" -ForegroundColor Red
    Write-Host "Please ensure the file is in the same directory as this launcher." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

try {
    # Try to open with default browser
    Write-Host "🪟 Opening on Windows with default browser..." -ForegroundColor Cyan
    Start-Process $HtmlFile
    
    Write-Host "✅ Crisis Communications Generator should now be open in your browser!" -ForegroundColor Green
    Write-Host ""
    Write-Host "📋 Instructions:" -ForegroundColor Yellow
    Write-Host "• Fill out the required fields (marked with *)" -ForegroundColor White
    Write-Host "• Click 'Generate' to create your communication" -ForegroundColor White
    Write-Host "• Use the copy button to copy to clipboard" -ForegroundColor White
    Write-Host "• Use the download button to save as a file" -ForegroundColor White
    Write-Host ""
    Write-Host "🔧 This is a standalone application that runs entirely in your browser." -ForegroundColor Cyan
    Write-Host "   No internet connection or server required after opening!" -ForegroundColor Cyan
}
catch {
    Write-Host "❌ Error opening the application: $($_.Exception.Message)" -ForegroundColor Red
}

Write-Host ""
Read-Host "Press Enter to close this window"
