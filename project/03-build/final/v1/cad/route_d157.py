"""D-157: route the wires that replaced the custom boards, on a 1 mm occupancy grid of the droid (about 5 min).

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md. Prints each path's length beside the
saved one; names ("W25" "W40 off") re-route just those; --write replaces d157-routes.json. check_body_harness, check_chassis_harness and check_d157_no_boards own
acceptance: this only proposes centrelines. Printed parts, modules, splices, keep-outs, the yaw rotor, the neck
bundle and every wire already placed are obstacles; power wires repel signal wires, motor leads most of all.
"""
import heapq
import json
import re
import sys

import numpy as np
from scipy import ndimage

import d107_umbilical as U
import d109_body_parts as BP
import d157_no_custom_boards as D
import d158_home_build as D158
import module_checks as C

LO, HI = np.array([-66., -95., 28.]), np.array([104., 95., 142.])
SIGNALS = re.compile(r"W(11_SS34|25|26|29|3[0-46]|40_PI|41|48|49)_")   # re-routed here or in route_d158.py
hard = np.zeros((HI - LO).astype(int), bool)
power, pwm = hard.copy(), hard.copy()
near_part = near_power = near_pwm = None


def fill(b, *grids):
    a = np.clip(np.floor(np.array(b[0::2]) - LO + 1e-6).astype(int), 0, None)
    c = np.ceil(np.array(b[1::2]) - LO - 1e-6).astype(int)
    for g in grids:
        g[a[0]:c[0], a[1]:c[1], a[2]:c[2]] = True


def surface(shape, box, *grids):
    """Mark every voxel a shape's surface passes through."""
    if any(box[k + 3] < LO[k] or box[k] > HI[k] for k in range(3)):
        return
    try:
        V, T = shape.tessellate(0.4, 0.6)
    except AttributeError:                      # a face OCC can't mesh (the yaw spring): take its whole box
        return fill((box[0], box[3], box[1], box[4], box[2], box[5]), *grids)
    V, T = np.array([(v.X, v.Y, v.Z) for v in V]), np.array(T)
    if not len(T):
        return
    A, B, E = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]
    edge = np.maximum(np.linalg.norm(B - A, axis=1), np.maximum(np.linalg.norm(E - A, axis=1), np.linalg.norm(E - B, axis=1)))
    n = np.ceil(edge / 0.7).astype(int) + 1
    for q in np.unique(n):
        m = n == q
        i, j = np.meshgrid(np.arange(q + 1), np.arange(q + 1), indexing="ij")
        s = (i + j) <= q
        u, v = (i[s] / q)[None, :, None], (j[s] / q)[None, :, None]
        for r in range(0, m.sum(), 4000):
            a, b, c = A[m][r:r + 4000, None], B[m][r:r + 4000, None], E[m][r:r + 4000, None]
            I = np.floor((a + (b - a) * u + (c - a) * v).reshape(-1, 3) - LO).astype(int)
            I = I[((I >= 0) & (I < hard.shape)).all(1)]
            for g in grids:
                g[I[:, 0], I[:, 1], I[:, 2]] = True


def tube(pts, r, *grids):
    pts, R = [np.array(p, float) for p in pts], int(np.ceil(r))
    off = np.array([(i, j, k) for i in range(-R, R + 1) for j in range(-R, R + 1) for k in range(-R, R + 1)])
    for p, q in zip(pts, pts[1:]):
        for t in np.linspace(0, 1, max(2, int(np.linalg.norm(q - p) / 0.5))):
            c = p + (q - p) * t
            J = np.floor(c - LO).astype(int) + off
            J = J[((J >= 0) & (J < hard.shape)).all(1) & (np.linalg.norm(LO + J + .5 - c, axis=1) <= r + .5)]
            for g in grids:
                g[J[:, 0], J[:, 1], J[:, 2]] = True


def fields():
    global near_part, near_power, near_pwm
    near_part, near_power, near_pwm = (ndimage.distance_transform_edt(~g) for g in (hard, power, pwm))


