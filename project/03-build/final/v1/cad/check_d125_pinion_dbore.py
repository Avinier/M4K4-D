"""D-125: aluminium fixed pinion half on BO-047's D-flat, with the pre-wind peg, through
the droid entry.

Builds the chassis + body droid tree (module_checks.droid_tree) and checks:
- the shaft carries the stock's full-length flat (2.0 from the axis);
- the droid's fixed half is the fab half (d125_pinion_dbore.metal_half_local) plus
  the pressed Ø2 x 4 peg, in place;
- no interference between the half and the shaft at the nominal flat and at the
  stock's thickest flat (4.55 across), and the key engages (shaft turned ±3 deg);
- the peg: clear of the sprung half at neutral, stops the spring's +θ turn on the
  slot's end after about 1.2 deg, and lets the half wind about 12.9 deg the other way;
  clear of every other part; the slot leaves PETG ligaments to the bore and the root;
- sprung half and hub unchanged against the shaft;
- key bearing stress (`E`): 0.22 N.m preload + demand (0.22 paper peak, 0.30 proposed
  ceiling) on the 3.0 x 2.0 mm flat, uniform and triangular pressure; screened
  against 6061-T6 yield (240 MPa; 7075-T6 is about 500) and recorded for PETG (why);
- D-136: the 1.5 mm half sits on the land (Z 148.6-150.1), BO-047 and the peg stand
  0.5 mm proud of it, the peg still runs 1.8 mm into the slot; tooth face against the
  driven gear and Lewis bending (`E`) on the printed gear's teeth, D-127 spring, against
  the values D-044 accepted for 2 mm PETG halves with the 0.22 N.m spring;
- mass rows for check_d107_mass: half PETG -> aluminium, plus the steel peg.

Run from this folder with the legacy runtime, PYTHONPATH ../../../02-body/v1/cad:.
(about 1 min). Writes check_d125_pinion_dbore-report.json.
"""
import math

from build123d import Axis, Cylinder, Location

import module_checks as C
import d125_pinion_dbore as D
import d127_yaw_catalogue_spring as S
import body_v1_model as B

PRELOAD, PAPER_PEAK, CEILING = B.YAW_SCISSOR_PRELOAD_NM, 0.22, B.YAW_SERVO_TORQUE_LIMIT_NM
AL_YIELD, PETG_SUSTAINED = 240.0, 15.0
Y_LEWIS = 0.383   # z37, 20 deg full depth, as 02-body check_yaw_stage.py


def segment(r, d):
    return r * r * math.acos(d / r) - d * math.sqrt(r * r - d * d)


def turned(shape, deg):
    return shape.moved(Location((-D.PX, -D.PY, 0))).rotate(Axis.Z, deg).moved(Location((D.PX, D.PY, 0)))


def symdiff(a, b):
    return a.volume + b.volume - 2 * C.common(a, b)


