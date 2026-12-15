# Security Policy

## Supported use

ShellHunt is intended for defensive static analysis of files on systems and directories that the operator owns or is explicitly authorized to assess.

## Safe scanning design

- Scanned content is treated as data and is never executed.
- Source files are not edited, deleted or automatically quarantined.
- Symlink files are skipped by the scanner.
- File size limits and extension filters reduce accidental processing.
- Findings are heuristic indicators and require manual validation.

## Reporting a vulnerability

Please do not publish exploitable details in a public issue. Use GitHub's private vulnerability reporting feature if it is enabled for this repository, or contact the repository owner through the GitHub profile. Include the affected version, reproduction steps, impact and a minimal safe proof of concept. Do not attach confidential production files, credentials or personal data.

## Operational cautions

Reports can include local paths and short evidence snippets. Protect report files as potentially sensitive data. Do not treat a score as a malware probability or as a replacement for incident response tooling.