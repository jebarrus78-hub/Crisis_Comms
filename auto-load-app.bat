@echo off
REM Crisis Communications Auto-Loader for Windows

echo 🚀 Starting Crisis Communications App Auto-Loader...

REM Check if Node.js is available
where npm >nul 2>nul
if errorlevel 1 (
    echo ❌ npm not found. Please install Node.js
    pause
    exit /b 1
)

REM Check if server is already running
curl -s http://localhost:5173 >nul 2>nul
if %errorlevel% equ 0 (
    echo ✅ Development server already running
    goto OPEN_BROWSER
)

echo 🔧 Starting development server...
start /b npm run dev

REM Wait for server to start
echo ⏳ Waiting for server to be ready...
timeout /t 5 /nobreak >nul

:CHECK_LOOP
curl -s http://localhost:5173 >nul 2>nul
if %errorlevel% neq 0 (
    echo    Still starting...
    timeout /t 2 /nobreak >nul
    goto CHECK_LOOP
)

echo ✅ Server is ready!

:OPEN_BROWSER
echo 🌐 Opening Crisis Communications App...
start http://localhost:5173

echo.
echo ✨ Crisis Communications App is now running!
echo 📍 URL: http://localhost:5173
echo.
echo 🎉 Auto-loader complete!
pause
