"""CH-066: the MISUMI C-UY3-15 nose cap return springs in the final chassis tree.

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md (chassis tree only,
about 1 min). Measures, on the chassis tree with the droid edits applied:

1. Both springs are the C-UY3-15 model (OD 3.0, wire 0.23) and span pocket floor to cap at rest.
2. Fit: OD 3.0 in the Ø3.3 pocket (radial clearance), and no spring overlaps any part at rest or with
   the cap at its 3 mm stop (cap, magnet and springs moved/compressed together).
3. Guidance: the unguided span between the seat face and the cap at rest, against the coil OD.
4. Catalogue band (free length 15 +-1.5, rate 0.098 +-10 %): every spring still pushes at rest, the
   pair holds the cap against its own weight by a wide margin, the stop stays inside MISUMI's Fmax
   (L x 75 %) and above the solid length. Forces at rest, at the nominal 0.71 mm Hall trip and at
   the stop, against the dropped RS PRO 821245 (2.41 / 2.67 / 3.49 N).
5. The springs are slightly magnetic: their distance to the Hall sensor, for the bench check.
"""

from build123d import Location

import body_v1_model as B
import module_checks as C

S = None  # NOSE_SPRING_FIX from the entry
TRIP = 0.71                  # nominal Hall trip, mm of cap travel (D-013)
PETG = 1.27e-3               # g/mm3
G = 9.81e-3                  # N per g
RS_PRO = (2.41, 2.67, 3.49)  # pair N at rest, trip, stop (D-020)


def walk(tree, entry):
    out = {}

    def rec(node, loc):
        kids = list(node.children) if getattr(node, "children", None) else []
        if kids:
            for kid in kids:
                rec(kid, loc * node.location)
        else:
            out.setdefault(node.label or f"?{len(out)}", entry._shifted(node, loc))
    rec(tree, Location())
    return out


def overlap(a, b):
    common = a & b
    return sum(s.volume for s in common.solids()) if common is not None else 0.0


