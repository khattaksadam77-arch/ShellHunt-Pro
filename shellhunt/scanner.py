"""Core static-analysis scanner for ShellHunt.

Scanned files are read as data only: they are never executed, imported,
edited, deleted, or quarantined.
"""

from __future__ import annotations

import base64
import hashlib
import json
import math
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Callable, Iterable

DEFAULT_EXTENSIONS = {
    ".php", ".phtml", ".php3", ".php4", ".php5", ".asp", ".aspx",
    ".ashx", ".asmx", ".jsp", ".jspx", ".js", ".py", ".pl", ".cgi",
    ".sh", ".ps1",
}
DEFAULT_WATCH_DIRS = {"uploads", "upload", "tmp", "temp", "cache", "backup"}
DEFAULT_WEIGHTS = {
    "command_execution": 25,
    "code_evaluation": 20,
    "file_writing": 12,
    "encoded_blob": 18,
    "obfuscation": 18,
    "payload_decoding": 15,
    "remote_fetch": 12,
    "request_input": 10,
    "dynamic_include": 18,
    "hidden_name": 8,
    "unusual_location": 8,
    "recently_modified": 5,
}
DEFAULT_PATTERNS = {
    "command_execution": [
        r"\b(?:shell_exec|exec|system|passthru|popen|proc_open)\s*\(",
        r"\bRuntime\s*[.+]\s*getRuntime\s*\(\s*\)\s*[.+]\s*exec\s*\(",
        r"\bProcessBuilder\s*\(",
        r"\bWScript\s*[.+]\s*Shell\b",
    ],
    "code_evaluation": [
        r"\beval\s*\(",
        r"\bassert\s*\(",
        r"\b(?:ScriptEngine|eval)\b",
    ],
    "file_writing": [
        r"\b(?:file_put_contents|fwrite|fopen|move_uploaded_file)\s*\(",
        r"\b(?:FileOutputStream|Files\s*[.+]\s*write)\b",
    ],
    "payload_decoding": [
        r"\b(?:base64_decode|gzinflate|gzuncompress|str_rot13|hex2bin)\s*\(",
    ],
    "remote_fetch": [
        r"\b(?:curl_exec|curl_init|fsockopen|pfsockopen)\s*\(",
        r"\bfile_get_contents\s*\(\s*['\"]https?://",
    ],
    "request_input": [r"\$_(?:GET|POST|REQUEST|COOKIE|FILES)\b"],
    "dynamic_include": [
        r"\b(?:include|include_once|require|require_once)\s*\(?\s*\$",
    ],
}

#: Findings that describe file context rather than file content.  They may
#: raise the score of a file that already has a content indicator, but they
#: must never turn an otherwise clean file into a finding on their own.
CONTEXT_CATEGORIES = frozenset(
    {"hidden_name", "unusual_location", "recently_modified"}
)

BASE64_CANDIDATE = re.compile(
    r"(?<![A-Za-z0-9+/=_-])[A-Za-z0-9+/]{80,}={0,2}(?![A-Za-z0-9+/=_-])"
)
CONCAT_PATTERN = re.compile(
    r"""(?:['"][^'"\n]{1,30}['"]\s*[.+]\s*){2,}['"][^'"\n]{1,30}['"]"""
)
CHARCODE_PATTERN = re.compile(
    r"(?:chr|char)\s*\(\s*\d{1,3}\s*\)"
    r"(?:\s*[.+]\s*(?:chr|char)\s*\(\s*\d{1,3}\s*\)){2,}",
    re.I,
)
JS_CHARCODE_PATTERN = re.compile(
    r"String\s*[.+]\s*fromCharCode\s*\([^)]{8,}\)", re.I
)
_SHA256_HEX = re.compile(r"[0-9a-fA-F]{64}")


@dataclass
class Finding:
    category: str
    description: str
    line: int | None = None
    evidence: str = ""


