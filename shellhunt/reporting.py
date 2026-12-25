"""Report builders and writers: JSON, TXT, HTML, and SARIF 2.1.0."""

from __future__ import annotations

import html
import json
from datetime import datetime, timezone
from pathlib import Path

from . import __version__
from .scanner import DEFAULT_WEIGHTS, FileResult

SARIF_SCHEMA = "https://json.schemastore.org/sarif-2.1.0.json"
REPOSITORY_URL = "https://github.com/khattaksadam77-arch/ShellHunt-Pro"

_CATEGORY_DESCRIPTIONS = {
    "command_execution": "Shell or process command execution API/pattern.",
    "code_evaluation": "Dynamic code evaluation API/pattern.",
    "file_writing": "File writing or upload handling API/pattern.",
    "encoded_blob": "Long high-entropy Base64-like encoded blob.",
    "obfuscation": "String concatenation or character-code obfuscation.",
    "payload_decoding": "Payload decoding/decompression API/pattern.",
    "remote_fetch": "Remote fetch or network access API/pattern.",
    "request_input": "Request-controlled input source.",
    "dynamic_include": "Variable-based include/require.",
    "hidden_name": "Filename begins with a dot (context signal).",
    "unusual_location": "Located in a watched directory (context signal).",
    "recently_modified": "Recently modified file (context signal).",
}


def build_report(
    root: Path, results: list[FileResult], changes: dict | None = None
) -> dict:
    # Allowlisted files keep their evidence in "results" but are excluded
    # from every indicator count.
    suspects = [x for x in results if x.score > 0 and not x.allowlisted]
    allowlisted = [x for x in results if x.allowlisted]
    return {
        "tool": "ShellHunt",
        "version": __version__,
        "generated_utc": datetime.now(timezone.utc).isoformat(
            timespec="seconds"
        ),
        "scan_root": str(root.resolve()),
        "summary": {
            "files_scanned": len(results),
            "files_with_indicators": len(suspects),
            "high": sum(x.risk == "High" for x in suspects),
            "medium": sum(x.risk == "Medium" for x in suspects),
            "low": sum(x.risk == "Low" for x in suspects),
            "allowlisted_files": len(allowlisted),
            "allowlisted_with_indicators": sum(
                x.score > 0 for x in allowlisted
            ),
            "read_or_skip_errors": sum(
                x.error is not None for x in results
            ),
        },
        "baseline_changes": changes,
        "results": [x.to_dict() for x in results],
        "notice": (
            "Indicators are heuristic evidence, not proof of compromise. "
            "Review findings manually."
        ),
    }


def _write_text(destination: Path, text: str) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


def write_json_report(report: dict, destination: Path) -> None:
    _write_text(destination, json.dumps(report, indent=2))


def write_text_report(report: dict, destination: Path) -> None:
    lines = [
        "SHELLHUNT REPORT",
        "=" * 72,
        f"Version: {report['version']}",
        f"Generated (UTC): {report['generated_utc']}",
        f"Scan root: {report['scan_root']}",
        "",
        "SUMMARY",
        "-" * 72,
    ]
    lines.extend(
        f"{k.replace('_', ' ').title()}: {v}"
        for k, v in report["summary"].items()
    )
    changes = report.get("baseline_changes")
    if changes is not None:
        lines += ["", "BASELINE COMPARISON", "-" * 72]
        lines.extend(
            f"{k.title()}: {', '.join(v) if v else 'None'}"
            for k, v in changes.items()
        )
    lines += ["", "RANKED FILE RESULTS", "-" * 72]
    if not report["results"]:
        lines.append("No scannable files found.")
    for item in report["results"]:
        marker = " [ALLOWLISTED]" if item.get("allowlisted") else ""
        lines += [
            f"[{item['risk'].upper()}] Score {item['score']:>3}/100  "
            f"{item['path']}{marker}",
            f"  Size: {item['size_bytes']} bytes | "
            f"Modified: {item['modified_utc']}",
        ]
        if item["sha256"]:
            lines.append(f"  SHA-256: {item['sha256']}")
        if item.get("allowlisted"):
            lines.append(
                f"  Allowlist match: {item.get('allowlist_entry', '')} "
                "(excluded from indicator counts)"
            )
        if item["error"]:
            lines.append(f"  Note: {item['error']}")
        for finding in item["findings"]:
            location = f" line {finding['line']}" if finding["line"] else ""
            lines.append(
                f"  - {finding['category']}{location}: "
                f"{finding['description']}"
            )
            if finding["evidence"]:
                lines.append(f"    Evidence: {finding['evidence']}")
        if not item["findings"] and not item["error"]:
            lines.append("  No configured indicators found.")
        lines.append("")
    lines += ["NOTICE", "-" * 72, report["notice"], ""]
    _write_text(destination, "\n".join(lines))


