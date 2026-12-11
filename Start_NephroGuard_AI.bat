@echo off
setlocal
cd /d "%~dp0"
if not exist "ai-local\app.py" (
  echo Extract the whole ZIP before running this launcher.
  pause
  exit /b 1
)
where py >nul 2>nul
if not errorlevel 1 (
  py -3 --version >nul 2>nul
  if not errorlevel 1 goto runpy
)
where python >nul 2>nul
if not errorlevel 1 (
  python --version >nul 2>nul
  if not errorlevel 1 goto runpython
)
echo Python not found. Install Python 3.10+ from https://www.python.org/downloads/
start "" "%~dp0index.html"
pause
exit /b 1
:runpy
py -3 ai-local\app.py
goto finish
:runpython
python ai-local\app.py
:finish
if errorlevel 1 echo Startup failed. Share the error message above, not your API key.
pause
