"""Write floor-sensor.html from template.html and the chassis page's CAD meshes.

Run ../chassis-assembly/extract.py first if ../chassis-assembly/chassis.json is missing.
The sensor's single mesh is split here into case, light eye, seeing eye and legs, so each gets its own colour."""
import base64, json, math, struct
from pathlib import Path
HERE = Path(__file__).resolve().parent
KEEP = {'front', 'rear', 'carrier', 'podseat', 'casterbase', 'casterhousing', 'casterball', 'scr_j04', 'keel', 'shoe', 'imuped',
        'scr_imu', 'ins_driver', 'ins_plate', 'motor', 'motorenc', 'shaft', 'scr_face', 'scr_driver', 'scr_keel', 'scr_shoe', 'bezel', 'shim'}
src = json.loads((HERE.parent / 'chassis-assembly' / 'chassis.json').read_text())
parts = [p for p in src['parts'] if p['k'] in KEEP]
missing = KEEP - {p['k'] for p in parts}
assert not missing, missing


# D-150 (2026-12-25): the new keel from its print file, turned back into robot coordinates; the holder and
# spacers turned back to front; the putty as a smooth shape by eye, inside the CAD's putty envelope.
def pack(k, n, verts, tris):
    return {'k': k, 'n': n, 'i32': False,
            'p': base64.b64encode(b''.join(struct.pack('<3h', *(round(c * 100) for c in v)) for v in verts)).decode(),
            'i': base64.b64encode(b''.join(struct.pack('<3H', *t) for t in tris)).decode()}

stl = (HERE.parents[2] / '04-print/01-chassis/stl/CH-008_REAR_KEEL_FACETED_BODY.stl').read_bytes()
index, tris = {}, []
for n in range(struct.unpack_from('<I', stl, 80)[0]):
    c = struct.unpack_from('<9f', stl, 84 + 50 * n + 12)
    t = [index.setdefault((round(c[i] - 67.2, 2), round(10.2 - c[i + 1], 2), round(34 - c[i + 2], 2)), len(index)) for i in (0, 3, 6)]
    if len(set(t)) == 3: tris.append(t)
assert len(index) < 65536 and abs(min(v[2] for v in index) - 6) < .02 and abs(max(v[0] for v in index) + 17) < .02
for p in parts:
    if p['k'] == 'keel': p['k'], p['n'] = 'keelold', 'OLD_KEEL'
    if p['k'] in ('bezel', 'shim'):
        q = struct.unpack(f"<{len(base64.b64decode(p['p'])) // 2}h", base64.b64decode(p['p']))
        p['p'] = base64.b64encode(b''.join(struct.pack('<3h', -11050 - q[i], -q[i + 1], q[i + 2]) for i in range(0, len(q), 3))).decode()
parts.append(pack('keel', 'REAR_KEEL_D150', list(index), tris))

N, rings, pv, pt = 48, [(12.42, 6.7, 7.1, 5), (14, 6.2, 6.4, 4), (16.5, 5.3, 5.3, 2.6), (20, 4.9, 4.9, 2.2), (25, 4.6, 4.5, 2.1), (27, 3.9, 3.8, 2), (27.5, 2.6, 2.6, 2)], [], []
for z, a, b, e in rings:                            # superellipses: nearly square at the foot, round at the top
    for j in range(N):
        c, s = math.cos(2 * math.pi * j / N), math.sin(2 * math.pi * j / N)
        r = (abs(c / a) ** e + abs(s / b) ** e) ** (-1 / e)
        r *= 1 + .025 * math.sin(3 * j * 2 * math.pi / N + z)
        pv.append((-56 + r * c, r * s, z))
for i in range(len(rings) - 1):
    for j in range(N):
        a, b = i * N + j, i * N + (j + 1) % N
        pt += [(a, b, a + N), (b, b + N, a + N)]
top = len(pv); pv.append((-56, 0, 27.7)); pt += [((len(rings) - 1) * N + j, (len(rings) - 1) * N + (j + 1) % N, top) for j in range(N)]
base = len(pv)                                      # the blob over the short edge, now at the back
for i in range(9):
    for j in range(16):
        u, w = math.pi * i / 8, 2 * math.pi * j / 16
        pv.append((-62.9 + 1.7 * math.sin(u) * math.cos(w), 4.2 * math.cos(u), 12.2 + 2.2 * math.sin(u) * math.sin(w)))
pt += [t for i in range(8) for j in range(16) for a, b in [(base + 16 * i + j, base + 16 * i + (j + 1) % 16)] for t in ((a, b, a + 16), (b, b + 16, a + 16))]
parts.append(pack('putty', 'BUILDER_PUTTY', pv, pt))
for n, y0, y1 in (('PLUG_LEFT', 7.5, 10.25), ('PLUG_RIGHT', -10.25, -7.5)):
    b = [(x, y, z) for x in (-58.4, -53.6) for y in (y0, y1) for z in (10.05, 12.15)]
    parts.append(pack('puttyplug', n, b, [(0, 1, 3), (0, 3, 2), (4, 6, 7), (4, 7, 5), (0, 4, 5), (0, 5, 1), (2, 3, 7), (2, 7, 6), (0, 2, 6), (0, 6, 4), (1, 5, 7), (1, 7, 3)]))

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
