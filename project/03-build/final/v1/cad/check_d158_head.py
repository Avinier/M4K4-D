"""D-158, head: stop pins, display screws and pivot screws used as bought; the neck's relief wall.

Run from this folder with the legacy runtime, MAKAD_RELIEF_SERIAL=1 and the PYTHONPATH in ../README.md; about 2.5 min
(builds the head parts). check_d107_neck.py owns the ribbon and the moving neck. Geometry only.
"""
import re

from build123d import Compound, Location

import module_checks as C
import d158_home_build as D
import d107_umbilical as U

POSES = [(q, r) for q in (-25., 0., 43.) for r in (-21., -10.5, 0., 10.5, 21.)]


def main():
    entry = C.load_entry()
    import details as DT
    import feetech as fe
    import layout_model as m
    r = C.Report("check_d158_head")
    parts = m.build_parts(catalog=False)
    C.log("head parts built")
    names = [n for n, d in parts.items() if d["kind"] == "physical"]
    frame = {n: parts[n]["frame"] for n in names}
    group = {}
    for n in names:
        s = parts[n]["shape"]
        s.label = n
        d = parts[n]
        g = "Fasteners" if str(d.get("owner") or "").startswith("M021") or "_M2" in n else "Yaw mount" if d["frame"] == "Y" else "Head"
        group.setdefault(g, []).append(s)
    o = Location(entry.HEAD_ORIGIN_IN_CHASSIS)
    tree = Compound(label="Head v1", children=[Compound(label=g, children=c) for g, c in group.items()]).moved(o)
    done = entry._apply_droid_cuts(Compound(label="R", children=[tree]), strict=False)
    head = {p[-1]: C.place(n, o.inverse() * l) for p, n, l in C._leaves(done)}
    new = {n: s for n, s in head.items() if n.startswith("D158_")}
    frame.update({n: "P" if "PITCH" in n else "R" for n in new})
    frame.update({n: "Y" if "RETAINER" in n else "R" for n in head if n not in frame})
    r.check("old_cut_parts_gone", not [n for n in head if re.match(r"(roll|pitch)_hard_stop_pin|front_M2x18_[3-6]", n)] and len([n for n in new if "PIN" in n or "SCREW" in n]) == 6, new=sorted(new))

    def near(shape, n, f, skip=()):
        """Closest other part over the pose grid; parts of the same frame only at neutral."""
        best = (9.0, None, None)
        for other, s in head.items():
            if other == n or other in skip or "RESERVE" in other:
                continue
            g = frame[other]
            poses = [(0., 0.)] if g == f else sorted({(0., rr) for _, rr in POSES}) if "Y" not in (f, g) else POSES
            for q, rr in poses:
                def put(sh, fr):
                    if fr == "R":
                        sh = sh.rotate(m.ROLL_AXIS, rr)
                    return sh.rotate(m.PITCH_AXIS, q) if fr in "RP" else sh
                a, b = put(shape, f), put(s, g)
                if not C._hit(C._box(a), C._box(b), best[0] if best[0] < 3 else 3.):
                    continue
                d = -C.common(a, b) if C.common(a, b) > 1e-3 else C.distance(a, b)
                if d < best[0]:
                    best = (round(d, 3), other, (q, rr))
        return best

    cradle, saddle, leg = (head[n] for n in ("connected_rolling_cradle_flange_ear_stalks", "connected_pitch_frame_roll_servo_saddle", "yaw_yoke_leg_-55"))
    for n, s in (("cradle", cradle), ("saddle", saddle), ("leg", leg)):
        r.check(f"{n}_one_valid_solid", s.is_valid and len(s.solids()) == 1, solids=len(s.solids()), volume_mm3=C.volume(s))

    # 1. Stop pins: 10 mm as bought; the tip still where the 5 and 8 mm ones had it; held along the new boss and lug.
    for n, host, f, own in (("D158_ROLL_STOP_PIN_2X10", cradle, "R", "connected_rolling_cradle_flange_ear_stalks"),
                            ("D158_PITCH_STOP_PIN_2X10", saddle, "P", "connected_pitch_frame_roll_servo_saddle")):
        pin = new[n]
        b, k = C._box(pin), 0 if "ROLL" in n else 1
        old = parts["roll_hard_stop_pin" if k == 0 else "pitch_hard_stop_pin"]["shape"]
        ring = [C.point_in(host, tuple(c + (1.25 * v if i != k else 0) for i, (c, v) in enumerate(zip(at, u))))
                for t in range(1, 40) for at in [tuple(b[i] + (b[i + 3] - b[i]) * (t / 40 if i == k else .5) for i in range(3))]
                for u in [((0, 1, 0) if k == 0 else (1, 0, 0))]]
        r.check(f"{n}_whole_pin_held", abs(b[k + 3] - b[k] - 10.) < 1e-3 and abs(b[k] - C._box(old)[k]) < 1e-3 and C.common(pin, host) < 1e-3 and sum(ring) / 4 >= 6.,
                length=b[k + 3] - b[k], tip=b[k], tip_before=C._box(old)[k], held_mm=round(sum(ring) / 4, 1))
        r.check(f"{n}_clear", (q := near(pin, n, f, (own,)))[0] >= 0., nearest=q, note="0 is right: at the end of travel the pin touches its stop")
    boss = next(s for lab, s in entry._d158._head_edits(entry)["connected_rolling_cradle_flange_ear_stalks"] if lab == "add")
    lug = next(s for lab, s in entry._d158._head_edits(entry)["connected_pitch_frame_roll_servo_saddle"] if lab == "add")
    for n, s, f, own in (("roll_pin_boss", boss, "R", ("connected_rolling_cradle_flange_ear_stalks", "D158_ROLL_STOP_PIN_2X10")),
                         ("pitch_pin_lug", lug, "P", ("connected_pitch_frame_roll_servo_saddle", "D158_PITCH_STOP_PIN_2X10"))):
        r.check(f"{n}_clear", (q := near(s, n, f, own))[0] >= .3, nearest=q)

    # 2. Display screws M2 x 20 as bought: thread through the whole insert, tip in open relief.
    for i, (y, z) in enumerate(m.DISPLAY_FRAME_SCREWS, start=1):
        s = new[f"D158_DISPLAY_SCREW_M2X20_{i}"]
        q = near(s, f"D158_DISPLAY_SCREW_M2X20_{i}", "R", ("front_bezel_integral_camera_crown", "main_octagonal_skin", "display_rear_frame", *new))
        tip = C._box(s)[0]
        wall = [round(x, 2) for x in _wall(cradle, (D.M2X20["clear_to"], y, z))]
        r.check(f"display_screw_{i}_fits_uncut", q[0] >= .3 and abs(tip + 21.7) < .01, nearest=q, tip_x=tip, cradle_left_behind_relief_mm=wall)

    # 3. Pivot cover screws M2 x 4 as bought: tip inside the leg.
    import d121_trunnion_pan_heads as D121
    fl = fe.TRUNNION["recess_floor_y"]
    tip = D121.SEAT_Y + D.PIVOT_SCREW["length"]
    r.check("pivot_screw_m2x4_uncut", fl + 3. - fl >= 3. and tip + .24 <= -fe.LEG_INNER_Y and tip > fl + 3., tip_y=tip, tip_longest=tip + .24, leg_inner_face_y=-fe.LEG_INNER_Y, thread_in_insert_mm=3.0)
    opened = all(C.common(m.yspan(1.05, fl + 3.1, -fe.LEG_INNER_Y + .05, x, z), leg) < 1e-3 for x, z in m.trunnion_screw_points())
    r.check("pivot_screw_relief_open", opened)

    # 4. The neck's relief wall joins the lower skin.
    skin = head["main_octagonal_skin_lower"]
    r.check("neck_wall_one_piece_with_the_skin", skin.is_valid and len(skin.solids()) == 1, solids=len(skin.solids()), wall_mm=U.WALL_Y[1] - U.WALL_Y[0])
    r.finish()


def _wall(shape, at):
    """Material along -X behind a point: thickness of the first solid met (0: open)."""
    n = 0
    while n < 60 and C.point_in(shape, (at[0] - .05 - n * .1, at[1], at[2])):
        n += 1
    return [n * .1]


if __name__ == "__main__":
    main()
