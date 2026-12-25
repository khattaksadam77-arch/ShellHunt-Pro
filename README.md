# ShellHunt-Pro

**Defensive PHP web shell detection and web shell scanner — static security analysis for Windows, Linux and macOS.**

ShellHunt-Pro is a free, open-source defensive security tool that recursively inspects supported files for suspicious indicators, with a Windows desktop GUI, a CLI with CI `--fail-on` exit codes, SARIF export and allowlist suppression. It is designed for authorized defensive triage: scanned content is read as data and is never executed, edited, deleted or quarantined.

🌐 **Website:** https://zohaibanwar77.github.io/ShellHunt-Pro/

[![Download](https://img.shields.io/badge/Download-Windows%20Installer-blue?logo=windows)](https://github.com/zohaibanwar77/ShellHunt-Pro/releases)
[![Tests](https://github.com/zohaibanwar77/ShellHunt-Pro/actions/workflows/tests.yml/badge.svg)](https://github.com/zohaibanwar77/ShellHunt-Pro/actions/workflows/tests.yml)

> **Version note:** **v3.3.0** is the latest published release
> (2026-12-25), including the Windows installer on the
> [v3.3.0 GitHub Release](https://github.com/zohaibanwar77/ShellHunt-Pro/releases/tag/v3.3.0).
> The previous release was v3.1.0.

## What's new in v3.3.0

- Neon dashboard redesign matched to the ShellHunt reference design:
  gradient Security Overview, icon metric cards with real shares and
  sparklines, Findings badge, honest last-scan status card, smooth
  scan-activity chart with max-score callout, risk donut with percentages,
  timestamped recent activity and a Latest Updates panel. Every number is
  from the real scan — no sample data is shown as results.
- **Quick Scan on Overview:** browse, custom rules, start/stop and progress
  directly on the Overview page (fully synced with File Scanner), plus a
  **full Scan Report panel** — verdict banner, complete statistics grid
  (clean/flagged, total indicators, highest/average score, duration, rules),
  top-5 findings table (click to inspect) and export — not just
  High/Medium/Low counts.
- GUI/installer parity: the Windows EXE is built by PyInstaller from this
  identical `shellhunt_gui.py`, and the EXE/installer icon and wizard
  artwork are generated at build time from the same in-app brand mark
  (`scripts/make_icon.py`). CI fails if the installer version differs from
  the package version.
- Context signals (hidden name, watched directory, recent modification) no
  longer flag an otherwise clean file; they only add weight when a content
  indicator exists.
- HTML reports now show finding line numbers.
- CI support: `--fail-on {none,low,medium,high}` exit codes and
  `--sarif` SARIF 2.1.0 export.
- `--allowlist` suppression by relative path or `sha256:<hex>`, with
  evidence preserved in reports.
- `pyproject.toml` packaging: `pip install .` provides the `shellhunt`
  command; `pip install ".[gui]"` adds the desktop GUI dependency.

## What was new in v3.1.0 (previous release)

- Desktop dashboard now shows Low, Medium and High risk counts.
- Keyboard shortcuts: **Ctrl+O** select folder, **Ctrl+E** export reports, **F1** open the in-app user guide.
- Expanded in-app help with a beginner-friendly scan and review workflow.
- Dedicated installation, user, security and contribution documentation.
- Added colourful risk-distribution and top detection-category charts to the dashboard.
- Added a subtle startup fade-in animation.
- Added Windows PyInstaller and Inno Setup build workflow; Windows installer and portable app are published as a permanent GitHub Release asset.
- Added third-party dependency notices and an installed-package license audit helper.
- CLI, desktop GUI and generated reports shared version **3.1.0** in that release.

## Features

- Desktop GUI built with optional PySide6; CLI remains dependency-light.
- Recursive scan of supported server-side and script files.
- Heuristic indicators for command execution, code evaluation, file writing, payload decoding, remote fetch/network access, request-controlled input, dynamic inclusion, Base64-like blobs and obfuscation.
- Line-numbered evidence snippets and SHA-256 fingerprints.
- Weighted triage score with Low / Medium / High labels.
- Search and severity filtering in the GUI.
- Background scanning, per-file progress and cooperative Stop scan.
- User-editable JSON rules with validation.
- JSON, TXT, standalone HTML (with finding line numbers) and SARIF 2.1.0 reports.
- Baseline creation and comparison in the CLI.
- Allowlist suppression by relative path or SHA-256, and CI exit codes with `--fail-on`.
- Read-only scanning; files are never run or modified.

## Download ShellHunt Desktop (v3.3.0)

**Windows users:** download [`ShellHunt-Setup-3.3.0-Windows-x64.exe`](https://github.com/zohaibanwar77/ShellHunt-Pro/releases/download/v3.3.0/ShellHunt-Setup-3.3.0-Windows-x64.exe) from the [v3.3.0 GitHub Release](https://github.com/zohaibanwar77/ShellHunt-Pro/releases/tag/v3.3.0), or visit the [professional Download page](DOWNLOAD.md). Download the `.exe` asset from the release Assets section; source-code ZIPs and Actions artifacts are not the installed application.

[![Get Windows Installer](https://img.shields.io/badge/Get%20Windows%20Installer-GitHub%20Releases-2563eb?style=for-the-badge&logo=windows)](https://github.com/zohaibanwar77/ShellHunt-Pro/releases/latest)

## Desktop preview

![ShellHunt Desktop v3.3 dashboard — real screenshot, lab scan](docs/images/shellhunt-dashboard-v3.3.png)

*Real screenshot of the v3.3.0 desktop GUI after scanning the
included `lab_webroot` fixtures. Counts, percentages and times are the actual
scan results. The Windows installer EXE bundles this identical GUI source, so
the installed interface matches the source GUI exactly.*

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

**Recommended — Windows installer:** Download [`ShellHunt-Setup-3.3.0-Windows-x64.exe`](https://github.com/zohaibanwar77/ShellHunt-Pro/releases/download/v3.3.0/ShellHunt-Setup-3.3.0-Windows-x64.exe) from the [v3.3.0 GitHub Release](https://github.com/zohaibanwar77/ShellHunt-Pro/releases/tag/v3.3.0). Run the setup wizard; it installs for the current user, adds a Start Menu entry, offers an optional Desktop shortcut, and registers an uninstaller. The bundled desktop application does not require a separate Python installation.

**Run from source instead:**
1. Download or clone this repository and extract it to a normal folder, for example `C:\Tools\ShellHunt-Pro`.
2. Open the extracted folder.
3. Double-click `launch_shellhunt_gui.bat`; it checks for PySide6 and installs the optional GUI dependency if needed.

Manual installation from PowerShell in the project folder:

```powershell
py --version
py -m pip install -r requirements-gui.txt
py shellhunt_gui.py
```

If the `py` command is unavailable, use `python` instead. For CLI-only use, no PySide6 installation is required.

## Quick installation — Linux / Kali

```bash
git clone https://github.com/zohaibanwar77/ShellHunt-Pro.git
cd ShellHunt-Pro
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-gui.txt
bash launch_shellhunt_gui.sh
```

If venv support is missing, install your distribution's Python venv package first. For CLI-only use, skip the PySide6 installation and run `python3 shellhunt.py --help`.

## How to use the desktop GUI

1. **Overview:** use **Quick Scan** to browse and start a scan without leaving the dashboard; the full **Scan Report** result (verdict, statistics, top findings) appears on the same page.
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
- **Zero:** no configured content indicator was found by this scan. Context signals alone (hidden filename, watched directory such as `uploads/`, recent modification) never raise a clean file above zero; they only add weight when a content indicator already exists.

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

### Install from source with pip

```bash
git clone https://github.com/zohaibanwar77/ShellHunt-Pro.git
cd ShellHunt-Pro
python3 -m pip install .          # CLI only; provides the `shellhunt` command
python3 -m pip install ".[gui]"   # CLI + PySide6 desktop GUI dependency
shellhunt --help
```

### CI usage: exit codes, SARIF and allowlists

```bash
# Fail the CI job when a non-allowlisted Medium-or-higher file is found,
# and also write a SARIF 2.1.0 report (reports/sample.sarif) for
# GitHub code scanning or other SARIF consumers:
python3 shellhunt.py --root ./lab_webroot --out ./reports/sample \
  --sarif --fail-on medium
echo "exit code: $?"   # 1 when the threshold is met, otherwise 0
```

`--fail-on` accepts `none` (default; always exit 0 after a completed scan),
`low` (any content indicator), `medium` (score ≥ 30) and `high`
(score ≥ 60). Reports are always written before the exit code is decided.

Reviewed false positives can be suppressed with an allowlist file:

```text
# allowlist.txt — blank lines and # comments are ignored
uploads/known-fixture.php
sha256:<64-hex-character SHA-256 of a reviewed file>
```

```bash
python3 shellhunt.py --root ./webroot --allowlist allowlist.txt --fail-on high
```

Allowlisted files stay in the reports with their evidence and an
"allowlisted" marking (SARIF results are marked as externally suppressed),
but they are excluded from indicator counts and from `--fail-on`.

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
- [GitHub discoverability checklist](docs/GITHUB_RANKING.md)
- [Code signing policy](docs/CODE_SIGNING.md)

## Tests

```bash
python -m unittest discover -s tests -v
```

GitHub Actions runs the core test suite across Python 3.10–3.13 and performs an offscreen GUI startup smoke test.

## Responsible use

Use ShellHunt only on systems and directories you own or have explicit permission to assess. Scan reports can contain sensitive paths and code snippets; protect them accordingly. ShellHunt is a defensive triage aid and is provided without a guarantee that every malicious file will be detected.

## Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).

- **What is signed:** the Windows installer (`ShellHunt-Setup-*-Windows-x64.exe`) and the packaged desktop application executable inside it, built by GitHub Actions from tagged releases of this public repository only. Locally built binaries are never signed and never distributed as official releases.
- **Roles:** Author, Reviewer and Approver — Zohaib Anwar ([@zohaibanwar77](https://github.com/zohaibanwar77)), the project maintainer and repository owner. Multi-factor authentication (MFA) is enabled on the maintainer's GitHub account.
- **Defensive purpose:** ShellHunt-Pro is a defensive, read-only static-analysis tool. It never executes, edits, deletes or exploits the files it scans, and it contains no offensive or hacking functionality.
- **Privacy:** ShellHunt-Pro collects no telemetry and sends no data anywhere; scans and reports stay on the user's machine.

Full policy and signing setup: [docs/CODE_SIGNING.md](docs/CODE_SIGNING.md).

## License

ShellHunt-Pro is licensed under the **MIT License**. Copyright © 2026 Zohaib Anwar. You may use, copy, modify, distribute, sublicense and sell copies of the project, provided that the copyright and permission notice are included with substantial copies or portions. The software is provided “AS IS”, without warranty. See the [LICENSE](LICENSE) file for the complete terms.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Third-party dependency:** The optional desktop GUI uses PySide6, which is distributed under its own Qt for Python licensing terms. The MIT license in this repository applies to ShellHunt-Pro project code; it does not replace or relicense PySide6 or other third-party components. Review dependency terms before redistributing a bundled application.