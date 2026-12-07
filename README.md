# ShellHunt

ShellHunt is a Python-based defensive static-analysis utility for reviewing suspicious files and identifying potentially risky code patterns without executing the scanned content.

## Features

- Static inspection of files and directories.
- Indicators for dangerous function usage and suspicious code patterns.
- Base64 and entropy-related signals.
- Obfuscation-oriented indicators.
- Text and JSON report output.
- Sample lab webroot fixtures and unit tests.

## Requirements

- Python 3.10 or newer
- No third-party Python dependencies

## Quick start

```bash
python3 shellhunt.py --help
```

Run the test suite:

```bash
python3 -m unittest discover -s tests -v
```

## Safety

ShellHunt performs static inspection. It is intended for defensive review and lab use. Do not execute suspicious samples. Treat findings as indicators for manual investigation, not as a definitive malware verdict.

## Repository contents

The original project archive is included as `ShellHunt_v1.0.zip`. Extract it to access the source package, sample fixtures, reports, and tests.

## License

No license file was included in the supplied archive. All rights are reserved by the respective copyright holder unless a license is added.
