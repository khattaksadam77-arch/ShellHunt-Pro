# Changelog

## 2.0.0
- Added validated external JSON rules loading.
- Added SHA-256 file fingerprints and baseline create/compare workflows.
- Added standalone HTML reporting alongside JSON and TXT.
- Added exclusion-directory support and stricter CLI validation.
- Corrected binary detection to check for actual NUL bytes.
- Expanded tests for custom rules, baselines, binary content and HTML escaping.
- Kept scanning read-only and non-executing.

## 1.0.0
- Recursive scanning of supported web/script files.
- Dangerous-function, encoded-blob and obfuscation indicators.
- File-level signals and weighted risk scoring.
- Ranked TXT and JSON reports.
- Harmless lab fixtures and unit tests.
- Read-only scanning; no file execution or modification.
