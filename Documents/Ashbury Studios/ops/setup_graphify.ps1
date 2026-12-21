# One-time setup for the Ashbury graph map. Run in a normal (not admin) PowerShell window in the Bots account:
#   powershell -NoProfile -ExecutionPolicy Bypass -File "<this folder>\ops\setup_graphify.ps1"
# It: 1) checks graphify is installed (it is, for the YouTube team), 2) builds the first graph,
# 3) registers this folder's weekly task (Sundays, runs at next sign-in if missed),
# 4) runs the task once as a test. Everything is logged to ops\logs\graphify-setup-last.txt.
$ErrorActionPreference = 'Continue'
$root = Split-Path -Parent $PSScriptRoot
$leaf = Split-Path -Leaf $root
if ($leaf -eq 'Business Team') { $task = 'Ashbury Business weekly refresh'; $at = '3:45AM' } else { $task = 'Ashbury weekly refresh'; $at = '3:30AM' }
$log  = Join-Path $root 'ops\logs\graphify-setup-last.txt'
New-Item -ItemType Directory -Force -Path (Join-Path $root 'ops\logs') | Out-Null
function Log($m) { $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $m"; Write-Host $line; Add-Content -Path $log -Value $line -Encoding UTF8 }
Set-Content -Path $log -Value "Ashbury graphify setup" -Encoding UTF8
Log "Root: $root   User: $env:USERDOMAIN\$env:USERNAME"

$env:PATH = "$env:APPDATA\Python\Python312\Scripts;$env:USERPROFILE\.local\bin;$env:PATH"
$g = Get-Command graphify -ErrorAction SilentlyContinue
if ($g) { Log "graphify found: $($g.Source)" } else { Log "graphify not on PATH (the refresh script looks for it through uv; continuing)" }

Log "Step 2: first graph build"
Push-Location $root
$out = & py ops\graphify_refresh.py 2>&1
$code = $LASTEXITCODE
Pop-Location
$out | ForEach-Object { Log "  $_" }
Log "First build exit code: $code"

Log "Step 3: register weekly task"
$cmd = Join-Path $root 'ops\graphify_weekly.cmd'
try {
  $action    = New-ScheduledTaskAction -Execute 'cmd.exe' -Argument "/c `"$cmd`"" -WorkingDirectory $root
  $trigger   = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At $at
  $settings  = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 20) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
  $principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited
  Register-ScheduledTask -TaskName $task -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Description 'Rebuilds the Ashbury graphify map and zips a setup backup. See GRAPHIFY.md.' -Force | Out-Null
  Log "Task registered: $task (Sundays $at, StartWhenAvailable, 20 min limit)"
} catch { Log "ERROR registering task: $($_.Exception.Message)" }

Log "Step 4: run the task once as a test"
try {
  Start-ScheduledTask -TaskName $task
  Start-Sleep -Seconds 45
  $info = Get-ScheduledTaskInfo -TaskName $task
  Log "Last run: $($info.LastRunTime)  Last result: $($info.LastTaskResult) (0 = success, 267009 = still running)"
} catch { Log "ERROR starting task: $($_.Exception.Message)" }
Log "Done. Refresh log: ops\logs\graphify-refresh-last.txt   Backup log: ops\logs\backup-last.txt"
