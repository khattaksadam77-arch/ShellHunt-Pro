# ShellHunt-Pro v3.1.0

**Defensive web-shell and suspicious script static analysis for Windows, Linux and macOS.**

ShellHunt recursively inspects supported files for suspicious indicators. It is designed for authorized defensive triage: scanned content is read as data and is never executed, edited, deleted or quarantined.

[![Download](https://img.shields.io/badge/Download-Windows%20Installer-blue?logo=windows)](https://github.com/khattaksadam77-arch/ShellHunt-Pro/releases)\n[![Tests](https://github.com/khattaksadam77-arch/ShellHunt-Pro/actions/workflows/tests.yml/badge.svg)](https://github.com/khattaksadam77-arch/ShellHunt-Pro/actions/workflows/tests.yml)

## What is new in v3.1.0

- Desktop dashboard now shows Low, Medium and High risk counts.
- Keyboard shortcuts: **Ctrl+O** select folder, **Ctrl+E** export reports, **F1** open the in-app user guide.
- Expanded in-app help with a beginner-friendly scan and review workflow.
- Dedicated installation, user, security and contribution documentation.
- Added colourful risk-distribution and top detection-category charts to the dashboard.
- Added a subtle startup fade-in animation.
- Added Windows PyInstaller and Inno Setup build workflow; Windows installer and portable app are published as GitHub Actions artifacts when the workflow succeeds.
- Added third-party dependency notices and an installed-package license audit helper.
- CLI, desktop GUI and generated reports share version **3.1.0**.

## Features

- Desktop GUI built with optional PySide6; CLI remains dependency-light.
- Recursive scan of supported server-side and script files.
- Heuristic indicators for command execution, code evaluation, file writing, payload decoding, remote fetch/network access, request-controlled input, dynamic inclusion, Base64-like blobs and obfuscation.
- Line-numbered evidence snippets and SHA-256 fingerprints.
- Weighted triage score with Low / Medium / High labels.
- Search and severity filtering in the GUI.
- Background scanning, per-file progress and cooperative Stop scan.
- User-editable JSON rules with validation.
- JSON, TXT and standalone HTML reports.
- Baseline creation and comparison in the CLI.
- Read-only scanning; files are never run or modified.

## Download ShellHunt Desktop\n\n**Windows users:** visit the [professional Download page](DOWNLOAD.md) or [GitHub Releases](https://github.com/khattaksadam77-arch/ShellHunt-Pro/releases) for the permanent Windows installer. Download the `.exe` asset from the release Assets section; source-code ZIPs and Actions artifacts are not the installed application. If the Releases page has no published asset yet, a permanent installer release is not available.\n\n[![Get Windows Installer](https://img.shields.io/badge/Get%20Windows%20Installer-GitHub%20Releases-2563eb?style=for-the-badge&logo=windows)](https://github.com/khattaksadam77-arch/ShellHunt-Pro/releases/latest)\n\n## Desktop preview

![ShellHunt Desktop v3.1 dashboard preview](docs/images/shellhunt-dashboard-v3.1.jpg)

*Promotional UI concept preview. The actual interface and displayed scan data may differ; dashboard counts in this illustration are sample values.*

## Requirements

| Component | Requirement |
|---|---|
| Operating system | Windows 10/11, modern Linux (including Kali), or macOS |
| Python | Python 3.10 or newer |
| CLI | Python standard library only; no third-party packages |
| Desktop GUI | PySide6, installed from `requirements-gui.txt` |
| Disk/network | Internet connection for the first GUI dependency installation; enough disk space for Python and PySide6 |

Use a 64-bit Python installation where available. On Windows, install Python from [python.org](https://www.python.org/downloads/) and enable **Add Python to PATH** in the installer. On Linux, use the distribution's Python 3 and venv packages.

## Quick installation — Windows

**Installer availability:** The repository now contains a Windows build workflow. After a successful run, download the `ShellHunt-Setup-3.1.0-Windows-x64.exe` artifact from [GitHub Actions](https://github.com/khattaksadam77-arch/ShellHunt-Pro/actions/workflows/windows-build.yml). This is a per-user installer with a Start Menu entry, optional Desktop shortcut, and uninstall entry. It bundles the GUI runtime, so end users do not need to install Python separately. GitHub Actions artifacts are temporary build downloads (30-day retention), not a permanent release asset.

1. Open this repository and select **Code → Download ZIP**, or clone it with Git.
2. Extract the ZIP into a normal folder, for example `C:\Tools\ShellHunt-Pro`.
3. Open the extracted folder.
4. Double-click **`launch_shellhunt_gui.bat`**.
5. On first launch, the script checks for PySide6 and installs the optional GUI dependency if needed. Allow it to finish; the desktop window should then open.

Manual installation from PowerShell in the project folder:

```powershell
py --version
py -m pip install -r requirements-gui.txt
py shellhunt_gui.py
```

If the `py` command is unavailable, use `python` instead. For CLI-only use, no PySide6 installation is required.

## Quick installation — Linux / Kali

```bash
git clone https://github.com/khattaksadam77-arch/ShellHunt-Pro.git
cd ShellHunt-Pro
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-gui.txt
bash launch_shellhunt_gui.sh
```

If venv support is missing, install your distribution's Python venv package first. For CLI-only use, skip the PySide6 installation and run `python3 shellhunt.py --help`.

## How to use the desktop GUI

1. **Overview:** review the dashboard and select a scan folder.
2. **File Scanner:** choose **Browse folder** and select a web root, project directory or test folder you own or are authorized to assess.
3. **Custom rules (optional):** select **Load custom rules** and choose a valid JSON rules file. Built-in rules work without custom rules.
4. **Start scan:** press **Start scan**. Progress is shown while scanning runs in the background. **Stop scan** safely requests cancellation between file operations; completed partial results remain reviewable.
5. **Findings:** inspect the file path, risk label, score, indicators and SHA-256 prefix. Use the risk dropdown and search box to filter. Double-click a row to view line numbers and evidence.
6. **Export:** choose **Export reports** to save JSON, TXT and HTML report files.

Keyboard shortcuts: **Ctrl+O** select a folder, **Ctrl+E** export reports, **F1** open the quick guide. The in-app Help menu also contains About.

### Understanding risk scores

- **High (60–100):** prioritize manual review.
- **Medium (30–59):** investigate the file and its application context.
- **Low (1–29):** lower-priority indicator; review when relevant.
- **Zero:** no configured indicator was found by this scan.

These are heuristic triage priorities, not malware probabilities. A high score is not proof of compromise, and a zero score does not prove a file is safe. Legitimate applications can use APIs that also appear in malicious scripts.

## CLI usage

The CLI uses only the Python standard library.

```powershell
py shellhunt.py --help
py shellhunt.py --root .\lab_webroot --out .\reports\sample
```

Linux/macOS:

```bash
python3 shellhunt.py --help
python3 shellhunt.py --root ./lab_webroot --out ./reports/sample
```

The output prefix generates JSON, TXT and HTML reports (unless HTML is disabled). Use `--help` for all available options, including custom rules, exclusions, file-size limits and baseline workflows.

## Detection coverage

| Indicator family | Examples of patterns |
|---|---|
| Command execution | shell / process execution APIs |
| Code evaluation | eval-like dynamic evaluation |
| File writing | write and upload APIs |
| Payload decoding | Base64 / compression / string decoding functions |
| Remote fetch | cURL, socket and remote URL fetch patterns |
| Request input | PHP request-controlled superglobals |
| Dynamic inclusion | variable-based include / require |
| Obfuscation | encoded blobs, concatenation and character-code chains |
| Context signals | hidden names, watched directories, recent modification |

Detection is pattern-based and limited to configured extensions. It does not emulate a runtime, unpack every payload, or replace endpoint protection, malware analysis or incident response.

## Supported file extensions

The built-in scanner currently inspects: `.php`, `.phtml`, `.php3`, `.php4`, `.php5`, `.asp`, `.aspx`, `.ashx`, `.asmx`, `.jsp`, `.jspx`, `.js`, `.py`, `.pl`, `.cgi`, `.sh` and `.ps1`. Custom rules can change the extension list.

## Packaging and dependency licensing

- Build tools: `python -m pip install -r requirements-gui.txt -r requirements-build.txt`.
- License metadata audit: `python scripts/audit_licenses.py`. The audit reports installed distribution metadata; it does not replace manual license review.
- Third-party notices: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
- Windows build workflow: [windows-build.yml](.github/workflows/windows-build.yml).
- Inno Setup definition: [installer/ShellHunt.iss](installer/ShellHunt.iss).

## Documentation

- [Installation guide](INSTALL.md)
- [Full user guide](USER_GUIDE.md)
- [Security policy and safe-use notes](SECURITY.md)
- [Contributing guide](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## Tests

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the core test suite across Python 3.10–3.13 and performs an offscreen GUI startup smoke test.

## Responsible use

Use ShellHunt only on systems and directories you own or have explicit permission to assess. Scan reports can contain sensitive paths and code snippets; protect them accordingly. ShellHunt is a defensive triage aid and is provided without a guarantee that every malicious file will be detected.

## License

ShellHunt-Pro is licensed under the **MIT License**. Copyright © 2026 Zohaib Anwar. You may use, copy, modify, distribute, sublicense and sell copies of the project, provided that the copyright and permission notice are included with substantial copies or portions. The software is provided “AS IS”, without warranty. See the [LICENSE](LICENSE) file for the complete terms.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Third-party dependency:** The optional desktop GUI uses PySide6, which is distributed under its own Qt for Python licensing terms. The MIT license in this repository applies to ShellHunt-Pro project code; it does not replace or relicense PySide6 or other third-party components. Review dependency terms before redistributing a bundled application.