"""Run the Cisco scanners against fixed, reviewed fixtures (Linux, no sockets)."""
import argparse
import ctypes
import errno
import json
import os
from importlib import metadata
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
CONTROLS = ROOT / 'assets/intake/controls'
SKILL = 'orbit-esim-readiness-control'
TOOLS = 'orbit-esim-tools.json'
BOM_FIXTURE = 'orbit_esim_mcp.py'


def block_sockets():
    """Deny creating sockets in this process and its children, fail closed."""
    seccomp = ctypes.CDLL('libseccomp.so.2')
    seccomp.seccomp_init.argtypes = [ctypes.c_uint32]
    seccomp.seccomp_init.restype = ctypes.c_void_p
    seccomp.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
    seccomp.seccomp_rule_add.argtypes = [ctypes.c_void_p, ctypes.c_uint32,
                                        ctypes.c_int, ctypes.c_uint]
    seccomp.seccomp_load.argtypes = [ctypes.c_void_p]
    seccomp.seccomp_release.argtypes = [ctypes.c_void_p]
    ctx = seccomp.seccomp_init(0x7FFF0000)  # SCMP_ACT_ALLOW
    if not ctx:
        raise RuntimeError('seccomp_init failed')
    try:
        for name in (b'socket', b'io_uring_setup'):
            call = seccomp.seccomp_syscall_resolve_name(name)
            if call < 0 or seccomp.seccomp_rule_add(ctx, 0x00050000 | errno.EPERM, call, 0):
                raise RuntimeError(f'Cannot add seccomp rule for {name!r}')
        if seccomp.seccomp_load(ctx):
            raise RuntimeError('Cannot load seccomp filter')
    finally:
        seccomp.seccomp_release(ctx)
    for family in (socket.AF_INET, socket.AF_INET6, socket.AF_UNIX):
        try:
            with socket.socket(family):
                raise RuntimeError(f'Socket was not blocked: {family.name}')
        except OSError as exc:
            if exc.errno != errno.EPERM:
                raise


def run(out, work, env, label, args):
    executable = sys.executable if args[0] == 'python' else Path(sys.executable).parent / args[0]
    cmd = [str(executable), *args[1:]]
    log = out / f'{label}.stderr.txt'
    with log.open('xb') as stderr:
        completed = subprocess.run(cmd, cwd=work, env=env, stdin=subprocess.DEVNULL,
                                   stdout=subprocess.PIPE, stderr=stderr, timeout=90)
    (out / f'{label}.stdout.txt').write_bytes(completed.stdout)
    return {'command': args, 'exit_code': completed.returncode}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='new directory for run evidence')
    out = parser.parse_args().output.resolve()
    dependencies = Path(__file__).with_name('scanners-requirements.txt').read_text().splitlines()
    versions = {}
    for pin in dependencies:
        name, expected = pin.split('==')
        actual = metadata.version(name)
        if actual != expected:
            raise RuntimeError(f'{name}: expected {expected}, found {actual}')
        versions[name] = actual

    out.mkdir(mode=0o700)
    block_sockets()
    with tempfile.TemporaryDirectory(prefix='orbit-scanners-') as tmp:
        work = Path(tmp)
        env = {'PATH': '/usr/bin:/bin', 'HOME': tmp, 'TMPDIR': tmp,
               'LC_ALL': 'C.UTF-8', 'LITELLM_LOCAL_MODEL_COST_MAP': 'True',
               'OPENBLAS_NUM_THREADS': '1'}
        # Copy exactly the reviewed inputs, not an artifact tree or MCP config.
        (work / SKILL).mkdir()
        shutil.copyfile(CONTROLS / SKILL / 'SKILL.md', work / SKILL / 'SKILL.md')
        shutil.copyfile(CONTROLS / TOOLS, work / TOOLS)
        shutil.copyfile(ROOT / 'assets/ai' / BOM_FIXTURE, work / BOM_FIXTURE)
        adapter = Path(__file__).with_name('scanners_aibom.py')
        shutil.copyfile(adapter, work / adapter.name)
        jobs = {
            'skill': ['skill-scanner', 'scan', SKILL, '--format', 'json'],
            'mcp': ['mcp-scanner', '--analyzers', 'yara', '--format', 'raw',
                    '--server-url', 'https://offline.invalid/', 'static', '--tools', TOOLS],
            'aibom': ['python', '-I', adapter.name],
        }
        results = {label: run(out, work, env, label, cmd) for label, cmd in jobs.items()}
    (out / 'versions.json').write_text(json.dumps({
        'python': sys.version.split()[0], 'packages': versions,
        'network_guard': 'seccomp; IPv4, IPv6 and Unix socket creation checked',
        'runs': results,
    }, indent=2) + '\n')
    for label, result in results.items():
        if result['exit_code']:
            raise RuntimeError(f'{label} exited {result["exit_code"]}; see logs in {out}')
        raw = (out / f'{label}.stdout.txt').read_bytes()
        report = json.loads(raw)
        if label == 'skill' and report['skill_name'] != SKILL:
            raise ValueError('Missing expected skill result')
        if label == 'mcp':
            rows = report['scan_results']
            if (report['requested_analyzers'] != ['yara'] or len(rows) != 1
                    or rows[0]['status'] != 'completed'
                    or rows[0]['tool_name'] != 'orbit_esim_readiness'
                    or 'yara_analyzer' not in rows[0]['findings']):
                raise ValueError('Incomplete MCP YARA result')
        if label == 'aibom' and not report['components']:
            raise ValueError('AI BOM detector returned no components')
        (out / f'{label}.stdout.txt').rename(out / f'{label}.json')
    print(f'Scanner reports: {out}')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, RuntimeError, metadata.PackageNotFoundError,
            subprocess.TimeoutExpired) as exc:
        sys.exit(str(exc))
