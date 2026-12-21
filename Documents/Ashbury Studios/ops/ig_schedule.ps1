# Registers a daily Windows task that fetches Instagram numbers for the Content Analyst (read-only), then runs it once.
# Run it through ops\ig_schedule.cmd in a normal (not admin) window in the Bots account. Safe to run again.
# Log: ops\logs\ig-schedule-last.txt
$ErrorActionPreference = 'Continue'
$stu = Split-Path -Parent $PSScriptRoot
$script = Join-Path $stu '.claude\skills\content-learning\scripts\fetch_instagram.py'
$logDir = Join-Path $PSScriptRoot 'logs'
$log = Join-Path $logDir 'ig-schedule-last.txt'
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
function Log($m) { $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $m"; Write-Host $line; Add-Content -Path $log -Value $line -Encoding UTF8 }
Set-Content -Path $log -Value "Instagram numbers task" -Encoding UTF8
Log "Studio folder: $stu   User: $env:USERDOMAIN\$env:USERNAME"
$env:PATH = "$env:APPDATA\Python\Python312\Scripts;$env:USERPROFILE\.local\bin;$env:PATH"

if (-not (Test-Path $script)) { Log "MISSING: $script (stop here and tell Claude)"; exit 1 }
$cfg = Join-Path $env:USERPROFILE '.ashbury\instagram.json'
if (Test-Path $cfg) { Log "token file found: $cfg" } else { Log "NOTE: no token file yet. Run ops\ig_connect.cmd first; the task will do nothing useful until then." }

try {
  $pyw = Get-Command pyw.exe -ErrorAction SilentlyContinue
  if ($pyw) { $exe = $pyw.Source; Log "using pyw (no window): $exe" } else { $exe = (Get-Command py.exe).Source; Log "pyw not found; using py (a window may flash once a day)" }
  $action    = New-ScheduledTaskAction -Execute $exe -Argument "`"$script`" run" -WorkingDirectory $stu
  $trigger   = New-ScheduledTaskTrigger -Daily -At '10:07'
  $settings  = New-ScheduledTaskSettingsSet -StartWhenAvailable -RunOnlyIfNetworkAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 10) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
  $principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited
  Register-ScheduledTask -TaskName 'Ashbury Instagram numbers' -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Description 'Reads post numbers from Instagram (read-only) into Ashbury Studios\results' -Force | Out-Null
  Log "registered: Ashbury Instagram numbers (daily 10:07, runs when the computer is next on if it was off)"
} catch { Log "ERROR registering the task: $($_.Exception.Message)" }

Log "Running it once now"
Push-Location $stu
$out = & py $script run 2>&1
Pop-Location
foreach ($l in $out) { Log "  $l" }
Get-ScheduledTask -TaskName 'Ashbury*' -ErrorAction SilentlyContinue | ForEach-Object { Log "task $($_.TaskName): $($_.State)" }
Log "Done."
