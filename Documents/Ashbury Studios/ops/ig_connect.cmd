@echo off
REM Connects one Instagram account so the Content Analyst can read its numbers (read-only). Run once per account.
cd /d "%~dp0.."
echo.
echo Connect an Instagram account (read-only numbers). Have the token ready from the Meta app page.
echo Guide: ops\instagram-numbers-setup.md
echo.
set /p ACCT=Which account is this token for? Type ashbury or personal, then Enter: 
set /p SHOW=Hide the token while you paste it? Press Enter for yes, or type n to see it: 
if /i "%SHOW%"=="n" (set FLAG=--show) else (set FLAG=)
py ".claude\skills\content-learning\scripts\fetch_instagram.py" setup %ACCT% %FLAG%
echo.
pause
