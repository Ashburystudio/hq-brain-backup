@echo off
rem Weekly graph refresh. Run by the Windows scheduled task "Graphify weekly refresh" (see GRAPHIFY.md).
rem Last run's output: ops\logs\graphify-refresh-last.txt
set "PATH=%APPDATA%\Python\Python312\Scripts;%USERPROFILE%\.local\bin;%PATH%"
cd /d "%~dp0.."
if not exist ops\logs mkdir ops\logs
echo Started %DATE% %TIME% > ops\logs\graphify-refresh-last.txt
py ops\graphify_refresh.py >> ops\logs\graphify-refresh-last.txt 2>&1
echo Exit code %ERRORLEVEL% >> ops\logs\graphify-refresh-last.txt
echo Finished %DATE% %TIME% >> ops\logs\graphify-refresh-last.txt
