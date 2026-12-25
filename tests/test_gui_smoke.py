import os
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

try:
    from PySide6.QtWidgets import QApplication
    from shellhunt_gui import APP_VERSION, ShellHuntWindow
except ImportError as exc:
    raise unittest.SkipTest(f"GUI dependency unavailable: {exc}")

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
        self.assertTrue(window.motion_button.isChecked())
        self.assertEqual(window.accent_selector.count(), 3)
        self.assertTrue(window.dashboard_nav.isChecked())
        self.assertTrue(window.nav_group.exclusive())
        self.assertEqual(window.card_low.value.text(), "0")
        self.assertEqual(set(window.risk_bars), {"High", "Medium", "Low"})
        self.assertEqual(len(window.category_bars), 3)
        window.risk_donut.set_counts({"High": 2, "Medium": 3, "Low": 5})
        self.assertEqual(sum(window.risk_donut.counts.values()), 10)
        window.close()

if __name__ == "__main__":
    unittest.main()
