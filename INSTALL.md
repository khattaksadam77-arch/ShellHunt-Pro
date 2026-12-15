# Installation Guide

## System requirements
- Windows 10/11, modern Linux (including Kali), or macOS.
- Python 3.10 or newer.
- CLI: Python standard library only.
- GUI: optional PySide6 dependency installed from `requirements-gui.txt`.
- Internet access for first-time GUI dependency installation.

## Windows — easiest method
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