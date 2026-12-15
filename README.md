# ShellHunt v2.2.0

**Defensive static-analysis and web-root triage tool.** ShellHunt inspects supported server-side and script files for suspicious indicators without executing or modifying the scanned content.

## Highlights
- Heuristic detection for command-execution, code-evaluation, file-writing, encoded-blob and obfuscation indicators.
- Evidence snippets and line numbers for content matches.
- SHA-256 file fingerprints in scan results.
- Validated, user-editable JSON detection rules.
- Baseline creation and comparison to identify added, modified and removed files.
- JSON, readable TXT and standalone HTML reports.
- File-size limits, directory exclusions, and null-byte binary-file checks.
- Python standard library only; no third-party dependencies.

## Requirements
- Python 3.10+
- Windows, Linux or macOS

## Quick start

Windows PowerShell:
```powershell
py -m unittest discover -s tests -v
py shellhunt.py --root .\lab_webroot --out .\reports\scan
```

Linux/macOS:
```bash
python3 -m unittest discover -s tests -v
python3 shellhunt.py --root ./lab_webroot --out ./reports/scan
```

The default command writes JSON, TXT and HTML reports under the selected output prefix.

## CLI options

| Option | Purpose |
|---|---|
| `--root` | Required directory to scan |
| `--out` | Output path prefix |
| `--rules` | Load a custom JSON rules file |
| `--recent-days` | Recent-modification signal window |
| `--max-file-size` | Maximum bytes read per file |
| `--exclude-dir` | Exclude a directory name; repeat to add more |
| `--save-baseline` | Save a SHA-256 baseline JSON file |
| `--compare-baseline` | Compare current scan with a saved baseline |
| `--no-html` | Skip HTML report generation |

Examples:
```bash
python3 shellhunt.py --root ./lab_webroot --rules ./rules.json --out ./reports/custom
python3 shellhunt.py --root /var/www/html --save-baseline ./baseline.json
python3 shellhunt.py --root /var/www/html --compare-baseline ./baseline.json
python3 shellhunt.py --root /var/www/html --exclude-dir vendor --exclude-dir node_modules
```

## Custom rules
The included `rules.json` supports `extensions`, `watch_directories`, `weights`, `patterns` (Python regular expressions), and `base64` settings (`min_length`, `entropy_threshold`). Invalid JSON, malformed values and invalid regular expressions stop the scan with an actionable error. Omitted settings use built-in defaults.

## Detection and scoring
A category contributes at most once to a file score; scores are capped at 100. Default labels are Low (0–29), Medium (30–59) and High (60–100). These are triage heuristics, not calibrated malware probabilities.

| Category | Weight |
|---|---:|
| Command execution | 25 |
| Code evaluation | 20 |
| File writing | 12 |
| Encoded blob | 18 |
| Obfuscation | 18 |\n| Payload decoding | 15 |\n| Remote fetch / network access | 12 |\n| Request-controlled input | 10 |\n| Dynamic file inclusion | 18 |
| Hidden filename | 8 |
| Unusual location | 8 |
| Recently modified | 5 |

## Safety and limitations
- Scanning is read-only: ShellHunt does not execute, delete, quarantine or rewrite scanned files.
- Only files with configured extensions are inspected; symlink files are skipped.
- Findings are indicators, not proof of compromise. Legitimate applications may use flagged APIs.
- Static heuristics can produce false positives and false negatives; review context manually.
- Baselines are integrity snapshots, not trusted proof by themselves. Store baseline files separately and protect them.
- Use only on systems and directories you own or are authorized to assess.

## License
No license was supplied with the original project. No open-source license is implied. Add a license only after confirming the rights holder's preferred terms.


## Desktop GUI (ShellHunt Desktop)

The optional PySide6 desktop interface uses the same scanner and report engine as the CLI.

### Install and launch

Windows PowerShell:
```powershell
py -m pip install -r requirements-gui.txt
py launch_shellhunt_gui.bat
```

Linux:
```bash
python3 -m pip install -r requirements-gui.txt
bash launch_shellhunt_gui.sh
```

The GUI provides a security overview, folder selection, background scanning with per-file progress, a safe Stop scan control, custom JSON rules, risk filtering, finding details, and JSON/TXT/HTML report export. Stop scan completes the current file operation and retains partial results. Use the supplied Windows or Linux launcher for clearer dependency checks and startup errors. The desktop interface is an optional dependency; the CLI continues to work without PySide6.

**Safety:** scans remain read-only and never execute scanned files. Findings are heuristic indicators and require manual review.


### GUI startup troubleshooting
- Windows: double-click `launch_shellhunt_gui.bat` or run it from PowerShell to keep error messages visible.
- Linux: run `bash launch_shellhunt_gui.sh`. If PySide6 is missing, the launcher prints the exact install command.
- For a manual launch, run from the repository root so the `shellhunt` package can be imported.
- If the window still fails, copy the full terminal error output when reporting the issue.