def main():
    entry = C.load_entry()
    s = entry.NOSE_SPRING_FIX
    r = C.Report("check_ch066_nose_springs")
    parts = walk(entry._apply_droid_cuts(B.chassis_v1_reference(), strict=False), entry)
    C.log("chassis tree built")
    skip = ("RESERVE", "KEEP_OUT", "CORRIDOR", "SLIDE_PATH", "OPTICAL_AXIS", "PHYSICS", "AXES", "HARNESS_", "TRAVEL")
    solid = {k: v for k, v in parts.items() if not any(t in k for t in skip)}
    springs = {k: v for k, v in solid.items() if k.startswith("BALL_NOSE_RETURN_SPRING_")}

    x0, cap_x = B.NOSE_SPRING_POCKET[1], B.TACTILE_CAP_INNER_X
    seat_face = cap_x - B.TACTILE_NOSE_TRAVEL
    rest, stop = cap_x - x0, cap_x - B.TACTILE_NOSE_TRAVEL - x0

    # 1. The model.
    sizes = {k: v.bounding_box().size for k, v in springs.items()}
    ok = sorted(springs) == ["BALL_NOSE_RETURN_SPRING_L", "BALL_NOSE_RETURN_SPRING_R"] and all(
        abs(z.Y - s["od"]) < 0.01 and abs(z.Z - s["od"]) < 0.01 and abs(z.X - rest) < 0.01 for z in sizes.values())
    r.check("springs_are_c_uy3_15_at_rest", ok, springs=sorted(springs),
            od=[round(z.Y, 3) for z in sizes.values()], installed_length=[round(z.X, 3) for z in sizes.values()])

    # 2. Fit and clearance at rest and at the stop.
    r.check("od_in_pocket_radial_clearance", B.NOSE_SPRING_POCKET[0] - s["od"] / 2.0 >= 0.1,
            pocket_d=2 * B.NOSE_SPRING_POCKET[0], spring_od=s["od"], radial=B.NOSE_SPRING_POCKET[0] - s["od"] / 2.0)
    others = {k: v for k, v in solid.items() if k not in springs}
    clash = {}
    for name, sp in springs.items():
        for k, v in others.items():
            if _near(sp, v):
                vol = overlap(sp, v)
                if vol > 1e-3:
                    clash[f"{name}/{k}"] = round(vol, 3)
    r.check("springs_clear_at_rest", not clash, clashes=clash)
    moving = ("BALL_NOSE_TOUCH_CAP", "BALL_NOSE_MAGNET")
    back = Location((-B.TACTILE_NOSE_TRAVEL, 0, 0))
    fixed = {k: v for k, v in others.items() if not k.startswith(moving)}
    moved = {k: entry._shifted(v, back) for k, v in others.items() if k.startswith(moving)}
    ro = s["od"] / 2.0
    clash = {}
    for (y, z), side in zip(B.NOSE_SPRING_YZ, "LR"):
        comp = entry._x_cyl(ro, x0, x0 + stop, y, z) - entry._x_cyl(ro - s["wire"], x0 - 0.1, x0 + stop + 0.1, y, z)
        for k, v in {**fixed, **moved}.items():
            if _near(comp, v):
                vol = overlap(comp, v)
                if vol > 1e-3:
                    clash[f"{side}/{k}"] = round(vol, 3)
    r.check("springs_clear_at_3mm_stop", not clash, clashes=clash, stop_length=stop)

    # 3. Guidance: unguided span at rest against the coil OD.
    span = cap_x - seat_face
    r.check("unguided_span_at_rest", span <= s["od"] * 1.5, span=span, pocket_depth=seat_face - x0, od=s["od"],
            free_to_od=s["free"] / s["od"])

    # 4. Catalogue band.
    cap = solid["BALL_NOSE_TOUCH_CAP"]
    cap_g = cap.volume * PETG
    rows, worst = [], dict(min_rest=1e9, min_pair_rest=1e9, fmax_use=0.0)
    for L in (s["free"] - s["free_tol"], s["free"], s["free"] + s["free_tol"]):
        fmax = L * s["fmax"] / s["free"]          # MISUMI: Fmax = L x 75 %
        for k in (s["rate"] * (1 - s["rate_tol"]), s["rate"], s["rate"] * (1 + s["rate_tol"])):
            d_rest, d_stop = L - rest, L - stop
            worst["min_rest"] = min(worst["min_rest"], d_rest)
            worst["min_pair_rest"] = min(worst["min_pair_rest"], 2 * k * max(d_rest, 0.0))
            worst["fmax_use"] = max(worst["fmax_use"], d_stop / fmax)
            rows.append(dict(free=L, rate=round(k, 4), pair_rest=round(2 * k * d_rest, 3),
                             pair_stop=round(2 * k * d_stop, 3), stop_defl_of_fmax=round(d_stop / fmax, 3)))
    r.check("always_pushes_at_rest", worst["min_rest"] > 0, min_rest_compression=worst["min_rest"])
    r.check("holds_cap_against_its_weight", worst["min_pair_rest"] >= 10 * cap_g * G,
            min_pair_rest_N=worst["min_pair_rest"], cap_g=cap_g, ratio=worst["min_pair_rest"] / (cap_g * G))
    r.check("stop_inside_fmax", worst["fmax_use"] <= 1.0, worst_stop_deflection_of_fmax=worst["fmax_use"])
    r.check("stop_above_solid_length", stop - s["solid"] >= 1.0, stop_length=stop, solid=s["solid"])
    k, L = s["rate"], s["free"]
    nominal = tuple(round(2 * k * (L - rest + d), 3) for d in (0.0, TRIP, B.TACTILE_NOSE_TRAVEL))
    r.check("nominal_pair_force_rest_trip_stop", True, misumi_c_uy3_15=nominal, rs_pro_821245=RS_PRO, band=rows)

    # 5. Magnetic springs near the Hall sensor (informational).
    sensor = solid.get("BALL_NOSE_HALL_DRV5055A3_SOT23")
    d = min(C.distance(sp, sensor) for sp in springs.values()) if sensor is not None else None
    r.check("spring_to_hall_sensor_distance", sensor is not None, min_distance=d,
            note="SUS304-WPB is slightly magnetic; boot calibration and the item 19 bench sweep cover it")
    r.finish()


def _near(a, b, pad=0.05):
    ba, bb = a.bounding_box(), b.bounding_box()
    return not (ba.min.X > bb.max.X + pad or ba.max.X < bb.min.X - pad or ba.min.Y > bb.max.Y + pad
                or ba.max.Y < bb.min.Y - pad or ba.min.Z > bb.max.Z + pad or ba.max.Z < bb.min.Z - pad)


if __name__ == "__main__":
    main()
