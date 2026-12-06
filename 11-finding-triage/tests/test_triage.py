"""Tests for the Trivy JSON triage queue parser."""
import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "triage.py"
spec = importlib.util.spec_from_file_location("triage", SCRIPT)
triage = importlib.util.module_from_spec(spec)
spec.loader.exec_module(triage)


class TriageTests(unittest.TestCase):
    def test_empty_results(self):
        self.assertEqual(triage.rows_from_report({"Results": []}), [])
        self.assertEqual(triage.rows_from_report({}), [])

    def test_severity_order_and_dedupe(self):
        result = {"Results": [{"Target": "image", "Vulnerabilities": [
            {"VulnerabilityID": "CVE-B", "PkgName": "lib2", "Severity": "LOW"},
            {"VulnerabilityID": "CVE-A", "PkgName": "lib1", "Severity": "HIGH"},
            {"VulnerabilityID": "CVE-A", "PkgName": "lib1", "Severity": "HIGH"},
        ]}]}
        rows = triage.rows_from_report(result)
        self.assertEqual(len(rows), 2)
        self.assertEqual([r["severity"] for r in rows], ["HIGH", "LOW"])
        self.assertEqual(rows[0]["decision"], "review")
        self.assertEqual(rows[0]["owner"], "")

    def test_missing_fields(self):
        rows = triage.rows_from_report({"Results": [{"Vulnerabilities": [{}]}]})
        self.assertEqual(rows[0]["target"], "unknown")
        self.assertEqual(rows[0]["severity"], "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
