# Builds Kheta Tool and its installer.
#   Requirements: Python 3.9+ (py launcher), Inno Setup 6 (winget install JRSoftware.InnoSetup)
#   Result:       dist\Kheta Tool\ (program folder) and dist\Kheta Tool Setup <version>.exe (installer)
param([string]$Work = "build")
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

py -m pip install --user --disable-pip-version-check -q -r requirements.txt
py make_icon.py

# SDL 3 (controllers): official, unmodified build, checked against its SHA-256
$sdlDir = Join-Path $PSScriptRoot "installer\vendor\sdl"; $sdlZip = Join-Path $PSScriptRoot "installer\vendor\SDL3-3.4.22-win32-x64.zip"
$sdlHash = "274A51D063F1E66DC4A529AF80E52E5F9DE382BE3F045B84F0560D76B277F417"
New-Item -ItemType Directory -Force $sdlDir | Out-Null
if (-not (Test-Path $sdlZip) -or (Get-FileHash $sdlZip).Hash -ne $sdlHash) {
    Invoke-WebRequest -UseBasicParsing -OutFile $sdlZip "https://github.com/libsdl-org/SDL/releases/download/release-3.4.22/SDL3-3.4.22-win32-x64.zip"
    if ((Get-FileHash $sdlZip).Hash -ne $sdlHash) { Remove-Item $sdlZip; throw "SDL3: checksum mismatch" }
}
Expand-Archive $sdlZip $sdlDir -Force
py -m PyInstaller --noconfirm --distpath dist --workpath $Work kheta_tool.spec
if ($LASTEXITCODE) { throw "PyInstaller build failed" }

# Add-ons bundled in the installer: official, unmodified builds, each checked against its SHA-256
$vendor = Join-Path $PSScriptRoot "installer\vendor"
New-Item -ItemType Directory -Force $vendor | Out-Null
$addons = @(
    @("EqualizerAPO-x64-1.4.2.exe", "7403BE7427BBE1936A40DDED082829B6E217FC4F5990FEE5CBA501F0AE055AFA",
      "https://downloads.sourceforge.net/project/equalizerapo/1.4.2/EqualizerAPO-x64-1.4.2.exe"),
    @("LibreHardwareMonitor-0.9.6.zip", "086D9F1B5A99E643EDC2CFAAAC16051685B551E4C5AC0B32A57C58C0E529C001",
      "https://github.com/LibreHardwareMonitor/LibreHardwareMonitor/releases/download/v0.9.6/LibreHardwareMonitor.zip"),
    @("OpenRGB-1.1.zip", "63291726C6FC84EB479EF2EE752E97E1187F6CE9C49FD27EEE40DED588A8172A",
      "https://codeberg.org/OpenRGB/OpenRGB/releases/download/release_1.1/OpenRGB_1.1_Windows_64_8e16de2.zip"),
    @("PawnIO_setup.exe", "1F519A22E47187F70A1379A48CA604981C4FCF694F4E65B734AAA74A9FBA3032",
      "https://github.com/namazso/PawnIO.Setup/releases/download/2.2.0/PawnIO_setup.exe"))
foreach ($a in $addons) {
    $f = Join-Path $vendor $a[0]
    if (-not (Test-Path $f) -or (Get-FileHash $f).Hash -ne $a[1]) {
        Invoke-WebRequest -UseBasicParsing -UserAgent "Wget/1.21" -OutFile $f $a[2]
        if ((Get-FileHash $f).Hash -ne $a[1]) { Remove-Item $f; throw "$($a[0]): checksum mismatch" }
    }
}
# the sensor reader: our own program (installer\KhetaSensors.cs) + only the libraries LibreHardwareMonitorLib needs
$raw = Join-Path $vendor "lhm"; $sensors = Join-Path $vendor "sensors"; $orgb = Join-Path $vendor "openrgb"
foreach ($d in $raw, $sensors, $orgb) { if (Test-Path $d) { Remove-Item $d -Recurse -Force } }
Expand-Archive (Join-Path $vendor "LibreHardwareMonitor-0.9.6.zip") $raw
New-Item -ItemType Directory $sensors | Out-Null
"LibreHardwareMonitorLib", "BlackSharp.Core", "DiskInfoToolkit", "HidSharp", "RAMSPDToolkit-NDD", "System.Buffers", "System.Memory",
"System.Numerics.Vectors", "System.Runtime.CompilerServices.Unsafe" | ForEach-Object { Copy-Item "$raw\$_.dll" $sensors }
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /target:winexe /platform:x64 /optimize+ /codepage:65001 `
    "/win32icon:kheta.ico" "/out:$sensors\KhetaSensors.exe" "/r:$sensors\LibreHardwareMonitorLib.dll" "installer\KhetaSensors.cs"
if ($LASTEXITCODE) { throw "Sensor reader build failed" }
Expand-Archive (Join-Path $vendor "OpenRGB-1.1.zip") "$raw\orgb"
Move-Item "$raw\orgb\OpenRGB Windows 64-bit" $orgb
Remove-Item $raw -Recurse -Force
# Qt loads these two (13 MB) only for Direct3D 12 drawing, which OpenRGB does not use
"dxcompiler.dll", "dxil.dll" | ForEach-Object { Remove-Item (Join-Path $orgb $_) }

$iscc = @("$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe", "${env:ProgramFiles(x86)}\Inno Setup 6\ISCC.exe",
          "$env:ProgramFiles\Inno Setup 6\ISCC.exe") | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $iscc) { throw "Inno Setup 6 not found: winget install JRSoftware.InnoSetup" }
& $iscc /Q "installer\kheta_tool.iss"
if ($LASTEXITCODE) { throw "Installer build failed" }
Get-ChildItem dist\*.exe | ForEach-Object { "{0}  ({1:N1} MB)" -f $_.Name, ($_.Length / 1MB) }
