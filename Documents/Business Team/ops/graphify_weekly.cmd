@echo off
rem Weekly upkeep for the Ashbury team. Run by this folder's weekly Windows scheduled task (see GRAPHIFY.md).
rem 1) Rebuilds the graphify map. Output: ops\logs\graphify-refresh-last.txt
rem 2) Zips a backup of the team setup. Output: ops\logs\backup-last.txt
rem 3) Checks the token budgets. Output: ops\logs\token-report-last.txt
set "PATH=%APPDATA%\Python\Python312\Scripts;%USERPROFILE%\.local\bin;%PATH%"
cd /d "%~dp0.."
if not exist ops\logs mkdir ops\logs
echo Started %DATE% %TIME% > ops\logs\graphify-refresh-last.txt
py ops\graphify_refresh.py >> ops\logs\graphify-refresh-last.txt 2>&1
echo Exit code %ERRORLEVEL% >> ops\logs\graphify-refresh-last.txt
echo Finished %DATE% %TIME% >> ops\logs\graphify-refresh-last.txt
echo Started %DATE% %TIME% > ops\logs\backup-last.txt
py ops\backup.py >> ops\logs\backup-last.txt 2>&1
echo Exit code %ERRORLEVEL% >> ops\logs\backup-last.txt
py ops\token_report.py > ops\logs\token-report-last.txt 2>&1
py ops\radar_purge.py > ops\logs\radar-purge-last.txt 2>&1
py ops\contests_page.py > ops\logs\contests-page-last.txt 2>&1
