import unittest

from url_scanner import analyze_url


class AnalyzeURLTests(unittest.TestCase):
    def test_normalizes_domain_and_reports_no_obvious_indicators(self):
        result = analyze_url("example.com")

        self.assertEqual(result.normalized_url, "https://example.com")
        self.assertEqual(result.score, 0)
        self.assertEqual(result.level, "Low")

    def test_reports_multiple_suspicious_url_indicators(self):
        result = analyze_url("http://192.0.2.1/login/verify")

        self.assertEqual(result.level, "High")
        self.assertGreaterEqual(result.score, 5)
        self.assertTrue(result.indicators)

    def test_rejects_non_http_schemes_and_empty_input(self):
        for value in ("", "ftp://example.com"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                analyze_url(value)


if __name__ == "__main__":
    unittest.main()