def astar(a, b, r, gap=0.7, sep=0.0, pwm_gap=0.0):
    s, t = (tuple(np.floor(np.array(p) - LO).astype(int)) for p in (a, b))
    need = r + gap
    ok = near_part >= need
    if pwm_gap:
        ok &= near_pwm >= r + pwm_gap + .3
    cost = 1 + 3 * np.exp(-(near_part - need) / 2) + np.where(near_power < r + sep + .5, 6 * (r + sep + .5 - near_power), 0) + np.where(near_pwm < r + 5.5, 8, 0)
    for e in (s, t):                                             # the last few mm at each end may be tight
        sl = tuple(slice(max(0, c - 3), c + 4) for c in e)
        ok[sl] |= near_part[sl] >= min(need, 1.0)
        ok[e] = True
    nb = [(i, j, k, (i * i + j * j + k * k) ** .5) for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1) if (i, j, k) != (0, 0, 0)]
    G, P, q, done = {s: 0}, {}, [(0, s)], set()
    while q:
        u = heapq.heappop(q)[1]
        if u in done:
            continue
        done.add(u)
        if u == t:
            break
        for i, j, k, w in nb:
            v = (u[0] + i, u[1] + j, u[2] + k)
            if v in done or min(v) < 0 or any(v[n] >= ok.shape[n] for n in range(3)) or not ok[v]:
                continue
            c = G[u] + w * cost[v]
            if c < G.get(v, 1e18):
                G[v], P[v] = c, u
                heapq.heappush(q, (c + sum((v[n] - t[n]) ** 2 for n in range(3)) ** .5, v))
    if t not in done:
        return None
    path = [t]
    while path[-1] != s:
        path.append(P[path[-1]])
    pts = [LO + np.array(p) + .5 for p in path[::-1]]
    pts[0], pts[-1] = np.array(a, float), np.array(b, float)
    floor = min(near_power[tuple(np.floor(p - LO).astype(int))] for p in pts)

    def clear(p, q_):
        for u in np.linspace(0, 1, max(2, int(np.linalg.norm(q_ - p) / 0.5))):
            c = p + (q_ - p) * u
            i = tuple(np.floor(c - LO).astype(int))
            if min(np.linalg.norm(c - pts[0]), np.linalg.norm(c - pts[-1])) >= 3 and (
                    near_part[i] < need or (sep and near_power[i] < min(r + sep, floor)) or (pwm_gap and near_pwm[i] < r + pwm_gap + .3)):
                return False
        return True
    out, i = [pts[0]], 0
    while i < len(pts) - 1:
        j = len(pts) - 1
        while j > i + 1 and not clear(pts[i], pts[j]):
            j -= 1
        out.append(pts[j])
        i = j
    return [[round(float(v), 1) for v in p] for p in out]


def occupancy():
    from body_harness import build_body_harness
    from chassis_harness import build_chassis_harness
    entry, _, leaves = C.droid_tree()
    for lf in leaves:
        if C.is_part(lf.path):
            fill((lf.box[0], lf.box[3], lf.box[1], lf.box[4], lf.box[2], lf.box[5]), hard) if lf.vendor else surface(lf.shape, lf.box, hard)
    for g in (build_chassis_harness(entry), build_body_harness(entry)):
        for p, n, loc in C._leaves(g):
            if SIGNALS.search("/".join(p)):
                continue
            s = C.place(n, loc)
            surface(s, C._box(s), hard, *([] if re.search("W27|W28", p[-2]) else [power]), *([pwm] if re.search("W08|W09", "/".join(p)) else []))
    for b in ((3, 21, -41.5, -35.5, 72.5, 78.5), BP.HUB_V2_BOARD, *D158.mic_pin_boxes(),
              (4.5, 9, -21.9, -16.6, 113.8, 115.4), (4.6, 8.4, -20.9, -17.1, 115.4, 116.7), (-6.3, 6.1, -47.9, -34.5, 92, 100.3),   # keeper, its screw, Pi power plug
              (-50, -26, -11, 11, 94.5, 116.5), (82, 97.5, -27, 27, 72, 126), (-40, -11.5, -54.3, -48.8, 99, 122),                   # button, speaker, ESP32 USB
              (40.4, 65.6, -43.9, -16, 111.5, 125.6), (44, 62, -16.1, 1.7, 117, 122), (40, 54, -49, -23, 99, 117)):                  # camera adapter, HDMI plug, ribbon
        fill(b, hard)
    g = np.indices(hard.shape).transpose(1, 2, 3, 0) + LO + .5
    hard[((g[..., 0] - 16) ** 2 + g[..., 1] ** 2 < 32 ** 2) & (g[..., 2] > 120)] = True                                             # turning yaw stage
    tube([(28, -24, 118), *reversed(U.body_path()[1:4]), (16, 0, 140)], 4.2, hard)
    for x0, x1, y0, y1, z0, z1 in ((10.5, 58.5, 6.5, 17.5, 116.6, 119), U.RIBBON_SURPLUS, (47.5, 58.5, 1.5, 17.5, 118, 120.5)):          # D-158: camera ribbon
        fill((x0, x1, y0, y1, z0, z1), hard)


