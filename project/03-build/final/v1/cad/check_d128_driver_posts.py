"""D-128: 45-degree corbels under the two inner driver posts, measured on the droid tree.

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md; about 1 min.
The inner J15B posts (41.05, +-34.04, Ø7) stood half over the battery opening; the +Y one snapped
off the 2026-12-01 print. Checks, per inner post:

1. The corbel landed: the front module is one solid and gained the corbel's volume (less what it
   shares with the deck and tub wall).
2. Footprint: the post's footprint just under the deck top (Z 55.8) is material everywhere except
   the ledge inboard of the corbel's top edge, and that ledge is at most LEDGE wide (prints
   without support; check_frame_print.py uses the same 2 mm rule).
3. Slope: under the post's axis line along Y, the lowest material from the corbel's top edge
   (|Y| 31.4) to the deck edge (|Y| 34) never drops more than 1 mm per 1 mm outboard (45 degrees
   or steeper), and the corbel is one column with the deck.
4. Clearance: the corbel keeps CLEAR from every part, pack envelope, strap, foam pad and harness
   reserve below the deck top in the droid tree (bought modules included), and never rises above
   the deck top, so whatever lies on the deck is as clear of it as of the deck.
5. The post's M2.5 pilot is still open over its 4.1 mm and walled (as check_frame_print.py).
6. Planted: the front module without the corbel has only about half the footprint on material.
"""

import json
import sys

import numpy as np

import module_checks as C

LABEL = "CHASSIS_FRAME_FRONT_MODULE"
LEDGE = 2.0
CLEAR = 1.0


def footprint(shape, x, y, r, z, step=0.25):
    """(fraction on material, widest |Y| ledge inboard of material) over the post disc at height z."""
    pts, on = 0, 0
    sy = 1.0 if y > 0 else -1.0
    ledge = 0.0
    for dx in np.arange(-r + step / 2, r, step):
        for dy in np.arange(-r + step / 2, r, step):
            if dx * dx + dy * dy > (r - 0.05) ** 2:
                continue
            pts += 1
            if C.point_in(shape, (x + dx, y + dy, z)):
                on += 1
            else:
                # how far inboard of the nearest material along Y at this X
                for k in range(1, 41):
                    if C.point_in(shape, (x + dx, y + dy + sy * 0.1 * k, z)):
                        ledge = max(ledge, 0.1 * k)
                        break
                else:
                    ledge = max(ledge, 99.0)
    return on / pts, ledge


def lowest_material(shape, x, y_abs, sy, z_top=55.9):
    """Lowest Z of the material column continuous down from z_top at (x, sy*y_abs); None if empty there."""
    segs = C.ray(shape, (x, sy * y_abs, 0.0), (0, 0, 1))
    for a, b in segs:
        if a - 1e-6 <= z_top <= b + 1e-6:
            return a
    return None


