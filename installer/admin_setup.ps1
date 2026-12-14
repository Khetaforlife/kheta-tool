# Run elevated by the Kheta Tool installer (one UAC prompt for every admin step):
#   a. copies LibreHardwareMonitor and OpenRGB (zips downloaded and SHA-256 checked by the setup) into
#      "%ProgramFiles%\Kheta Tool Addons" (only administrators can change files there) and registers two tasks
#      "\Kheta Tool\Sensors" and "\Kheta Tool\OpenRGB" for the user, so Kheta Tool can start them as administrator
#      without a Windows prompt every time (motherboard sensors and RAM / motherboard lighting need admin rights),
#   0. installs the PawnIO driver silently when -PawnIO is given (CPU temperatures, motherboard / RAM lighting),
#   1. installs Equalizer APO silently if missing (only with -Eq),
#   2. links it with Kheta Tool right away: adds "Include: kheta_eq.txt" to config.txt and lets the user write that
#      file, so Kheta Tool can change the EQ later without admin rights,
#   3. opens APO's device selector (tick your headphones/speakers there), then restarts the Windows audio service so
#      APO is active at once (no PC restart).
param([string]$Installer, [string]$User, [switch]$Eq, [string]$PawnIO, [string]$LhmZip, [string]$OrgbZip,
      [string]$LhmConfig)
$ErrorActionPreference = 'Stop'

$addons = Join-Path $env:ProgramFiles 'Kheta Tool Addons'

function Install-Addon([string]$Zip, [string]$Name) {
    if (-not $Zip -or -not (Test-Path -LiteralPath $Zip)) { return }
    $dest = Join-Path $addons $Name
    if (Test-Path -LiteralPath $dest) { Remove-Item -LiteralPath $dest -Recurse -Force }
    New-Item -ItemType Directory -Force -Path $dest | Out-Null
    Expand-Archive -LiteralPath $Zip -DestinationPath $dest -Force
}

function Register-Elevated([string]$Name, [string]$Exe, [string]$Arguments) {
    if (-not $Exe -or -not (Test-Path -LiteralPath $Exe)) { return }
    $act = @{ Execute = $Exe; WorkingDirectory = (Split-Path -Parent $Exe) }
    if ($Arguments) { $act.Argument = $Arguments }
    $a = New-ScheduledTaskAction @act
    $p = New-ScheduledTaskPrincipal -UserId $User -LogonType Interactive -RunLevel Highest
    $st = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
          -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew
    Register-ScheduledTask -TaskPath '\Kheta Tool\' -TaskName $Name -Action $a -Principal $p -Settings $st -Force | Out-Null
}

try {
    Install-Addon $LhmZip 'LibreHardwareMonitor'
    $lhm = Join-Path $addons 'LibreHardwareMonitor\LibreHardwareMonitor.exe'
    if ($LhmConfig -and (Test-Path -LiteralPath $LhmConfig) -and (Test-Path -LiteralPath $lhm)) {
        Copy-Item -LiteralPath $LhmConfig -Destination (Join-Path $addons 'LibreHardwareMonitor\LibreHardwareMonitor.config') -Force
    }
    Register-Elevated 'Sensors' $lhm ''
} catch { }
try {
    Install-Addon $OrgbZip 'OpenRGB'
    $orgb = Get-ChildItem -LiteralPath (Join-Path $addons 'OpenRGB') -Recurse -Filter 'OpenRGB.exe' -ErrorAction SilentlyContinue |
            Select-Object -First 1
    if ($orgb) { Register-Elevated 'OpenRGB' $orgb.FullName '--server --server-port 6742 --noautoconnect --startminimized' }
} catch { }

if ($PawnIO -and (Test-Path -LiteralPath $PawnIO)) {
    $p = Start-Process -FilePath $PawnIO -ArgumentList '-install' -PassThru
    $p.WaitForExit()
}
if (-not $Eq) { exit 0 }

function Get-ApoPath {
    $p = (Get-ItemProperty 'HKLM:\SOFTWARE\EqualizerAPO' -ErrorAction SilentlyContinue).InstallPath
    if (-not $p) { $p = Join-Path $env:ProgramFiles 'EqualizerAPO' }
    if (Test-Path (Join-Path $p 'config')) { return $p }
    return $null
}

$fresh = $false
if (-not (Get-ApoPath)) {
    if (-not (Test-Path -LiteralPath $Installer)) { exit 3 }
    $p = Start-Process -FilePath $Installer -ArgumentList '/S' -PassThru
    $p.WaitForExit()   # the installer process only (not programs it may leave open)
    $fresh = $true
}
$apo = Get-ApoPath
if (-not $apo) { exit 2 }   # installation failed or cancelled

$cfg = Join-Path $apo 'config\config.txt'
$inc = Join-Path $apo 'config\kheta_eq.txt'
if (-not (Test-Path -LiteralPath $inc)) { Set-Content -LiteralPath $inc -Value '# Kheta Tool EQ' -Encoding UTF8 }
if (-not (Test-Path -LiteralPath $cfg)) { Set-Content -LiteralPath $cfg -Value '' -Encoding UTF8 }
if (-not (Select-String -LiteralPath $cfg -SimpleMatch 'Include: kheta_eq.txt' -Quiet)) {
    Add-Content -LiteralPath $cfg -Value "`r`nInclude: kheta_eq.txt" -Encoding UTF8
}
if ($User) { icacls $inc /grant "${User}:(M)" | Out-Null }

# device selection: always after a fresh install; otherwise only if APO is not yet on any device
$sel = Join-Path $apo 'DeviceSelector.exe'
$hasDevice = @(Get-ChildItem -LiteralPath $apo -Filter 'backup_*.reg' -ErrorAction SilentlyContinue).Count -gt 0
if ((Test-Path -LiteralPath $sel) -and ($fresh -or -not $hasDevice)) {
    $d = Start-Process -FilePath $sel -PassThru
    $d.WaitForExit()
    # Equalizer APO is loaded by the Windows audio service: restarting that service (a second of silence) replaces the
    # PC restart the APO installer asks for
    Restart-Service -Name AudioEndpointBuilder -Force -ErrorAction SilentlyContinue
    Start-Service -Name audiosrv -ErrorAction SilentlyContinue
}
exit 0