@dataclass
class FileResult:
    path: str
    size_bytes: int
    modified_utc: str
    sha256: str = ""
    score: int = 0
    risk: str = "Low"
    findings: list[Finding] = field(default_factory=list)
    error: str | None = None
    # Allowlist state.  Defaults keep GUI-constructed and older callers
    # working unchanged; evidence and score are preserved when set.
    allowlisted: bool = False
    allowlist_entry: str = ""

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class Allowlist:
    """Parsed allowlist entries: relative POSIX paths and SHA-256 hashes."""

    paths: frozenset[str] = frozenset()
    sha256_hashes: frozenset[str] = frozenset()

    def match(self, result: FileResult) -> str:
        """Return the entry that allowlists *result*, or ``""``."""
        if result.path in self.paths:
            return result.path
        if result.sha256 and result.sha256.lower() in self.sha256_hashes:
            return f"sha256:{result.sha256.lower()}"
        return ""


def load_allowlist(path: Path) -> Allowlist:
    """Load an allowlist text file.

    Blank lines and ``#`` comments are ignored.  Each remaining line is
    either a path relative to the scan root (POSIX separators) or
    ``sha256:<64 hex characters>``.  Raises :class:`ValueError` for an
    unreadable file or an invalid entry.
    """
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as exc:
        raise ValueError(f"Unable to load allowlist file {path}: {exc}") from exc

    paths: set[str] = set()
    hashes: set[str] = set()
    for number, raw_line in enumerate(lines, 1):
        entry = raw_line.strip()
        if not entry or entry.startswith("#"):
            continue
        if entry.lower().startswith("sha256:"):
            digest = entry.split(":", 1)[1].strip()
            if not _SHA256_HEX.fullmatch(digest):
                raise ValueError(
                    f"Invalid allowlist entry on line {number}: "
                    "'sha256:' must be followed by 64 hex characters"
                )
            hashes.add(digest.lower())
            continue
        normalized = entry.replace("\\", "/")
        while normalized.startswith("./"):
            normalized = normalized[2:]
        parts = normalized.split("/")
        if (
            not normalized
            or normalized.startswith("/")
            or re.match(r"^[A-Za-z]:", normalized)
            or ".." in parts
            or "" in parts
        ):
            raise ValueError(
                f"Invalid allowlist entry on line {number}: {entry!r} "
                "must be a path relative to the scan root"
            )
        paths.add(normalized)
    return Allowlist(paths=frozenset(paths), sha256_hashes=frozenset(hashes))


def apply_allowlist(results: list[FileResult], allowlist: Allowlist) -> int:
    """Mark allowlisted results in place; return how many matched.

    Findings, scores, and evidence are kept intact so reports can show
    exactly what was suppressed and why.
    """
    matched = 0
    for result in results:
        entry = allowlist.match(result)
        if entry:
            result.allowlisted = True
            result.allowlist_entry = entry
            matched += 1
    return matched


def load_rules(path: Path | None = None) -> dict:
    rules = {
        "extensions": sorted(DEFAULT_EXTENSIONS),
        "watch_directories": sorted(DEFAULT_WATCH_DIRS),
        "weights": dict(DEFAULT_WEIGHTS),
        "patterns": {k: list(v) for k, v in DEFAULT_PATTERNS.items()},
        "base64": {"min_length": 80, "entropy_threshold": 4.2},
    }
    if path is None:
        return rules
    try:
        custom = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Unable to load rules file {path}: {exc}") from exc
    if not isinstance(custom, dict):
        raise ValueError("Rules file must contain a JSON object")
    for key in ("extensions", "watch_directories", "weights", "patterns", "base64"):
        if key in custom:
            rules[key] = custom[key]
    if not isinstance(rules["extensions"], list) or not all(
        isinstance(x, str) and x.startswith(".") for x in rules["extensions"]
    ):
        raise ValueError(
            "rules.extensions must be a list of extensions beginning with '.'"
        )
    if not isinstance(rules["watch_directories"], list) or not all(
        isinstance(x, str) for x in rules["watch_directories"]
    ):
        raise ValueError("rules.watch_directories must be a list of directory names")
    if not isinstance(rules["weights"], dict) or any(
        not isinstance(v, int) or isinstance(v, bool) or v < 0
        for v in rules["weights"].values()
    ):
        raise ValueError(
            "rules.weights must map categories to non-negative integers"
        )
    if not isinstance(rules["patterns"], dict):
        raise ValueError(
            "rules.patterns must be an object mapping categories to regex lists"
        )
    for category, patterns in rules["patterns"].items():
        if (
            not isinstance(category, str)
            or not isinstance(patterns, list)
            or not all(isinstance(p, str) for p in patterns)
        ):
            raise ValueError(
                "Each rules.patterns entry must be a category with a list "
                "of regex strings"
            )
        try:
            for pattern in patterns:
                re.compile(pattern, re.I)
        except re.error as exc:
            raise ValueError(
                f"Invalid regex in category {category}: {exc}"
            ) from exc
    b64 = rules["base64"]
    if (
        not isinstance(b64, dict)
        or not isinstance(b64.get("min_length"), int)
        or isinstance(b64.get("min_length"), bool)
        or b64["min_length"] < 20
    ):
        raise ValueError("rules.base64.min_length must be an integer >= 20")
    if (
        not isinstance(b64.get("entropy_threshold"), (int, float))
        or isinstance(b64.get("entropy_threshold"), bool)
        or not 0 <= b64["entropy_threshold"] <= 8
    ):
        raise ValueError(
            "rules.base64.entropy_threshold must be between 0 and 8"
        )
    return rules