def main():
    r = C.Report("check_d125_pinion_dbore")
    entry, _, leaves = C.droid_tree(with_modules=False, revb_pcb08=False)
    shaft = C.find(leaves, "YAW_PINION_SHAFT_D5_STEEL").shape
    fixed = C.find(leaves, "YAW_DRIVE_SCISSOR_PINION_FIXED_HALF").shape
    sprung = C.find(leaves, "YAW_DRIVE_SCISSOR_PINION_SPRUNG_HALF").shape
    hub = C.find(leaves, "YAW_DRIVE_HUB_ON_ST3215_HS_HORN").shape
    R, L = D.R, D.Z1 - D.Z0
    z0, z1 = D.FIXED_Z

    # --- Shaft -------------------------------------------------------------
    sb = shaft.bounding_box()
    want = math.pi * R * R * L - segment(R, D.SHAFT_FLAT) * L
    r.check("shaft_flat_full_length", abs(shaft.volume - want) < 1e-3 and abs(sb.min.Y - (D.PY - D.SHAFT_FLAT)) < 1e-6,
            volume=shaft.volume, expected=want, across_flat=R + D.SHAFT_FLAT)

    # --- Fixed half = fab half + peg ---------------------------------------
    made = D.metal_half_local().moved(Location((D.PX, D.PY, z0)))
    peg = D.peg_pin()
    d = symdiff(fixed, made + peg)
    r.check("droid_half_is_fab_half_plus_peg", d < 1e-2, symdiff_mm3=d, half_volume=made.volume, peg_volume=peg.volume)

    v = C.common(shaft, fixed)
    thick = Cylinder(R, L).moved(Location((D.PX, D.PY, (D.Z0 + D.Z1) / 2))) - D._minus_y_slab(D.BORE_FLAT, D.Z0 - 1, D.Z1 + 1, R + 1)
    v_thick = C.common(thick, fixed)
    r.check("shaft_clears_fixed_half", v < 1e-4 and v_thick < 1e-4, nominal_mm3=v, thickest_stock_flat_mm3=v_thick,
            clearance_nominal=D.BORE_FLAT - D.SHAFT_FLAT)
    play = math.degrees(math.atan2(math.sqrt(R * R - D.SHAFT_FLAT ** 2), D.SHAFT_FLAT) - math.acos(D.BORE_FLAT / R))
    hits = {deg: C.common(turned(shaft, deg), fixed) for deg in (-3.0, 3.0)}
    r.check("key_engages", all(h > 1e-3 for h in hits.values()), turned_3deg_mm3=hits, play_each_way_deg=play,
            note="play cannot open as lash while demand < preload: the preload loads the key one way")

    # --- Peg and slot ------------------------------------------------------
    s = D.SPRING_SENSE   # D-127: -1, the right-hand catalogue spring turns the half clockwise
    at = {deg: C.common(turned(sprung, s * deg), peg) for deg in (0.0, 0.8, 1.6, -12.4, -13.4)}
    r.check("peg_stop_and_travel", at[0.0] < 1e-4 and at[0.8] < 1e-4 and at[1.6] > 1e-4 and at[-12.4] < 1e-4 and at[-13.4] > 1e-4,
            peg_vs_sprung_mm3_by_turn_deg=at, spring_sense=s,
            note="deg in the spring's direction (x SPRING_SENSE for CCW-positive turns): stops on the slot end after ~1.2 deg "
                 "(0.39 mm at the pitch circle); winds ~12.9 deg the other way")
    others = [lf for lf in leaves if lf.label not in ("YAW_DRIVE_SCISSOR_PINION_FIXED_HALF",)]
    cl = C.clashes(peg, others)
    pb = peg.bounding_box()
    r.check("peg_clear_of_other_parts", not cl and pb.min.Z > D.SPRUNG_Z[0] + 0.1, clashes=cl,
            peg_bottom_above_sprung_bottom_mm=pb.min.Z - D.SPRUNG_Z[0])
    root_r = B.YAW_GEAR_MODULE * (B.YAW_GEAR_TEETH / 2 - 1.25)
    inner = D.PEG["r"] - D.SLOT["width"] / 2 - (R + 0.1)
    outer = root_r - (D.PEG["r"] + D.SLOT["width"] / 2)
    r.check("slot_ligaments_mm", inner >= 3.0 and outer >= 3.0, to_bore=inner, to_root=outer)

    r.check("sprung_half_and_hub_unchanged", C.common(shaft, sprung) < 1e-4 and C.common(shaft, hub) < 1e-4,
            sprung_mm3=C.common(shaft, sprung), hub_mm3=C.common(shaft, hub),
            note="hub bore stays round; the shaft is bonded in it")

    # --- Key bearing stress (E) --------------------------------------------
    w, hl = 2 * math.sqrt(R * R - D.SHAFT_FLAT ** 2), z1 - z0

    def p(t_nm):
        t = t_nm * 1000.0
        return round(4 * t / (hl * w * w), 1), round(6 * t / (hl * w * w), 1)
    sustained, peak, ceiling = p(PRELOAD), p(PRELOAD + PAPER_PEAK), p(PRELOAD + CEILING)
    r.check("fixed_half_key_bearing_stress", ceiling[1] <= AL_YIELD,
            flat_width=w, key_length=hl, preload_only_MPa=sustained, preload_plus_paper_peak_MPa=peak,
            preload_plus_ceiling_MPa=ceiling, aluminium_6061_yield_MPa=AL_YIELD,
            petg_sustained_screen_MPa=PETG_SUSTAINED, petg_fails=sustained[0] > PETG_SUSTAINED,
            note="E; the steel shaft side is far below its yield")

    # --- D-136: 1.5 mm half -------------------------------------------------
    above = Cylinder(30.0, 5.0).moved(Location((D.PX, D.PY, z1 + 2.5)))
    fb = (fixed - D.peg_pin()).bounding_box()
    proud = dict(half_z=(round(fb.min.Z, 3), round(fb.max.Z, 3)), thickness=round(fb.max.Z - fb.min.Z, 3),
                 shaft_proud=round(D.Z1 - z1, 3), peg_proud=round(pb.max.Z - z1, 3),
                 peg_into_slot=round(D.SPRUNG_Z[1] - pb.min.Z, 3), peg_grip_in_half=round(z1 - z0, 3),
                 droid_half_above_top_mm3=round(C.common(fixed, above), 4))
    r.check("d136_half_1p5_on_land", abs(proud["thickness"] - D.FIXED_T) < 1e-6 and abs(fb.min.Z - D.FIXED_Z[0]) < 1e-6
            and abs(proud["peg_proud"] - 0.5) < 1e-6 and abs(proud["peg_into_slot"] - 1.8) < 1e-6
            and abs(proud["droid_half_above_top_mm3"] - math.pi * (D.PEG["d"] / 2) ** 2 * 0.5) < 1e-3, **proud,
            note="only the peg stands above the half; its top is where the 2 mm half's face was (Z 150.6)")
    face = min(z1, B.YAW_GEAR_Z[1]) - max(z0, B.YAW_GEAR_Z[0])
    rp = B.YAW_GEAR_PITCH_RADIUS
    lf = S.load_facts()
    pre_new = lf["torque_window_pm10deg"][1] / 1000.0      # D-127 spring, top of its +-10 deg window
    loads = dict(preload_only=0.0, preload_plus_peak=B.YAW_PEAK_EXTERNAL_TORQUE_NM,
                 preload_plus_current_limit=B.YAW_SERVO_CURRENT_LIMIT_TORQUE_NM)
    lewis = lambda t_nm, b: round(t_nm * 1000.0 / rp / (b * B.YAW_GEAR_MODULE * Y_LEWIS), 1)
    now = {k: lewis(pre_new + v, face) for k, v in loads.items()}
    d044 = {k: lewis(PRELOAD + v, B.YAW_SCISSOR_HALF_FACE) for k, v in loads.items()}
    r.check("d136_tooth_load_on_printed_gear", face >= D.FIXED_T - 1e-6 and all(now[k] <= d044[k] for k in loads),
            face_on_driven_gear=round(face, 3), lewis_MPa_1p5_half_d127_spring=now,
            lewis_MPa_d044_accepted_2mm_0p22_spring=d044, d127_preload_window_top_Nm=round(pre_new, 4),
            note="E; Lewis on the narrower contact band; the wider PETG gear spreads it, so this is conservative")

    # --- Mass rows for check_d107_mass --------------------------------------
    t = B.YAW_SCISSOR_HALF_FACE
    petg = B._involute_gear(B.YAW_GEAR_TEETH, B.YAW_GEAR_MODULE, 0.0, t, 0.0, 0.0, D.PHASE) - \
        Cylinder(R, t + 2).moved(Location((0, 0, t / 2)))
    c_petg = (D.PX, D.PY, z0 + t / 2)      # the body's 2 mm PETG half
    c_half = (D.PX, D.PY, (z0 + z1) / 2)   # the 1.5 mm aluminium half (D-136)
    pc = pb.center()
    rows = [("fixed pinion half PETG removed", round(-petg.volume * D.DENSITY["petg"], 3), c_petg),
            ("fixed pinion half aluminium 1.5 mm", round(D.metal_half_local().volume * D.DENSITY["al7075"], 3), c_half),
            ("pre-wind peg ISO 8734 2x4", round(peg.volume * D.DENSITY["steel"], 3), (pc.X, pc.Y, pc.Z))]
    r.check("mass rows", True, rows=rows, net_g=round(sum(g for _, g, _ in rows), 3))
    r.finish()


if __name__ == "__main__":
    main()
