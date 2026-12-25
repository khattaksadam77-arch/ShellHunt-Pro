# Changelog

All notable changes to ShellHunt-Pro are documented here. The latest
published release is **3.1.0**; version **3.3.0** below is unreleased
source only and has no published installer yet.

## [3.3.0] - Unreleased

### Added

- Reference-matched neon dashboard: gradient title/brand, icon metric cards
  with real shares and per-file sparklines, Findings count badge, honest
  last-scan status card (no absolute "secure" claim), smooth scan-activity
  chart with axis and max-score callout, donut percentages, timestamped
  recent activity, Latest Updates panel and Ready-for-Scan status bar.
  All values come from the real scan; empty states show before scanning.
- Quick Scan panel on Overview (browse/custom rules/start/stop/progress,
  synced with File Scanner) and a full Scan Report panel: verdict banner,
  statistics grid (clean/flagged, total indicators, highest/average score,
  real duration, rules used, folder and times), clickable top-5 findings
  table, Export Reports and View Findings actions.
- GUI/installer parity: shared brand-mark drawing for sidebar, window icon,
  EXE icon and Inno Setup wizard artwork (`scripts/make_icon.py`, generated
  in CI); windows-build workflow verifies installer AppVersion matches
  `shellhunt/_version.py` and builds the EXE with the generated icon.
- Fixed GUI crashes from stale references (`dashboard_path`, `risk_bars`)
  left over from the previous dashboard layout.
- Custom ShellHunt shield mark and branded sidebar title.
- Per-file risk score line chart based on the latest scan results.
- Workspace settings for motion effects and accent color.
- Animated page transitions and feedback for setting changes.
- Reworked desktop workspace with a refined dark visual system, clearer
  navigation states, a workspace header and consistent controls. The
  PyInstaller Windows desktop build packages this same GUI source, so a
  future installed EXE will use the redesigned interface.
- CLI `--fail-on {none,low,medium,high}` for CI exit codes (default
  `none` preserves the previous always-exit-0 behavior).
- CLI `--sarif` export of a SARIF 2.1.0 report (`<out>.sarif`) with rule
  metadata, locations/line numbers and risk-mapped levels.
- CLI `--allowlist` suppression by scan-root-relative path or
  `sha256:<hex>`; allowlisted files keep their evidence in reports but
  are excluded from indicator counts and `--fail-on`.
- `pyproject.toml` packaging with a `shellhunt` console script and an
  optional `gui` extra (`pip install ".[gui]"`).
- Issue/PR templates, Dependabot configuration and a CodeQL workflow.

### Changed

- Windows build artifact and installer version updated to 3.3.0 in the
  build configuration (not yet published as a release).
- HTML reports now include finding line numbers.

### Fixed

- Context signals (hidden filename, watched directory, recent
  modification) no longer flag an otherwise clean file; they only add
  weight when a content indicator exists.
- Removed literal `\n` sequences from the README and clarified that the
  published installer is v3.1.0 while the source is v3.3.0 unreleased.


## 3.1.0
- Added colorful risk-distribution and top-detection-category charts to the desktop overview.
- Added a subtle fade-in animation when the desktop application opens.
- Added a Windows PyInstaller build and Inno Setup installer workflow for distributable desktop setup packages.
- Added third-party dependency license notices and a machine-readable environment license audit helper.
- Added a professional desktop dashboard preview image to the repository.
- Synchronized GUI, package and report version strings to 3.1.0.


## 3.0.0
- Promoted the project to the v3 release with synchronized package, desktop GUI and report version numbers.
- Added a Low-risk dashboard metric so all triage bands are visible at a glance.
- Added keyboard shortcuts: Ctrl+O to select a scan folder, Ctrl+E to export reports, and F1 for the in-app quick guide.
- Expanded the in-app user guide with an end-to-end workflow, safe-use notes, and risk-score interpretation.
- Added dedicated installation, user, security and contribution documentation.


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


## Unreleased — GUI usability and scan control
- Added per-file scan progress reporting to the scanner API.
- Added cooperative cancellation checks that stop safely between files.
- Added a Stop scan control and partial-results review to the desktop GUI.
- Added regression tests for progress callbacks and cancellation.


## 2.2.0
- Added defensive web-shell indicators for payload decoding, remote fetch APIs, request-controlled input and dynamic includes.
- Added Windows and Linux launchers with dependency checks and visible startup errors.
- Added clearer missing-PySide6 guidance and synchronized project, GUI and report version numbers.
- Added GUI startup smoke-test workflow coverage.