def write_html_report(report: dict, destination: Path) -> None:
    summary = report["summary"]
    cards = "".join(
        "<div class='card'><b>{}</b><strong>{}</strong></div>".format(
            html.escape(k.replace("_", " ").title()), v
        )
        for k, v in summary.items()
    )
    rows = []
    for item in report["results"]:
        if item["findings"]:
            findings = "<ul>" + "".join(
                "<li><b>{}</b>{}: {}<pre>{}</pre></li>".format(
                    html.escape(f["category"]),
                    f" (line {f['line']})" if f.get("line") else "",
                    html.escape(f["description"]),
                    html.escape(f["evidence"]),
                )
                for f in item["findings"]
            ) + "</ul>"
        else:
            findings = "—"
        notes = item["error"] or ""
        if item.get("allowlisted"):
            allowlist_note = (
                f"Allowlisted ({item.get('allowlist_entry', '')}); "
                "excluded from indicator counts."
            )
            notes = f"{notes} {allowlist_note}".strip()
        risk = item["risk"] + (
            " (allowlisted)" if item.get("allowlisted") else ""
        )
        rows.append(
            "<tr><td>{}</td><td>{}</td><td>{}/100</td><td>{}</td>"
            "<td><code>{}</code></td><td>{}</td><td>{}</td></tr>".format(
                html.escape(item["path"]),
                html.escape(risk),
                item["score"],
                item["size_bytes"],
                html.escape(item["sha256"][:16]),
                findings,
                html.escape(notes),
            )
        )
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ShellHunt Report</title><style>body{{font:15px system-ui;background:#0b1220;color:#e8eef8;margin:0;padding:24px}}main{{max-width:1400px;margin:auto}}.cards{{display:flex;flex-wrap:wrap;gap:12px}}.card{{background:#121d30;padding:16px;border:1px solid #26364e;border-radius:10px}}table{{border-collapse:collapse;width:100%;margin-top:20px}}td,th{{padding:10px;border-bottom:1px solid #26364e;text-align:left;vertical-align:top}}pre{{white-space:pre-wrap;overflow-wrap:anywhere}}</style></head><body><main><h1>ShellHunt Security Scan</h1><p>Version {html.escape(report['version'])} · {html.escape(report['generated_utc'])}</p><div class="cards">{cards}</div><table><thead><tr><th>File</th><th>Risk</th><th>Score</th><th>Bytes</th><th>SHA-256</th><th>Evidence</th><th>Notes</th></tr></thead><tbody>{''.join(rows)}</tbody></table><p>{html.escape(report['notice'])}</p></main></body></html>"""
    _write_text(destination, doc)


def _sarif_level(risk: str) -> str:
    return {"High": "error", "Medium": "warning"}.get(risk, "note")


def _rule_level(category: str) -> str:
    weight = DEFAULT_WEIGHTS.get(category, 10)
    if weight >= 20:
        return "error"
    if weight >= 12:
        return "warning"
    return "note"


def build_sarif_report(report: dict) -> dict:
    """Build a SARIF 2.1.0 log from a ShellHunt report dict.

    One SARIF result is emitted per finding in files with a score above
    zero.  Allowlisted findings are kept as externally suppressed results
    so the evidence stays visible without counting as active alerts.
    """
    categories: list[str] = []
    results = []
    for item in report["results"]:
        if item["score"] <= 0:
            continue
        for finding in item["findings"]:
            category = finding["category"]
            if category not in categories:
                categories.append(category)
            physical: dict = {
                "artifactLocation": {"uri": item["path"]},
            }
            if finding.get("line"):
                physical["region"] = {"startLine": finding["line"]}
            message = finding["description"]
            if finding.get("evidence"):
                message = f"{message} Evidence: {finding['evidence']}"
            result = {
                "ruleId": category,
                "level": _sarif_level(item["risk"]),
                "message": {"text": message},
                "locations": [{"physicalLocation": physical}],
                "properties": {
                    "score": item["score"],
                    "risk": item["risk"],
                    "sha256": item["sha256"],
                    "allowlisted": bool(item.get("allowlisted")),
                },
            }
            if item.get("allowlisted"):
                result["suppressions"] = [
                    {
                        "kind": "external",
                        "justification": (
                            "Allowlisted by ShellHunt entry: "
                            f"{item.get('allowlist_entry', '')}"
                        ),
                    }
                ]
            results.append(result)

    rules = []
    for category in categories:
        description = _CATEGORY_DESCRIPTIONS.get(
            category,
            f"Potential {category.replace('_', ' ')} indicator.",
        )
        rules.append(
            {
                "id": category,
                "name": "".join(
                    part.capitalize() for part in category.split("_")
                ),
                "shortDescription": {"text": description},
                "fullDescription": {
                    "text": (
                        f"{description} Heuristic triage indicator; "
                        "not proof of compromise."
                    )
                },
                "help": {
                    "text": (
                        "Review the file in its application context. "
                        "Legitimate code can use the same APIs as "
                        "malicious scripts."
                    )
                },
                "defaultConfiguration": {"level": _rule_level(category)},
                "properties": {"tags": ["security", "web-shell", "triage"]},
            }
        )

    return {
        "$schema": SARIF_SCHEMA,
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "ShellHunt",
                        "version": report["version"],
                        "semanticVersion": report["version"],
                        "informationUri": REPOSITORY_URL,
                        "rules": rules,
                    }
                },
                "results": results,
                "properties": {
                    "generated_utc": report["generated_utc"],
                    "summary": report["summary"],
                    "notice": report["notice"],
                },
            }
        ],
    }


def write_sarif_report(report: dict, destination: Path) -> None:
    _write_text(destination, json.dumps(build_sarif_report(report), indent=2))
