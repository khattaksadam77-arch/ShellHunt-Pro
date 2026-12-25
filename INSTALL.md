# Installation Guide

## System requirements
- Windows 10/11, modern Linux (including Kali), or macOS.
- Python 3.10 or newer.
- CLI: Python standard library only.
- GUI: optional PySide6 dependency installed from `requirements-gui.txt`.
- Internet access for first-time GUI dependency installation.

## Windows — recommended installer
1. Download [`ShellHunt-Setup-3.1.0-Windows-x64.exe`](https://github.com/khattaksadam77-arch/ShellHunt-Pro/releases/download/v3.1.0/ShellHunt-Setup-3.1.0-Windows-x64.exe) from the [permanent v3.1.0 GitHub Release](https://github.com/khattaksadam77-arch/ShellHunt-Pro/releases/tag/v3.1.0).
2. Optionally verify the SHA-256 checksum: `933fa93475b72bd3709795f2b7f719246545c01635b4f5ca4f8f742d43b8d6a6`.
3. Run the installer and follow the setup wizard. It installs for the current user, creates a Start Menu entry, and offers an optional Desktop shortcut.
4. Launch **ShellHunt Desktop** from the Start Menu or Desktop. The bundled application does not require a separate Python installation.
5. To uninstall, open **Windows Settings → Apps → Installed apps**.

Windows may show a SmartScreen warning because this installer is not code-signed. Only run the installer downloaded from this official repository.

> **Interface parity:** the Windows installer bundles the exact same `shellhunt_gui.py` desktop GUI as the source distribution, built into the EXE with PyInstaller. Every GUI update therefore appears in the installer automatically; the EXE/installer icon and setup-wizard artwork are generated from the same in-app brand mark.

## Windows — run from source
1. Install Python 3.10+ from https://www.python.org/downloads/ and enable **Add Python to PATH**.
2. Download the project ZIP from GitHub and extract it.
3. Double-click `launch_shellhunt_gui.bat`.
4. The launcher checks and installs PySide6 when necessary, then starts the GUI.

Manual PowerShell commands from the project directory:

```powershell
py --version
py -m pip install -r requirements-gui.txt
py shellhunt_gui.py
```

If `py` is unavailable, replace it with `python`.

## Linux / Kali

```bash
git clone https://github.com/khattaksadam77-arch/ShellHunt-Pro.git
cd ShellHunt-Pro
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-gui.txt
bash launch_shellhunt_gui.sh
```

If the venv module is missing, install your distribution's Python venv package. Activate the virtual environment again whenever starting a new terminal session.

## CLI-only installation
No third-party packages are required:

```bash
python3 shellhunt.py --help
```

On Windows:

```powershell
py shellhunt.py --help
```

## Verify installation

```bash
python -m unittest discover -s tests -v
```

For a GUI launch smoke check, start the GUI normally. The repository's CI also performs an offscreen GUI construction check.