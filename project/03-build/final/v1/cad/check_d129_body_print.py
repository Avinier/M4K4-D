"""D-129: the two body-frame fixes from the 2026-12-05 body print-release review, measured on the droid tree.

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md; about 2 min.

1. J13 rear-right key: with only the body frame (and foot cassette, pins, bolts) on the chassis, a 2.5 mm
   hex key (R 1.443 across corners) reaches the (-22, -48) bolt head from above; and the other two
   top-driven J13 bolts still do (check_frame_assembly step 6, all three).
2. The key slot takes only the cradle corner (a Ø3.5 bore with straight sides out through the channel lip):
   it stays at least 0.2 mm from the PCB-08 board, and the board's -X edge still meets the end stop over
   Y -46.25..-43.
3. Keeper pilot: the Ø1.6 M2 pilot at (6.5, -19) has at least 1.0 mm of wall all round (was 0.2 mm to the
   +Y face); 1.6 mm to the new +Y face.
4. Keeper: its Ø2.2 hole stays inside the part (no break-out), and the M2 head (R 1.9) lies wholly on it.
5. Clear: the boss growth and the wider keeper keep CLEAR from every other part and reserve (the Pi
   included); the keeper still lifts straight off (+Z 10 mm) once its screw is out.
6. Planted: the cradle without the bore blocks the key, and the frame without the boss growth leaves
   0.2 mm of pilot wall.
"""

import numpy as np

import d107_umbilical as U
import module_checks as C

CLEAR = 0.3
KEY_R = 1.443


def wall_from_axis(shape, x, y, z, r_hole, angle):
    """Material thickness outward from a hole of radius r_hole along one direction (first solid segment)."""
    d = (np.cos(angle), np.sin(angle), 0.0)
    for a, b in C.ray(shape, (x, y, z), d):
        if b > r_hole + 0.05:
            return b - max(a, r_hole)
    return 0.0


