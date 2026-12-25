# Download ShellHunt-Pro

**ShellHunt Desktop — Windows installer and source distribution**

ShellHunt-Pro is a defensive, read-only static-analysis tool for identifying suspicious web-shell and script indicators. Scanned files are treated as data and are never executed or modified.

## Windows desktop installer

**Latest stable version:** 3.3.0  
**Platform:** Windows 10/11, 64-bit  
**Package:** `ShellHunt-Setup-3.3.0-Windows-x64.exe`

### Download

[**Download ShellHunt-Setup-3.3.0-Windows-x64.exe**](https://github.com/khattaksadam77-arch/ShellHunt-Pro/releases/download/v3.3.0/ShellHunt-Setup-3.3.0-Windows-x64.exe)

The installer is published as a permanent asset on the [v3.3.0 GitHub Release](https://github.com/khattaksadam77-arch/ShellHunt-Pro/releases/tag/v3.3.0). Do not use the source-code ZIP or temporary Actions artifact as the Windows installer.

**SHA-256:** published with the v3.3.0 release assets; verify the downloaded installer against the checksum shown on the release page.

### Install

1. Download the Windows x64 `.exe` from the Releases page.
2. Optionally verify its SHA-256 checksum against the value published with that release.
3. Run the installer and follow the setup wizard.
4. Use the Start Menu entry or optional Desktop shortcut to launch ShellHunt Desktop.
5. To remove it, use **Windows Settings → Apps → Installed apps**.

The installer bundles the Python and GUI runtime; a separate Python installation is not required for end users. Windows SmartScreen may show an unrecognized-publisher warning because the installer is not code-signed. Only run installers downloaded from this official repository.

> **Interface parity:** the Windows installer bundles the exact same `shellhunt_gui.py` desktop GUI as the source distribution, built into the EXE with PyInstaller. Every GUI update therefore appears in the installer automatically; the EXE/installer icon and setup-wizard artwork are generated from the same in-app brand mark.

## Source code

- [GitHub repository](https://github.com/khattaksadam77-arch/ShellHunt-Pro)
- [Download source ZIP](https://github.com/khattaksadam77-arch/ShellHunt-Pro/archive/refs/heads/main.zip)
- [Full installation guide](INSTALL.md)
- [User guide](USER_GUIDE.md)
- [MIT License](LICENSE)
- [Third-party notices](THIRD_PARTY_NOTICES.md)

## Requirements

| Distribution | Requirement |
|---|---|
| Windows installer | Windows 10/11 x64; no separate Python required |
| Windows source / GUI | Python 3.10+ and PySide6 |
| Linux / Kali GUI | Python 3.10+, venv and PySide6 |
| CLI | Python 3.10+; standard library only |

## Verify and use safely

ShellHunt is a heuristic triage aid, not a malware verdict. Review findings manually and only scan systems or files you own or are authorized to assess. Reports may contain sensitive paths and code snippets; store them securely.

**Publisher:** Zohaib Anwar  
**License:** MIT for ShellHunt-Pro project code. Third-party components retain their own licenses.
