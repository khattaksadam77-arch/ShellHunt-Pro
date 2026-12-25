; ShellHunt-Pro Windows installer definition for Inno Setup.
; PARITY: the installer packages the PyInstaller EXE built from the same
; shellhunt_gui.py source as the desktop GUI, so both interfaces are
; identical. AppVersion MUST match shellhunt/_version.py (CI enforces it).
; Artwork in assets/generated is produced by scripts/make_icon.py from the
; GUI brand mark before this script runs (see windows-build.yml).
#define AppName "ShellHunt Desktop"
#define AppVersion "3.3.0"
#define AppPublisher "Zohaib Anwar"
#define AppExeName "ShellHunt.exe"

[Setup]
AppId={{A2D52E53-BA3D-4B47-AC1E-6F6E0E9D31A7}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher={#AppPublisher}
DefaultDirName={localappdata}\Programs\ShellHunt Desktop
DefaultGroupName={#AppName}
UninstallDisplayIcon={app}\{#AppExeName}
OutputDir=..\dist\installer
OutputBaseFilename=ShellHunt-Setup-{#AppVersion}-Windows-x64
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
SetupIconFile=..\assets\generated\shellhunt.ico
WizardImageFile=..\assets\generated\wizard.bmp
WizardSmallImageFile=..\assets\generated\wizard-small.bmp
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=lowest
LicenseFile=..\LICENSE

[Files]
Source: "..\dist\ShellHunt\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion
Source: "..\README.md"; DestDir: "{app}\Documentation"; Flags: ignoreversion
Source: "..\USER_GUIDE.md"; DestDir: "{app}\Documentation"; Flags: ignoreversion
Source: "..\THIRD_PARTY_NOTICES.md"; DestDir: "{app}\Documentation"; Flags: ignoreversion

[Icons]
Name: "{group}\ShellHunt Desktop"; Filename: "{app}\{#AppExeName}"
Name: "{autodesktop}\ShellHunt Desktop"; Filename: "{app}\{#AppExeName}"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"

[Run]
Filename: "{app}\{#AppExeName}"; Description: "Launch ShellHunt Desktop"; Flags: postinstall nowait skipifsilent
