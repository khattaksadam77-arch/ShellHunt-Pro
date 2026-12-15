import unittest
from shellhunt.scanner import analyze_content, calculate_score, load_rules

class WebShellDetectionV22Tests(unittest.TestCase):
    def test_payload_decoding_indicators(self):
        findings = analyze_content("<?php $payload = base64_decode($data); $code = gzinflate($payload);")
        categories = {item.category for item in findings}
        self.assertIn("payload_decoding", categories)

    def test_request_input_and_dynamic_include_indicators(self):
        findings = analyze_content("<?php $file = $_GET['page']; include($file);")
        categories = {item.category for item in findings}
        self.assertIn("request_input", categories)
        self.assertIn("dynamic_include", categories)

    def test_remote_fetch_indicators(self):
        findings = analyze_content("$body = file_get_contents('https://example.invalid/payload');")
        self.assertIn("remote_fetch", {item.category for item in findings})

    def test_bundled_rules_include_new_weights(self):
        rules = load_rules()
        for category in ("payload_decoding", "remote_fetch", "request_input", "dynamic_include"):
            self.assertIn(category, rules["patterns"])
            self.assertIn(category, rules["weights"])

if __name__ == "__main__":
    unittest.main()
