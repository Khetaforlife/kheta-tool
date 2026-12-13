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

# Equalizer APO installer bundled for the optional EQ step (official build, checked against its SHA-256)
$apo = "installer\vendor\EqualizerAPO-x64-1.4.2.exe"
$apoSha = "7403BE7427BBE1936A40DDED082829B6E217FC4F5990FEE5CBA501F0AE055AFA"
if (-not (Test-Path $apo) -or (Get-FileHash $apo).Hash -ne $apoSha) {
    New-Item -ItemType Directory -Force "installer\vendor" | Out-Null
    Invoke-WebRequest -UseBasicParsing -UserAgent "Wget/1.21" -OutFile $apo `
        "https://downloads.sourceforge.net/project/equalizerapo/1.4.2/EqualizerAPO-x64-1.4.2.exe"
    if ((Get-FileHash $apo).Hash -ne $apoSha) { Remove-Item $apo; throw "Equalizer APO checksum mismatch" }
}

$iscc = @("$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe", "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe",
          "$env:ProgramFiles\Inno Setup 6\ISCC.exe") | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $iscc) { throw "Inno Setup 6 not found: winget install JRSoftware.InnoSetup" }
& $iscc /Q "installer\kheta_tool.iss"
if ($LASTEXITCODE) { throw "Installer build failed" }
Get-ChildItem dist\*.exe | ForEach-Object { "{0}  ({1:N1} MB)" -f $_.Name, ($_.Length / 1MB) }
