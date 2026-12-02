#define AppName "GladLang"
#define AppPublisher "Glad432"
#define AppExeName "gladlang.exe"
#define AppWebsiteURL "https://gladlang.pages.dev/"
#define AppSupportURL "https://github.com/gladw-in/gladlang/issues"
#define AppUpdatesURL "https://github.com/gladw-in/gladlang/releases/latest"
#define AppReadmeURL "https://github.com/gladw-in/gladlang#gladlang"
#define AppDescription "GladLang Programming Language"

#define AppVersion GetEnv("GLADLANG_VERSION")
#define CopyrightYear GetDateTimeString("yyyy", "-", ":")

#if AppVersion == ""
  #error GLADLANG_VERSION environment variable is not set
#endif


[Setup]

AppId={{7AD3AA6C-5F5B-4B52-9C04-1188CDE1D3A4}}

AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
AppPublisherURL={#AppWebsiteURL}
AppSupportURL={#AppSupportURL}
AppUpdatesURL={#AppUpdatesURL}
AppReadmeFile={#AppReadmeURL}
AppComments={#AppDescription}
AppCopyright=Copyright (C) {#CopyrightYear} {#AppPublisher}

DefaultDirName={localappdata}\Programs\GladLang
DefaultGroupName=GladLang

PrivilegesRequired=lowest
Uninstallable=yes
ChangesEnvironment=yes
ChangesAssociations=yes

OutputDir=..\installer-output
OutputBaseFilename=GladLang-{#AppVersion}-Setup

SetupIconFile=..\favicon.ico

Compression=lzma
SolidCompression=yes
WizardStyle=modern

UninstallDisplayName=GladLang
UninstallDisplayIcon={app}\gladlang.exe

VersionInfoCompany={#AppPublisher}
VersionInfoDescription={#AppDescription}
VersionInfoProductName=GladLang
VersionInfoVersion={#AppVersion}.0
VersionInfoProductVersion={#AppVersion}.0
VersionInfoProductTextVersion={#AppVersion}
VersionInfoTextVersion={#AppVersion}
VersionInfoCopyright=Copyright (C) {#CopyrightYear} Glad432


[Files]

Source: "..\dist\gladlang.dist\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
Source: "..\modules\*"; DestDir: "{app}\modules"; Flags: ignoreversion recursesubdirs createallsubdirs


[UninstallDelete]

Type: filesandordirs; Name: "{app}\modules"
Type: dirifempty; Name: "{app}"


[Icons]

Name: "{autoprograms}\GladLang"; \
    Filename: "{app}\gladlang.exe"; \
    IconFilename: "{app}\gladlang.exe"

Name: "{autodesktop}\GladLang"; \
    Filename: "{app}\gladlang.exe"; \
    IconFilename: "{app}\gladlang.exe"


[Tasks]

Name: "addtopath"; \
    Description: "Add GladLang to PATH"; \
    GroupDescription: "Additional options:"


[Registry]

Root: HKCU; \
    Subkey: "Environment"; \
    ValueType: expandsz; \
    ValueName: "Path"; \
    ValueData: "{olddata};{app}"; \
    Check: NeedsAddPath(ExpandConstant('{app}')); \
    Flags: preservestringtype

Root: HKCU; \
    Subkey: "Software\Classes\.glad"; \
    ValueType: string; \
    ValueName: ""; \
    ValueData: "GladLang.File"; \
    Flags: uninsdeletevalue

Root: HKCU; \
    Subkey: "Software\Classes\GladLang.File"; \
    ValueType: string; \
    ValueName: ""; \
    ValueData: "GladLang Source File"; \
    Flags: uninsdeletekey

Root: HKCU; \
    Subkey: "Software\Classes\GladLang.File\DefaultIcon"; \
    ValueType: string; \
    ValueName: ""; \
    ValueData: "{app}\gladlang.exe,0"

Root: HKCU; \
    Subkey: "Software\Classes\GladLang.File\shell\open\command"; \
    ValueType: string; \
    ValueName: ""; \
    ValueData: """{app}\gladlang.exe"" ""%1"""


[Code]

const
  UninstallRegKey = 'Software\Microsoft\Windows\CurrentVersion\Uninstall\{7AD3AA6C-5F5B-4B52-9C04-1188CDE1D3A4}_is1';

procedure SHChangeNotify(wEventId: Integer; uFlags: Integer; dwItem1: Integer; dwItem2: Integer);
external 'SHChangeNotify@shell32.dll stdcall';

function NeedsAddPath(AppPath: string): Boolean;
var
  Paths: string;
  Entry: string;
  Remaining: string;
  NormalizedAppPath: string;
  NormalizedEntry: string;
  P: Integer;
begin
  if not WizardIsTaskSelected('addtopath') then
  begin
    Result := False;
    Exit;
  end;

  if not RegQueryStringValue(
    HKEY_CURRENT_USER,
    'Environment',
    'Path',
    Paths
  ) then
  begin
    Result := True;
    Exit;
  end;

  NormalizedAppPath := UpperCase(AppPath);

  while (Length(NormalizedAppPath) > 0) and
        (NormalizedAppPath[Length(NormalizedAppPath)] = '\') do
  begin
    Delete(
      NormalizedAppPath,
      Length(NormalizedAppPath),
      1
    );
  end;

  Remaining := Paths;

  while Remaining <> '' do
  begin
    P := Pos(';', Remaining);

    if P > 0 then
    begin
      Entry := Copy(Remaining, 1, P - 1);
      Delete(Remaining, 1, P);
    end
    else
    begin
      Entry := Remaining;
      Remaining := '';
    end;

    Entry := Trim(Entry);

    while (Length(Entry) > 0) and
          (Entry[Length(Entry)] = '\') do
    begin
      Delete(
        Entry,
        Length(Entry),
        1
      );
    end;

    NormalizedEntry := UpperCase(Entry);

    if NormalizedEntry = NormalizedAppPath then
    begin
      Result := False;
      Exit;
    end;
  end;

  Result := True;
end;


procedure RemoveGladLangFromPath(AppPath: string);
var
  Paths: string;
  Entry: string;
  Remaining: string;
  NewPath: string;
  NormalizedAppPath: string;
  NormalizedEntry: string;
  P: Integer;
begin
  if not RegQueryStringValue(
    HKEY_CURRENT_USER,
    'Environment',
    'Path',
    Paths
  ) then
    Exit;

  NormalizedAppPath := UpperCase(AppPath);

  while (Length(NormalizedAppPath) > 0) and
        (NormalizedAppPath[Length(NormalizedAppPath)] = '\') do
  begin
    Delete(
      NormalizedAppPath,
      Length(NormalizedAppPath),
      1
    );
  end;

  Remaining := Paths;
  NewPath := '';

  while Remaining <> '' do
  begin
    P := Pos(';', Remaining);

    if P > 0 then
    begin
      Entry := Copy(Remaining, 1, P - 1);
      Delete(Remaining, 1, P);
    end
    else
    begin
      Entry := Remaining;
      Remaining := '';
    end;

    Entry := Trim(Entry);

    NormalizedEntry := Entry;

    while (Length(NormalizedEntry) > 0) and
          (NormalizedEntry[Length(NormalizedEntry)] = '\') do
    begin
      Delete(
        NormalizedEntry,
        Length(NormalizedEntry),
        1
      );
    end;

    NormalizedEntry := UpperCase(NormalizedEntry);

    if NormalizedEntry <> NormalizedAppPath then
    begin
      if NewPath <> '' then
        NewPath := NewPath + ';';

      NewPath := NewPath + Entry;
    end;
  end;

  RegWriteExpandStringValue(
    HKEY_CURRENT_USER,
    'Environment',
    'Path',
    NewPath
  );
end;


procedure CurUninstallStepChanged(
  CurUninstallStep: TUninstallStep
);
begin
  if CurUninstallStep = usUninstall then
  begin
    RemoveGladLangFromPath(
      ExpandConstant('{app}')
    );

    SHChangeNotify($08000000, $0000, 0, 0);
  end;
end;


function TakeVersionPart(var Version: String): Integer;
var
  P: Integer;
  I: Integer;
  Part: String;
  Digits: String;
begin
  P := Pos('.', Version);

  if P > 0 then
  begin
    Part := Copy(Version, 1, P - 1);
    Delete(Version, 1, P);
  end
  else
  begin
    Part := Version;
    Version := '';
  end;

  Digits := '';

  for I := 1 to Length(Part) do
  begin
    if (Part[I] >= '0') and (Part[I] <= '9') then
      Digits := Digits + Part[I]
    else
      Break;
  end;

  Result := StrToIntDef(Digits, 0);
end;


function CompareVersions(A: String; B: String): Integer;
var
  PartA: Integer;
  PartB: Integer;
begin
  Result := 0;

  while (A <> '') or (B <> '') do
  begin
    PartA := TakeVersionPart(A);
    PartB := TakeVersionPart(B);

    if PartA > PartB then
    begin
      Result := 1;
      Exit;
    end;

    if PartA < PartB then
    begin
      Result := -1;
      Exit;
    end;
  end;
end;


function GetInstalledVersion(): String;
begin
  Result := '';

  if RegQueryStringValue(
    HKEY_CURRENT_USER,
    UninstallRegKey,
    'DisplayVersion',
    Result
  ) then
    Exit;

  if RegQueryStringValue(
    HKEY_LOCAL_MACHINE,
    UninstallRegKey,
    'DisplayVersion',
    Result
  ) then
    Exit;

  Result := '';
end;


function InitializeSetup(): Boolean;
var
  InstalledVersion: String;
  NewVersion: String;
begin
  Result := True;

  InstalledVersion := GetInstalledVersion();

  if InstalledVersion = '' then
    Exit;

  NewVersion := '{#AppVersion}';

  if CompareVersions(InstalledVersion, NewVersion) > 0 then
  begin
    SuppressibleMsgBox(
      'GladLang ' + InstalledVersion + ' is already installed, and this ' +
      'installer is for the older version ' + NewVersion + '.' + #13#10 + #13#10 +
      'Downgrading is not supported. To go back to ' + NewVersion +
      ', uninstall GladLang first and then run this installer again.',
      mbError,
      MB_OK,
      IDOK
    );

    Result := False;
  end;
end;