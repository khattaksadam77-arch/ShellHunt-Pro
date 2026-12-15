@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
  set "PYTHON=python"
) else (
  set "PYTHON=py"
)
%PYTHON% -c "import PySide6" >nul 2>nul
if errorlevel 1 (
  echo [ShellHunt] PySide6 is not installed. Installing GUI requirements...
  %PYTHON% -m pip install -r requirements-gui.txt
  if errorlevel 1 (
    echo.
    echo [ERROR] Could not install GUI requirements. Check Python and pip.
    pause
    exit /b 1
  )
)
%PYTHON% shellhunt_gui.py
if errorlevel 1 (
  echo.
  echo [ERROR] ShellHunt GUI stopped. Copy the error above for troubleshooting.
  pause
  exit /b 1
)
endlocal
