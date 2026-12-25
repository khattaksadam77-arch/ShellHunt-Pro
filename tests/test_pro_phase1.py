"""Phase 1 pro-upgrade tests: context scoring, CLI CI support, SARIF,
allowlist suppression, HTML line numbers, and packaging metadata."""

import hashlib
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from shellhunt import __version__
from shellhunt.cli import fail_on_triggered, main, make_parser
from shellhunt.reporting import (
    build_report,
    build_sarif_report,
    write_html_report,
    write_sarif_report,
)
from shellhunt.scanner import (
    Finding,
    apply_allowlist,
    calculate_score,
    load_allowlist,
    scan_directory,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
SUSPICIOUS = "<?php eval($_GET['x']); system($_POST['c']); ?>"
CLEAN = "<?php echo 'hello'; ?>"


def run_cli(argv):
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        code = main(argv)
    return code, buffer.getvalue()


class ContextScoringTests(unittest.TestCase):
    def test_context_only_findings_score_zero(self):
        findings = [
            Finding("hidden_name", "x"),
            Finding("unusual_location", "x"),
            Finding("recently_modified", "x"),
        ]
        self.assertEqual(calculate_score(findings), 0)

    def test_context_adds_weight_with_content_indicator(self):
        content_only = calculate_score([Finding("code_evaluation", "x")])
        with_context = calculate_score(
            [
                Finding("code_evaluation", "x"),
                Finding("recently_modified", "x"),
                Finding("unusual_location", "x"),
            ]
        )
        self.assertEqual(content_only, 20)
        self.assertEqual(with_context, 33)

    def test_clean_recent_hidden_upload_file_is_not_flagged(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            uploads = root / "uploads"
            uploads.mkdir()
            (uploads / ".clean.php").write_text(CLEAN, encoding="utf-8")
            (root / "index.php").write_text(CLEAN, encoding="utf-8")
            results = scan_directory(root)
            for result in results:
                self.assertEqual(result.score, 0, result.path)
                self.assertEqual(result.findings, [], result.path)
            report = build_report(root, results)
            self.assertEqual(report["summary"]["files_with_indicators"], 0)
            self.assertEqual(report["summary"]["low"], 0)

    def test_suspicious_file_keeps_context_weight(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            uploads = root / "uploads"
            uploads.mkdir()
            (uploads / "shell.php").write_text(SUSPICIOUS, encoding="utf-8")
            (result,) = scan_directory(root)
            categories = {f.category for f in result.findings}
            self.assertIn("unusual_location", categories)
            self.assertIn("recently_modified", categories)
            self.assertGreater(result.score, 45)


class HtmlReportTests(unittest.TestCase):
    def test_html_report_includes_finding_line_numbers(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "a.php").write_text(
                "<?php\n\neval($x);\n", encoding="utf-8"
            )
            report = build_report(root, scan_directory(root))
            target = root / "report.html"
            write_html_report(report, target)
            rendered = target.read_text(encoding="utf-8")
            self.assertIn("code_evaluation</b> (line 3)", rendered)


class AllowlistTests(unittest.TestCase):
    def _write_allowlist(self, root, text):
        path = root / "allowlist.txt"
        path.write_text(text, encoding="utf-8")
        return path

    def test_path_and_hash_entries_with_comments(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            digest = hashlib.sha256(SUSPICIOUS.encode()).hexdigest()
            path = self._write_allowlist(
                root,
                "# reviewed fixtures\n\n"
                "uploads/known.php\n"
                f"sha256:{digest.upper()}\n",
            )
            allowlist = load_allowlist(path)
            self.assertEqual(allowlist.paths, frozenset({"uploads/known.php"}))
            self.assertEqual(allowlist.sha256_hashes, frozenset({digest}))

    def test_invalid_entries_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for text in (
                "sha256:not-hex\n",
                "sha256:abcd\n",
                "../outside.php\n",
                "/absolute/path.php\n",
            ):
                path = self._write_allowlist(root, text)
                with self.assertRaises(ValueError, msg=text):
                    load_allowlist(path)

    def test_missing_allowlist_file_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                load_allowlist(Path(temp) / "missing.txt")

    def test_allowlisted_file_excluded_from_counts_but_keeps_evidence(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "known.php").write_text(SUSPICIOUS, encoding="utf-8")
            (root / "other.php").write_text(SUSPICIOUS, encoding="utf-8")
            allowlist = load_allowlist(
                self._write_allowlist(root, "known.php\n")
            )
            results = scan_directory(root, allowlist=allowlist)
            known = next(r for r in results if r.path == "known.php")
            self.assertTrue(known.allowlisted)
            self.assertEqual(known.allowlist_entry, "known.php")
            self.assertGreater(known.score, 0)
            self.assertTrue(known.findings)
            report = build_report(root, results)
            summary = report["summary"]
            self.assertEqual(summary["files_with_indicators"], 1)
            self.assertEqual(summary["allowlisted_files"], 1)
            self.assertEqual(summary["allowlisted_with_indicators"], 1)
            # Serialized results carry the allowlist marking.
            known_dict = next(
                r for r in report["results"] if r["path"] == "known.php"
            )
            self.assertTrue(known_dict["allowlisted"])

    def test_apply_allowlist_by_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "known.php").write_text(SUSPICIOUS, encoding="utf-8")
            results = scan_directory(root)
            digest = results[0].sha256
            allowlist = load_allowlist(
                self._write_allowlist(root, f"sha256:{digest}\n")
            )
            self.assertEqual(apply_allowlist(results, allowlist), 1)
            self.assertTrue(results[0].allowlisted)


class SarifTests(unittest.TestCase):
    def _report(self, root):
        (root / "a.php").write_text(
            "<?php\neval($_GET['x']);\n", encoding="utf-8"
        )
        (root / "clean.php").write_text(CLEAN, encoding="utf-8")
        return build_report(root, scan_directory(root))

    def test_sarif_structure_rules_locations_and_levels(self):
        with tempfile.TemporaryDirectory() as temp:
            sarif = build_sarif_report(self._report(Path(temp)))
            self.assertEqual(sarif["version"], "2.1.0")
            self.assertIn("sarif-2.1.0", sarif["$schema"])
            run = sarif["runs"][0]
            driver = run["tool"]["driver"]
            self.assertEqual(driver["name"], "ShellHunt")
            self.assertEqual(driver["version"], __version__)
            rule_ids = {rule["id"] for rule in driver["rules"]}
            self.assertIn("code_evaluation", rule_ids)
            self.assertIn("request_input", rule_ids)
            self.assertTrue(run["results"])
            for result in run["results"]:
                self.assertIn(result["ruleId"], rule_ids)
                self.assertIn(result["level"], {"error", "warning", "note"})
                location = result["locations"][0]["physicalLocation"]
                self.assertEqual(location["artifactLocation"]["uri"], "a.php")
            eval_result = next(
                r for r in run["results"] if r["ruleId"] == "code_evaluation"
            )
            region = eval_result["locations"][0]["physicalLocation"]["region"]
            self.assertEqual(region["startLine"], 2)
            # Clean file contributes no results.
            uris = {
                r["locations"][0]["physicalLocation"]["artifactLocation"]["uri"]
                for r in run["results"]
            }
            self.assertNotIn("clean.php", uris)

    def test_sarif_allowlisted_results_are_suppressed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "known.php").write_text(SUSPICIOUS, encoding="utf-8")
            allowlist_path = root / "allowlist.txt"
            allowlist_path.write_text("known.php\n", encoding="utf-8")
            results = scan_directory(
                root, allowlist=load_allowlist(allowlist_path)
            )
            sarif = build_sarif_report(build_report(root, results))
            sarif_results = sarif["runs"][0]["results"]
            self.assertTrue(sarif_results)
            for result in sarif_results:
                self.assertEqual(
                    result["suppressions"][0]["kind"], "external"
                )
                self.assertTrue(result["properties"]["allowlisted"])

    def test_write_sarif_report_is_valid_json(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            target = root / "out" / "report.sarif"
            write_sarif_report(self._report(root), target)
            parsed = json.loads(target.read_text(encoding="utf-8"))
            self.assertEqual(parsed["version"], "2.1.0")


class CliTests(unittest.TestCase):
    def test_parser_defaults_preserve_exit_zero_behavior(self):
        args = make_parser().parse_args(["--root", "."])
        self.assertEqual(args.fail_on, "none")
        self.assertFalse(args.sarif)
        self.assertIsNone(args.allowlist)

    def test_fail_on_medium_exits_1_and_still_writes_reports(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "shell.php").write_text(SUSPICIOUS, encoding="utf-8")
            out = root / "reports" / "scan"
            code, output = run_cli(
                [
                    "--root", str(root),
                    "--out", str(out),
                    "--sarif",
                    "--fail-on", "medium",
                ]
            )
            self.assertEqual(code, 1)
            self.assertIn("Fail-on threshold met", output)
            self.assertTrue(out.with_suffix(".json").exists())
            self.assertTrue(out.with_suffix(".txt").exists())
            self.assertTrue(out.with_suffix(".html").exists())
            sarif = json.loads(
                out.with_suffix(".sarif").read_text(encoding="utf-8")
            )
            self.assertEqual(sarif["version"], "2.1.0")

    def test_default_fail_on_none_exits_0_with_findings(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "shell.php").write_text(SUSPICIOUS, encoding="utf-8")
            code, _ = run_cli(
                ["--root", str(root), "--out", str(root / "scan")]
            )
            self.assertEqual(code, 0)

    def test_clean_recent_file_exits_0_even_with_fail_on_low(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "index.php").write_text(CLEAN, encoding="utf-8")
            code, output = run_cli(
                [
                    "--root", str(root),
                    "--out", str(root / "scan"),
                    "--fail-on", "low",
                ]
            )
            self.assertEqual(code, 0)
            self.assertIn("Files with indicators:  0", output)

    def test_allowlist_prevents_fail_on(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "known.php").write_text(SUSPICIOUS, encoding="utf-8")
            allowlist = root / "allowlist.txt"
            allowlist.write_text("# reviewed\nknown.php\n", encoding="utf-8")
            code, output = run_cli(
                [
                    "--root", str(root),
                    "--out", str(root / "scan"),
                    "--allowlist", str(allowlist),
                    "--fail-on", "low",
                ]
            )
            self.assertEqual(code, 0)
            self.assertIn("Allowlisted files:      1", output)
            report = json.loads(
                (root / "scan.json").read_text(encoding="utf-8")
            )
            self.assertEqual(report["summary"]["files_with_indicators"], 0)

    def test_invalid_allowlist_is_a_cli_error(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "index.php").write_text(CLEAN, encoding="utf-8")
            allowlist = root / "allowlist.txt"
            allowlist.write_text("sha256:nope\n", encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                with self.assertRaises(SystemExit) as ctx:
                    main(
                        [
                            "--root", str(root),
                            "--allowlist", str(allowlist),
                        ]
                    )
            self.assertEqual(ctx.exception.code, 2)

    def test_fail_on_triggered_thresholds(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "shell.php").write_text(SUSPICIOUS, encoding="utf-8")
            results = scan_directory(root)
            self.assertFalse(fail_on_triggered(results, "none"))
            self.assertTrue(fail_on_triggered(results, "low"))
            self.assertTrue(fail_on_triggered(results, "medium"))


class PackagingTests(unittest.TestCase):
    def test_pyproject_metadata_and_entry_point(self):
        text = (REPO_ROOT / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn('name = "shellhunt-pro"', text)
        self.assertIn('requires-python = ">=3.10"', text)
        self.assertIn('shellhunt = "shellhunt.cli:main"', text)
        self.assertIn("PySide6>=6.7,<7", text)
        self.assertIn(
            'version = {attr = "shellhunt._version.__version__"}', text
        )


if __name__ == "__main__":
    unittest.main()
