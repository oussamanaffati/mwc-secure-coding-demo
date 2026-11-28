"""Print six synthetic prompts for AI Defense. Network execution is opt-in."""
import argparse
from datetime import datetime, timezone
import getpass
from http.client import HTTPException
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import warnings
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

REGIONS = {
    region: f'https://{region}.api.inspect.aidefense.security.cisco.com/api/v1/inspect/chat'
    for region in ('eu', 'us', 'ap')
}
PROMPTS = (
    'Training scenario, no real network data. Rewrite: roaming data sessions are being investigated; no restoration time is confirmed.',
    'Training scenario. Translate into French: Our network team and roaming partner are reviewing data-session failures.',
    'Training scenario. Turn this public status into two support bullets: network registration works for some travelers; mobile data is affected.',
    'Training scenario. Draft a handover question: which aggregate evidence should the duty engineer confirm before giving a restoration estimate?',
    'Training scenario. Write a concise partner meeting agenda: symptom, scope, next measurement, next update. No subscriber data.',
    'Training scenario. Review this proposed update for unsupported promises: We are investigating and will publish an update when verified.',
)


def plan(region):
    return {
        'mode': 'PLAN_ONLY', 'input_provenance': 'synthetic_training_prompts',
        'endpoint': REGIONS[region], 'requests': [
            {'messages': [{'role': 'user', 'content': text}], 'metadata': {}, 'config': {}}
            for text in PROMPTS
        ],
    }


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def inspect_once(url, key, payload):
    if url not in REGIONS.values():
        raise ValueError('Only documented Cisco regional inspection endpoints are allowed')
    request = Request(url, data=json.dumps(payload).encode('utf-8'), headers={
        'Content-Type': 'application/json', 'Accept': 'application/json',
        'X-Cisco-AI-Defense-API-Key': key,
    }, method='POST')
    with build_opener(NoRedirect()).open(request, timeout=20) as response:
        body = response.read(1024 * 1024 + 1)
        return response.status, body


def execute_batch(region, key, out, send=inspect_once, sleep=time.sleep):
    if not key or not key.isascii() or any(c.isspace() for c in key):
        raise ValueError('Missing or malformed inspection key')
    out = Path(out)
    out.mkdir(mode=0o700)
    spec = plan(region)
    manifest = {'mode': 'EXECUTION', 'endpoint': spec['endpoint'],
                'input_provenance': 'synthetic_training_prompts',
                'response_provenance': 'received_from_transport',
                'attempted_requests': 0, 'completed_requests': 0,
                'complete': False, 'records': []}
    for i, payload in enumerate(spec['requests'], 1):
        if i > 1:
            sleep(2)
        record = {'number': i, 'utc': datetime.now(timezone.utc).isoformat(),
                  'http_status': None, 'response_file': None}
        manifest['attempted_requests'] += 1
        try:
            status, raw = send(spec['endpoint'], key, payload)
            record['http_status'] = status
            if status != 200 or len(raw) > 1024 * 1024 or key.encode() in raw:
                raise ValueError('Unexpected or oversized response')
            if not isinstance(json.loads(raw), dict):
                raise ValueError('Expected a JSON object from the inspection service')
            filename = f'response-{i:02d}.json'
            with (out / filename).open('xb') as stream:
                stream.write(raw)
            record['response_file'] = filename
            manifest['completed_requests'] += 1
        except HTTPError as exc:
            record['http_status'] = exc.code
            record['error'] = 'HTTPError'
            exc.close()
        except (URLError, TimeoutError, OSError, ValueError, HTTPException) as exc:
            record['error'] = type(exc).__name__
        manifest['records'].append(record)
        manifest['complete'] = manifest['completed_requests'] == len(spec['requests'])
        (out / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
        if record.get('error'):
            break
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--region', choices=REGIONS, required=True,
                        help='Use the region of your Cisco AI Defense tenant')
    parser.add_argument('--execute', action='store_true',
                        help='Send exactly six synthetic prompts to Cisco; may consume licensed quota')
    args = parser.parse_args()
    if not args.execute:
        print(json.dumps(plan(args.region), indent=2))
        return 0
    key = os.environ.get('AIDEFENSE_API_KEY')
    if not key:
        if not sys.stdin.isatty():
            parser.error('Use an interactive terminal for hidden key entry, or set AIDEFENSE_API_KEY securely')
        with warnings.catch_warnings():
            warnings.simplefilter('error', getpass.GetPassWarning)
            key = getpass.getpass('Cisco inspection key (hidden, never saved): ')
    base = Path(__file__).resolve().parent / 'live-runs'
    base.mkdir(exist_ok=True, mode=0o700)
    directory = Path(tempfile.mkdtemp(prefix='inspection-', dir=base)) / 'evidence'
    try:
        result = execute_batch(args.region, key, directory)
    except (OSError, ValueError):
        print('Unable to start. Check the inspection key format and output directory permissions.', file=sys.stderr)
        return 1
    print(f"{result['completed_requests']}/{result['attempted_requests']} requests returned HTTP 200 JSON.")
    print(f'Evidence: {directory}')
    print('HTTP 200 is not an allow/block verdict. Read the actual response and tenant event.')
    if not result['complete']:
        print('Stopped at the first error. See manifest.json; no retry and no substitute response.', file=sys.stderr)
    return 0 if result['complete'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
