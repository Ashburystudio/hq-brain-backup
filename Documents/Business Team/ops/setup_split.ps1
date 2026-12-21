# One-time setup after splitting the team into two folders. Run in a normal (not admin) PowerShell window in the Bots account:
#   powershell -NoProfile -ExecutionPolicy Bypass -File "C:\Users\Bots\Documents\Business Team\ops\setup_split.ps1"
# It: 1) checks both folders, 2) runs the setup check in each, 3) rebuilds both graph maps,
# 4) registers one weekly upkeep task per folder, 5) registers the relay task (every 5 minutes), 6) runs the relay once.
# Everything is logged to ops\logs\setup-split-last.txt in the Business Team folder.
$ErrorActionPreference = 'Continue'
$biz = Split-Path -Parent $PSScriptRoot
$stu = Join-Path (Split-Path -Parent $biz) 'Ashbury Studios'
$logDir = Join-Path $biz 'ops\logs'
$log = Join-Path $logDir 'setup-split-last.txt'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
function Log($m) { $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $m"; Write-Host $line; Add-Content -Path $log -Value $line -Encoding UTF8 }
Set-Content -Path $log -Value "Ashbury split setup" -Encoding UTF8
Log "Business folder: $biz"
Log "Studio folder:   $stu   User: $env:USERDOMAIN\$env:USERNAME"
$env:PATH = "$env:APPDATA\Python\Python312\Scripts;$env:USERPROFILE\.local\bin;$env:PATH"

Log "Step 1: folders"
foreach ($f in @($biz, $stu)) {
  if (Test-Path $f) { Log "  found: $f" } else { Log "  MISSING: $f (stop here and tell Claude)" }
}

function RunPy($root, $script) {
  Push-Location $root
  $out = & py $script 2>&1
  $code = $LASTEXITCODE
  Pop-Location
  $out | ForEach-Object { Log "    $_" }
  Log "  exit code: $code"
}

Log "Step 2: setup checks"
Log "  Business Team:"
RunPy $biz 'ops\check_setup.py'
Log "  Ashbury Studios:"
RunPy $stu 'ops\check_setup.py'

Log "Step 3: graph maps (about a minute each)"
Log "  Business Team:"
RunPy $biz 'ops\graphify_refresh.py'
Log "  Ashbury Studios:"
RunPy $stu 'ops\graphify_refresh.py'

Log "Step 4: weekly upkeep tasks"
function RegisterWeekly($root, $task, $at) {
  try {
    $cmd = Join-Path $root 'ops\graphify_weekly.cmd'
    $action    = New-ScheduledTaskAction -Execute 'cmd.exe' -Argument "/c `"$cmd`"" -WorkingDirectory $root
    $trigger   = New-ScheduledTaskTrigger -Weekly -DaysOfWeek Sunday -At $at
    $settings  = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 20) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
    $principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited
    Register-ScheduledTask -TaskName $task -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Description 'Rebuilds the graphify map, zips a setup backup, checks token budgets. See GRAPHIFY.md.' -Force | Out-Null
    Log "  registered: $task (Sundays $at)"
  } catch { Log "  ERROR registering ${task}: $($_.Exception.Message)" }
}
RegisterWeekly $biz 'Ashbury Business weekly refresh' '3:45AM'
RegisterWeekly $stu 'Ashbury weekly refresh' '3:30AM'

Log "Step 5: relay task (every 5 minutes)"
try {
  $relay = Join-Path $biz 'ops\relay.py'
  $pyw = Get-Command pyw.exe -ErrorAction SilentlyContinue
  if ($pyw) { $exe = $pyw.Source; Log "  using pyw (no window): $exe" } else { $exe = (Get-Command py.exe).Source; Log "  pyw not found; using py (a window may flash every 5 minutes)" }
  $action    = New-ScheduledTaskAction -Execute $exe -Argument "`"$relay`"" -WorkingDirectory $biz
  $trigger   = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes 5) -RepetitionDuration (New-TimeSpan -Days 3650)
  $settings  = New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 4) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
  $principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited
  Register-ScheduledTask -TaskName 'Ashbury relay' -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Description 'Passes messages between Business Team and Ashbury Studios and keeps shared files in sync. See TEAMS.md.' -Force | Out-Null
  Log "  registered: Ashbury relay (every 5 minutes)"
} catch { Log "  ERROR registering the relay task: $($_.Exception.Message)" }

Log "Step 6: run the relay once"
RunPy $biz 'ops\relay.py'

Log "Done. Tasks:"
Get-ScheduledTask -TaskName 'Ashbury*' -ErrorAction SilentlyContinue | ForEach-Object { Log "  $($_.TaskName): $($_.State)" }
Log "Log file: $log"
