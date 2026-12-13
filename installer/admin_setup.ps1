# Run elevated by the Kheta Tool installer (one UAC prompt for every admin step):
#   0. installs the PawnIO driver silently when -PawnIO is given (CPU temperatures, motherboard / RAM lighting),
#   1. installs Equalizer APO silently if missing (only with -Eq),
#   2. links it with Kheta Tool right away: adds "Include: kheta_eq.txt" to config.txt and lets the user write that
#      file, so Kheta Tool can change the EQ later without admin rights,
#   3. opens APO's device selector (tick your headphones/speakers there). The restart is offered by Kheta Tool's
#      installer at the end, so nothing can reboot the PC before the link is done.
param([string]$Installer, [string]$User, [switch]$Eq, [string]$PawnIO)
$ErrorActionPreference = 'Stop'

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
}
exit 0