def main():
    entry, _, leaves = C.droid_tree()
    r = C.Report("check_d129_body_print")
    m = entry.D129
    frame = C.find(leaves, "BODY_FRAME_MAIN_PRINT").shape
    by = {lf.label: lf for lf in leaves}

    # 1. J13 keys, body frame only (chassis parts + body frame, foot, pins and bolts).
    body_frame = ("BODY_FRAME_MAIN_PRINT", "BODY_FRAME_FRONT_LEFT_FOOT_CASSETTE", "BODY_CHASSIS_")
    frame_on = [lf for lf in leaves if lf.label.startswith(body_frame) and not lf.label.startswith("BODY_CHASSIS_M4_")
                or "CHASSIS_V1_REFERENCE" in lf.path]
    for k, (x, y) in enumerate(entry.J13_FIX["points"], start=1):
        head = by[f"BODY_CHASSIS_M4_HEAD_{k}"]
        key = entry._z_cyl(KEY_R, head.box[5] - 1.5, 200.0, x, y)
        hits = [(lf.label, round(C.common(key, lf.solid), 3)) for lf in frame_on
                if C._hit(C._box(key), lf.box, 0.0) and C.common(key, lf.solid) > 1e-3]
        r.check(f"J13_({x:.0f},{y:.0f})_key_from_above_body_frame_only", not hits, hits=hits)

    # 2. What the bore took.
    bore = entry.d129_j13_key_bore()
    old = U.pcb08_cradle()
    taken = C.common(bore, old)
    board = next(lf for lf in leaves if lf.label.endswith("_PCB") and "pcb-08" in lf.label)
    gap = C.distance(bore, board.solid)
    stop = []
    for yy in np.arange(-46.0, -43.1, 0.5):
        segs = [(a, b) for a, b in C.ray(frame, (board.box[0] + 0.05, float(yy), 112.8), (-1, 0, 0)) if b > 0]
        stop.append(round(max(segs[0][0], 0.0), 2) if segs else None)
    r.check("key_slot_takes_only_the_cradle_corner", 5.0 < taken < 25.0 and gap >= 0.2 and C.common(bore, frame) < 1e-3
            and all(s is not None and s <= 0.4 for s in stop),
            removed_mm3=round(taken, 2), gap_to_board_mm=round(gap, 3), end_stop_gap_mm_y_minus46_to_minus43=stop)

    # 3. Keeper pilot walls.
    px, py = 6.5, -19.0
    walls = {}
    for z in (111.3, 112.4, 113.5):
        for a in np.linspace(0, 2 * np.pi, 16, endpoint=False):
            walls[(z, round(float(np.degrees(a))))] = wall_from_axis(frame, px, py, z, 0.8, a)
    worst = min(walls.values())
    plus_y = min(v for (z, a), v in walls.items() if a == 90)
    r.check("keeper_pilot_wall_at_least_1mm", worst >= 1.0 and plus_y >= 1.5,
            min_wall_mm=round(worst, 3), plus_y_wall_mm=round(plus_y, 3),
            at=min(walls, key=walls.get))

    # 4. Keeper hole and head.
    keeper = by["D107_PCB08_REMOVABLE_KEEPER"]
    kwalls = [wall_from_axis(keeper.shape, px, py, 114.6, 1.1, a) for a in np.linspace(0, 2 * np.pi, 16, endpoint=False)]
    screw = by["D107_PCB08_KEEPER_M2X4"]
    hb = screw.box
    on = keeper.box[0] <= hb[0] and hb[3] <= keeper.box[3] and keeper.box[1] <= hb[1] and hb[4] <= keeper.box[4]
    r.check("keeper_hole_inside_and_head_on_keeper", min(kwalls) >= 0.8 and on and abs(keeper.box[4] - m["keeper_y1"]) < 0.01,
            keeper_hole_min_wall_mm=round(min(kwalls), 3), keeper_box=[round(v, 2) for v in keeper.box],
            head_box=[round(v, 2) for v in hb])

    # 5. Clearances of what changed, and the keeper's lift-off path.
    grow = C.blk(m["keeper_boss"])
    kgrow = C.blk((4.5, 9.0, -18.0, -16.6, 113.8, 115.4))
    lift = C.blk((4.5, 9.0, -21.9, -16.6, 115.4, 125.4))
    own = {"BODY_FRAME_MAIN_PRINT", "D107_PCB08_REMOVABLE_KEEPER", "D107_PCB08_KEEPER_M2X4"}
    for name, tool in (("boss_growth", grow), ("keeper_growth", kgrow)):
        near = []
        tb = C._box(tool)
        for lf in leaves:
            if lf.label in own or not C._hit(tb, lf.box, CLEAR + 1.0):
                continue
            if lf.vendor:
                # module_checks measures vendor STEPs as their box (the Pi's reaches Z 111.9); measure the real
                # part instead: its highest point under the growth's footprint, against the growth's underside.
                tops = []
                for x in np.arange(tb[0] - CLEAR, tb[3] + CLEAR + 1e-6, 0.5):
                    for y in np.arange(tb[1] - CLEAR, tb[4] + CLEAR + 1e-6, 0.5):
                        segs = C.ray(lf.shape, (float(x), float(y), 200.0), (0, 0, -1))
                        if segs:
                            tops.append(200.0 - min(a for a, _ in segs))
                near.append((round(tb[2] - max(tops), 3) if tops else 99.0, lf.label + " (real geometry, below)"))
            else:
                near.append((round(C.distance(tool, lf.solid), 3), lf.label))
        near.sort()
        r.check(f"{name}_clear_{CLEAR}mm", all(d >= CLEAR for d, _ in near), nearest=near[:3])
    blocked = [(lf.label, round(C.common(lift, lf.solid), 3)) for lf in leaves
               if lf.label not in {"D107_PCB08_REMOVABLE_KEEPER", "D107_PCB08_KEEPER_M2X4"}
               and C._hit(C._box(lift), lf.box, 0.0) and C.common(lift, lf.solid) > 1e-3]
    r.check("keeper_lifts_off_10mm_with_screw_out", not blocked, blocked=blocked)

    # 6. Planted.
    head = by["BODY_CHASSIS_M4_HEAD_1"]
    key = entry._z_cyl(KEY_R, head.box[5] - 1.5, 200.0, -22.0, -48.0)
    r.check("planted_cradle_without_bore_blocks_the_key", C.common(key, old) > 5.0, overlap_mm3=round(C.common(key, old), 3))
    bare = frame - grow
    r.check("planted_frame_without_boss_has_0p2mm_wall", wall_from_axis(bare, px, py, 112.4, 0.8, np.pi / 2) < 0.3,
            plus_y_wall_mm=round(wall_from_axis(bare, px, py, 112.4, 0.8, np.pi / 2), 3))
    r.finish()


if __name__ == "__main__":
    main()
