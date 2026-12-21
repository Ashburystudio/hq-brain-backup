# Retry of the Real SFX sound-library step, with the full error text. Safe to re-run.
# Run:  powershell -NoProfile -ExecutionPolicy Bypass -File "<project folder>\ops\setup_realsfx.ps1"
# Log:  ops\logs\realsfx-setup-last.txt
$root = Split-Path -Parent $PSScriptRoot
$log = Join-Path $root "ops\logs\realsfx-setup-last.txt"
New-Item -ItemType Directory -Force -Path (Split-Path $log) | Out-Null
"Started $(Get-Date)" | Set-Content $log -Encoding utf8
function Say($m) { Write-Host $m; Add-Content $log "$m" -Encoding utf8 }
$env:Path = "$env:APPDATA\Python\Python312\Scripts;$env:USERPROFILE\.local\bin;$env:Path"
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
$rs = Join-Path $env:USERPROFILE ".claude\skills\real-sfx"
if (-not (Test-Path $rs)) { Say "Real SFX folder not found: $rs"; exit 1 }
foreach ($t in @("ffmpeg","ffprobe")) {
  $c = Get-Command $t -ErrorAction SilentlyContinue
  if ($c) { Say ("$t found at: " + $c.Source); try { $o = @(& $t -version 2>&1); Say ("$t says: " + $o[0]) } catch { Say "$t could not run: $_" } }
  else { Say "$t NOT FOUND on PATH" }
}
Set-Location $rs
foreach ($lib in @(@("channel-kit","main"),@("openverse","main"),@("openverse-extra","extra"))) {
  $p = Join-Path $root ("library\sfx\" + $lib[0])
  Say ("REGISTER " + $lib[0] + " -> " + $p)
  & py scripts\setup.py add-library $lib[0] $p --tier $lib[1] 2>&1 | ForEach-Object { Say ("   " + $_) }
}
Say "BUILD INDEX"
& py scripts\build_index.py --quick 2>&1 | ForEach-Object { Say ("   " + $_) }
Say ("build_index exit code: " + $LASTEXITCODE)
Say "CHECK"
& py scripts\setup.py check 2>&1 | ForEach-Object { Say ("   " + $_) }
Say "Finished $(Get-Date)"
Write-Host ""; Write-Host "Done. Tell Claude it finished."
