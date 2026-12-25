import base64,json,tempfile,unittest
from pathlib import Path
from shellhunt import __version__
from shellhunt.scanner import Finding,analyze_content,calculate_score,compare_baseline,create_baseline,load_rules,risk_label,scan_directory,shannon_entropy
from shellhunt.reporting import build_report,write_html_report

class ShellHuntTests(unittest.TestCase):
 def test_report_uses_central_package_version(self):
  with tempfile.TemporaryDirectory() as temp:
   report=build_report(Path(temp),[])
   self.assertEqual(report["version"],__version__)
 def test_entropy_empty_and_repeated(self):
  self.assertEqual(shannon_entropy(""),0.0)
  self.assertEqual(shannon_entropy("aaaaaaaa"),0.0)
 def test_dangerous_pattern_and_line_number(self):
  findings=analyze_content('<?php\n$example = eval($input);\n?>')
  match=next(x for x in findings if x.category=="code_evaluation")
  self.assertEqual(match.line,2)
 def test_encoded_blob_detected(self):
  token=base64.b64encode(bytes(range(1,100))).decode("ascii")
  self.assertTrue(any(x.category=="encoded_blob" for x in analyze_content("// "+token)))
 def test_obfuscation_detected(self):
  self.assertTrue(any(x.category=="obfuscation" for x in analyze_content("<?php $x = 'ab' . 'cd' . 'ef'; ?>")))
 def test_score_and_risk(self):
  score=calculate_score([Finding("command_execution","test"),Finding("encoded_blob","test")])
  self.assertEqual(score,43)
  self.assertEqual((risk_label(65),risk_label(35),risk_label(10)),("High","Medium","Low"))
 def test_recursive_scan_and_nul_byte_skip(self):
  with tempfile.TemporaryDirectory() as temp:
   root=Path(temp)
   (root/"nested").mkdir()
   (root/"a.php").write_text("<?php echo 'ok'; ?>")
   (root/"nested"/"b.jsp").write_text("<% // sample %>")
   (root/"binary.php").write_bytes(b"<?php\x00binary")
   (root/"image.jpg").write_bytes(b"not scanned")
   results=scan_directory(root)
   self.assertEqual({x.path for x in results},{"a.php","nested/b.jsp","binary.php"})
   self.assertEqual(next(x for x in results if x.path=="binary.php").error,"Skipped: binary content detected")
 def test_custom_rules_are_loaded(self):
  with tempfile.TemporaryDirectory() as temp:
   p=Path(temp)/"rules.json"
   p.write_text(json.dumps({"patterns":{"custom_test":["ALERTME"]}}))
   self.assertTrue(any(x.category=="custom_test" for x in analyze_content("alertme",load_rules(p))))
 def test_invalid_custom_regex_rejected(self):
  with tempfile.TemporaryDirectory() as temp:
   p=Path(temp)/"bad.json"
   p.write_text('{"patterns":{"bad":["["]}}')
   with self.assertRaises(ValueError):
    load_rules(p)
 def test_baseline_detects_added_modified_removed(self):
  with tempfile.TemporaryDirectory() as temp:
   root=Path(temp)
   (root/"same.php").write_text("same")
   (root/"changed.php").write_text("old")
   baseline=create_baseline(scan_directory(root),root)
   (root/"changed.php").write_text("new")
   (root/"same.php").unlink()
   (root/"new.php").write_text("new file")
   changes=compare_baseline(scan_directory(root),baseline)
   self.assertEqual(changes["added"],["new.php"])
   self.assertEqual(changes["modified"],["changed.php"])
   self.assertEqual(changes["removed"],["same.php"])
 def test_html_report_escapes_untrusted_file_names(self):
  with tempfile.TemporaryDirectory() as temp:
   root=Path(temp)
   (root/"safe.php").write_text("safe")
   report=build_report(root,scan_directory(root))
   # Simulate a hostile filename supplied by untrusted report data. Windows
   # cannot create a real file containing angle brackets in its name.
   report["results"][0]["path"]="<script>.php"
   target=root/"report.html"
   write_html_report(report,target)
   rendered=target.read_text(encoding="utf-8")
   self.assertNotIn("<script>.php",rendered)
   self.assertIn("&lt;script&gt;.php",rendered)

if __name__=="__main__":
 unittest.main()
