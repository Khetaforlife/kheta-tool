; Inno Setup script for Kheta Tool (https://jrsoftware.org/isinfo.php)
; Build with build.ps1, or:  ISCC.exe installer\kheta_tool.iss   (after the PyInstaller build in dist\Kheta Tool
; and with installer\vendor\EqualizerAPO-x64-1.4.2.exe present - build.ps1 downloads and checks it)

#define AppName "Kheta Tool"
#define AppVersion "2.2.0"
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
WizardStyle=modern dynamic
WizardSizePercent=110
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
CloseApplications=yes
RestartApplications=no

[Languages]
Name: "hungarian"; MessagesFile: "compiler:Languages\Hungarian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"
Name: "eq"; Description: "Hangszínszabályzó (EQ): Equalizer APO telepítése és összekapcsolása (a megjelenő ablakban jelöld be a fejhallgatódat)"; GroupDescription: "Hang:"; Check: not EqLinked
Name: "autostart"; Description: "Indítás a Windows-zal (a mentett világítás automatikusan visszaáll)"; GroupDescription: "Egyéb:"; Flags: unchecked

[Files]
Source: "{#DistDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#VendorDir}\{#ApoSetup}"; DestDir: "{tmp}"; Flags: deleteafterinstall; Tasks: eq
Source: "eq_setup.ps1"; DestDir: "{tmp}"; Flags: deleteafterinstall; Tasks: eq
Source: "..\THIRD_PARTY_NOTICES.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "{#AppName}"; ValueData: """{app}\{#AppExe}"" --minimized"; Flags: uninsdeletevalue; Tasks: autostart

[Run]
; equalizer: one elevated step installs Equalizer APO (its own wizard) and links it with Kheta Tool
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File ""{tmp}\eq_setup.ps1"" -Installer ""{tmp}\{#ApoSetup}"" -User ""{username}"""; Verb: "runas"; Flags: shellexec waituntilterminated runhidden; StatusMsg: "Hangszínszabályzó (Equalizer APO) telepítése…"; Tasks: eq; Check: not IsAutoUpdate
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,{#AppName}}"; Flags: nowait postinstall skipifsilent
; automatic update from inside Kheta Tool (silent install with /AUTOUPDATE): start the new version again
Filename: "{app}\{#AppExe}"; Flags: nowait runasoriginaluser; Check: IsAutoUpdate

[UninstallDelete]
Type: filesandordirs; Name: "{app}"

[Code]
var
  ApoWasInstalled: Boolean;

function IsAutoUpdate: Boolean;
begin
  Result := Pos('/AUTOUPDATE', Uppercase(GetCmdTail)) > 0;
end;

function ApoPath: String;
begin
  if not RegQueryStringValue(HKLM64, 'SOFTWARE\EqualizerAPO', 'InstallPath', Result) then
    Result := ExpandConstant('{commonpf64}\EqualizerAPO');
end;

{ Equalizer APO needs a restart after a fresh install: offered on the last page }
function NeedRestart: Boolean;
begin
  Result := WizardIsTaskSelected('eq') and not IsAutoUpdate and not ApoWasInstalled;
end;

function InitializeSetup: Boolean;
begin
  ApoWasInstalled := FileExists(AddBackslash(ApoPath) + 'EqualizerAPO.dll');
  Result := True;
end;

{ Equalizer APO already installed and linked with Kheta Tool: the EQ option is not shown }
function EqLinked: Boolean;
begin
  Result := FileExists(AddBackslash(ApoPath) + 'config\kheta_eq.txt');
end;