def shannon_entropy(value: str) -> float:
    if not value:
        return 0.0
    counts = Counter(value)
    length = len(value)
    return -sum(
        (count / length) * math.log2(count / length)
        for count in counts.values()
    )


def _line_number(text: str, position: int) -> int:
    return text.count("\n", 0, position) + 1


def _add_match(
    findings: list[Finding],
    category: str,
    description: str,
    text: str,
    match: re.Match,
) -> None:
    findings.append(
        Finding(
            category,
            description,
            _line_number(text, match.start()),
            " ".join(match.group(0).split())[:140],
        )
    )


def analyze_content(text: str, rules: dict | None = None) -> list[Finding]:
    rules = rules or load_rules()
    findings: list[Finding] = []
    for category, patterns in rules["patterns"].items():
        for pattern in patterns:
            for match in re.finditer(pattern, text, re.I):
                _add_match(
                    findings,
                    category,
                    f"Potential {category.replace('_', ' ')} API/pattern",
                    text,
                    match,
                )
    for match in BASE64_CANDIDATE.finditer(text):
        token = match.group(0)
        if len(token) < rules["base64"]["min_length"]:
            continue
        padded = token + "=" * ((4 - len(token) % 4) % 4)
        try:
            decoded = base64.b64decode(padded, validate=True)
        except (ValueError, base64.binascii.Error):
            continue
        entropy = shannon_entropy(token)
        if len(decoded) >= 20 and entropy >= rules["base64"]["entropy_threshold"]:
            _add_match(
                findings,
                "encoded_blob",
                f"Long Base64-like token (length={len(token)}, "
                f"entropy={entropy:.2f})",
                text,
                match,
            )
    for pattern, description in (
        (CONCAT_PATTERN, "Repeated string concatenation pattern"),
        (CHARCODE_PATTERN, "Character-code chain pattern"),
        (JS_CHARCODE_PATTERN, "String.fromCharCode construction pattern"),
    ):
        for match in pattern.finditer(text):
            _add_match(findings, "obfuscation", description, text, match)
    return findings


def calculate_score(
    findings: Iterable[Finding], weights: dict | None = None
) -> int:
    """Weighted triage score for a file's findings.

    Context-only categories (hidden name, watched directory, recent
    modification) add weight only when at least one content indicator is
    present; on their own they score 0 so clean files are not flagged.
    """
    weights = weights or DEFAULT_WEIGHTS
    categories = {finding.category for finding in findings}
    if not categories - CONTEXT_CATEGORIES:
        return 0
    return min(100, sum(weights.get(category, 0) for category in categories))


def risk_label(score: int) -> str:
    return "High" if score >= 60 else "Medium" if score >= 30 else "Low"


