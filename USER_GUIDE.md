# ShellHunt-Pro — Desktop User Guide

Version: 3.1.0

## 1. Purpose

ShellHunt is a defensive static-analysis tool. It reads supported files and looks for suspicious code patterns. It does not execute the files, change their contents, delete them or quarantine them.

Only scan folders you own or are explicitly authorized to inspect.

## 2. First launch on Windows

### Install the ready-made desktop setup (recommended)

The v3.1.0 Windows build is complete. Download the installer package here:
1. Open the [successful v3.1.0 Windows build run](https://github.com/khattaksadam77-arch/ShellHunt-Pro/actions/runs/49516885431).
2. Scroll to **Artifacts** and download `ShellHunt-Windows-v3.1.0` (ZIP).
3. In File Explorer, right-click the ZIP and choose **Extract All**.
4. Open the extracted folder and run `ShellHunt-Setup-3.1.0-Windows-x64.exe`.
5. If Windows SmartScreen appears, verify that the file came from the official ShellHunt-Pro GitHub Actions artifact before choosing **More info → Run anyway**. Do not run installers from unofficial mirrors.
6. Follow the setup wizard. It installs for the current Windows user, adds a Start Menu shortcut, optionally creates a Desktop shortcut, and offers to launch ShellHunt.
7. After installation, launch **ShellHunt Desktop** from the Start Menu or Desktop shortcut.

The packaged application does not require the end user to install Python separately. The successful build also passed the repository's core test suite, dependency license audit, PyInstaller packaging, and Inno Setup installer compilation. The GitHub Actions artifact is temporary and expires on 2027-01-14; keep a local copy. It is not yet a permanent GitHub Release asset.

### Run from source

1. Download the repository ZIP from GitHub and extract it.
2. Open the extracted `ShellHunt-Pro` directory.
3. Double-click `launch_shellhunt_gui.bat`.
4. The launcher checks whether PySide6 is installed. If it is missing, it attempts to install `requirements-gui.txt`.
5. Wait for installation and the ShellHunt Desktop window.

If the launcher closes or fails, open Command Prompt in the project directory and run:

```bat
py --version
py -m pip install -r requirements-gui.txt
py shellhunt_gui.py
```

Copy the full error output when requesting support. Do not hide the error by repeatedly double-clicking.

## 3. First launch on Linux / Kali

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-gui.txt
bash launch_shellhunt_gui.sh
```

For CLI-only use, PySide6 is not required.

## 4. Dashboard

The Overview page displays:
- Files scanned: supported files inspected or skipped with a recorded result.
- Files with indicators: files with one or more heuristic indicators.
- High / Medium / Low: counts grouped by triage score.
- Risk distribution bars: visual comparison of the three risk levels.
- Top detection categories: most frequently matched indicator families.
- A subtle fade-in transition when the desktop window opens.

The dashboard is a summary, not a malware verdict.

## 5. Run a scan

1. Select **File Scanner** in the left navigation.
2. Press **Browse folder** and select a web root or project folder.
3. Optionally press **Load custom rules** and select a JSON rules file.
4. Press **Start scan**.
5. Watch the progress bar and current file label.
6. To stop, press **Stop scan**. The scanner cooperatively stops between file operations. Any completed results remain available.

The default rules are loaded automatically. Custom rules are optional.

## 6. Review findings

Open **Findings** after the scan:
- Use the dropdown to show all risk levels, High, Medium, Low, or files with no indicators.
- Search by file path, finding description or evidence text.
- Double-click a row to view the full finding details, including line number, evidence and SHA-256 fingerprint.

A finding means a pattern matched; it does not establish intent or compromise. Verify the file's purpose and compare it with trusted application source.

## 7. Export reports

Press **Export reports**. Choose a filename prefix and ShellHunt writes three files beside that prefix:
- `.json` — structured machine-readable results.
- `.txt` — readable text summary.
- `.html` — standalone report for browser viewing.

Reports may contain local paths and short code evidence. Store and share them carefully.

## 8. Risk score guide

| Label | Score | Suggested triage |
|---|---:|---|
| High | 60–100 | Review promptly and correlate multiple indicators. |
| Medium | 30–59 | Investigate in application and deployment context. |
| Low | 1–29 | Lower priority; review when relevant. |
| No indicators | 0 | No configured pattern matched; not proof of safety. |

Scores are heuristic weights, not probabilities.

## 9. Keyboard shortcuts

- **Ctrl+O** — select a scan folder.
- **Ctrl+E** — export reports.
- **F1** — open this quick guide in the application.

## 10. What ShellHunt does not do

ShellHunt does not execute scripts, emulate PHP/ASP/JSP/Python runtimes, guarantee malware detection, modify source files, delete files, or automatically quarantine threats. Use a separate, trusted incident-response process for containment and remediation.

## 11. Troubleshooting

**GUI dependency missing:** run `py -m pip install -r requirements-gui.txt` on Windows or `python -m pip install -r requirements-gui.txt` inside your Linux virtual environment.

**Python command not found:** install Python 3.10+ and ensure it is available on PATH. On Windows, try `py` instead of `python`.

**No files found:** confirm that the selected folder contains files with supported extensions. See the extension list in README.md.

**Permission / read errors:** choose a folder your account can read. Do not run as Administrator/root unless required by an authorized operational procedure.

**Custom rules rejected:** validate JSON syntax and check the schema described in README.md and rules.json.

**Scan result seems suspicious or benign:** review evidence and source context. Static pattern matches can produce false positives and false negatives.

## 12. Windows setup and distribution

The repository contains a PyInstaller build configuration through the Windows Actions workflow and an Inno Setup installer definition at `installer/ShellHunt.iss`. The workflow creates a per-user Windows setup executable and a portable application folder. The build is not considered ready for public distribution until the workflow succeeds and the resulting installer has been tested on a clean Windows machine. Qt/PySide6 redistribution terms must be reviewed for the exact bundled package versions; see `THIRD_PARTY_NOTICES.md`.
