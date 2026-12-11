@echo off
title PlantKart - Polyglot Plant Management System (Port 5001)
cd /d "%~dp0"
color 0A

echo =====================================================================
echo    PLANTKART: POLYGLOT PERSISTENCE STORE (ADBT MINI-PROJECT)
echo    MySQL (Transactional ACID) + MongoDB (Polymorphic Catalog)
echo =====================================================================
echo.

rem 1. If already running on port 5001, just open the browser!
netstat -ano | findstr :5001 | findstr LISTENING >nul 2>&1
if %errorlevel% equ 0 (
    echo [*] PlantKart server is already running on http://127.0.0.1:5001!
    echo [*] Opening browser now...
    start http://127.0.0.1:5001
    timeout /t 3 >nul
    exit /b 0
)

rem 2. Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not found in your system PATH!
    echo Please install Python 3.10+ from python.org and check "Add Python to PATH".
    echo.
    pause
    exit /b 1
)

echo [*] Starting PlantKart server on http://127.0.0.1:5001 ...
set PORT=5001

echo [*] Opening web browser...
start http://127.0.0.1:5001

echo.
echo =====================================================================
echo  PlantKart is running!
echo  URL: http://127.0.0.1:5001
echo  Keep this window open while using PlantKart.
echo =====================================================================
echo.
python run.py

pause