def scan_directory(
    root: Path,
    recent_days: int = 7,
    max_file_size: int = 2_000_000,
    rules: dict | None = None,
    exclude_dirs: set[str] | None = None,
    progress_callback: Callable[[int, int, str], None] | None = None,
    cancel_check: Callable[[], bool] | None = None,
    allowlist: Allowlist | None = None,
) -> list[FileResult]:
    root = root.expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError(f"Scan root is not an existing directory: {root}")
    if recent_days < 0 or max_file_size <= 0:
        raise ValueError(
            "recent_days must be >= 0 and max_file_size must be > 0"
        )
    rules = rules or load_rules()
    extensions = {x.lower() for x in rules["extensions"]}
    watch_dirs = {x.lower() for x in rules["watch_directories"]}
    excluded = {x.lower() for x in (exclude_dirs or set())}
    now = datetime.now(timezone.utc)
    results: list[FileResult] = []
    candidates = sorted(root.rglob("*"))
    targets = [
        p
        for p in candidates
        if not p.is_symlink()
        and p.is_file()
        and p.suffix.lower() in extensions
        and not any(
            part.lower() in excluded
            for part in p.relative_to(root).parts[:-1]
        )
    ]
    total = len(targets)
    for index, path in enumerate(targets, 1):
        if cancel_check is not None and cancel_check():
            break
        if progress_callback is not None:
            progress_callback(
                index, total, path.relative_to(root).as_posix()
            )
        try:
            relative = path.relative_to(root)
            if any(part.lower() in excluded for part in relative.parts[:-1]):
                continue
            if (
                path.is_symlink()
                or not path.is_file()
                or path.suffix.lower() not in extensions
            ):
                continue
            stat = path.stat(follow_symlinks=False)
            modified = datetime.fromtimestamp(stat.st_mtime, timezone.utc)
            result = FileResult(
                relative.as_posix(),
                stat.st_size,
                modified.isoformat(timespec="seconds"),
            )
            if stat.st_size > max_file_size:
                result.error = (
                    f"Skipped: file exceeds size limit "
                    f"({max_file_size} bytes)"
                )
                results.append(result)
                continue
            try:
                raw = path.read_bytes()
                result.sha256 = hashlib.sha256(raw).hexdigest()
                if b"\x00" in raw:
                    result.error = "Skipped: binary content detected"
                else:
                    content = raw.decode("utf-8", errors="replace")
                    result.findings = analyze_content(content, rules)
                    # Context signals only annotate files that already
                    # have a content indicator; a clean file stays clean
                    # even if it is hidden, in a watched directory, or
                    # recently modified.
                    if result.findings:
                        if path.name.startswith("."):
                            result.findings.append(
                                Finding(
                                    "hidden_name",
                                    "Filename begins with a dot",
                                )
                            )
                        if path.parent.name.lower() in watch_dirs:
                            result.findings.append(
                                Finding(
                                    "unusual_location",
                                    "Located in configured watch "
                                    f"directory: {path.parent.name}",
                                )
                            )
                        if now - modified <= timedelta(days=recent_days):
                            result.findings.append(
                                Finding(
                                    "recently_modified",
                                    "Modified within the last "
                                    f"{recent_days} days",
                                )
                            )
                    result.score = calculate_score(
                        result.findings, rules["weights"]
                    )
                    result.risk = risk_label(result.score)
            except OSError as exc:
                result.error = f"Read error: {exc}"
            results.append(result)
        except OSError:
            continue
    if progress_callback is not None:
        progress_callback(
            total,
            total,
            "Scan stopped"
            if cancel_check is not None and cancel_check()
            else "Complete",
        )
    if allowlist is not None:
        apply_allowlist(results, allowlist)
    results.sort(
        key=lambda item: (item.allowlisted, -item.score, item.path.lower())
    )
    return results


def create_baseline(results: list[FileResult], root: Path) -> dict:
    return {
        "tool": "ShellHunt",
        "baseline_version": 1,
        "created_utc": datetime.now(timezone.utc).isoformat(
            timespec="seconds"
        ),
        "scan_root": str(root.resolve()),
        "files": {x.path: x.sha256 for x in results if x.sha256},
    }


def compare_baseline(results: list[FileResult], baseline: dict) -> dict:
    old = baseline.get("files", {})
    current = {x.path: x.sha256 for x in results if x.sha256}
    return {
        "added": sorted(set(current) - set(old)),
        "modified": sorted(
            p for p in set(current) & set(old) if current[p] != old[p]
        ),
        "removed": sorted(set(old) - set(current)),
    }
