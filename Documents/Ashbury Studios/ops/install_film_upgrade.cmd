@echo off
rem Ashbury Studio film upgrade (2026-12-03). Double-click as the Bots user.
rem Backs up the 8 skill files, copies the new ones in, installs earshot, runs the checks.
rem Everything it does is written to ops\logs\install-film-upgrade.txt
setlocal
cd /d "%~dp0.."
set "LOG=ops\logs\install-film-upgrade.txt"
set "SRC=ops\drafts\2026-12-03-film-upgrade\skills"
set "BK=ops\backups\2026-12-03-before-film-upgrade\skills"
if not exist ops\logs mkdir ops\logs
echo Film upgrade %DATE% %TIME% > "%LOG%"

echo -- Skills >> "%LOG%"
for %%S in (lean-short taste-loop creative-pipeline creative-critique sound-design finish-and-deliver generation-runs technique-scouting) do call :copyskill %%S

echo -- Earshot (about 1.3 GB of downloads the first time; outside the project folders) >> "%LOG%"
echo Installing earshot. This can take 5-15 minutes the first time...
where uv >nul 2>&1
if errorlevel 1 (
  echo FAIL uv not found. Install uv, then run this again. >> "%LOG%"
  goto checks
)
uv tool install --force "earshot[listen,mcp] @ git+https://github.com/Leonxlnx/earshot" >> "%LOG%" 2>&1
if errorlevel 1 (echo FAIL earshot install >> "%LOG%") else (echo OK earshot installed >> "%LOG%")
uv tool update-shell >> "%LOG%" 2>&1
set "PATH=%USERPROFILE%\.local\bin;%PATH%"
echo Downloading the listening models...
earshot doctor --fetch >> "%LOG%" 2>&1
if errorlevel 1 (echo FAIL earshot doctor >> "%LOG%") else (echo OK earshot doctor >> "%LOG%")

:checks
echo -- Checks >> "%LOG%"
py ops\check_setup.py >> "%LOG%" 2>&1
py ops\token_report.py >> "%LOG%" 2>&1
py ops\build_claude_agents.py >> "%LOG%" 2>&1
py ops\graphify_refresh.py >> "%LOG%" 2>&1
echo -- Done >> "%LOG%"
echo.
echo Done. Results:
findstr /b /c:"OK" /c:"FAIL" /c:"check_setup" /c:"token_report" "%LOG%"
echo.
echo Now close MausBot fully and reopen it so the bots see earshot.
pause
exit /b

:copyskill
if exist ".claude\skills\%1\SKILL.md" (
  if not exist "%BK%\%1" mkdir "%BK%\%1"
  copy /y ".claude\skills\%1\SKILL.md" "%BK%\%1\SKILL.md" >nul
)
if not exist ".claude\skills\%1" mkdir ".claude\skills\%1"
copy /y "%SRC%\%1\SKILL.md" ".claude\skills\%1\SKILL.md" >nul
if errorlevel 1 (echo FAIL skill %1 >> "%LOG%") else (echo OK skill %1 >> "%LOG%")
exit /b
