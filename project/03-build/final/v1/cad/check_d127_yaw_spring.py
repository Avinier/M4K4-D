"""D-127: MISUMI C-UA90R6-4-1 catalogue torsion spring on the yaw pinion, through the droid entry.

Builds the chassis + body droid tree (module_checks.droid_tree) and checks:
- the edits landed: the D-044 spring envelope is gone; the new spring and printed seat are
  the module's solids; hub collar, sprung half and housing carry their cuts and the lip;
- the coil rides on BO-047 with clearance; the seat's D-bore is clear of the shaft and
  keys on its flat (turned +-3 deg); key bearing stress (`E`) against PETG's 15 MPa screen;
- both catches: each arm sits GAP off its catch on the arm's outer side, and the catch
  faces cover the arm's centre height; the sprung half rests on the coil top;
- no interference at neutral between the new or changed parts and any other part;
- yaw sweep -62.5..+62.5 deg (2.5 deg steps; the pinion turns -yaw, head-borne parts
  turn +yaw about the yaw axis): the spring, seat and lip against every non-pinion part
  near the pinion, clearance >= 0.3 mm and no interference;
- the coil pushed onto the shaft by the catch forces stays clear of the bearing over the
  sweep;
- the housing notch: flange left under it, clear of the bearing wall and the screws;
- assembly: the pre-wound unit (seat, spring, both halves) slides down BO-047 from 30 mm
  above with the lug outward and touches nothing stationary on the way (the mesh lead-in
  is D-044's, so the driven gear is not tested here);
- spring load facts (`E`) and the catch stresses;
- mass rows for check_d107_mass.

Run from this folder with the legacy runtime, PYTHONPATH ../../../02-body/v1/cad:. (a few
minutes). Writes check_d127_yaw_spring-report.json. Re-run check_d125_pinion_dbore.py
(mirrored slot) and MAKAD_D109_MASS=1 check_d107_mass.py after it.
"""
import math

from build123d import Axis, Location

import module_checks as C
import body_v1_model as B
import d125_pinion_dbore as D125
import d127_yaw_catalogue_spring as S

YAWS = [2.5 * k for k in range(-25, 26)]
PETG, STEEL_OLD = 1.20e-3, 7.85e-3
PETG_SUSTAINED = 15.0
PINION_BORNE = ("D127_", "YAW_DRIVE_SCISSOR_PINION_", "YAW_PINION_SHAFT", "YAW_DRIVE_HUB")
HEAD_BORNE = ("YAW_HUB_", "YAW_ROTOR_", "PCB14_", "D107_ROTOR")


def solid_or_none(s):
    try:
        return s if s is not None and s.wrapped is not None and s.volume > 1e-6 else None
    except AssertionError:   # build123d asserts on an empty boolean result
        return None


def symdiff(a, b):
    return a.volume + b.volume - 2 * C.common(a, b)


def about_yaw_axis(shape, yaw):
    ax = B.BODY_AXIS_X
    return shape.moved(Location((-ax, 0, 0))).rotate(Axis.Z, yaw).moved(Location((ax, 0, 0)))


