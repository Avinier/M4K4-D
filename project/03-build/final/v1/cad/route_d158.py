"""D-158: route the rear power wires to the switch's own holes and the battery-sense wire from M5 (about 2 min).

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md. Uses route_d157's occupancy grid and
search. Prints each length beside the saved one; --write replaces d158-routes.json. check_body_harness and
check_d158_home_build own acceptance.
"""
import json
import sys

import numpy as np

import d157_no_custom_boards as D157
import d158_home_build as D8
import route_d157 as R


def main():
    old, new = D8.routes(), {}
    import body_harness as H                       # these wires are what this script routes: not obstacles
    for name in D8.WIRES:
        H.WIRES.pop(name, None)
    R.occupancy()
    for sy in (1, -1):                             # the motor cables' loops on the deck
        R.fill((-21, -1, *sorted((sy * 6, sy * 18)), 56, 64), R.hard)
    saved = D157.routes()                          # the signal wires route_d157 owns stay where they are
    for kind in ("body", "chassis"):
        for pts in saved[kind].values():
            R.tube(pts, 1.3, R.hard)
    R.fields()
    size = lambda w: round(sum(float(np.linalg.norm(np.array(u) - np.array(v))) for u, v in zip(w, w[1:])))

    def go(name, pre, end, r, tail=(), **k):
        p = R.astar(pre[-1], end, r, **k)
        full = None if p is None else [list(map(float, q)) for q in pre[:-1]] + p + [list(t) for t in tail]
        new[name] = full or old.get(name)
        print(f"{name}: {'NO PATH' if full is None else size(full)} mm (saved {size(old[name]) if name in old else '-'})  {new[name]}", flush=True)
        if new[name]:
            R.tube(new[name], r, R.hard, *([R.power] if name != "W48" else []))
            R.fields()
    (xi, yi, zi), (xo, yo, zo), (xs, ys, zs) = D8.M1_IN, D8.M1_OUT, D8.M1_SMALL
    go("W05c", [D8.M1_OUT, (xo + 4, yo, zo)], (-23.5, 26.85, 62.1), 2.0, tail=((-19.5, 26.85, 62.1),))
    go("W03r", [(-19.5, -26.85, 62.1), (-23.5, -26.85, 62.1)], (xi + 4, yi, zi), 2.0, tail=(D8.M1_IN,))
    go("W05b M4", [D8.M1_SMALL, (xs + 4, ys, zs)], (-7.5, 18.5, 74.5), 1.8, tail=(D8.M4_PADS,))
    go("W05b M5", [D8.M1_SMALL, (xs + 4, ys - 2, zs)], (-7.5, -32.3, 74.5), 1.8, tail=(D8.M5_PADS,))
    go("W48", [D8.M5_PADS, (-4.0, -35.0, 76.0)], (43.6, -55.6, 80.5), .8, sep=1)
    if "--write" in sys.argv:
        assert all(new.values())
        (D8.HERE / "d158-routes.json").write_text(json.dumps(dict(note="D-158 wire centrelines, world mm, from route_d158.py. Nominal, E.", body=new), indent=1) + "\n")


if __name__ == "__main__":
    main()
