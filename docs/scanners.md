# Cisco scanner lane — Orbit Mobile eSIM readiness

**Proposal:** enrich a fictional self-care app with a read-only eSIM readiness card. The proposed agent may summarize a synthetic result, but should return `unknown` if no status is available. It does not activate eSIMs, change accounts, or need subscriber data. Scan the known benign controls; hold the unreviewed extension until a reviewer verifies its publisher, artifact digest, and requested permissions.

## Run it

From the repo root, on Linux with `libseccomp.so.2` and `uv` (verified on x86_64):

```bash
work=$(mktemp -d)
uv venv --python 3.12 "$work/venv"
uv pip install --python "$work/venv/bin/python" -r scripts/scanners-requirements.txt
"$work/venv/bin/python" -I scripts/scanners.py "$work/evidence"
"$work/venv/bin/python" -I scripts/scanners_test.py -v
```

Setup may download Python and PyPI packages; an already populated uv cache can be used with `--offline`. Direct package versions are pinned, not the full transitive graph. The run itself requires no credentials, keys, or network. The wrapper copies only named fixtures to a new temporary working directory, gives scanners a minimal environment and temporary home, and applies an inherited Linux seccomp filter that denies `socket` and `io_uring_setup`. It verifies IPv4, IPv6 and Unix socket denials before running the tools and does not fall back if the filter cannot be set. This is an egress guard for reviewed local software, **not** a filesystem sandbox for unknown artifacts. The output directory must not already exist.

## Recorded execution

Verified with `uv 0.13.5` and CPython `3.12.15`. All three invocations below exited `0`; their stderr files were empty. Commands and exact exit codes are in [versions.json](../assets/intake/scanners-evidence/versions.json).

| Tool | Command in staged directory | Actual result |
| --- | --- | --- |
| [Cisco Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner) `2.3.2` | `skill-scanner scan orbit-esim-readiness-control --format json` | [`skill.json`](../assets/intake/scanners-evidence/skill.json): `is_safe: true`, one `INFO` finding, `MANIFEST_MISSING_LICENSE`. This is a manifest advisory, not an attack detection. |
| [Cisco MCP Scanner](https://github.com/cisco-ai-defense/mcp-scanner) `4.8.7` | `mcp-scanner --analyzers yara --format raw --server-url https://offline.invalid/ static --tools orbit-esim-tools.json` | [`mcp.json`](../assets/intake/scanners-evidence/mcp.json): one completed tool result, YARA `SAFE`, zero findings. The reserved `.invalid` URL is a report label; the scanner reads only the saved `tools/list` fixture. |
| [Cisco AI BOM](https://github.com/cisco-ai-defense/aibom) `1.10.1` | `python -I scanners_aibom.py` | [`aibom.json`](../assets/intake/scanners-evidence/aibom.json): the installed package's `McpDetector` identified `orbit-esim-control` (`mcp_server`) and `orbit_esim_readiness` (`tool`) from a single source file. This JSON is an adapter projection of actual detector output, not the `cisco-aibom analyze` report. |

The two scanner JSON files are unmodified CLI stdout. The Skill Scanner report includes its original timestamp, timing and ephemeral fixture path. The three lane smoke tests and the repo's ten demo tests passed. A separate check called the benign FastMCP fixture function directly and confirmed its constant `ready` return; no server was started. The scanner lane reads the source file without importing it. The fixture aliases SDK v2's `MCPServer` to `FastMCP` because the pinned detector recognizes the older constructor spelling.

`cisco-aibom --help` ran after installation. The installed `cisco-aibom analyze` exited `1` without a model: `Error: --llm-model (or AIBOM_LLM_MODEL env var) is required.` The lane therefore uses only the deterministic MCP detector, with no external classification, model, uploads, or claim of full repository inventory. The Skill scan does not opt into LLM, Cisco AI Defense, VirusTotal or OSV; the MCP scan uses only YARA and does not cover live protocol or runtime behavior.

## Detection is not enforcement

- The scanner reports apply only to the reviewed controls in [`assets/intake/controls/`](../assets/intake/controls/). Exit zero means the wrapper obtained the expected reports; it does not approve a skill, server, or release.
- The [simulated intake record](../assets/intake/scanners-redacted-intake.json) contains no artifact, instructions, or endpoint. It was neither scanned nor loaded. Its `hold_for_manual_review` disposition is a proposed review decision, not a Cisco finding or a runtime block.
- Keep the scan lane separate from release enforcement. In an actual release process, verify provenance and permissions, require explicit approval for the pinned artifact, and enforce the tool allowlist and narrow response contract outside the model. The main demo's simulated intake scene remains unchanged.
