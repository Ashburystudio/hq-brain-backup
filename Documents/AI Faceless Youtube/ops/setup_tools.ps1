# Channel helper tools: checks THIS Windows account and installs what is missing. Safe to re-run. No admin needed.
# Run:  powershell -NoProfile -ExecutionPolicy Bypass -File "<project folder>\ops\setup_tools.ps1"
# Log:  ops\logs\tools-setup-last.txt
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
New-Item -ItemType Directory -Force -Path "ops\logs" | Out-Null
$log = Join-Path $root "ops\logs\tools-setup-last.txt"
"Started $(Get-Date)" | Set-Content $log -Encoding utf8
function Say($m) { Write-Host $m; Add-Content $log $m -Encoding utf8 }
function Has($c) { [bool](Get-Command $c -ErrorAction SilentlyContinue) }
function First($cmd, $a) { try { $o = @(& $cmd $a 2>&1); "$($o[0])" } catch { "error" } }
$env:Path = "$env:APPDATA\Python\Python312\Scripts;$env:USERPROFILE\.local\bin;$env:Path"
Say "Account: $env:USERNAME   Folder: $root"

# 1. Programs that need an all-users install from the admin account (this script only reports them)
if (Has py)     { Say ("OK       Python: " + (First "py" "--version")) } else { Say "MISSING  Python (py)" }
if ((Has ffmpeg) -and (Has ffprobe)) { $fv = First "ffmpeg" "-version"; if ($fv -match "^ffmpeg version") { Say ("OK       FFmpeg: " + $fv) } else { Say "BROKEN   FFmpeg is on PATH but will not run for this account: $fv" } } else { Say "MISSING  FFmpeg + ffprobe (install all-users from the admin account)" }
if (Has node)   { Say ("OK       Node: " + (First "node" "-v")) } else { Say "MISSING  Node.js" }
if (Has git)    { Say ("OK       Git: " + (First "git" "--version")) } else { Say "MISSING  Git (needed to fetch earshot and Real SFX)" }

# 2. Pillow (Python image library: power map, contact sheets, thumbnail previews, saving generated images)
& py -c "import PIL" 2>$null
if ($LASTEXITCODE -eq 0) { Say "OK       Pillow" } else {
  Say "INSTALL  Pillow"; & py -m pip install --user pillow 2>&1 | Select-Object -Last 2 | ForEach-Object { Say "         $_" }
  & py -c "import PIL" 2>$null
  if ($LASTEXITCODE -eq 0) { Say "OK       Pillow installed" } else { Say "FAILED   Pillow" } }

# 3. uv (installs earshot)
if (-not (Has uv)) { Say "INSTALL  uv"; & py -m pip install --user uv 2>&1 | Select-Object -Last 1 | ForEach-Object { Say "         $_" } }
if (Has uv) { Say ("OK       uv: " + (First "uv" "--version")) } else { Say "FAILED   uv" }

# 4. Remotion (motion graphics): npm install inside its folder, about 0.8 GB
$rem = Join-Path $root ".claude\skills\edit-and-finish\remotion"
if (Test-Path (Join-Path $rem "node_modules")) { Say "OK       Remotion packages" }
elseif (Has node) {
  Say "INSTALL  Remotion packages (npm install, a few minutes)"
  Push-Location $rem; & npm.cmd install 2>&1 | Select-Object -Last 3 | ForEach-Object { Say "         $_" }; Pop-Location
  if (Test-Path (Join-Path $rem "node_modules")) { Say "OK       Remotion packages installed" } else { Say "FAILED   Remotion packages" } }
else { Say "SKIPPED  Remotion (Node missing)" }

# 5. earshot (the channel's signature sounds; the kit is already rendered in library\sfx\channel-kit)
if (Has earshot) { Say "OK       earshot" }
elseif ((Has uv) -and (Has git)) {
  Say "INSTALL  earshot"
  & uv tool install "earshot[mcp] @ git+https://github.com/Leonxlnx/earshot" 2>&1 | Select-Object -Last 2 | ForEach-Object { Say "         $_" }
  if (Has earshot) { Say "OK       earshot installed"; & earshot doctor --fetch 2>&1 | Select-Object -Last 4 | ForEach-Object { Say "         $_" } } else { Say "FAILED   earshot" } }
else { Say "SKIPPED  earshot (needs uv and git)" }

# 6. Real SFX (places each sound on its frame). Lives in this account's own skills folder, like in the main account.
$rs = Join-Path $env:USERPROFILE ".claude\skills\real-sfx"
if (-not (Test-Path $rs) -and (Has git)) {
  Say "INSTALL  Real SFX"
  $tmp = Join-Path $env:TEMP "clipwing-skills"
  if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
  & git clone --depth 1 https://github.com/Clipwing/skills.git $tmp 2>&1 | Select-Object -Last 1 | ForEach-Object { Say "         $_" }
  New-Item -ItemType Directory -Force -Path (Split-Path $rs) | Out-Null
  if (Test-Path (Join-Path $tmp "skills\real-sfx")) { Copy-Item -Recurse -Force (Join-Path $tmp "skills\real-sfx") $rs }
}
if (Test-Path $rs) {
  Push-Location $rs
  & py scripts\setup.py check 2>&1 | Select-Object -Last 6 | ForEach-Object { Say "         $_" }
  foreach ($lib in @(@("channel-kit","main"),@("openverse","main"),@("openverse-extra","extra"))) {
    $p = Join-Path $root ("library\sfx\" + $lib[0])
    if (Test-Path $p) { Say ("REGISTER Real SFX library " + $lib[0]); & py scripts\setup.py add-library $lib[0] $p --tier $lib[1] --index 2>&1 | Select-Object -Last 2 | ForEach-Object { Say "         $_" } }
  }
  Pop-Location
} else { Say "SKIPPED  Real SFX (Git missing or download failed)" }

# 7. Rebuild the project map (the skills and bot files changed)
Say "REFRESH  project map"; & py ops\graphify_refresh.py 2>&1 | Select-Object -Last 2 | ForEach-Object { Say "         $_" }

Say "Finished $(Get-Date)"
Write-Host ""; Write-Host "Done. Tell Claude it finished; it will read ops\logs\tools-setup-last.txt."
