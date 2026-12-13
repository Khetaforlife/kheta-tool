# Builds Kheta Tool and its installer.
#   Requirements: Python 3.9+ (py launcher), Inno Setup 6 (winget install JRSoftware.InnoSetup)
#   Result:       dist\Kheta Tool\ (program folder) and dist\Kheta Tool Setup <version>.exe (installer)
param([string]$Work = "build")
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

py -m pip install --user --disable-pip-version-check -q -r requirements.txt
py make_icon.py
py -m PyInstaller --noconfirm --distpath dist --workpath $Work kheta_tool.spec
if ($LASTEXITCODE) { throw "PyInstaller build failed" }

$iscc = @("$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe", "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe",
          "$env:ProgramFiles\Inno Setup 6\ISCC.exe") | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $iscc) { throw "Inno Setup 6 not found: winget install JRSoftware.InnoSetup" }
& $iscc /Q "installer\kheta_tool.iss"
if ($LASTEXITCODE) { throw "Installer build failed" }
Get-ChildItem dist\*.exe | ForEach-Object { "{0}  ({1:N1} MB)" -f $_.Name, ($_.Length / 1MB) }
