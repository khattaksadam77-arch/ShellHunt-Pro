#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
if ! command -v python3 >/dev/null 2>&1; then
  echo "[ERROR] Python 3 was not found. Install Python 3.10 or newer."
  exit 1
fi
if ! python3 -c "import PySide6" >/dev/null 2>&1; then
  echo "[ShellHunt] PySide6 is missing."
  echo "Install it with: python3 -m pip install -r requirements-gui.txt"
  echo "On Debian/Kali systems using an externally-managed Python, use a virtual environment:"
  echo "  python3 -m venv .venv && source .venv/bin/activate"
  echo "  python -m pip install -r requirements-gui.txt"
  exit 1
fi
exec python3 shellhunt_gui.py
