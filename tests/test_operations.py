import importlib.util
import io
from http.client import HTTPResponse
import unittest
import json
import os
import subprocess
import sys
import tempfile
from email.message import Message
from urllib.error import HTTPError
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / 'commercial' / 'operations'


def load(name):
    path = BASE / (name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise AssertionError('Missing module spec')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class OperationsTests(unittest.TestCase):
    def test_truncated_chunked_response_is_recorded_without_retry(self):
        module = load('aidefense_traffic')
        calls = []
        class TruncatedSocket:
            def makefile(self, *_args, **_kwargs):
                return io.BytesIO(b'HTTP/1.1 200 OK\r\nTransfer-Encoding: chunked\r\n\r\n5\r\n{}')
        def transport(url, key, payload):
            calls.append(url)
            response = HTTPResponse(TruncatedSocket())  # type: ignore[arg-type] -- in-memory HTTP parser fixture
            response.begin()
            return response.status, response.read()
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / 'run'
            result = module.execute_batch('eu', 'unit-test-placeholder', out,
                                          send=transport, sleep=lambda _: None)
            self.assertFalse(result['complete'])
            self.assertEqual(result['completed_requests'], 0)
            self.assertEqual(result['attempted_requests'], 1)
            self.assertEqual(result['records'][0]['error'], 'IncompleteRead')
            self.assertEqual(len(calls), 1)
            self.assertEqual(json.loads((out / 'manifest.json').read_text()), result)
            self.assertEqual(list(out.glob('response-*.json')), [])

    def test_generated_page_matches_template_and_data(self):
        module = load('build')
        self.assertEqual((BASE / 'OPEN-ME.html').read_text(encoding='utf-8'), module.render())

    def test_inspection_rejects_redirects_and_unapproved_hosts(self):
        module = load('aidefense_traffic')
        self.assertIsNone(module.NoRedirect().redirect_request(None, None, 302, '', {}, 'https://example.org'))
        with self.assertRaises(ValueError):
            module.inspect_once('https://example.org', 'unit-test-placeholder', {})

    def test_invalid_responses_do_not_become_product_evidence(self):
        module = load('aidefense_traffic')
        for status, raw in [(200, b'not json'), (200, b'[]'), (503, b'{}'),
                            (200, b'{"echo":"unit-test-placeholder"}'),
                            (200, b' ' * (1024 * 1024 + 1))]:
            with self.subTest(status=status, size=len(raw)), tempfile.TemporaryDirectory() as d:
                out = Path(d) / 'run'
                result = module.execute_batch('eu', 'unit-test-placeholder', out,
                    send=lambda *_: (status, raw), sleep=lambda _: None)
                self.assertFalse(result['complete'])
                self.assertEqual(result['attempted_requests'], 1)
                self.assertEqual(list(out.glob('response-*.json')), [])

    def test_execute_without_key_is_fail_closed_in_noninteractive_terminal(self):
        env = dict(os.environ)
        env.pop('AIDEFENSE_API_KEY', None)
        result = subprocess.run([sys.executable, str(BASE / 'aidefense_traffic.py'),
                                 '--region', 'eu', '--execute'], env=env,
                                stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 2)
        self.assertIn('hidden key entry', result.stderr)

    def test_inspection_runner_saves_real_transport_result_without_inventing_verdict(self):
        module = load('aidefense_traffic')
        self.assertTrue(callable(getattr(module, 'execute_batch', None)), 'Batch executor is missing')
        calls = []
        raw = b'{"unit_test_fixture":true,"decision_not_supplied":true}'
        def transport(url, key, payload):
            calls.append((url, key, payload))
            return 200, raw
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / 'run'
            result = module.execute_batch('eu', 'unit-test-placeholder', out, send=transport, sleep=lambda _: None)
            self.assertTrue(result['complete'])
            self.assertEqual(result['completed_requests'], 6)
            self.assertEqual(len(calls), 6)
            self.assertEqual((out / 'response-01.json').read_bytes(), raw)
            self.assertNotIn('safe', json.dumps(result).lower())
            self.assertNotIn('unit-test-placeholder', (out / 'manifest.json').read_text())

    def test_inspection_runner_stops_on_auth_error(self):
        module = load('aidefense_traffic')
        self.assertTrue(callable(getattr(module, 'execute_batch', None)), 'Batch executor is missing')
        calls = []
        def transport(url, key, payload):
            calls.append(url)
            raise HTTPError(url, 401, 'Unauthorized', Message(), None)
        with tempfile.TemporaryDirectory() as d:
            result = module.execute_batch('eu', 'unit-test-placeholder', Path(d) / 'run',
                                          send=transport, sleep=lambda _: None)
            self.assertFalse(result['complete'])
            self.assertEqual(result['completed_requests'], 0)
            self.assertEqual(result['attempted_requests'], 1)
            self.assertEqual(result['records'][0]['http_status'], 401)
            self.assertEqual(len(calls), 1)

    def test_inspection_plan_is_bounded_and_offline_by_default(self):
        path = BASE / 'aidefense_traffic.py'
        self.assertTrue(path.is_file(), 'Inspection runner is missing')
        result = subprocess.run([sys.executable, str(path), '--region', 'eu'],
                                capture_output=True, text=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        plan = json.loads(result.stdout)
        self.assertEqual(plan['mode'], 'PLAN_ONLY')
        self.assertEqual(len(plan['requests']), 6)
        self.assertEqual(plan['endpoint'], 'https://eu.api.inspect.aidefense.security.cisco.com/api/v1/inspect/chat')
        self.assertTrue(all(p['config'] == {} for p in plan['requests']))
        bad = subprocess.run([sys.executable, str(path), '--region', 'not-cisco'],
                             capture_output=True, text=True, timeout=5)
        self.assertNotEqual(bad.returncode, 0)

    def test_operator_surface_embeds_only_synthetic_data_and_complete_prompts(self):
        module = load('build')
        self.assertTrue(callable(getattr(module, 'render', None)), 'Renderer is missing')
        html = module.render()
        self.assertIn('SYNTHETIC LAB', html)
        self.assertIn('ORBITDLPTEST2716', module.PROMPTS['internal'])
        self.assertNotIn('ORBITDLPTEST2716', module.PROMPTS['safe'])
        self.assertTrue(module.PROMPTS['internal'].startswith(module.PROMPTS['safe']))
        self.assertNotIn('__DATA__', html)
        self.assertNotIn('<script src=', html)
        self.assertNotIn('fetch(', html)

    def test_dataset_is_ordered_and_cannot_be_mistaken_for_cisco_output(self):
        self.assertTrue((BASE / 'build.py').is_file(), 'Dataset generator is missing')
        module = load('build')
        first, second = module.events(), module.events()
        self.assertEqual(first, second)
        self.assertEqual(len(first), 360)
        self.assertEqual(len({x['event_id'] for x in first}), len(first))
        self.assertEqual([x['offset_seconds'] for x in first], sorted(x['offset_seconds'] for x in first))
        self.assertTrue(all(x['synthetic'] and x['source'] == 'orbit-fixture' for x in first))
        self.assertTrue(all('cisco_verdict' not in x for x in first))

    def test_roster_jobs_match_activity(self):
        for row in load('build').events():
            if row['category'] == 'NOC':
                self.assertEqual(row['actor'], 'marc.noc')
            if row['category'] == 'SERVICE DESK':
                self.assertIn(row['actor'], ('lina.care', 'sara.b2b'))
