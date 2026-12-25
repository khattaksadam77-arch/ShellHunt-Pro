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
        self.assertEqual(window.pages.count(), 4)\n        self.assertIsNotNone(window.brand_mark)\n        self.assertIsNotNone(window.risk_trend)\n        self.assertTrue(window.motion_button.isChecked())\n        self.assertEqual(window.accent_selector.count(), 3)
        self.assertTrue(window.dashboard_nav.isChecked())
        self.assertTrue(window.nav_group.exclusive())
        self.assertEqual(window.card_low.value.text(), "0")
        self.assertEqual(set(window.risk_bars), {"High", "Medium", "Low"})
        self.assertEqual(len(window.category_bars), 3)
        window.close()

if __name__ == "__main__":
    unittest.main()