def main():
    r = C.Report("check_d127_yaw_spring")
    entry, _, leaves = C.droid_tree(with_modules=False, revb_pcb08=False)
    get = lambda lab: C.find(leaves, lab).shape
    spring = get("D127_YAW_PRELOAD_SPRING_MISUMI_C_UA90R6_4_1")
    seat = get("D127_YAW_SPRING_SEAT")
    hub = get("YAW_DRIVE_HUB_ON_ST3215_HS_HORN")
    sprung = get("YAW_DRIVE_SCISSOR_PINION_SPRUNG_HALF")
    fixed = get("YAW_DRIVE_SCISSOR_PINION_FIXED_HALF")
    shaft = get("YAW_PINION_SHAFT_D5_STEEL")
    housing = get("YAW_CARTRIDGE_HOUSING")
    bearing = get("YAW_BEARING_61810_2Z")
    clamp = get("YAW_BEARING_CLAMP_RING")
    lf = S.load_facts()

    # --- Edits landed ------------------------------------------------------
    old = [x for x in leaves if x.label == "YAW_SCISSOR_PRELOAD_TORSION_SPRING"]
    d_spring, d_seat = symdiff(spring, S.spring()), symdiff(seat, S.seat())
    cut_left = dict(hub_collar=C.common(hub, S.collar_cut_tool()), housing_notch=C.common(housing, S.housing_notch_tool()),
                    sprung_counterbore=C.common(sprung, S.sprung_cut_tool()))
    lip = C.common(sprung, S.tab())
    r.check("edits_applied", not old and d_spring < 1e-2 and d_seat < 1e-2 and max(cut_left.values()) < 1e-3
            and abs(lip - S.tab().volume) < 2e-2,
            old_spring_leaves=len(old), spring_symdiff_mm3=d_spring, seat_symdiff_mm3=d_seat,
            material_left_in_cuts_mm3=cut_left, lip_in_sprung_mm3=lip, lip_volume_mm3=S.tab().volume)

    # --- Coil and seat on the shaft ----------------------------------------
    radial = S.RM - S.D_W / 2 - B.YAW_SHAFT[0]
    r.check("coil_rides_on_shaft", radial >= 0.3 and C.common(spring, shaft) < 1e-4,
            installed_id=lf["installed_id"], radial_float=radial, spring_vs_shaft_mm3=C.common(spring, shaft))
    turn = lambda s, deg: S.turned(s, -deg)
    key = {deg: C.common(turn(seat, deg), shaft) for deg in (-3.0, 3.0)}
    w, hl = 2 * math.sqrt(B.YAW_SHAFT[0] ** 2 - D125.SHAFT_FLAT ** 2), S.SEAT_TOP - S.COLLAR_TOP

    def p(t):
        return round(4 * t / (hl * w * w), 1), round(6 * t / (hl * w * w), 1)
    stress = dict(nominal=p(lf["torque_Nmm"]), window_top=p(lf["torque_window_pm10deg"][1]),
                  assembly_wind=p(lf["rate_Nmm_per_deg"] * (S.WIND + 11.7)))
    r.check("seat_keyed_on_flat", C.common(seat, shaft) < 1e-4 and all(v > 1e-3 for v in key.values())
            and stress["window_top"][1] <= PETG_SUSTAINED,
            seat_vs_shaft_mm3=C.common(seat, shaft), turned_3deg_mm3=key, key_length=hl, flat_width=w,
            bearing_MPa_uniform_triangular=stress, petg_sustained_MPa=PETG_SUSTAINED,
            note="E; the preload loads the key one way, like BO-046's (D-125)")
    r.check("seat_on_hub_collar", C.common(seat, hub) < 1e-4 and C.distance(seat, hub) < 1e-3,
            seat_vs_hub_mm3=C.common(seat, hub), gap=C.distance(seat, hub), collar_top_z=S.COLLAR_TOP)

    # --- Catches -----------------------------------------------------------
    lo = S.lower_arm().moved(Location((0, 0, 0.2)))         # off the seat face: what is left is the post gap
    up = S.upper_arm().moved(Location((0, 0, -0.2)))        # off the counterbore floor: the groove-wall gap
    gap_lo, gap_up = C.distance(lo, seat), C.distance(up, sprung)
    post_top = seat.bounding_box().max.Z
    r.check("catches_engage", abs(gap_lo - S.GAP) < 0.02 and abs(gap_up - S.GAP) < 0.02
            and post_top >= S.Z_LOWER + S.D_W / 2 + 0.3 and S.TAB_BOTTOM <= S.Z_UPPER - 0.3
            and C.common(spring, seat) < 1e-4 and C.common(spring, sprung) < 1e-4,
            lower_arm_to_post=gap_lo, upper_arm_to_groove_wall=gap_up, post_top_over_arm_top=post_top - (S.Z_LOWER + S.D_W / 2),
            upper_catch_z=(S.TAB_BOTTOM, S.RECESS_TOP), upper_arm_centre_z=S.Z_UPPER,
            spring_vs_seat_mm3=C.common(spring, seat), spring_vs_sprung_mm3=C.common(spring, sprung),
            arm_trim_from_coil_axis=(lf["arm_trim_lower"], lf["arm_trim_upper"]))
    r.check("sprung_half_rests_on_coil", abs(S.RECESS_TOP - S.COIL_TOP - S.GAP) < 1e-6
            and B.YAW_PINION_Z[0] + B.YAW_SCISSOR_HALF_FACE - S.RECESS_TOP >= 1.2,
            coil_top=S.COIL_TOP, counterbore_floor=S.RECESS_TOP, bore_length_left=B.YAW_PINION_Z[0] + B.YAW_SCISSOR_HALF_FACE - S.RECESS_TOP,
            upper_arm_over_clamp_ring=S.Z_UPPER - S.D_W / 2 - B.YAW_CLAMP_RING[3],
            note="coil height is the close-wound estimate; set SPRING['coil_height'] from the received spring before printing")

    # --- Neutral interference ----------------------------------------------
    others = [x for x in leaves if not x.label.startswith(("D127_",))]
    hits = dict(spring=C.clashes(spring, others), seat=C.clashes(seat, others),
                sprung=C.clashes(sprung, [x for x in others if x.label != "YAW_DRIVE_SCISSOR_PINION_SPRUNG_HALF"]),
                housing=C.clashes(housing, [x for x in others if x.label != "YAW_CARTRIDGE_HOUSING"]))
    r.check("no_interference_at_neutral", not any(hits.values()), clashes=hits)

    # --- Yaw sweep ---------------------------------------------------------
    region = (S.PX - 14, S.PY - 14, 132.0, S.PX + 14, S.PY + 14, 152.0)
    near = [x for x in leaves if C.is_part(x.path) and C._hit(x.box, region) and not x.label.startswith(PINION_BORNE)]
    crop = C.bbox_shape(region)
    local = {x.label: (x.solid if x.label.startswith(HEAD_BORNE) else solid_or_none(x.solid & crop)) for x in near}
    moving = dict(spring=spring, seat=seat, lip=S.tab())
    worst = {}
    for yaw in YAWS:
        for name, feat in moving.items():
            f = S.turned(feat, yaw)
            fb = C._box(f)
            for x in near:
                part = about_yaw_axis(local[x.label], yaw) if x.label.startswith(HEAD_BORNE) else local[x.label]
                if part is None:
                    continue
                if not C._hit(fb, C._box(part), 1.0):
                    continue
                v = C.common(f, part)
                d = 0.0 if v > 1e-4 else C.distance(f, part)
                k = f"{name}|{x.label}"
                if k not in worst or d < worst[k][0]:
                    worst[k] = (round(d, 3), yaw, round(v, 4))
    low = {k: v for k, v in worst.items() if v[0] < 0.3}
    r.check("yaw_sweep_clearance", not low, min_clearance_by_pair=dict(sorted(worst.items(), key=lambda kv: kv[1][0])),
            parts_tested=sorted({x.label for x in near}), below_0p3=low,
            note="(min distance, yaw at min, interference mm3); the pinion turns -yaw, head-borne parts +yaw")

    # --- Coil float under the catch forces -------------------------------------
    ux, uy = S.coil_push_dir()
    fl = radial
    cl = {}
    for yaw in YAWS:
        a = math.radians(-yaw)
        dx, dy = fl * (ux * math.cos(a) - uy * math.sin(a)), fl * (ux * math.sin(a) + uy * math.cos(a))
        cl[yaw] = C.distance(S.turned(S.coil(), yaw).moved(Location((dx, dy, 0))), bearing)
    ymin = min(cl, key=cl.get)
    r.check("coil_float_clear_of_bearing", cl[ymin] >= 0.15, worst_clearance=cl[ymin], at_yaw=ymin,
            centred_clearance=C.distance(S.coil(), bearing), push_dir_world_yaw0=(ux, uy), float=fl,
            note="the preload pushes the coil onto the round side of the shaft (away from the flat); unloaded it could reach the bearing")

    # --- Housing notch -------------------------------------------------------
    tool = S.housing_notch_tool()
    src = B._yaw_housing()
    removed = C.common(src, tool)
    wall = S._cyl(B.YAW_HOUSING_WALL[1] - 0.01, B.YAW_HOUSING_WALL[2], B.YAW_HOUSING_WALL[3], B.BODY_AXIS_X, 0.0)
    pocket = S._cyl(B.YAW_SPRING[1] / 2 + 0.6, 130, 150, S.PX, S.PY)
    into_wall = C.common(tool - pocket, wall)
    screws = [B._yaw_polar(B.YAW_FLANGE_SCREW_R, d) for d in B.YAW_FLANGE_SCREW_DEG] + \
             [B._yaw_polar(B.YAW_CLAMP_SCREW_R, d) for d in B.YAW_CLAMP_SCREW_DEG]
    screw_gap = min(math.hypot(x - S.PX, y - S.PY) for x, y in screws) - S.NOTCH_R
    flange_left = S.NOTCH_Z[0] - B.YAW_HOUSING_FLANGE[2]
    r.check("housing_notch", flange_left >= 1.5 and into_wall < 1e-3 and screw_gap > 5.0,
            removed_mm3=removed, flange_left_under_notch=flange_left, notch_radius=S.NOTCH_R, notch_z=S.NOTCH_Z,
            into_bearing_wall_mm3=into_wall, nearest_screw_axis_beyond_notch=screw_gap)

    # --- Assembly: the pre-wound unit slides down BO-047 -----------------------------
    unit = [spring, seat, sprung, fixed]
    stationary = [x for x in leaves if C.is_part(x.path) and C._hit(x.box, (S.PX - 25, S.PY - 25, 130, S.PX + 25, S.PY + 25, 185))
                  and not x.label.startswith(PINION_BORNE) and not x.label.startswith(HEAD_BORNE)]
    corridor = C.blk((S.PX - 21, S.PX + 21, S.PY - 21, S.PY + 21, 134.0, 185.0))
    cropped = [(x.label, solid_or_none(x.solid & corridor)) for x in stationary]
    cropped = [(lab, s) for lab, s in cropped if s is not None]
    drop = []
    for k in range(1, 61):
        dz = 0.5 * k
        for u in unit:
            um = u.moved(Location((0, 0, dz)))
            ub = C._box(um)
            for label, s in cropped:
                if C._hit(ub, C._box(s)):
                    v = C.common(um, s)
                    if v > 1e-4:
                        drop.append((dz, label, round(v, 4)))
    r.check("prewound_unit_drops_in", not drop, clashes=drop[:10], tested_mm=30.0,
            note="lug outward (it is keyed to the flat, which faces -Y at neutral); the mesh lead-in is D-044's")

    # --- Load (E) -----------------------------------------------------------
    lever = S.Z_LOWER - S.SEAT_TOP
    post_sigma = 6 * lf["post_force_N"] * lever / (S.POST[0] * S.POST[1] ** 2)
    wall_p = lf["tab_force_N"] / ((S.S_UPPER - 0.6) * (S.RECESS_TOP - S.TAB_BOTTOM))
    r.check("spring_load", lf["stress_MPa"] <= lf["misumi_rated_stress_MPa"] and post_sigma <= PETG_SUSTAINED
            and wall_p <= PETG_SUSTAINED,
            **{k: v for k, v in lf.items()}, post_bending_MPa=post_sigma, groove_wall_bearing_MPa=wall_p,
            note="E; rate from MISUMI 1.4045 N.mm/deg (30 mm arms) re-based to the short arms; free-angle tolerance assumed +-10 deg")

    # --- Mass rows for check_d107_mass ----------------------------------------------
    w_, od, _, z0, z1 = B.YAW_SPRING
    old_ring = S._cyl(od / 2, z0, z1, S.PX, S.PY) - S._cyl(od / 2 - w_, z0 - 1, z1 + 1, S.PX, S.PY)
    src_parts = {s.label: s for s in B.yaw_pinion_parts(0.0)}
    body_hub = src_parts["YAW_DRIVE_HUB_ON_ST3215_HS_HORN"]
    body_sprung = src_parts["YAW_DRIVE_SCISSOR_PINION_SPRUNG_HALF"] - D125.sprung_slot_tool()
    c = lambda s: (round(s.center().X, 2), round(s.center().Y, 2), round(s.center().Z, 2))
    rows = [("D-044 spring envelope removed", round(-old_ring.volume * STEEL_OLD, 3), c(old_ring)),
            ("MISUMI C-UA90R6-4-1 (wire as trimmed)", round(S.spring_wire_volume() * S.SPRING["density"], 3), c(S.coil())),
            ("spring seat PETG", round(seat.volume * PETG, 3), c(seat)),
            ("hub collar cut", round(-C.common(body_hub, S.collar_cut_tool()) * PETG, 3), c(S.collar_cut_tool())),
            ("housing notch", round(-removed * PETG, 3), c(tool)),
            ("sprung half counterbore, groove and lip", round((sprung.volume - body_sprung.volume) * PETG, 3), (S.PX, S.PY, 146.8))]
    r.check("mass rows", True, rows=rows, net_g=round(sum(g for _, g, _ in rows), 3))
    r.finish()


if __name__ == "__main__":
    main()
