@echo off
cd /d "%~dp0backend\templates\Frontend_Eventos"
if not exist node_modules\.bin\next.cmd (
    call npm.cmd ci --no-audit --no-fund || exit /b 1
)
set NEXT_PUBLIC_API_URL=http://127.0.0.1:8000/api/v1
call npm.cmd run dev -- --port 3000
