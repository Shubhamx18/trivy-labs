import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from compare import counts


class ReportTests(unittest.TestCase):
    def test_failed_only(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'report.json'
            path.write_text(json.dumps({'Results': [{'Misconfigurations': [
                {'Severity': 'HIGH', 'Status': 'FAIL'},
                {'Severity': 'HIGH', 'Status': 'PASS'}]}]}))
            self.assertEqual(counts(path), {'HIGH': 1})

    def test_empty(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'report.json'
            path.write_text('{"Results": null}')
            self.assertFalse(counts(path))


if __name__ == '__main__':
    unittest.main()
