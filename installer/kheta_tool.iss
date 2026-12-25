; Inno Setup script for Kheta Tool (https://jrsoftware.org/isinfo.php)
; Build with build.ps1, or:  ISCC.exe installer\kheta_tool.iss   (after the PyInstaller build in dist\Kheta Tool
; and with installer\vendor\EqualizerAPO-x64-1.4.2.exe present - build.ps1 downloads and checks it)

#define AppName "Kheta Tool"
#define AppVersion "2.16.10"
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
RestartIfNeededByRun=no

[Languages]
Name: "hungarian"; MessagesFile: "compiler:Languages\Hungarian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"
Name: "autostart"; Description: "{cm:AutostartTask}"; GroupDescription: "{cm:OtherGroup}"; Flags: unchecked

[Files]
Source: "{#DistDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "{#VendorDir}\{#ApoSetup}"; DestDir: "{tmp}"; Flags: deleteafterinstall; Check: WantEq
Source: "admin_setup.ps1"; DestDir: "{tmp}"; Flags: deleteafterinstall; Check: NeedAdminStep
Source: "LibreHardwareMonitor.config"; DestDir: "{tmp}"; Flags: deleteafterinstall; Check: NeedAdminStep
Source: "..\THIRD_PARTY_NOTICES.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#AppName}"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\{#AppName}"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Registry]
; the language chosen in the wizard: the program starts in it (a later choice inside the program wins until the next install)
Root: HKCU; Subkey: "Software\Kheta Tool"; ValueType: string; ValueName: "Language"; ValueData: "{language}"; Flags: uninsdeletekey; Check: not WizardSilent
Root: HKCU; Subkey: "Software\Microsoft\Windows\CurrentVersion\Run"; ValueType: string; ValueName: "{#AppName}"; ValueData: """{app}\{#AppExe}"" --minimized"; Flags: uninsdeletevalue; Tasks: autostart

[Run]
; every add-on in one elevated run (one UAC prompt): LibreHardwareMonitor + OpenRGB (Program Files, no-prompt tasks),
; PawnIO driver, Equalizer APO + link with Kheta Tool
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File ""{tmp}\admin_setup.ps1"" -Installer ""{tmp}\{#ApoSetup}"" -User ""{username}""{code:AdminArgs}"; Verb: "runas"; Flags: shellexec waituntilterminated runhidden; StatusMsg: "{cm:AddonsStatus}"; Check: NeedAdminStep
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,{#AppName}}"; Flags: nowait postinstall skipifsilent
; automatic update from inside Kheta Tool (silent install with /AUTOUPDATE): start the new version again
Filename: "{app}\{#AppExe}"; Flags: nowait runasoriginaluser; Check: IsAutoUpdate

[UninstallRun]
; the add-ons in Program Files and their tasks (one UAC prompt); PawnIO and Equalizer APO stay (system components)
Filename: "powershell.exe"; Parameters: "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -Command ""Get-ScheduledTask -TaskPath '\Kheta Tool\' -ErrorAction SilentlyContinue | Unregister-ScheduledTask -Confirm:$false; Get-Process LibreHardwareMonitor,OpenRGB -ErrorAction SilentlyContinue | Where-Object {{ $_.Path -like '*Kheta Tool Addons*' } | Stop-Process -Force; Start-Sleep 1; Remove-Item -LiteralPath (Join-Path $env:ProgramFiles 'Kheta Tool Addons') -Recurse -Force -ErrorAction SilentlyContinue"""; Verb: "runas"; Flags: shellexec waituntilterminated runhidden; RunOnceId: "KhetaAddons"; Check: NeedAdminStep or AddonsInstalled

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
hungarian.DownloadingAddons=Kiegészítők letöltése (ellenőrzőkóddal)...
english.DownloadingAddons=Downloading add-ons (checksum verified)...
hungarian.ConsentTitle=Kiegészítők letöltése
english.ConsentTitle=Downloading add-ons
hungarian.ConsentSubtitle=A Kheta Tool minden funkciójához kellenek az alábbi kiegészítők
english.ConsentSubtitle=Kheta Tool needs these add-ons for all of its functions
hungarian.ConsentText=A telepítő most, az elején letölti őket, így később semmit nem kell külön letöltened. Csak ezeket tölti le, mindegyiket ellenőrzőkóddal (SHA-256) ellenőrzi, és csak az általad bejelöltet. Az egyenlítő (Equalizer APO) már a telepítőben van, ahhoz nincs letöltés.
english.ConsentText=The installer downloads them now, at the start, so you never have to download anything separately later. It downloads only these, checks each with a checksum (SHA-256) and fetches only what you tick. The equalizer (Equalizer APO) is already inside the installer, it needs no download.
hungarian.AddonOpenRGB=OpenRGB – RGB-eszközök (gépház, RAM, alaplap) vezérlése · kb. 21 MB · codeberg.org
english.AddonOpenRGB=OpenRGB – control of RGB devices (case, RAM, motherboard) · about 21 MB · codeberg.org
hungarian.AddonLhm=LibreHardwareMonitor – hőmérséklet-, ventilátor- és feszültségszenzorok · kb. 6 MB · github.com
english.AddonLhm=LibreHardwareMonitor – temperature, fan and voltage sensors · about 6 MB · github.com
hungarian.AddonPawn=PawnIO – az alaplapi szenzorokhoz szükséges meghajtó · kb. 3 MB · github.com
english.AddonPawn=PawnIO – the driver needed for the motherboard sensors · about 3 MB · github.com
hungarian.DownloadFailed=Egy kiegészítőt nem sikerült letölteni (%1). A Kheta Tool így is települ, a hiányzó kiegészítőhöz futtasd újra a telepítőt.
english.DownloadFailed=An add-on could not be downloaded (%1). Kheta Tool is installed anyway; run the installer again for the missing add-on.
hungarian.NoDownload=Letöltés nélkül a Kheta Tool települ, de az RGB-eszközök és a szenzorok csak akkor működnek, ha később a programból letöltöd a kiegészítőket.
english.NoDownload=Without the download Kheta Tool is installed, but the RGB devices and the sensors work only if you download the add-ons later from inside the program.

[Code]
const
  OpenRGBUrl = 'https://codeberg.org/OpenRGB/OpenRGB/releases/download/release_1.1/OpenRGB_1.1_Windows_64_8e16de2.zip';
  OpenRGBSha = '63291726c6fc84eb479ef2ee752e97e1187f6ce9c49fd27eee40ded588a8172a';
  LhmUrl = 'https://github.com/LibreHardwareMonitor/LibreHardwareMonitor/releases/download/v0.9.6/LibreHardwareMonitor.zip';
  LhmSha = '086d9f1b5a99e643edc2cfaaac16051685b551e4c5ac0b32a57c58c0e529c001';
  PawnUrl = 'https://github.com/namazso/PawnIO.Setup/releases/download/2.2.0/PawnIO_setup.exe';
  PawnSha = '1f519a22e47187f70a1379a48ca604981c4fcf694f4e65b734aaa74a9fba3032';

var
  ApoWasInstalled, EqWanted: Boolean;
  DownloadPage: TDownloadWizardPage;
  ConsentPage: TInputOptionWizardPage;
  IdxOrgb, IdxLhm, IdxPawn: Integer;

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

function AddonDir(Name: String): String;
begin
  Result := ExpandConstant('{commonpf64}\Kheta Tool Addons\') + Name;
end;

function AddonsInstalled: Boolean;
begin
  Result := DirExists(ExpandConstant('{commonpf64}\Kheta Tool Addons'));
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

{ every add-on is installed automatically (nothing to tick); a silent automatic update installs none }
function NeedOpenRGB: Boolean;
begin
  Result := (not IsAutoUpdate) and (not OpenRGBPresent);
end;

function NeedLhm: Boolean;
begin
  Result := (not IsAutoUpdate) and (not LhmPresent);
end;

function NeedPawnIO: Boolean;
begin
  Result := (not IsAutoUpdate) and (not PawnIOPresent);
end;

{ decided once at the start: after the admin step the EQ is linked, but the restart must still be offered }
function WantEq: Boolean;
begin
  Result := EqWanted;
end;

function Got(Name: String): Boolean;
begin
  Result := FileExists(ExpandConstant('{tmp}\') + Name);
end;

function NeedAdminStep: Boolean;
begin
  Result := WantEq or (NeedOpenRGB and Got('openrgb.zip')) or (NeedLhm and Got('lhm.zip')) or
            (NeedPawnIO and Got('PawnIO_setup.exe'));
end;

function AdminArgs(Param: String): String;
begin
  Result := '';
  if WantEq then Result := Result + ' -Eq';
  if NeedPawnIO and Got('PawnIO_setup.exe') then Result := Result + ' -PawnIO "' + ExpandConstant('{tmp}\PawnIO_setup.exe') + '"';
  if NeedLhm and Got('lhm.zip') then
    Result := Result + ' -LhmZip "' + ExpandConstant('{tmp}\lhm.zip') + '" -LhmConfig "' +
              ExpandConstant('{tmp}\LibreHardwareMonitor.config') + '"';
  if NeedOpenRGB and Got('openrgb.zip') then Result := Result + ' -OrgbZip "' + ExpandConstant('{tmp}\openrgb.zip') + '"';
end;

procedure InitializeWizard;
begin
  DownloadPage := CreateDownloadPage(SetupMessage(msgWizardPreparing), CustomMessage('DownloadingAddons'), nil);
  IdxOrgb := -1; IdxLhm := -1; IdxPawn := -1;
  { right after the welcome page: ONE place that asks permission for everything that is downloaded }
  ConsentPage := CreateInputOptionPage(wpWelcome, CustomMessage('ConsentTitle'),
    CustomMessage('ConsentSubtitle'),
    CustomMessage('ConsentText'), False, False);
  if NeedOpenRGB then begin
    IdxOrgb := ConsentPage.Add(CustomMessage('AddonOpenRGB'));
    ConsentPage.Values[IdxOrgb] := True;
  end;
  if NeedLhm then begin
    IdxLhm := ConsentPage.Add(CustomMessage('AddonLhm'));
    ConsentPage.Values[IdxLhm] := True;
  end;
  if NeedPawnIO then begin
    IdxPawn := ConsentPage.Add(CustomMessage('AddonPawn'));
    ConsentPage.Values[IdxPawn] := True;
  end;
end;

function ShouldSkipPage(PageID: Integer): Boolean;
begin
  Result := (PageID = ConsentPage.ID) and (IdxOrgb < 0) and (IdxLhm < 0) and (IdxPawn < 0);
end;

{ downloads what was allowed (SHA-256 checked); a failed download does not stop the setup }
procedure DoDownloads(Orgb, Lhm, Pawn: Boolean);
begin
  if not (Orgb or Lhm or Pawn) then exit;
  DownloadPage.Clear;
  if Orgb then DownloadPage.Add(OpenRGBUrl, 'openrgb.zip', OpenRGBSha);
  if Lhm then DownloadPage.Add(LhmUrl, 'lhm.zip', LhmSha);
  if Pawn then DownloadPage.Add(PawnUrl, 'PawnIO_setup.exe', PawnSha);
  DownloadPage.Show;
  try
    try
      DownloadPage.Download;
    except
      if not DownloadPage.AbortedByUser then
        SuppressibleMsgBox(FmtMessage(CustomMessage('DownloadFailed'), [GetExceptionMessage]), mbInformation, MB_OK, IDOK);
    end;
  finally
    DownloadPage.Hide;
  end;
end;

function NextButtonClick(CurPageID: Integer): Boolean;
var
  O, L, P: Boolean;
begin
  Result := True;
  if CurPageID <> ConsentPage.ID then exit;
  O := (IdxOrgb >= 0) and ConsentPage.Values[IdxOrgb];
  L := (IdxLhm >= 0) and ConsentPage.Values[IdxLhm];
  P := (IdxPawn >= 0) and ConsentPage.Values[IdxPawn];
  if not (O or L or P) then
    SuppressibleMsgBox(CustomMessage('NoDownload'), mbInformation, MB_OK, IDOK);
  DoDownloads(O, L, P);
end;

{ silent install: downloads only when the command line says so (/DOWNLOADADDONS) - never on its own }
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
  if (CurStep = ssInstall) and WizardSilent and (Pos('/DOWNLOADADDONS', Uppercase(GetCmdTail)) > 0) then
    DoDownloads(NeedOpenRGB, NeedLhm, NeedPawnIO);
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
