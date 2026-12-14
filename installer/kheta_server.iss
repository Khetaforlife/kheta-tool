; Inno Setup script for Kheta Server (Windows 11 / Server 2019+). Build after the PyInstaller build (kheta_server.spec):
;   ISCC.exe /DDistDir=<dist\Kheta Server> /DOutDir=<folder> installer\kheta_server.iss
#define AppName "Kheta Server"
#define AppVersion "1.3.0"
#define AppExe "kheta-server.exe"
#ifndef DistDir
  #define DistDir "..\dist\Kheta Server"
#endif
#ifndef OutDir
  #define OutDir "..\dist"
#endif

[Setup]
AppId={{B7D2E9A4-5C61-4F0B-8E3A-7A1D4C9F2E60}
AppName={#AppName}
AppVersion={#AppVersion}
AppVerName={#AppName} {#AppVersion}
AppPublisher=Kheta
DefaultDirName={autopf}\{#AppName}
DisableProgramGroupPage=yes
; the service runs as SYSTEM and the config lives in ProgramData: administrator rights are needed
PrivilegesRequired=admin
OutputDir={#OutDir}
OutputBaseFilename=Kheta Server Setup {#AppVersion}
SetupIconFile=..\kheta.ico
UninstallDisplayIcon={app}\{#AppExe}
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
ChangesEnvironment=yes
CloseApplications=yes
RestartApplications=no
RestartIfNeededByRun=no

[Languages]
Name: "hungarian"; MessagesFile: "compiler:Languages\Hungarian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "service"; Description: "Automatikus indítás a Windows-zal (feladatütemező, rendszerként fut)"; GroupDescription: "Szerver:"
Name: "firewall"; Description: "Tűzfal: a szerver portjának engedélyezése (ha Tailscale van, csak a Tailscale-hálózatból; a program alapból csak a Tailscale-címen figyel, vagy ha nincs, csak ezen a gépen)"; GroupDescription: "Szerver:"
Name: "addpath"; Description: "A parancs hozzáadása a PATH-hoz (kheta-server parancs bármelyik terminálból)"; GroupDescription: "Szerver:"

[Files]
Source: "{#DistDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Dirs]
Name: "{commonappdata}\Kheta Server"; Permissions: admins-full system-full

[InstallDelete]
Type: files; Name: "{autoprograms}\Kheta Server (élő nézet).lnk"

[Icons]
Name: "{autoprograms}\Kheta Server"; Filename: "{sys}\WindowsPowerShell\v1.0\powershell.exe"; Parameters: "-NoProfile -WindowStyle Hidden -Command ""Start-Process -FilePath '{app}\{#AppExe}' -Verb RunAs"""; IconFilename: "{app}\{#AppExe}"; Comment: "Kheta Server parancssor (rendszergazdaként)"

[Run]
; first-time set-up: config + API key; then the scheduled task (+ firewall rule); then show the key once
Filename: "{sys}\icacls.exe"; Parameters: """{commonappdata}\Kheta Server"" /inheritance:r /grant:r *S-1-5-32-544:(OI)(CI)F *S-1-5-18:(OI)(CI)F"; Flags: runhidden waituntilterminated
Filename: "{app}\{#AppExe}"; Parameters: "init"; Flags: runhidden waituntilterminated; StatusMsg: "Beállításfájl és API-kulcs létrehozása…"
Filename: "{app}\{#AppExe}"; Parameters: "service install --firewall"; Flags: runhidden waituntilterminated; Tasks: service and firewall; StatusMsg: "Szolgáltatás telepítése…"
Filename: "{app}\{#AppExe}"; Parameters: "service install"; Flags: runhidden waituntilterminated; Tasks: service and not firewall; StatusMsg: "Szolgáltatás telepítése…"
Filename: "{sys}\cmd.exe"; Parameters: "/k """"{app}\{#AppExe}"" key show"""; Description: "Az API-kulcs megmutatása (más gépekhez ezt add meg)"; Flags: postinstall nowait skipifsilent

[UninstallRun]
Filename: "{app}\{#AppExe}"; Parameters: "service uninstall"; Flags: runhidden; RunOnceId: "KhetaServerService"

[Registry]
Root: HKLM; Subkey: "SYSTEM\CurrentControlSet\Control\Session Manager\Environment"; ValueType: expandsz; ValueName: "Path"; ValueData: "{olddata};{app}"; Check: NeedsPath(ExpandConstant('{app}')); Tasks: addpath

[Code]
function PrepareToInstall(var NeedsRestart: Boolean): String;
var Code: Integer;
begin
  { stop the running task and program, otherwise the old exe is locked during an update }
  Exec(ExpandConstant('{sys}\schtasks.exe'), '/End /TN "Kheta Server"', '', SW_HIDE, ewWaitUntilTerminated, Code);
  Exec(ExpandConstant('{sys}\taskkill.exe'), '/F /IM kheta-server.exe', '', SW_HIDE, ewWaitUntilTerminated, Code);
  Sleep(800);
  Result := '';
end;

function NeedsPath(Dir: string): Boolean;
var Cur: string;
begin
  if not RegQueryStringValue(HKLM, 'SYSTEM\CurrentControlSet\Control\Session Manager\Environment', 'Path', Cur) then
  begin Result := True; Exit; end;
  Result := Pos(';' + Uppercase(Dir) + ';', ';' + Uppercase(Cur) + ';') = 0;
end;
