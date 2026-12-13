; Inno Setup script for Kheta Tool (https://jrsoftware.org/isinfo.php)
; Build with build.ps1, or:  ISCC.exe installer\kheta_tool.iss   (after the PyInstaller build in dist\Kheta Tool
; and with installer\vendor\EqualizerAPO-x64-1.4.2.exe present - build.ps1 downloads and checks it)

#define AppName "Kheta Tool"
#define AppVersion "2.3.1"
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
Name: "openrgb"; Description: "OpenRGB letöltése (21 MB) – minden márka RGB-eszközeihez"; GroupDescription: "Kiegészítők letöltése most (később nem kell várni rájuk):"; Check: not OpenRGBPresent and not IsAutoUpdate
Name: "sensors"; Description: "LibreHardwareMonitor letöltése (6,6 MB) – CPU-, alaplap-, lemezhőmérséklet, ventilátorok"; GroupDescription: "Kiegészítők letöltése most (később nem kell várni rájuk):"; Check: not LhmPresent and not IsAutoUpdate
Name: "pawnio"; Description: "PawnIO driver telepítése (3,4 MB) – CPU-hőmérséklethez és az alaplap / memória fényéhez"; GroupDescription: "Kiegészítők letöltése most (később nem kell várni rájuk):"; Check: not PawnIOPresent and not IsAutoUpdate
Name: "autostart"; Description: "Indítás a Windows-zal (a mentett világítás automatikusan visszaáll)"; GroupDescription: "Egyéb:"; Flags: unchecked

[Files]
Source: "{#DistDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#VendorDir}\{#ApoSetup}"; DestDir: "{tmp}"; Flags: deleteafterinstall; Tasks: eq
Source: "admin_setup.ps1"; DestDir: "{tmp}"; Flags: deleteafterinstall; Tasks: eq or pawnio
Source: "..\THIRD_PARTY_NOTICES.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Registry]
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "{#AppName}"; ValueData: """{app}\{#AppExe}"" --minimized"; Flags: uninsdeletevalue; Tasks: autostart

[Run]
; every admin step in one elevated run (one UAC prompt): PawnIO driver, Equalizer APO + link with Kheta Tool
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File ""{tmp}\admin_setup.ps1"" -Installer ""{tmp}\{#ApoSetup}"" -User ""{username}""{code:AdminArgs}"; Verb: "runas"; Flags: shellexec waituntilterminated runhidden; StatusMsg: "Hangszínszabályzó és driverek telepítése..."; Check: NeedAdminStep
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,{#AppName}}"; Flags: nowait postinstall skipifsilent
; automatic update from inside Kheta Tool (silent install with /AUTOUPDATE): start the new version again
Filename: "{app}\{#AppExe}"; Flags: nowait runasoriginaluser; Check: IsAutoUpdate

[UninstallDelete]
Type: filesandordirs; Name: "{app}"

[Code]
const
  OpenRGBUrl = 'https://codeberg.org/OpenRGB/OpenRGB/releases/download/release_1.1/OpenRGB_1.1_Windows_64_8e16de2.zip';
  OpenRGBSha = '63291726c6fc84eb479ef2ee752e97e1187f6ce9c49fd27eee40ded588a8172a';
  LhmUrl = 'https://github.com/LibreHardwareMonitor/LibreHardwareMonitor/releases/download/v0.9.6/LibreHardwareMonitor.zip';
  LhmSha = '086d9f1b5a99e643edc2cfaaac16051685b551e4c5ac0b32a57c58c0e529c001';
  PawnUrl = 'https://github.com/namazso/PawnIO.Setup/releases/download/2.2.0/PawnIO_setup.exe';
  PawnSha = '1f519a22e47187f70a1379a48ca604981c4fcf694f4e65b734aaa74a9fba3032';

var
  ApoWasInstalled: Boolean;
  DownloadPage: TDownloadWizardPage;

function IsAutoUpdate: Boolean;
begin
  Result := Pos('/AUTOUPDATE', Uppercase(GetCmdTail)) > 0;
end;

function AddonDir(Name: String): String;
begin
  Result := ExpandConstant('{localappdata}\Kheta Tool\') + Name;
end;

function OpenRGBPresent: Boolean;
begin
  Result := FileExists(AddonDir('OpenRGB\OpenRGB Windows 64-bit\OpenRGB.exe'));
end;

function LhmPresent: Boolean;
begin
  Result := FileExists(AddonDir('LibreHardwareMonitor\LibreHardwareMonitor.exe'));
end;

function PawnIOPresent: Boolean;
begin
  Result := RegKeyExists(HKLM64, 'SYSTEM\CurrentControlSet\Services\PawnIO') or
            RegKeyExists(HKLM64, 'SOFTWARE\PawnIO');
end;

function PawnDownloaded: Boolean;
begin
  Result := WizardIsTaskSelected('pawnio') and FileExists(ExpandConstant('{tmp}\PawnIO_setup.exe'));
end;

function NeedAdminStep: Boolean;
begin
  Result := (not IsAutoUpdate) and (WizardIsTaskSelected('eq') or PawnDownloaded);
end;

function AdminArgs(Param: String): String;
begin
  Result := '';
  if WizardIsTaskSelected('eq') then Result := Result + ' -Eq';
  if PawnDownloaded then Result := Result + ' -PawnIO "' + ExpandConstant('{tmp}\PawnIO_setup.exe') + '"';
end;

procedure InitializeWizard;
begin
  DownloadPage := CreateDownloadPage(SetupMessage(msgWizardPreparing), 'Kiegészítők letöltése (ellenőrzőkóddal)...', nil);
end;

{ add-ons are downloaded (SHA-256 checked) before installing; a failed download does not stop the setup }
function NextButtonClick(CurPageID: Integer): Boolean;
begin
  Result := True;
  if CurPageID <> wpReady then exit;
  if not (WizardIsTaskSelected('openrgb') or WizardIsTaskSelected('sensors') or WizardIsTaskSelected('pawnio')) then exit;
  DownloadPage.Clear;
  if WizardIsTaskSelected('openrgb') then DownloadPage.Add(OpenRGBUrl, 'openrgb.zip', OpenRGBSha);
  if WizardIsTaskSelected('sensors') then DownloadPage.Add(LhmUrl, 'lhm.zip', LhmSha);
  if WizardIsTaskSelected('pawnio') then DownloadPage.Add(PawnUrl, 'PawnIO_setup.exe', PawnSha);
  DownloadPage.Show;
  try
    try
      DownloadPage.Download;
    except
      if not DownloadPage.AbortedByUser then
        SuppressibleMsgBox('Egy kiegészítőt nem sikerült letölteni (' + GetExceptionMessage + '). A Kheta Tool így is ' +
          'települ, a hiányzó kiegészítőt később a programból egy kattintással letöltheted.', mbInformation, MB_OK, IDOK);
    end;
  finally
    DownloadPage.Hide;
  end;
end;

procedure Unzip(Zip, Dest: String);
var
  Code: Integer;
begin
  if not FileExists(Zip) then exit;
  ForceDirectories(Dest);
  Exec('powershell.exe', '-NoProfile -NonInteractive -Command "Expand-Archive -LiteralPath ''' + Zip +
       ''' -DestinationPath ''' + Dest + ''' -Force"', '', SW_HIDE, ewWaitUntilTerminated, Code);
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then
  begin
    if WizardIsTaskSelected('openrgb') then Unzip(ExpandConstant('{tmp}\openrgb.zip'), AddonDir('OpenRGB'));
    if WizardIsTaskSelected('sensors') then Unzip(ExpandConstant('{tmp}\lhm.zip'), AddonDir('LibreHardwareMonitor'));
  end;
end;

function ApoPath: String;
begin
  if not RegQueryStringValue(HKLM64, 'SOFTWARE\EqualizerAPO', 'InstallPath', Result) then
    Result := ExpandConstant('{commonpf64}\EqualizerAPO');
end;

{ Equalizer APO needs a restart after a fresh install: offered on the last page }
function NeedRestart: Boolean;
begin
  Result := WizardIsTaskSelected('eq') and (not IsAutoUpdate) and (not ApoWasInstalled);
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
