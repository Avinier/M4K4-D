"""Cut the left axle through the grub-screw hole, for the page's grub-screw and glue sections.

Two cuts of the tessellated CAD in chassis.json:
  side: the vertical plane through the axle (X 0), drawn as x = Y, y = -Z
  end:  across the axle at the screw hole (Y 74.8), drawn as x = -X, y = -Z (seen from the wheel side)
Each part becomes one SVG path (even-odd fill). The shaft, grub screw, key and the stub's tapped
hole are drawn on the page from their sizes (the CAD stub has only a plain Ø3 hole).

extract.py calls sections() at the end; run this on its own to patch an existing chassis.json:
    .venv/bin/python project/03-build/visuals/chassis-assembly/grub_sections.py
"""
import base64, json
from collections import defaultdict
from pathlib import Path
import numpy as np

HOLE_Y = 74.8          # radial M3 in the stub (axle-stack.md)
EPS = 0.0037           # keeps the cut plane off the 0.01 mm vertex grid

SIDE = {'motor': 0.0, 'carrier': 0.0, 'stub': 0.0, 'bearing': 0.0, 'housing': 0.0, 'cap': 0.6,  # cap halves meet at X 0
        'rim': 0.0, 'hubcap': 0.0}
END = ('housing', 'stub')


def _mesh(o):
    V = np.frombuffer(base64.b64decode(o['p']), dtype=np.int16).reshape(-1, 3).astype(float) / 100
    I = np.frombuffer(base64.b64decode(o['i']), dtype=np.uint32 if o['i32'] else np.uint16).reshape(-1, 3)
    return V, I


def _cut(V, I, axis, val):
    d = V[:, axis] - val
    segs = []
    for t in I:
        p, q = V[t], d[t]
        pts = []
        for i in range(3):
            j = (i + 1) % 3
            if (q[i] > 0) != (q[j] > 0):
                u = q[i] / (q[i] - q[j])
                pts.append(p[i] + u * (p[j] - p[i]))
        if len(pts) == 2:
            segs.append(pts)
    return segs


def _loops(segs, axes, tol=0.02):
    pts, grid, S = [], defaultdict(list), set()

    def idx(p):
        q = (p[axes[0]], p[axes[1]])
        g = (int(np.floor(q[0] / tol)), int(np.floor(q[1] / tol)))
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for k in grid[(g[0] + dx, g[1] + dy)]:
                    if abs(pts[k][0] - q[0]) < tol and abs(pts[k][1] - q[1]) < tol:
                        return k
        pts.append(q)
        grid[g].append(len(pts) - 1)
        return len(pts) - 1

    for a, b in segs:
        i, j = idx(a), idx(b)
        if i != j:
            S.add((min(i, j), max(i, j)))
    S = list(S)
    adj = defaultdict(list)
    for n, (a, b) in enumerate(S):
        adj[a].append(n)
        adj[b].append(n)
    used = [False] * len(S)
    out = []
    for n in range(len(S)):
        if used[n]:
            continue
        used[n] = True
        L = list(S[n])
        while True:
            nxt = [m for m in adj[L[-1]] if not used[m]]
            if not nxt:
                break
            used[nxt[0]] = True
            a, b = S[nxt[0]]
            c = b if a == L[-1] else a
            if c == L[0]:
                break
            L.append(c)
        out.append([pts[k] for k in L])
    return out


def _simplify(P, tol=0.004):
    keep = True
    while keep and len(P) > 3:
        keep = False
        Q = []
        n = len(P)
        for i in range(n):
            a, b, c = np.array(P[i - 1]), np.array(P[i]), np.array(P[(i + 1) % n])
            ab, ac = b - a, c - a
            L = np.hypot(*ac)
            if L > 0 and abs(ab[0] * ac[1] - ab[1] * ac[0]) / L < tol and np.dot(ab, ac) > 0 and np.dot(ab, ac) < L * L:
                keep = True
                Q.extend(P[i + 1:])
                break
            Q.append(P[i])
        P = Q if keep else P
    return P


def _path(loops, sx):
    parts = []
    for L in loops:
        L = _simplify(L)
        if len(L) < 3:
            continue
        parts.append('M' + 'L'.join(f'{sx * x:.2f} {-y:.2f}' for x, y in L) + 'Z')
    return ''.join(parts)


def sections(parts):
    """parts: chassis.json 'parts' list. Returns {'side': {key: [paths]}, 'end': {key: [paths]}}."""
    side, end = defaultdict(list), defaultdict(list)
    for o in parts:
        k = o['k']
        if k not in SIDE and k not in END:
            continue
        V, I = _mesh(o)
        if V[:, 1].mean() < 0:          # left side only
            continue
        if k in SIDE:
            side[k].append(_path(_loops(_cut(V, I, 0, SIDE[k] + EPS), (1, 2)), 1))
        if k in END:
            end[k].append(_path(_loops(_cut(V, I, 1, HOLE_Y + EPS), (0, 2)), -1))
    return {'side': {k: [p for p in v if p] for k, v in side.items()},
            'end': {k: [p for p in v if p] for k, v in end.items()}}


if __name__ == '__main__':
    f = Path(__file__).resolve().parent / 'chassis.json'
    data = json.loads(f.read_text())
    data['grub'] = sections(data['parts'])
    f.write_text(json.dumps(data))
    print({v: {k: len(''.join(p)) for k, p in data['grub'][v].items()} for v in ('side', 'end')})
