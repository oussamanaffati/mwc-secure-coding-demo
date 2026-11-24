#!/usr/bin/env python3
"""Deterministic, defensive demonstration; no agent, network or exploit code."""
import argparse
import ast
import difflib
from html import escape
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo

from orbit import enrich

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"
ALLOWED = {"readiness", "next_step"}
SCENES = {
    "intro": ("The eSIM readiness card", "A useful feature. A narrow contract.", "LIVE · LOCAL FUNCTION"),
    "intake": ("Inspect before you trust", "Scan the inputs. Inventory the assets.", "SIMULATED INTAKE · DECLARED INVENTORY"),
    "coding": ("Put rules in the coding loop", "Give the agent the contract before it writes code.", "STAGED CODING REPLAY"),
    "build": ("Check the build", "Refuse an undeclared response field before packaging.", "LIVE · LOCAL POLICY GATE"),
    "pr": ("Review the change", "Show reviewers exactly what changed in the contract.", "LIVE · LOCAL PR DIFF"),
    "test": ("Test the built release", "A generic build passes. Retail staging has a stricter rule.", "LIVE · MINI-HARNESS"),
    "feedback": ("Move the lesson upstream", "Promote a post-build finding into the next build gate.", "LIVE · LOCAL RULE PROMOTION"),
    "supply": ("Fix upstream, too", "Work with maintainers to make dependency fixes durable.", "EXPLAINER · NO LIVE INTEGRATION"),
}


