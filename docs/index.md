---
layout: default
title: "ShellHunt-Pro — PHP Web Shell Detection & Web Shell Scanner"
description: "ShellHunt-Pro is a free, open-source defensive security tool for PHP web shell detection and static security analysis. Web shell scanner with Windows desktop GUI, CLI, SARIF export, allowlist and CI exit codes."
---

# ShellHunt-Pro — PHP Web Shell Detection & Static Security Analysis

**ShellHunt-Pro is a free, open-source web shell scanner and defensive
security tool** that helps you find suspicious PHP web shells and malicious
scripts hiding in a website's files. It performs **static security analysis**
only: scanned files are read as data and are never executed, edited, deleted
or quarantined, so it is safe to run during incident-response triage on a
compromised or suspected web server.

It ships as a **Windows desktop application** with a neon security dashboard,
plus a **command-line interface (CLI)** for Linux, macOS and CI pipelines,
with **SARIF** export for GitHub code scanning.

![ShellHunt-Pro v3.3.0 dashboard — web shell scanner with Quick Scan and full Scan Report](images/shellhunt-dashboard-v3.3.png)

*Real screenshot after scanning the included sample fixtures. Every number
shown comes from the actual scan — no sample data is presented as results.*

## Download

- **Windows installer (v3.3.0):**
  [ShellHunt-Setup-3.3.0-Windows-x64.exe](https://github.com/khattaksadam77-arch/ShellHunt-Pro/releases/download/v3.3.0/ShellHunt-Setup-3.3.0-Windows-x64.exe)
  — Windows 10/11 x64, per-user install, no separate Python required.
- **All releases:** [GitHub Releases](https://github.com/khattaksadam77-arch/ShellHunt-Pro/releases)
- **Source code:** [github.com/khattaksadam77-arch/ShellHunt-Pro](https://github.com/khattaksadam77-arch/ShellHunt-Pro)

The installer is not code-signed, so Windows SmartScreen may show an
unrecognized-publisher warning. Only download ShellHunt-Pro from this
official repository.

## Features

- **PHP web shell detection** — heuristic indicators for common web-shell
  patterns: code execution, encoded/obfuscated blobs, request-driven command
  execution, suspicious file operations and more.
- **Static security analysis** — read-only scanning; scanned content is
  never executed or modified.
- **Windows desktop GUI** — Security Overview dashboard with Quick Scan,
  a full Scan Report panel (verdict, complete statistics, top findings),
  risk charts and a findings table with per-file evidence.
- **CLI for automation and CI** — `--fail-on` exit codes fail your pipeline
  when Medium/High findings appear.
- **SARIF 2.1.0 export** — upload results to GitHub code scanning or other
  SARIF viewers.
- **Allowlist suppression** — mark known-good files by path or SHA-256 so
  they stop re-flagging, while keeping the evidence in reports.
- **JSON, TXT and HTML reports** — HTML findings include line numbers.
- **Baseline create/compare** — track new suspicious files between scans.
- **Custom JSON rules** — add your own detection patterns.
- **Context-aware scoring** — hidden names, watched directories and recent
  modification only add weight when a content indicator exists, so clean
  recently-modified files are not flagged.
- **GUI/installer parity** — the Windows EXE bundles the identical desktop
  GUI source, so the installed interface always matches the source GUI.

## CLI usage

```bash
# Scan a web root and write reports
python shellhunt.py /path/to/webroot --out report

# Fail CI when Medium or High findings are present, with SARIF export
python shellhunt.py /path/to/webroot --out report --sarif --fail-on medium

# Suppress known-good files with an allowlist
python shellhunt.py /path/to/webroot --out report --allowlist allowlist.txt
```

Install from source with `pip install .` to get the `shellhunt` console
command, or `pip install ".[gui]"` for the desktop interface.

## How it works

1. Point ShellHunt-Pro at a folder you are authorized to inspect — for
   example a website's web root copied from a server under investigation.
2. It recursively inspects supported script files (PHP and related web
   script types) for suspicious indicators and scores each file.
3. Findings are grouped into High, Medium and Low risk with the evidence
   for every indicator, so you can review *why* a file was flagged.
4. Export JSON/TXT/HTML/SARIF reports, allowlist known-good files, and
   re-scan later with a baseline to spot newly added suspicious files.

ShellHunt-Pro is a **defensive triage tool**: it helps you find and review
suspicious files. It does not remove malware, and a clean result is not a
guarantee that a server is safe — always review findings and follow proper
incident-response practice.

## FAQ

### What is a web shell?

A web shell is a malicious script uploaded to a web server that gives an
attacker remote control through the browser — running commands, browsing
files and uploading more malware. Web shells are commonly written in PHP
and hidden among legitimate website files, which is exactly what
ShellHunt-Pro's PHP web shell detection is designed to surface.

### How do I scan my website for web shells?

Download the Windows installer above, open ShellHunt Desktop, choose the
folder containing your website files on the Overview Quick Scan panel, and
press **Start Scan**. Review the Scan Report and Findings, then export a
report. On Linux/macOS or in CI, use the CLI shown above.

### Is ShellHunt-Pro free and open source?

Yes. ShellHunt-Pro is free and open source under the MIT license. The full
source code, issues and releases are on
[GitHub](https://github.com/khattaksadam77-arch/ShellHunt-Pro).

### Does it support Windows?

Yes — v3.3.0 ships a Windows 10/11 x64 installer with the full desktop GUI.
The CLI also runs on Linux and macOS with Python 3.10+.

### Does it execute or delete suspicious files?

No. Scanning is read-only static analysis. Files are never executed,
edited, deleted or quarantined; you decide what to do with each finding.

### Can I use it in CI / GitHub code scanning?

Yes. `--fail-on medium` (or `high`/`low`) makes the CLI exit non-zero when
findings meet the threshold, and `--sarif` produces a SARIF 2.1.0 report
for GitHub code scanning.

## Community & roadmap

- [Discussions](https://github.com/khattaksadam77-arch/ShellHunt-Pro/discussions)
  — questions, ideas and feedback
- [Issues](https://github.com/khattaksadam77-arch/ShellHunt-Pro/issues) —
  bug reports and feature requests
- [Roadmap project](https://github.com/users/khattaksadam77-arch/projects/2)
  — what is planned next, including broader ASP/JSP/JS/Python detection rules

## Author

Built by **Zohaib Anwar**, a Network Engineer from Pakistan working in
Windows & Linux administration and IT support, focused on cybersecurity
and defensive security tools.
[GitHub profile](https://github.com/khattaksadam77-arch)
