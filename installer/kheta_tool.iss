; Inno Setup script for Kheta Tool (https://jrsoftware.org/isinfo.php)
; Build with build.ps1, or:  ISCC.exe installer\kheta_tool.iss   (after the PyInstaller build in dist\Kheta Tool
; and with the add-ons in installer\vendor - build.ps1 downloads, checks and prepares them)

#define AppName "Kheta Tool"
#define AppVersion "2.17.3"
#define AppExe "Kheta Tool.exe"
#define ApoSetup "EqualizerAPO-x64-1.4.2.exe"
#ifndef DistDir
  #define DistDir "..\dist\Kheta Tool"
#endif
#ifndef OutDir
  #define OutDir "..\dist"
#endif
#ifndef VendorDir
  #define VendorDir "vendor"
#endif

[Setup]
AppId={{6F3C2A41-8B7E-4D2A-9C55-4B1E7E0A5D21}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher=Kheta
DefaultDirName={autopf}\{#AppName}
DefaultGroupName={#AppName}
DisableProgramGroupPage=yes
; installs for the current user without admin rights (can be switched to all users in the wizard);
; only the optional equalizer step asks Windows for admin rights (one UAC prompt)
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
OutputDir={#OutDir}
OutputBaseFilename=Kheta Tool Setup {#AppVersion}
SetupIconFile=..\kheta.ico
UninstallDisplayIcon={app}\{#AppExe}
UninstallDisplayName={#AppName}
Compression=lzma2/ultra64
SolidCompression=yes
LZMAUseSeparateProcess=yes
LZMANumFastBytes=273
LZMADictionarySize=131072
WizardStyle=modern dynamic
WizardSizePercent=110
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
CloseApplications=yes
; the running program is found by its exe; asking Windows about every DLL too only takes time
CloseApplicationsFilter=*.exe
RestartApplications=no
RestartIfNeededByRun=no

[Languages]
Name: "hungarian"; MessagesFile: "compiler:Languages\Hungarian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"
Name: "autostart"; Description: "{cm:AutostartTask}"; GroupDescription: "{cm:OtherGroup}"; Flags: unchecked

[Files]
Source: "{#DistDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
; (before the add-ons: an update that needs none of them does not have to unpack them)
Source: "licenses\*"; DestDir: "{app}\licenses"; Flags: ignoreversion
Source: "..\THIRD_PARTY_NOTICES.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#VendorDir}\{#ApoSetup}"; DestDir: "{tmp}"; Flags: deleteafterinstall; Check: WantEq
Source: "admin_setup.ps1"; DestDir: "{tmp}"; Flags: deleteafterinstall; Check: NeedAdminStep
; the add-ons are inside the setup (nothing is downloaded); the admin step copies them to Program Files
Source: "{#VendorDir}\sensors\*"; DestDir: "{tmp}\sensors"; Flags: deleteafterinstall; Check: NeedSensors
Source: "{#VendorDir}\openrgb\*"; DestDir: "{tmp}\openrgb"; Flags: deleteafterinstall recursesubdirs; Check: NeedOpenRGB
Source: "{#VendorDir}\PawnIO_setup.exe"; DestDir: "{tmp}"; Flags: deleteafterinstall; Check: NeedPawnIO

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Registry]
; the language chosen in the wizard: the program starts in it (a later choice inside the program wins until the next install)
Root: HKCU; Subkey: "Software\Kheta Tool"; ValueType: string; ValueName: "Language"; ValueData: "{language}"; Flags: uninsdeletekey; Check: not WizardSilent
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "{#AppName}"; ValueData: """{app}\{#AppExe}"" --minimized"; Flags: uninsdeletevalue; Tasks: autostart

[Run]
; every add-on in one elevated run (one UAC prompt): sensor reader + OpenRGB (Program Files, no-prompt tasks),
; PawnIO driver, Equalizer APO + link with Kheta Tool
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File ""{tmp}\admin_setup.ps1"" -Installer ""{tmp}\{#ApoSetup}"" -User ""{username}""{code:AdminArgs}"; Verb: "runas"; Flags: shellexec waituntilterminated runhidden; StatusMsg: "{cm:AddonsStatus}"; Check: NeedAdminStep
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,{#AppName}}"; Flags: nowait postinstall skipifsilent
; automatic update from inside Kheta Tool (silent install with /AUTOUPDATE): start the new version again
Filename: "{app}\{#AppExe}"; Flags: nowait runasoriginaluser; Check: IsAutoUpdate

[UninstallRun]
; the add-ons in Program Files and their tasks (one UAC prompt); PawnIO and Equalizer APO stay (system components)
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -Command ""Get-ScheduledTask -TaskPath '\Kheta Tool\' -ErrorAction SilentlyContinue | Unregister-ScheduledTask -Confirm:$false; Get-CimInstance Win32_Process | Where-Object {{ $_.ExecutablePath -like '*Kheta Tool Addons*' } | ForEach-Object {{ Stop-Process -Id $_.ProcessId -Force }; Start-Sleep 1; foreach ($r in $env:ProgramW6432, ${{env:ProgramFiles(x86)}) {{ if ($r) {{ Remove-Item -LiteralPath (Join-Path $r 'Kheta Tool Addons') -Recurse -Force -ErrorAction SilentlyContinue } }"""; Verb: "runas"; Flags: shellexec waituntilterminated runhidden; RunOnceId: "KhetaAddons"; Check: NeedAdminStep or AddonsInstalled

[InstallDelete]
; only the newest version stays: files of older versions (renamed / removed in the new one) are removed first
Type: filesandordirs; Name: "{app}\_internal"
Type: files; Name: "{app}\{#AppExe}"

[UninstallDelete]
Type: filesandordirs; Name: "{app}"

[CustomMessages]
hungarian.AutostartTask=Indítás a Windows-zal (a mentett világítás automatikusan visszaáll)
english.AutostartTask=Start with Windows (the saved lighting is restored automatically)
hungarian.OtherGroup=Egyéb:
english.OtherGroup=Other:
hungarian.AddonsStatus=Kiegészítők, driverek és a hangszínszabályzó telepítése...
english.AddonsStatus=Installing add-ons, drivers and the equalizer…
hungarian.ReadyAddons=Kiegészítők (a telepítőben vannak, egy Windows-jóváhagyás kell hozzájuk):
english.ReadyAddons=Add-ons (inside the installer, they need one Windows approval):
hungarian.AddonSensors=Szenzormérő – hőmérsékletek, ventilátorok, feszültségek
english.AddonSensors=Sensor reader – temperatures, fans, voltages
hungarian.AddonOpenRGB=OpenRGB – RGB-eszközök (gépház, RAM, alaplap) fénye
english.AddonOpenRGB=OpenRGB – lights of RGB devices (case, RAM, motherboard)
hungarian.AddonPawn=PawnIO – meghajtó a processzor és az alaplap szenzoraihoz
english.AddonPawn=PawnIO – driver for the CPU and motherboard sensors
hungarian.AddonEq=Equalizer APO – hangszínszabályzó
english.AddonEq=Equalizer APO – equalizer

[Code]
var
  ApoWasInstalled, EqWanted: Boolean;

function IsAutoUpdate: Boolean;
begin
  Result := Pos('/AUTOUPDATE', Uppercase(GetCmdTail)) > 0;
end;

function ApoPath: String;
begin
  if not RegQueryStringValue(HKLM64, 'SOFTWARE\EqualizerAPO', 'InstallPath', Result) then
    Result := ExpandConstant('{commonpf64}\EqualizerAPO');
end;

{ Equalizer APO already installed and linked with Kheta Tool: the EQ option is not shown }
function EqLinked: Boolean;
begin
  Result := FileExists(AddBackslash(ApoPath) + 'config\kheta_eq.txt');
end;

{ setups before 2.17 put the add-ons into Program Files (x86) }
function AddonsInstalled: Boolean;
begin
  Result := DirExists(ExpandConstant('{commonpf64}\Kheta Tool Addons')) or DirExists(ExpandConstant('{commonpf32}\Kheta Tool Addons'));
end;

function OpenRGBPresent: Boolean;
begin
  Result := FileExists(ExpandConstant('{commonpf64}\Kheta Tool Addons\OpenRGB\OpenRGB.exe')) or
            FileExists(ExpandConstant('{commonpf32}\Kheta Tool Addons\OpenRGB\OpenRGB Windows 64-bit\OpenRGB.exe'));
end;

{ the reader of this version is installed already }
function SensorsPresent: Boolean;
var
  V: String;
begin
  Result := GetVersionNumbersString(ExpandConstant('{commonpf64}\Kheta Tool Addons\Sensors\KhetaSensors.exe'), V) and
            (V = '{#GetVersionNumbersString(AddBackslash(SourcePath) + VendorDir + "\sensors\KhetaSensors.exe")}');
end;

function PawnIOPresent: Boolean;
begin
  Result := RegKeyExists(HKLM64, 'SYSTEM\CurrentControlSet\Services\PawnIO') or
            RegKeyExists(HKLM64, 'SOFTWARE\PawnIO');
end;

{ every add-on is installed automatically (nothing to tick). An automatic update installs none (it must not ask for
  administrator rights); any other silent install does it only with /ADDONS }
function AddonsAllowed: Boolean;
begin
  Result := (not IsAutoUpdate) and ((not WizardSilent) or (Pos('ADDONS', Uppercase(GetCmdTail)) > 0));
end;

function NeedOpenRGB: Boolean;
begin
  Result := AddonsAllowed and (not OpenRGBPresent);
end;

function NeedSensors: Boolean;
begin
  { also when the program it replaces is still there }
  Result := AddonsAllowed and ((not SensorsPresent) or
            DirExists(ExpandConstant('{commonpf32}\Kheta Tool Addons\LibreHardwareMonitor')) or
            DirExists(ExpandConstant('{commonpf64}\Kheta Tool Addons\LibreHardwareMonitor')));
end;

function NeedPawnIO: Boolean;
begin
  Result := AddonsAllowed and (not PawnIOPresent);
end;

{ decided once at the start: after the admin step the EQ is linked, but the restart must still be offered }
function WantEq: Boolean;
begin
  Result := EqWanted;
end;

function NeedAdminStep: Boolean;
begin
  Result := WantEq or NeedOpenRGB or NeedSensors or NeedPawnIO;
end;

function AdminArgs(Param: String): String;
begin
  Result := '';
  if WantEq then Result := Result + ' -Eq';
  if NeedPawnIO then Result := Result + ' -PawnIO "' + ExpandConstant('{tmp}\PawnIO_setup.exe') + '"';
  if NeedSensors then Result := Result + ' -Sensors "' + ExpandConstant('{tmp}\sensors') + '"';
  if NeedOpenRGB then Result := Result + ' -OpenRGB "' + ExpandConstant('{tmp}\openrgb') + '"';
end;

{ the last page before installing lists what else is installed }
function UpdateReadyMemo(Space, NewLine, MemoUserInfo, MemoDir, MemoType, MemoComponents, MemoGroup, MemoTasks: String): String;
var
  A: String;
begin
  Result := MemoDir;
  if MemoTasks <> '' then Result := Result + NewLine + NewLine + MemoTasks;
  if NeedSensors then A := A + NewLine + Space + CustomMessage('AddonSensors');
  if NeedOpenRGB then A := A + NewLine + Space + CustomMessage('AddonOpenRGB');
  if NeedPawnIO then A := A + NewLine + Space + CustomMessage('AddonPawn');
  if WantEq then A := A + NewLine + Space + CustomMessage('AddonEq');
  if A <> '' then Result := Result + NewLine + NewLine + CustomMessage('ReadyAddons') + A;
end;

{ a per-user copy of Kheta Tool must not stay next to an all-users install: it is removed (only the newest remains) }
procedure RemoveOtherScopeInstall;
var
  Cmd: String;
  Code: Integer;
begin
  if not IsAdminInstallMode then exit;
  if RegQueryStringValue(HKCU, 'Software\Microsoft\Windows\CurrentVersion\Uninstall\{6F3C2A41-8B7E-4D2A-9C55-4B1E7E0A5D21}_is1',
                         'UninstallString', Cmd) then
    Exec(RemoveQuotes(Cmd), '/VERYSILENT /SUPPRESSMSGBOXES /NORESTART', '', SW_HIDE, ewWaitUntilTerminated, Code);
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssInstall then RemoveOtherScopeInstall;
  if CurStep = ssPostInstall then
    DelTree(ExpandConstant('{%TEMP}\KhetaTool'), True, True, True);   { downloaded installers of earlier runs }
  { the per-user LibreHardwareMonitor copy of old versions is replaced by the reader }
  if (CurStep = ssPostInstall) and SensorsPresent then
    DelTree(ExpandConstant('{localappdata}\Kheta Tool\LibreHardwareMonitor'), True, True, True);
end;

{ no PC restart: admin_setup.ps1 restarts the Windows audio service, which loads Equalizer APO }
function NeedRestart: Boolean;
begin
  Result := False;
end;

function InitializeSetup: Boolean;
begin
  ApoWasInstalled := FileExists(AddBackslash(ApoPath) + 'EqualizerAPO.dll');
  EqWanted := (not IsAutoUpdate) and (not EqLinked);
  Result := True;
end;
