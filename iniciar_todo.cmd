@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    python -m venv .venv
)

".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 exit /b 1

".venv\Scripts\python.exe" manage.py migrate
if errorlevel 1 exit /b 1

start "Agenda - Backend" cmd /k ""%~dp0.venv\Scripts\python.exe" manage.py runserver"
start "Agenda - Frontend" cmd /k ""%~dp0iniciar_front_auto.cmd"

echo Se iniciaron el backend y el frontend.
echo Backend: http://127.0.0.1:8000/api/docs/
echo Frontend: http://localhost:3000