def main():
    entry, tree, leaves = C.droid_tree()
    r = C.Report("check_d128_driver_posts")
    m = entry.D128
    front = C.find(leaves, LABEL).shape
    corbels = entry.d128_post_corbels()
    x, rp = m["post_x"], m["post_r"]

    # 1. Landed, one solid, volume.
    solids = front.solids()
    bare = front
    for c in corbels:
        bare = bare - c
    inside = min(C.frac_inside(c, front) for c in corbels)
    own = sum(C.volume(c) for c in corbels)
    in_deck = sum(C.common(c, C.blk((30.0, 50.0, 34.0, 40.0, 50.0, 56.0))) +
                  C.common(c, C.blk((30.0, 50.0, -40.0, -34.0, 50.0, 56.0))) for c in corbels)
    r.check("corbels_landed_one_solid", len(solids) == 1 and inside > 0.999 and len(bare.solids()) == 1,
            solids=len(solids), corbel_inside_module=round(inside, 4), corbel_mm3=round(own, 2),
            net_added_mm3=round(own - in_deck, 2), run_into_deck_mm3=round(in_deck, 2))

    for sy in (1.0, -1.0):
        y = sy * m["post_y"]
        tag = "pY" if sy > 0 else "nY"

        # 2. Footprint on material.
        frac, ledge = footprint(front, x, y, rp, 55.8)
        frac0, ledge0 = footprint(bare, x, y, rp, 55.8)
        r.check(f"post_{tag}_footprint_on_material", frac > 0.9 and ledge <= LEDGE,
                fraction=round(frac, 3), widest_ledge_mm=round(ledge, 2), before=dict(fraction=round(frac0, 3), ledge=round(ledge0, 2)))

        # 3. Slope 45 degrees or steeper, joined to the tub wall.
        prof = []
        y_top = m["slope"] - m["top_z"]
        for ya in np.arange(y_top + 0.2, 33.91, 0.2):
            prof.append((round(float(ya), 2), lowest_material(front, x, float(ya), sy)))
        zs = [z for _, z in prof]
        ok_cont = all(z is not None for z in zs)
        drops = [zs[i] - zs[i + 1] for i in range(len(zs) - 1)] if ok_cont else [99.0]
        # joined: one material column from the corbel's foot down through the deck at |Y| 34.25
        deck = C.ray(front, (x, sy * 34.25, 0.0), (0, 0, 1))
        joined = any(a <= 52.0 + 1e-3 and b >= 55.9 for a, b in deck)
        r.check(f"post_{tag}_corbel_slope_45_and_joined", ok_cont and max(drops) <= 0.2 + 1e-3 and joined,
                profile=prof[::3], max_drop_per_0p2=round(max(drops), 3), deck_column=[tuple(round(v, 2) for v in s) for s in deck])

        # 4. Clearance to everything else in the tree.
        # Things wholly above the deck top (harness reserves lying on it) are as near the corbel as
        # they are to the deck; for them the corbel must only stay at or below the deck top.
        corbel = corbels[0 if sy > 0 else 1]
        cb = C._box(corbel)
        deck_top = m["top_z"]
        gap, who, above = 5.0, None, []
        for lf in leaves:
            if lf.label == LABEL or not C._hit(cb, lf.box, 5.0):
                continue
            d = C.distance(corbel, lf.solid)
            if lf.box[2] >= deck_top - 1e-6:
                above.append((round(d, 2), lf.label))
            elif d < gap:
                gap, who = d, lf.label
        r.check(f"post_{tag}_corbel_clear_{CLEAR}mm_below_deck_top", gap >= CLEAR and cb[5] <= deck_top + 1e-6,
                nearest_mm=round(gap, 2), nearest=who, corbel_top_z=round(cb[5], 3), on_deck_nearest=sorted(above)[:3])

        # 5. The pilot is untouched.
        z0, z1 = entry.FRAME_FIX["post_z"]
        pr = entry.FRAME_FIX["post_r"]
        empty = all(not C.point_in(front, (x + (pr - 0.1) * np.cos(a), y + (pr - 0.1) * np.sin(a), z))
                    for a in np.linspace(0, 2 * np.pi, 8, endpoint=False) for z in (z0 + 0.3, (z0 + z1) / 2, z1 - 0.3))
        walled = all(C.point_in(front, (x + (pr + 0.15) * np.cos(a), y + (pr + 0.15) * np.sin(a), z))
                     for a in np.linspace(0, 2 * np.pi, 8, endpoint=False) for z in (z0 + 0.3, (z0 + z1) / 2, z1 - 0.3))
        r.check(f"post_{tag}_pilot_open_and_walled", empty and walled, open=empty, walled=walled)

        # 6. Planted: without the corbel the post is half over air.
        r.check(f"planted_post_{tag}_half_over_air_without_corbel", frac0 < 0.6 and ledge0 > LEDGE,
                fraction=round(frac0, 3), ledge=round(ledge0, 2))

    r.finish()


if __name__ == "__main__":
    main()
