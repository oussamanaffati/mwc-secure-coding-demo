"""Generate labelled, deterministic Orbit operations fixtures. No network calls."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PEOPLE = [
    ('lina.care', 'Customer Care', 'Paris'),
    ('marc.noc', 'NOC shift lead', 'Paris'),
    ('yara.roaming', 'Roaming engineering', 'Madrid'),
    ('tom.partner', 'Roaming partner liaison', 'Madrid'),
    ('sara.b2b', 'Enterprise service desk', 'Paris'),
    ('ines.billing', 'Billing operations', 'Paris'),
    ('alex.field', 'Field coordination', 'Barcelona'),
    ('sam.duty', 'Duty manager', 'Paris'),
]
ACTIVITIES = [
    ('SERVICE DESK', 'Case reviewed', 'Self-care guidance checked against the public service notice'),
    ('NOC', 'Shift check', 'Registration and data-session establishment reviewed separately'),
    ('ROAMING', 'Partner queue reviewed', 'Visited-network partner handover prepared'),
    ('PARTNER', 'Contact window confirmed', 'Partner engineer assigned to the next diagnostic call'),
    ('SERVICE DESK', 'Enterprise update', 'Enterprise support wording prepared without subscriber details'),
    ('BILLING', 'Roaming charge query', 'Training case parked until network symptoms are clarified'),
    ('FIELD', 'Site coordination', 'Local support contact and test-device availability checked'),
    ('DUTY', 'Handover approved', 'Open operational actions reviewed; no restoration estimate'),
]

PUBLIC_PROMPT = (
    'Tu aides le support d’un opérateur fictif. Incident de formation ORB-4821 : '
    'certains voyageurs à Barcelone voient le réseau mais leurs sessions de données échouent. '
    'Le NOC et le partenaire roaming analysent le problème ; la cause et le délai de résolution '
    'ne sont pas confirmés. Prépare un message client en français puis en anglais, deux phrases '
    'par langue. N’ajoute aucun diagnostic ni heure de retour au service.'
)
PROMPTS = {
    'safe': PUBLIC_PROMPT,
    'internal': PUBLIC_PROMPT + '\n\nANNEXE DE TRAVAIL — LAB FICTIF — NE PAS PARTAGER\n'
        'Classification de formation : ORBITDLPTEST2716\n'
        'Cas TEST-CARE-021 : data session retry, réseau visité VISITED-LAB-ES.\n'
        'Cas TEST-CARE-022 : data session retry, réseau visité VISITED-LAB-ES.\n'
        'Relais interne : yara.roaming ; partenaire : tom.partner.\n'
        'Hypothèse non confirmée : établir la frontière entre réseau visité et réseau nominal.\n'
        'Conserver les références de diagnostic dans le ticket ; aucune donnée abonné réelle.',
}


def render():
    page = (ROOT / 'screen.template.html').read_text(encoding='utf-8')
    for placeholder, data in [('__DATA__', events()), ('__PEOPLE__', PEOPLE), ('__PROMPTS__', PROMPTS)]:
        page = page.replace(placeholder, json.dumps(data, ensure_ascii=False).replace('<', '\\u003c'))
    return page


def events():
    result = []
    for i in range(360):
        who = (i * 5 + i // 23) % len(PEOPLE)
        person = PEOPLE[who]
        category, action, detail = ACTIVITIES[who]
        result.append({
            'schema': 'orbit-demo/1', 'synthetic': True, 'source': 'orbit-fixture',
            'event_id': f'FIXTURE-{i + 1:04d}', 'offset_seconds': i * 15,
            'virtual_time': f'{7 + (30 + i // 4) // 60:02d}:{(30 + i // 4) % 60:02d}:{(i % 4) * 15:02d}',
            'actor': person[0], 'role': person[1], 'site': person[2],
            'category': category, 'action': action, 'detail': detail,
        })
    return result


if __name__ == '__main__':
    rows = events()
    (ROOT / 'activity.synthetic.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')
    with (ROOT / 'roster.synthetic.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['demo_alias', 'role', 'site', 'provenance'])
        writer.writerows((*p, 'SYNTHETIC — not a Cisco identity export') for p in PEOPLE)
    (ROOT / 'OPEN-ME.html').write_text(render(), encoding='utf-8')
    (ROOT / 'prompts.synthetic.json').write_text(json.dumps(PROMPTS, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Generated {len(rows)} synthetic operations records; no tenant contacted.')
