"""Write nose-sensor.html from template.html and the chassis page's CAD meshes.

Run ../chassis-assembly/extract.py first if ../chassis-assembly/chassis.json is missing.
The distance sensor's single mesh is split here into case, white socket, small board and lenses, so each gets its own colour."""
import base64, json, struct
from pathlib import Path
HERE = Path(__file__).resolve().parent
KEEP = {'front', 'rear', 'carrier', 'podseat', 'casterbase', 'casterhousing', 'casterball', 'scr_j04', 'keel', 'shoe', 'imuped', 'scr_imu',
        'ins_driver', 'ins_plate', 'motor', 'motorenc', 'shaft', 'scr_face', 'scr_driver', 'scr_keel', 'scr_shoe', 'scr_pod',
        'lid', 'scr_lid', 'nosecap', 'spring', 'magnet'}
src = json.loads((HERE.parent / 'chassis-assembly' / 'chassis.json').read_text())
parts = [p for p in src['parts'] if p['k'] in KEEP]
missing = KEEP - {p['k'] for p in parts}
assert not missing, missing

s = next(p for p in src['parts'] if p['k'] == 'gp2y')
raw, idx = base64.b64decode(s['p']), base64.b64decode(s['i'])
v = [[c / 100 for c in struct.unpack_from('<3h', raw, 6 * i)] for i in range(len(raw) // 6)]
f = struct.unpack(f'<{len(idx) // 2}H', idx)
def kind(tri):
    q = [v[i] for i in tri]
    if all(119.1 <= p[0] <= 124.1 and abs(p[1]) <= 4.1 and p[2] >= 45.9 for p in q): return 'sh_sock'
    if all(117.7 <= p[0] <= 119.3 and abs(p[1]) <= 5.1 and p[2] >= 47.9 for p in q) or all(abs(p[0] - 117.8) < .06 for p in q): return 'sh_pcb'
    if all(p[0] > 125.3 and min(((p[1] - y) ** 2 + (p[2] - 41.5) ** 2) ** .5 for y in (9.9, -9.8)) < 2.7 for p in q): return 'sh_lens'
    return 'sh_body'
groups = {}
for n in range(0, len(f), 3): groups.setdefault(kind(f[n:n + 3]), []).extend(f[n:n + 3])
assert set(groups) == {'sh_sock', 'sh_pcb', 'sh_lens', 'sh_body'}, groups.keys()
for k, tri in groups.items():
    used = {i: n for n, i in enumerate(sorted(set(tri)))}
    parts.append({'k': k, 'n': k.upper(), 'i32': False,
                  'p': base64.b64encode(b''.join(raw[6 * i:6 * i + 6] for i in used)).decode(),
                  'i': base64.b64encode(struct.pack(f'<{len(tri)}H', *(used[i] for i in tri))).decode()})
html = (HERE / 'template.html').read_text().replace('__DATA__', json.dumps({'parts': parts}), 1)
(HERE / 'nose-sensor.html').write_text(html)
print(f'written nose-sensor.html, {len(parts)} parts, {len(html) / 1e6:.2f} MB', {k: len(x) // 3 for k, x in groups.items()})