def read(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def contract(variant):
    return read("policy/contracts.json")[variant]


def gate(doc, rule=None):
    findings = []
    if set(doc["response_fields"]) != ALLOWED:
        findings.append("ORBIT-ESIM-001 · expected only readiness and next_step")
    if rule and doc.get("review_tier") != rule["expected"]:
        findings.append(rule["id"] + " · publish the required staging review tier")
    return findings


def scan_source(source):
    """Demo-only static check for the literal response shape of orbit.enrich."""
    tree = ast.parse(source)
    functions = [node for node in tree.body
                 if isinstance(node, ast.FunctionDef) and node.name == "enrich"]
    if len(functions) != 1:
        return ["ORBIT-ESIM-001 · cannot identify enrich"]
    returns = [node.value for node in ast.walk(functions[0]) if isinstance(node, ast.Return)]
    for value in returns:
        if (not isinstance(value, ast.Dict) or len(value.keys) != len(ALLOWED)
                or {key.value for key in value.keys
                    if isinstance(key, ast.Constant) and isinstance(key.value, str)} != ALLOWED):
            return ["ORBIT-ESIM-001 · source has an unverified response shape"]
    return [] if returns else ["ORBIT-ESIM-001 · enrich has no verifiable return"]


def build_gate(doc, rule=None):
    return scan_source((ROOT / "orbit.py").read_text(encoding="utf-8")) + gate(doc, rule)


def artifact(doc):
    buffer = BytesIO()
    with ZipFile(buffer, "w") as package:
        package.writestr(ZipInfo("contract.json"), json.dumps(doc, sort_keys=True))
        package.writestr(ZipInfo("orbit.py"), (ROOT / "orbit.py").read_bytes())
    return buffer.getvalue()


def harness(package):
    with ZipFile(BytesIO(package)) as zipped:
        doc = json.loads(zipped.read("contract.json"))
    env = read("policy/environment.json")
    rule = {"id": "ORBIT-ESIM-002", "expected": env["review_tier"],
            "environment": env["name"], "source": "post-build release metadata test"}
    return gate(doc, rule), rule


def scene(name):
    match name:
        case "intro":
            return 'ORBIT-42 / Self-care mobile app\nInput: orbit-a · travel\n' + json.dumps(enrich("orbit-a", "travel"), indent=2)
        case "intake":
            return ("SIMULATED / review queue — unverified provenance\n"
                    "SKILL   catalog-hints  → HOLD (not loaded)\n"
                    "MCP     catalog-tool   → HOLD (not connected)\n\n"
                    "DECLARED INVENTORY / not Cisco AI BOM output\n"
                    "1 agent skill · 1 proposed MCP tool\n"
                    "No instructions, endpoints or payloads in this replay.")
        case "coding":
            return ("DEVOPS → Add eSIM readiness enrichment.\n\n"
                    "REPLAY → Consult CodeGuard API and data protection guidance.\n"
                    "Local contract → Allow readiness and next_step only.\n"
                    "Implement → Unknown inputs return unknown.\n\n"
                    "Pinned official skill setup: scripts/codeguard.sh")
        case "build":
            blocked = build_gate(contract("draft"))
            allowed = build_gate(contract("baseline"))
            assert blocked and not allowed
            pkg = artifact(contract("baseline"))
            return f"DRAFT BUILD BLOCK\n{blocked[0]}\n\nBASELINE BUILD PASS\nStatic source check PASS · package created ({len(pkg)} bytes)"
        case "pr":
            fields = lambda variant: [item + "\n" for item in contract(variant)["response_fields"]]
            patch = ''.join(difflib.unified_diff(fields("draft"), fields("baseline"),
                                                 "draft / response fields", "reviewed / response fields"))
            return patch.rstrip() + "\n\nPASS · local review gate on corrected contract"
        case "test":
            before, rule = harness(artifact(contract("baseline")))
            after, _ = harness(artifact(contract("release")))
            assert before and not after
            return (f"ENVIRONMENT / {rule['environment']}\nBASELINE FAIL · {before[0]}\n"
                    f"Expected {rule['expected']}; got {contract('baseline')['review_tier']}.\n\n"
                    "RELEASE PASS · same post-build assertion, corrected metadata\n"
                    "Foundry blueprint · Antares and/or frontier LLM (design only)")
        case "feedback":
            found, rule = harness(artifact(contract("baseline")))
            assert found and not build_gate(contract("baseline"))
            assert build_gate(contract("baseline"), rule) and not build_gate(contract("release"), rule)
            return (f"PROPOSE RULE · {rule['id']}\n"
                    f"For {rule['environment']}, review_tier must be {rule['expected']}.\n\n"
                    "HUMAN APPROVAL / staged step, never automatic\n"
                    "NEXT BUILD BLOCK · prior baseline\nNEXT BUILD PASS  · corrected release")
        case "supply":
            return ("AKRITES / Linux Foundation\nCoordinate disclosure and upstream remediation.\n\n"
                    "ATHENA / Chainguard\nPool findings, harden before disclosure, reconcile upstream.\n\n"
                    "Operator handoff → Track fix → Rebuild → Retest.")
    raise ValueError(name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", choices=[*SCENES, "all", "render"], default="all", nargs="?")
    parser.add_argument("--gate", choices=["draft", "baseline", "release"])
    parser.add_argument("--accept-staging-rule", action="store_true",
                        help="Demonstrate a human opting into the promoted staging rule")
    args = parser.parse_args()
    if args.accept_staging_rule and (args.scene != "build" or not args.gate):
        parser.error("--accept-staging-rule requires build --gate")
    if args.gate:
        if args.scene not in ("pr", "build"):
            parser.error("--gate requires build or pr")
        rule = harness(artifact(contract("baseline")))[1] if args.accept_staging_rule else None
        findings = build_gate(contract(args.gate), rule) if args.scene == "build" else gate(contract(args.gate))
        print("BLOCK: " + "; ".join(findings) if findings else "PASS: checks for selected gate")
        return int(bool(findings))
    if args.scene == "render":
        render()
        return 0
    for name in SCENES if args.scene == "all" else [args.scene]:
        print(f"\n  $ python3 demo.py {name}\n{scene(name)}")
    return 0


def render():
    slides = []
    nav = []
    for i, (name, (title, subtitle, provenance)) in enumerate(SCENES.items(), 1):
        nav.append(f'<a href="#{i}" aria-label="Scene {i}: {title}">{i:02}</a>')
        phone = ''
        if name == 'intro':
            state = enrich('orbit-a', 'travel')['readiness']
            phone = ('<aside class="phone" aria-label="Sample mobile card">'
                     '<p class="source">SELF-CARE / TRAVEL</p><h2>eSIM readiness</h2>'
                     f'<p class="ready">{escape(state.title())}</p>'
                     '<p class="subtitle">Your sample device and plan support eSIM.</p>'
                     '<span class="cta">Start activation</span><small>Mockup · no provisioning</small></aside>')
        slides.append(f'<section id="{i}" hidden><p class="source">{provenance}</p><h1>{title}</h1>'
                      f'<p class="subtitle">{subtitle}</p><div class="panels"><article>'
                      f'<code>$ python3 demo.py {name}</code><pre>{escape(scene(name))}</pre></article>'
                      f'{phone}</div></section>')
    template = (ROOT / "visuals" / "deck.html").read_text(encoding="utf-8")
    OUT.mkdir(exist_ok=True)
    (OUT / "demo.html").write_text(template.replace("<!--NAV-->", "".join(nav))
                                  .replace("<!--SLIDES-->", "".join(slides)), encoding="utf-8")
    prefix = 'assets/intake/scanners-evidence/'
    skill, mcp, bom = (read(prefix + name + '.json') for name in ('skill', 'mcp', 'aibom'))
    items = [f"Skill Scanner · {skill['max_severity']} · {skill['findings'][0]['rule_id']}",
             f"MCP Scanner · YARA · {mcp['scan_results'][0]['findings']['yara_analyzer']['total_findings']} findings",
             'AI BOM detector · ' + ', '.join(item['type'] for item in bom['components']),
             'Partial inventory · no full AI BOM analysis · no approval implied']
    insert = ('<section id="1"><p class="source">RECORDED · BENIGN CONTROLS</p>'
              '<h1>Cisco AI Defense</h1><p class="subtitle">Observed scanner output</p><article>'
              '<pre>' + escape('\n\n'.join(items)) + '</pre></article></section>')
    (OUT / 'scanner-evidence.html').write_text(template.split('<script>')[0]
        .replace('<!--SLIDES-->', insert).replace('<!--NAV-->', '')
        .replace('REHEARSAL VIEW · ← / →', 'RECORDED EVIDENCE') + '\n</html>\n', encoding='utf-8')
    findings, rule = harness(artifact(contract("baseline")))
    (OUT / "feedback-proposal.md").write_text(
        f"# {rule['id']} — proposed local CodeGuard companion rule\n\n"
        f"Scope: {rule['environment']}. Require `review_tier: {rule['expected']}`.\n\n"
        f"Evidence: {findings[0]}. Human approval required. Not an upstream contribution.\n",
        encoding="utf-8")
    (OUT / "release.zip").write_bytes(artifact(contract("release")))
    print(f"Rendered {len(slides)} scenes · out/demo.html")


if __name__ == "__main__":
    raise SystemExit(main())
