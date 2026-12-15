import tempfile
import unittest
from pathlib import Path

from shellhunt.scanner import scan_directory


class ScanProgressTests(unittest.TestCase):
    def test_progress_reports_supported_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "one.php").write_text("<?php echo 'hello';", encoding="utf-8")
            (root / "ignore.txt").write_text("not scanned", encoding="utf-8")
            updates = []
            results = scan_directory(root, recent_days=0, progress_callback=lambda done, total, name: updates.append((done, total, name)))
            self.assertEqual([item.path for item in results], ["one.php"])
            self.assertEqual(updates[0], (1, 1, "one.php"))
            self.assertEqual(updates[-1], (1, 1, "Complete"))

    def test_scan_can_be_cancelled_before_first_file(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "one.php").write_text("<?php echo 'hello';", encoding="utf-8")
            results = scan_directory(root, cancel_check=lambda: True)
            self.assertEqual(results, [])


if __name__ == "__main__":
    unittest.main()
