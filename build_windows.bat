@echo off
setlocal
cd /d "%~dp0"
py -m pip install --upgrade pyinstaller
if errorlevel 1 exit /b 1
py -m PyInstaller --clean --onefile --name PurpleLuaAI --console main.py
if errorlevel 1 exit /b 1
echo Build complete: dist\PurpleLuaAI.exe
endlocal
