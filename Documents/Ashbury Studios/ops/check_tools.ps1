# Checks the tools the Studio bots need, on this Windows account. Changes nothing.
# Run in a normal PowerShell window in the Bots account (or double-click ops\check_tools.cmd):
#   powershell -NoProfile -ExecutionPolicy Bypass -File "C:\Users\Bots\Documents\Ashbury Studios\ops\check_tools.ps1"
# Log: ops\logs\tools-check-last.txt
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $PSScriptRoot
$log  = Join-Path $root 'ops\logs\tools-check-last.txt'
New-Item -ItemType Directory -Force -Path (Join-Path $root 'ops\logs') | Out-Null
Set-Content -Path $log -Value "Ashbury Studios tool check  $(Get-Date -Format 'yyyy-MM-dd HH:mm')  user $env:USERNAME" -Encoding UTF8
$script:fixes = @()
function Say($m) { Write-Host $m; Add-Content -Path $log -Value $m -Encoding UTF8 }
function Run($exe, [string[]]$argv) {
  try { $global:LASTEXITCODE = 0; $o = & $exe @argv 2>&1; if ($LASTEXITCODE -eq 0) { return (($o | Select-Object -First 1) -as [string]) } } catch { }
  return $null
}
function Check($label, $exe, [string[]]$argv, $fix) {
  $v = Run $exe $argv
  if ($v) { Say ("OK       {0}: {1}" -f $label, $v.Trim()) ; return $true }
  Say ("MISSING  {0}" -f $label); if ($fix) { $script:fixes += $fix }; return $false
}

Say "-- Programs"
$py  = Check 'Python'  'py'      @('--version')        'Python: winget install --id Python.Python.3.12 -e'
$pil = Check 'Pillow'  'py'      @('-c','import PIL; print(PIL.__version__)') 'Pillow: py -m pip install --user pillow'
$ff  = Check 'FFmpeg'  'ffmpeg'  @('-hide_banner','-version') 'FFmpeg: winget uninstall --id Gyan.FFmpeg ; winget install --id Gyan.FFmpeg -e --scope user   then close and reopen PowerShell and run this check again'
$fp  = Check 'ffprobe' 'ffprobe' @('-hide_banner','-version') ''
if (Get-Command earshot -ErrorAction SilentlyContinue) { Say "OK       earshot (08 and 18 listen with it)" } else { Say "MISSING  earshot (08 and 18 listen with it)"; $script:fixes += 'earshot: double-click ops\install_film_upgrade.cmd' }

Say "-- Key files (existence only; never read)"
foreach ($k in @(@('ElevenLabs key (08, 14)', "$env:USERPROFILE\.elevenlabs\api_key.txt"), @('Instagram token (17)', "$env:USERPROFILE\.ashbury\instagram.json"))) {
  if (Test-Path $k[1]) { Say ("OK       {0}" -f $k[0]) } else { Say ("MISSING  {0}: {1}" -f $k[0], $k[1]) }
}

Say "-- End-to-end test of the Studio scripts (a 3-second test clip in TEMP)"
if ($ff -and $fp -and $py) {
  $t = Join-Path $env:TEMP ("ashbury-toolcheck-" + (Get-Date -Format 'HHmmss'))
  New-Item -ItemType Directory -Force -Path $t | Out-Null
  $clip = Join-Path $t 'test.mp4'
  & ffmpeg -v error -y -f lavfi -i 'testsrc=duration=3:size=1080x1920:rate=24' -f lavfi -i 'sine=frequency=440:duration=3' -shortest -c:v libx264 -pix_fmt yuv420p -c:a aac $clip 2>&1 | Out-Null
  if (Test-Path $clip) { Say "OK       FFmpeg made a test clip" } else { Say "FAIL     FFmpeg could not make a test clip"; $script:fixes += 'FFmpeg runs but cannot encode H.264: reinstall the full build (Gyan.FFmpeg)' }
  Push-Location $root
  $o = & py ops\frame_grab.py $clip --n 4 --out (Join-Path $t 'frames') 2>&1 | Out-String
  if ($o -match 'frame_grab: 4/4') { Say "OK       frame_grab (18 Critic)" } else { Say "FAIL     frame_grab: $($o.Trim())" }
  if ($pil) {
    $o = & py ops\contact_sheet.py (Join-Path $t 'frames') --out (Join-Path $t 'sheet.jpg') 2>&1 | Out-String
    if ($o -match 'contact_sheet: 4 tiles') { Say "OK       contact_sheet (06, 15, 18)" } else { Say "FAIL     contact_sheet: $($o.Trim())" }
  }
  $o = & py .claude\skills\finish-and-deliver\scripts\export_check.py $clip --format vertical --seconds 3 2>&1 | Out-String
  if ($LASTEXITCODE -le 1 -and $o.Trim()) { Say "OK       export_check runs (09, 13; FAIL lines on a test tone are expected)" } else { Say "FAIL     export_check: $($o.Trim())" }
  Pop-Location
} else { Say "SKIPPED  (needs Python, FFmpeg and ffprobe)" }

Say "-- Set in MausBot, not checkable here: Higgsfield (07, 14), web search (05, 13, 16), Python and FFmpeg allowed for 09, 17, 18"
if ($script:fixes.Count -gt 0) { Say "-- To fix"; $script:fixes | ForEach-Object { Say "   $_" } } else { Say "-- All required tools OK" }
Say "Log saved: $log"
