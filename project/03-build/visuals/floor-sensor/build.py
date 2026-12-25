"""Write floor-sensor.html from template.html and the chassis page's CAD meshes.

Run ../chassis-assembly/extract.py first if ../chassis-assembly/chassis.json is missing.
The sensor's single mesh is split here into case, light eye, seeing eye and legs, so each gets its own colour."""
import base64, json, struct
from pathlib import Path
HERE = Path(__file__).resolve().parent
KEEP = {'front', 'rear', 'carrier', 'podseat', 'casterbase', 'casterhousing', 'casterball', 'scr_j04', 'keel', 'shoe', 'imuped',
        'scr_imu', 'ins_driver', 'ins_plate', 'motor', 'motorenc', 'shaft', 'scr_face', 'scr_driver', 'scr_keel', 'scr_shoe', 'bezel', 'shim', 'scr_bezel'}
src = json.loads((HERE.parent / 'chassis-assembly' / 'chassis.json').read_text())
parts = [p for p in src['parts'] if p['k'] in KEEP]
missing = KEEP - {p['k'] for p in parts}
assert not missing, missing

t = next(p for p in src['parts'] if p['k'] == 'tcrt')
raw, idx = base64.b64decode(t['p']), base64.b64decode(t['i'])
v = [struct.unpack_from('<3h', raw, 6 * i) for i in range(len(raw) // 6)]
f = struct.unpack(f'<{len(idx) // 2}H', idx)
LEGS, EYES = [(x, y) for x in (-56.76, -51.26) for y in (-1.27, 1.27)], {'tcrt_eye': -56.05, 'tcrt_led': -51.95}
def kind(tri):
    q = [[c / 100 for c in v[i]] for i in tri]
    if all(p[2] >= 16 and any(abs(p[0] - x) < .45 and abs(p[1] - y) < .5 for x, y in LEGS) for p in q): return 'tcrt_leg'
    for k, x in EYES.items():
        if all(p[2] < 14.2 and ((p[0] - x) ** 2 + p[1] ** 2) ** .5 < 1.62 for p in q): return k
    return 'tcrt_body'
groups = {}
for n in range(0, len(f), 3): groups.setdefault(kind(f[n:n + 3]), []).extend(f[n:n + 3])
assert set(groups) == {'tcrt_body', 'tcrt_eye', 'tcrt_led', 'tcrt_leg'}, groups.keys()
for k, tri in groups.items():
    used = {i: n for n, i in enumerate(sorted(set(tri)))}
    parts.append({'k': k, 'n': k.upper(), 'i32': False,
                  'p': base64.b64encode(b''.join(struct.pack('<3h', *v[i]) for i in used)).decode(),
                  'i': base64.b64encode(struct.pack(f'<{len(tri)}H', *(used[i] for i in tri))).decode()})
html = (HERE / 'template.html').read_text().replace('__DATA__', json.dumps({'parts': parts}), 1)
(HERE / 'floor-sensor.html').write_text(html)
print(f'written floor-sensor.html, {len(parts)} parts, {len(html) / 1e6:.2f} MB', {k: len(x) // 3 for k, x in groups.items()})
