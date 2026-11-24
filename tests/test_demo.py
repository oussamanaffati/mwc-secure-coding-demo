import subprocess
import sys
import unittest
from pathlib import Path

from demo import scan_source
from orbit import enrich

ROOT = Path(__file__).resolve().parents[1]


def run(*args):
    return subprocess.run([sys.executable, str(ROOT / 'demo.py'), *args],
                          cwd=ROOT.parent, capture_output=True, text=True, timeout=10)


class DemoTests(unittest.TestCase):
    def test_unknown_and_ineligible_remain_distinct(self):
        self.assertEqual(enrich('new-device', 'travel')['readiness'], 'unknown')
        self.assertEqual(enrich('orbit-b', 'travel')['readiness'], 'ineligible')

    def test_static_shape_gate_without_executing_source(self):
        self.assertEqual(scan_source('def enrich(): return {"readiness": "unknown", "next_step": "support"}'), [])
        self.assertTrue(scan_source('def enrich(): return {}'))

    def test_explicit_approval_changes_gate_exit_status(self):
        self.assertEqual(run('build', '--gate', 'baseline').returncode, 0)
        p = run('build', '--gate', 'baseline', '--accept-staging-rule')
        self.assertEqual(p.returncode, 1)
        self.assertIn('ORBIT-ESIM-002', p.stdout)
        self.assertEqual(run('build', '--gate', 'release', '--accept-staging-rule').returncode, 0)

    def test_mobile_enrichment(self):
        p = run('intro')
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('"readiness": "ready"', p.stdout)

    def test_gate_rejects_policy_metadata(self):
        p = run('pr', '--gate', 'draft')
        self.assertEqual(p.returncode, 1, p.stderr)
        self.assertIn('BLOCK', p.stdout)

    def test_gate_accepts_release(self):
        p = run('pr', '--gate', 'release')
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('PASS', p.stdout)

    def test_harness_finds_environment_mismatch_and_fix(self):
        p = run('test')
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('BASELINE FAIL', p.stdout)
        self.assertIn('RELEASE PASS', p.stdout)

    def test_feedback_shifts_gate_left(self):
        p = run('feedback')
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('ORBIT-ESIM-002', p.stdout)
        self.assertIn('NEXT BUILD BLOCK', p.stdout)

    def test_output_rehearsal_repeatable(self):
        a, b = run('all'), run('all')
        self.assertEqual(a.returncode, 0, a.stderr)
        self.assertEqual(a.stdout, b.stdout)
        self.assertEqual(a.stdout.count('\n  $'), 8)

    def test_default_inventory_is_declared_not_product_output(self):
        p = run('intake')
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn('SIMULATED', p.stdout)
        self.assertIn('DECLARED INVENTORY', p.stdout)
