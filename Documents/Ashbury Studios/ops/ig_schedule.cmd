@echo off
REM Registers the daily task that fetches Instagram numbers, then runs it once. Safe to run again.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0ig_schedule.ps1"
echo.
echo Done. Log: %~dp0logs\ig-schedule-last.txt
pause
