@echo off
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0setup_split.ps1"
echo.
echo Done. Log: %~dp0logs\setup-split-last.txt
pause
