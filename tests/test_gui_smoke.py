import os
import unittest
from datetime import datetime

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

try:
    from PySide6.QtWidgets import QApplication
    from shellhunt.scanner import FileResult, Finding
    from shellhunt_gui import (
        APP_VERSION, ShellHuntWindow, format_count, make_brand_pixmap, share_text,
    )
except ImportError as exc:
    raise unittest.SkipTest(f"GUI dependency unavailable: {exc}")


def _result(path, score, risk):
    findings = [Finding("code_evaluation", "eval", 3, "eval(")] if score else []
    return FileResult(path, 100, "2026-12-25T00:00:00+00:00", "ab" * 32, score, risk, findings)


class GuiStartupSmokeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_main_window_constructs(self):
        window = ShellHuntWindow()
        self.assertIn(APP_VERSION, window.windowTitle())
        self.assertEqual(window.pages.count(), 4)
        self.assertIsNotNone(window.brand_mark)
        self.assertIsNotNone(window.risk_trend)
        self.assertIsNotNone(window.risk_donut)
        self.assertEqual(len(window.recent_activity_labels), 4)
        self.assertEqual(window.custom_rules_nav.text(), "⬡   Custom Rules")
        self.assertEqual(window.help_nav.text(), "ⓘ   Help && About")
        self.assertTrue(window.motion_button.isChecked())
        self.assertEqual(window.accent_selector.count(), 3)
        self.assertTrue(window.dashboard_nav.isChecked())
        self.assertTrue(window.nav_group.exclusive())
        self.assertEqual(window.card_low.value.text(), "0")
        self.assertEqual(window.card_scanned.sublabel.text(), "No scan yet")
        self.assertFalse(window.findings_badge.isVisible())
        self.assertIn("No scan yet", window.system_title.text())
        self.assertIn("Last scan: —", window.dashboard_status.text())
        self.assertIn("Ready for Scan", window.ready_label.text())
        window.risk_donut.set_counts({"High": 2, "Medium": 3, "Low": 5})
        self.assertEqual(sum(window.risk_donut.counts.values()), 10)
        window.close()

    def test_refresh_summary_uses_real_counts(self):
        window = ShellHuntWindow()
        window.results = [
            _result("a.php", 80, "High"), _result("b.php", 40, "Medium"),
            _result("c.php", 10, "Low"), _result("clean.php", 0, "Low"),
        ]
        window.last_scan_at = datetime(2026, 12, 25, 14, 45)
        window.refresh_summary()
        self.assertEqual(window.card_scanned.value.text(), "4")
        self.assertEqual(window.card_flagged.value.text(), "3")
        self.assertEqual(window.card_flagged.sublabel.text(), "75.0% of scanned files")
        self.assertEqual(window.card_high.value.text(), "1")
        self.assertEqual(window.findings_badge.text(), "3")
        self.assertIn("Review High findings", window.system_title.text())
        self.assertIn("02:45 PM", window.dashboard_status.text())
        self.assertNotIn("Secure", window.system_title.text())
        window.close()

    def test_clean_scan_wording_and_badge_hidden(self):
        window = ShellHuntWindow()
        window.results = [_result("clean.php", 0, "Low")]
        window.last_scan_at = datetime(2026, 12, 25, 9, 5)
        window.refresh_summary()
        self.assertIn("No indicators found", window.system_title.text())
        self.assertFalse(window.findings_badge.isVisible())
        window.close()

    def test_formatting_helpers(self):
        self.assertEqual(format_count(12547), "12,547")
        self.assertEqual(format_count(0), "0")
        self.assertEqual(share_text(1, 4), "25.0% of scanned files")
        self.assertEqual(share_text(0, 0), "No scan yet")

    def test_overview_quick_scan_and_empty_report(self):
        window = ShellHuntWindow()
        self.assertIn("Start Scan", window.quick_scan_button.text())
        self.assertFalse(window.quick_stop_button.isEnabled())
        self.assertIn("No folder selected", window.quick_path.text())
        self.assertIn("Run a scan to generate the full report", window.report_verdict.text())
        self.assertEqual(window.report_stats["scanned"].text(), "—")
        self.assertEqual(window.report_table.rowCount(), 0)
        window._sync_scan_controls(scanning=True)
        self.assertFalse(window.quick_scan_button.isEnabled())
        self.assertFalse(window.scan_button.isEnabled())
        self.assertTrue(window.quick_stop_button.isEnabled())
        self.assertTrue(window.stop_button.isEnabled())
        window._sync_scan_controls(scanning=False)
        self.assertTrue(window.quick_scan_button.isEnabled())
        window.close()

    def test_scan_report_populates_full_result(self):
        from pathlib import Path
        window = ShellHuntWindow()
        window.results = [
            _result("uploads/a.php", 80, "High"), _result("b.php", 40, "Medium"),
            _result("c.php", 10, "Low"), _result("clean.php", 0, "Low"),
        ]
        window.scan_root = Path("lab_webroot")
        window.scan_started_at = datetime(2026, 12, 25, 14, 44)
        window.last_scan_at = datetime(2026, 12, 25, 14, 45)
        window.scan_duration_s = 1.25
        window.refresh_summary()
        self.assertIn("High-risk findings require immediate review", window.report_verdict.text())
        self.assertEqual(window.report_stats["scanned"].text(), "4")
        self.assertEqual(window.report_stats["clean"].text(), "1 (25%)")
        self.assertEqual(window.report_stats["flagged"].text(), "3 (75%)")
        self.assertEqual(window.report_stats["indicators"].text(), "3")
        self.assertEqual(window.report_stats["highest"].text(), "80/100")
        self.assertEqual(window.report_stats["average"].text(), "43.3/100")
        self.assertEqual(window.report_stats["duration"].text(), "1.2s")
        self.assertEqual(window.report_stats["rules"].text(), "Default")
        self.assertEqual(window.report_table.rowCount(), 3)
        self.assertEqual(window.report_table.item(0, 0).text(), "uploads/a.php")
        window.populate_table()
        window._open_report_finding(0, 0)
        self.assertEqual(window.pages.currentIndex(), 2)
        window.close()

    def test_brand_pixmap_and_window_icon(self):
        pixmap = make_brand_pixmap(64)
        self.assertFalse(pixmap.isNull())
        self.assertEqual((pixmap.width(), pixmap.height()), (64, 64))
        window = ShellHuntWindow()
        self.assertFalse(window.windowIcon().isNull())
        window.close()


if __name__ == "__main__":
    unittest.main()
