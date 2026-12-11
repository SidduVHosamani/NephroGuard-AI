@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  python ai-local\app.py
) else (
  py -3 ai-local\app.py
)
pause
