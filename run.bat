@echo off
cd /d "%~dp0"
if not exist venv python -m venv venv
venv\Scripts\python.exe -m pip install --default-timeout=100 -r requirements.txt || goto :fail
venv\Scripts\python.exe setup_db.py || goto :fail
echo Open http://127.0.0.1:8000  (keep this window open, Ctrl+C to stop)
start "" cmd /c "timeout /t 4 >nul & start http://127.0.0.1:8000"
venv\Scripts\python.exe -m uvicorn backend.main:app --port 8000
:fail
pause
