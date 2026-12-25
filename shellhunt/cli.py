"""Command-line interface for ShellHunt."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import __version__
from .reporting import (
    build_report,
    write_html_report,
    write_json_report,
    write_sarif_report,
    write_text_report,
)
from .scanner import (
    FileResult,
    compare_baseline,
    create_baseline,
    load_allowlist,
    load_rules,
    scan_directory,
)

#: Minimum score that triggers each ``--fail-on`` level.  "low" means any
#: file with a content indicator (score above zero); a clean file is
#: labelled Low risk with score 0 and never triggers a failure.
FAIL_ON_THRESHOLDS = {"low": 1, "medium": 30, "high": 60}


def fail_on_triggered(results: list[FileResult], level: str) -> bool:
    """Return True when a non-allowlisted result meets the threshold."""
    if level == "none":
        return False
    threshold = FAIL_ON_THRESHOLDS[level]
    return any(
        result.score >= threshold and not result.allowlisted
        for result in results
    )


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="shellhunt",
        description=(
            "Defensive static-analysis scanner. Scanned files are never "
            "executed or modified."
        ),
    )
    parser.add_argument("--root", required=True, help="Directory to scan")
    parser.add_argument(
        "--out",
        default="reports/shellhunt-report",
        help="Output report path prefix",
    )
    parser.add_argument("--rules", help="Optional custom JSON rules file")
    parser.add_argument(
        "--allowlist",
        help=(
            "Optional allowlist text file: one scan-root-relative path "
            "or sha256:<hex> entry per line; blank lines and # comments "
            "are ignored"
        ),
    )
    parser.add_argument(
        "--recent-days",
        type=int,
        default=7,
        help="Recent-modification signal window",
    )
    parser.add_argument(
        "--max-file-size",
        type=int,
        default=2_000_000,
        help="Maximum file size in bytes",
    )
    parser.add_argument(
        "--exclude-dir",
        action="append",
        default=[],
        help="Directory name to exclude; may be repeated",
    )
    parser.add_argument(
        "--save-baseline", help="Write a SHA-256 baseline JSON file"
    )
    parser.add_argument(
        "--compare-baseline",
        help="Compare this scan with an existing baseline JSON file",
    )
    parser.add_argument(
        "--no-html", action="store_true", help="Do not write the HTML report"
    )
    parser.add_argument(
        "--sarif",
        action="store_true",
        help="Also write a SARIF 2.1.0 report (<out>.sarif) for CI tooling",
    )
    parser.add_argument(
        "--fail-on",
        choices=["none", "low", "medium", "high"],
        default="none",
        help=(
            "Exit with status 1 when a non-allowlisted file reaches this "
            "risk level (default: none, always exit 0 after a scan)"
        ),
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = make_parser()
    args = parser.parse_args(argv)
    if args.recent_days < 0 or args.max_file_size <= 0:
        parser.error(
            "--recent-days must be >= 0 and --max-file-size must be > 0"
        )
    root = Path(args.root)
    try:
        rules = load_rules(Path(args.rules)) if args.rules else load_rules()
        allowlist = (
            load_allowlist(Path(args.allowlist)) if args.allowlist else None
        )
        results = scan_directory(
            root,
            args.recent_days,
            args.max_file_size,
            rules,
            set(args.exclude_dir),
            allowlist=allowlist,
        )
        changes = None
        if args.compare_baseline:
            baseline = json.loads(
                Path(args.compare_baseline).read_text(encoding="utf-8")
            )
            if baseline.get("tool") != "ShellHunt" or not isinstance(
                baseline.get("files"), dict
            ):
                raise ValueError("Invalid ShellHunt baseline file")
            changes = compare_baseline(results, baseline)
        if args.save_baseline:
            target = Path(args.save_baseline)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(
                json.dumps(create_baseline(results, root), indent=2),
                encoding="utf-8",
            )
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        parser.error(str(exc))

    prefix = Path(args.out)
    report = build_report(root, results, changes)
    json_path = prefix.with_suffix(".json")
    text_path = prefix.with_suffix(".txt")
    html_path = prefix.with_suffix(".html")
    sarif_path = prefix.with_suffix(".sarif")
    try:
        write_json_report(report, json_path)
        write_text_report(report, text_path)
        if not args.no_html:
            write_html_report(report, html_path)
        if args.sarif:
            write_sarif_report(report, sarif_path)
    except OSError as exc:
        parser.error(f"Unable to write report: {exc}")

    summary = report["summary"]
    print("\nSHELLHUNT SCAN COMPLETE\n" + "=" * 48)
    print(
        f"Files scanned:          {summary['files_scanned']}\n"
        f"Files with indicators:  {summary['files_with_indicators']}\n"
        f"High / Medium / Low:    {summary['high']} / "
        f"{summary['medium']} / {summary['low']}\n"
        f"Allowlisted files:      {summary['allowlisted_files']}"
    )
    print(f"JSON report:            {json_path}\nText report:            {text_path}")
    if not args.no_html:
        print(f"HTML report:            {html_path}")
    if args.sarif:
        print(f"SARIF report:           {sarif_path}")
    if changes is not None:
        print(
            f"Baseline: +{len(changes['added'])} added, "
            f"~{len(changes['modified'])} modified, "
            f"-{len(changes['removed'])} removed"
        )
    print(
        "\nReminder: findings are heuristic indicators, not proof of "
        "compromise."
    )
    if fail_on_triggered(results, args.fail_on):
        print(
            f"Fail-on threshold met: non-allowlisted findings at or above "
            f"'{args.fail_on}' risk."
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
