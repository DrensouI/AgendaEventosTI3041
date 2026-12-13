@echo off
chcp 65001 >nul
cd /d "%~dp0backend\templates\Frontend_Eventos"
set "NEXT_PUBLIC_API_URL=http://127.0.0.1:8000/api/v1"

if not exist "node_modules" (
    call npm.cmd ci --no-audit --no-fund
    if errorlevel 1 exit /b 1
)

call npm.cmd run dev -- --port 3000
