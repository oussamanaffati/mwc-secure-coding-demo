"""Integration smoke test; run with the scanner venv's Python."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RUNNER = Path(__file__).with_name('scanners.py').resolve()


class ScannerLane(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = cls.enterClassContext(tempfile.TemporaryDirectory())
        cls.out = Path(tmp) / 'evidence'
        result = subprocess.run(
            [sys.executable, '-I', str(RUNNER), str(cls.out)], cwd=tmp,
            capture_output=True, text=True, timeout=300,
        )
        if result.returncode:
            raise RuntimeError(result.stdout + result.stderr)

    def report(self, name):
        return json.loads((self.out / f'{name}.json').read_text())

    def test_offline_skill_control_records_informational_finding(self):
        skill = self.report('skill')
        self.assertEqual(skill['skill_name'], 'orbit-esim-readiness-control')
        self.assertTrue(skill['is_safe'])
        self.assertEqual([(f['rule_id'], f['severity']) for f in skill['findings']],
                         [('MANIFEST_MISSING_LICENSE', 'INFO')])

    def test_static_mcp_control_completes_yara_scan(self):
        report = self.report('mcp')
        self.assertEqual(report['requested_analyzers'], ['yara'])
        self.assertEqual(len(report['scan_results']), 1)
        row = report['scan_results'][0]
        self.assertEqual(row['tool_name'], 'orbit_esim_readiness')
        self.assertEqual(row['status'], 'completed')
        self.assertEqual(row['findings']['yara_analyzer']['total_findings'], 0)
        self.assertTrue(row['is_safe'])

    def test_aibom_detector_inventories_the_constant_tool(self):
        bom = self.report('aibom')
        self.assertEqual(bom['mode'], 'deterministic_detector_only')
        self.assertEqual({(c['type'], c['name']) for c in bom['components']},
                         {('mcp_server', 'orbit-esim-control'),
                          ('tool', 'orbit_esim_readiness')})


if __name__ == '__main__':
    unittest.main()
