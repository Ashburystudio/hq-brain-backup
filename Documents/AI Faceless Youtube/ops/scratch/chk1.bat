@echo off
set OUT=C:\Users\robdl\Documents\AI Faceless Youtube\ops\scratch\chk1.txt
echo === node === >> "%OUT%"
node --version >> "%OUT%" 2>&1
echo === npm === >> "%OUT%"
npm --version >> "%OUT%" 2>&1
echo === remotion dir === >> "%OUT%"
cd "C:\Users\robdl\Documents\AI Faceless Youtube\.claude\skills\edit-and-finish\remotion"
dir /b >> "%OUT%" 2>&1
echo === node_modules? === >> "%OUT%"
if exist node_modules (echo YES >> "%OUT%") else (echo NO >> "%OUT%")
echo === remotion binary === >> "%OUT%"
where remotion >> "%OUT%" 2>&1
echo === ffmpeg === >> "%OUT%"
where ffmpeg >> "%OUT%" 2>&1
echo === chrome === >> "%OUT%"
set REMOTION_BROWSER=
reg query "HKEY_CURRENT_USER\Software\Google\Chrome\BLBeacon" /v version >> "%OUT%" 2>&1