def main():
    old, new = D.routes(), dict(body={}, chassis={})
    occupancy()
    fields()

    only = [a for a in sys.argv[1:] if not a.startswith("--")]          # names given: re-route just those, round all the saved ones
    if only:
        for kind in ("body", "chassis"):
            for name, pts in old[kind].items():
                if name not in only:
                    tube(pts, 1.2, hard)

    def go(kind, name, pre, end, r, tail=(), **k):
        if only and name not in only:
            new[kind][name] = old[kind][name]
            return
        p = astar(pre[-1], end, r, **k)
        full = None if p is None else [list(map(float, q)) for q in pre[:-1]] + p + [list(t) for t in tail]
        new[kind][name] = full or old[kind][name]
        size = lambda w: round(sum(float(np.linalg.norm(np.array(u) - np.array(v))) for u, v in zip(w, w[1:])))
        print(f"{name}: {'NO PATH, kept' if full is None else size(full)} mm (saved {size(old[kind][name])})", flush=True)
        tube(new[kind][name], r, hard)
        fields()

    def plug(n, dx=0.0):
        x, y, z = D.plug_mouth(n, False)
        return round(x + dx, 1), y, z

    def pins(*n):
        return (*np.mean([D.pin_xy(i) for i in n], axis=0), 112.6)
    tube(old["body"]["W41"], .9, hard, power)
    tube(old["chassis"]["W29"], 1.2, hard)
    fields()
    ch = lambda n, k: [tuple(p) for p in old["chassis"][n][:k]]          # the checked D-106/D-148 runs these start with
    go("chassis", "W30", ch("W30", 6), plug("SPEED", -3), 1.1, sep=.6, pwm_gap=5)
    go("chassis", "W31", ch("W31", 5), plug("SPEED", 3), 1.1, sep=.6)
    go("chassis", "W33", ch("W33", 5), plug("MOTORS", 5), 1.3, sep=.6)
    go("chassis", "W32", ch("W32", 8), plug("MOTORS", -4), 1.3, sep=.6)
    go("chassis", "W36", ch("W36", 7), plug("FLOOR"), .9, sep=.6)
    go("chassis", "W34", ch("W34", 1), plug("NOSE"), 1.0, sep=.6)
    go("body", "W11 dot", [(21.2, -38.5, 75.5)], (38.6, -55.6, 80.5), 1.3)
    go("body", "W49", [(40.7, -55.6, 82.5)], (-24.5, -31.5, 108.5), 1.2, tail=((-24.0, -31.8, 113.5), (-20.6, -32.1, 116.8)), sep=5)
    go("body", "W25", [pins(7, 9, 29)], (40.7, -55.6, 84.5), 1.1, sep=5)
    new["body"].pop("W48", None)                                        # D-158: from M5's input hole, route_d158.py
    go("body", "W26", [pins(12, 14, 15, 16, 17, 35, 38, 39, 40)], (64, 49.3, 122.6), 1.7, sep=5)
    go("body", "W40 off", [pins(33, 34)], (-42.0, -20.0, 92.6), .8, sep=5)
    new["body"]["W41"] = old["body"]["W41"]                             # hand-placed: fan corner straight to W12
    new["chassis"]["W29"] = old["chassis"]["W29"]                       # hand-placed over the right motor's lap joints
    if "--write" in sys.argv:
        (D.HERE / "d157-routes.json").write_text(json.dumps(dict(note="D-157 wire centrelines, world mm, from route_d157.py. Nominal, E.", **new), indent=1) + "\n")


if __name__ == "__main__":
    main()
