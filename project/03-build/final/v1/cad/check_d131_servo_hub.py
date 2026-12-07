"""D-131 servo-bus hub: SCS-Y4 board in a pocket on the pitch-frame saddle floor.

Builds the head parts (catalog off) with the droid edits that matter inside the
head (DROID_REMOVES, the D-107 skin/collar/camera/clamp/PCB-12/fan-out leads and
camera ribbon, the D-120 roll output), adds the D-131 pocket, board, tape, plugs,
leads, coils and splice from d131_servo_bus_hub, then checks:

- the pocket fuses to the saddle as one valid solid and touches nothing else;
- the board sits on tape on the saddle floor, inside the pocket walls;
- static clearance of every new part to the other pitch-frame parts;
- a roll sweep (stop to stop, 1.5 deg) against every rolling part, the rolling
  fan-out leads, the camera ribbon and the 30 mm roll-crossing loop, and a
  pitch sweep against the yaw-frame parts;
- lead centrelines (pitch, roll, W47 servo run): clearance, bend radius, and
  that each 150 mm lead reaches with its excess fitting the coil envelope;
- the splice sits on the static pitch-frame run, not in the roll loop;
- the edits applied through the droid entry; mass rows for check_d107_mass.

Lead tubes are tested by centreline distance (tube Booleans miss clashes).
Run from this folder with the legacy runtime; PYTHONPATH = 03-head/v1/cad first,
then 02-body/v1/cad and '.', MAKAD_RELIEF_SERIAL=1. About 6 min.
"""
import math
import re
import numpy as np
from build123d import Compound, Location, Vector, Wire
import module_checks as C
import d107_umbilical as U
import d131_servo_bus_hub as D

STATIC_MIN, SWEEP_MIN, LEAD_MIN, BEND_MIN = .5, 1.0, .3, 1.5


def line(points):
    return Wire.make_polygon([tuple(map(float, p)) for p in points], close=False)


def trim(points, start=0., end=0.):
    p = np.asarray(points, float).tolist()
    def cut(pts, length):
        while length > 0 and len(pts) > 1:
            a, b = np.asarray(pts[-2]), np.asarray(pts[-1]); d = np.linalg.norm(b - a)
            if d <= length: pts.pop(); length -= d
            else: pts[-1] = (b - length * (b - a) / d).tolist(); length = 0
        return pts
    p = cut(p, end)
    p = cut(p[::-1], start)[::-1]
    return p


def rot_pts(points, axis, deg):
    """Rotate points (N,3) about a build123d Axis by deg (right hand)."""
    o = np.array([axis.position.X, axis.position.Y, axis.position.Z]); k = np.array([axis.direction.X, axis.direction.Y, axis.direction.Z])
    k = k / np.linalg.norm(k); t = math.radians(deg); p = np.asarray(points, float) - o
    return o + p * math.cos(t) + np.cross(k, p) * math.sin(t) + np.outer(p @ k, k) * (1 - math.cos(t))


def nearest(subject, pool, pad=4., skip=()):
    b = C._box(subject); best = (99., None)
    for n, s in pool.items():
        if n in skip or not C._hit(b, C._box(s), pad):
            continue
        d = C.distance(subject, s)
        if d < best[0]:
            best = (d, n)
    return best


def bend_radius(points):
    x = np.asarray(points, float); e = np.diff(x, axis=0); ln = np.linalg.norm(e, axis=1); t = e / ln[:, None]
    cosang = np.clip(np.einsum("ij,ij->i", t[:-1], t[1:]), -1, 1)
    kappa = 2.0 * np.tan(.5 * np.arccos(cosang)) / (.5 * (ln[:-1] + ln[1:]))
    return 1. / max(kappa.max(), 1e-9)


def main():
    entry = C.load_entry()
    import layout_model as m
    import head_harness as H
    import pcb_integration as P
    import d120_roll_horn_hub as D120
    parts = m.build_parts(catalog=False)
    C.log("head parts built")
    r = C.Report("check_d131_servo_hub")
    physical = {n: d["shape"] for n, d in parts.items()
                if d["kind"] == "physical" and not any(re.fullmatch(p, n) for p in entry.DROID_REMOVES)}
    frames = {n: d["frame"] for n, d in parts.items()}
    skin = "main_octagonal_skin_lower"
    physical[skin] = physical[skin] - U.opening() + U.collar()
    physical["main_octagonal_skin"] = physical["main_octagonal_skin"] + U.head_camera_mount()
    for n in ("C2_removable_open_rear_tray", "C2_tray_M2_-39", "C2_tray_M2_-19", "C2_ESP32_S3_Zero_23_5x18_footprint"):
        physical.pop(n, None)
    extra = {}
    loc = P.placements(12, entry._body, (0, 0, 0))[0][1]
    for name, sh in P.raw_parts(12):
        extra["PCB12_" + name] = P.placed_copy(sh, loc)
    for n, sh in U.camera_parts(U.HEAD_BOARD).items():
        extra["B0091_" + n] = sh
    extra["B0091_RETAINING_TIE"] = U.camera_tie(U.HEAD_BOARD, True)
    extra.update(CLAMP_JAW=U.clamp_bar(), CLAMP_COLLAR=U.collar())
    for n, sh in U.pcb12_plugs().items():
        extra["GHR_" + n] = sh
    inv = Location(tuple(-v for v in entry.HEAD_ORIGIN_IN_CHASSIS))
    for _, sh in D120.inserts(entry):
        extra[sh.label] = sh.moved(inv)
    for i, sh in enumerate(H.head_ffc(), 1):
        extra[f"W47_CAMERA_HEAD_STATIC_FFC_{i}"] = sh
    for n, s in extra.items():
        physical[n] = s; frames[n] = "R"
    pools = {f: {n: s for n, s in physical.items() if frames[n] == f} for f in ("Y", "P", "R")}
    saddle = pools["P"]["connected_pitch_frame_roll_servo_saddle"]

    # --- New parts ------------------------------------------------------------
    pocket, board, tape, plugs = D.pocket(), D.board(), D.tape(), D.plugs()
    coils = {k: D.slack(k) for k in D.SLACK}
    splice = D.splice_sleeve()
    hub = {"board": board, "tape": tape, **{f"plug_{k}": s for k, s in plugs.items()},
           **{f"coil_{k}": s for k, s in coils.items()}, "splice": splice}

    fused = saddle + pocket
    r.check("pocket_fuses_to_saddle", fused.is_valid and len(fused.solids()) == 1,
            valid=bool(fused.is_valid), solids=len(fused.solids()),
            added_mm3=C.volume(fused) - C.volume(saddle), pocket_mm3=C.volume(pocket))
    others = {n: s for n, s in pools["P"].items() if s is not saddle}
    pn = nearest(pocket, others)
    r.check("pocket_clear_of_other_pitch_parts", pn[0] >= STATIC_MIN, nearest=pn)

    # --- Seat -------------------------------------------------------------------
    gap_tape = C.distance(tape, saddle); pen = C.common(tape, saddle)
    x0, x1, y0, y1 = D.board_box()
    grid = [(x, y) for x in np.linspace(x0 + 2, x1 - 2, 7) for y in np.linspace(y0 + 2, y1 - 2, 9)]
    under = sum(fused.is_inside(Vector(x, y, D.FLOOR_Z - .3)) for x, y in grid) / len(grid)
    r.check("board_on_tape_on_saddle_floor", gap_tape < .02 and pen < .05 and under >= .9,
            tape_to_floor_gap=gap_tape, interpenetration_mm3=pen, floor_under_board=under,
            floor_z=D.FLOOR_Z, note="floor (with the pocket base) under 90 % of the outline; foam tape E 1.0 mm")
    wall_gap = C.distance(board, pocket)
    grip = D.FLOOR_Z + D.POCKET["top"] - D.BOARD_Z0
    r.check("board_located_by_pocket_walls", .2 <= wall_gap <= .4 and grip >= 2.5 and C.common(board, pocket) < 1e-3,
            lateral_clearance=wall_gap, wall_height_over_board=grip)

    # --- Static clearance on the pitch frame --------------------------------------
    allowed = {("tape", "connected_pitch_frame_roll_servo_saddle"), ("coil_ROLL", "connected_pitch_frame_roll_servo_saddle")}
    static, hits = {}, []
    pool_p = dict(pools["P"], D131_POCKET=pocket)
    for k, s in hub.items():
        best = (99., None)
        for n, t in pool_p.items():
            if (k, n) in allowed or (k == "coil_ROLL" and n == "D131_POCKET"):
                continue
            if k in ("tape", "board") and n == "D131_POCKET":
                continue
            if not C._hit(C._box(s), C._box(t), 4.):
                continue
            d = C.distance(s, t)
            if d < best[0]: best = (d, n)
            if d < 1e-3 and C._hit(C._box(s), C._box(t)) and C.common(s, t) > 1e-3: hits.append((k, n))
        static[k] = (round(best[0], 3), best[1])
    inner = [(a, b) for a in hub for b in hub if a < b and not ({a, b} <= {"board", "tape"} or (a.startswith("plug") and b == "board") or (b.startswith("plug") and a == "board"))
             and C._hit(C._box(hub[a]), C._box(hub[b])) and C.common(hub[a], hub[b]) > 1e-3]
    r.check("static_clear_on_pitch_frame", not hits and not inner and min(v[0] for v in static.values()) >= STATIC_MIN,
            minima=static, clashes=hits, between_new_parts=inner, allowed_contacts=sorted(allowed))

    # --- Sweeps ---------------------------------------------------------------
    rolls = [m.ROLL_STOP[0] + 1.5 * i for i in range(int(round((m.ROLL_STOP[1] - m.ROLL_STOP[0]) / 1.5)) + 1)]
    pitches = [m.PITCH_STOP[0] + 2. * i for i in range(int(round((m.PITCH_STOP[1] - m.PITCH_STOP[0]) / 2.)) + 1)] + [m.PITCH_STOP[1]]
    movers = dict(hub, pocket=pocket)
    rw, rhits = (99., None, None), []
    for roll in rolls:
        for k, s in movers.items():
            sp = s.rotate(m.ROLL_AXIS, -roll)          # hub into the rolling frame
            for n, t in pools["R"].items():
                if not C._hit(C._box(sp), C._box(t), 3.):
                    continue
                d = C.distance(sp, t)
                if d < rw[0]: rw = (round(d, 3), f"{k}/{n}", roll)
                if d < SWEEP_MIN: rhits.append((k, n, roll, round(d, 3)))
    r.check("roll_sweep_vs_rolling_parts", not rhits, poses=len(rolls), nearest=rw, under_min=rhits[:12])
    yw, yhits = (99., None, None), []
    for q in pitches:
        for k, s in movers.items():
            sp = s.rotate(m.PITCH_AXIS, q)
            for n, t in pools["Y"].items():
                if not C._hit(C._box(sp), C._box(t), 3.):
                    continue
                d = C.distance(sp, t)
                if d < yw[0]: yw = (round(d, 3), f"{k}/{n}", q)
                if d < SWEEP_MIN: yhits.append((k, n, q, round(d, 3)))
    r.check("pitch_sweep_vs_yaw_frame", not yhits, poses=len(pitches), nearest=yw, under_min=yhits[:12])

    # Rolling fan-out leads (R) and the roll-crossing loop (moves with both frames).
    rleads = {n: (np.asarray(p, float), .8 if n == "PCB12_J2_BRANCH" else (1.8 if n == "HEAD_CAMERA_HDMI" else (1. if n == "DISPLAY_POWER" else 1.5)))
              for n, p in H.lead_paths().items()}
    lw = (99., None, None)
    for roll in rolls:
        posed = {n: line(rot_pts(p, m.ROLL_AXIS, roll)) for n, (p, rad) in rleads.items()}
        posed["SERVO_ROLL_LOOP"] = line(H.servo_loop(roll, (0, m.ROLL_AXIS.position.Y, m.ROLL_AXIS.position.Z)))
        radii = {n: rad for n, (p, rad) in rleads.items()}; radii["SERVO_ROLL_LOOP"] = 1.5
        for k, s in movers.items():
            for n, w in posed.items():
                if not C._hit(C._box(s), C._box(w), radii[n] + 3.):
                    continue
                d = C.distance(s, w) - radii[n]
                if d < lw[0]: lw = (round(d, 3), f"{k}/{n}", roll)
    r.check("hub_clear_of_rolling_leads_and_loop", lw[0] >= SWEEP_MIN, nearest=lw, poses=len(rolls))

    # --- Lead centrelines -------------------------------------------------------
    (p_in, p_out), (r_in, r_out) = D.pitch_lead(), D.roll_lead()
    w47 = D.w47_servo_run()
    runs = {"pitch_in": (p_in, 4.5, 1.), "pitch_out": (p_out, 1., .5), "roll_in": (r_in, 4.5, 1.),
            "roll_out": (r_out, 1., .5), "w47": (w47, 4., .5)}
    own_skip = {"pitch_in": {"pitch_STS3045M_reference", "coil_PITCH"}, "pitch_out": {"coil_PITCH", "plug_C"},
                "roll_in": {"roll_STS3045M_reference", "coil_ROLL"}, "roll_out": {"coil_ROLL", "plug_B"},
                "w47": {"plug_A", "splice"}}
    lead_static, lead_roll, lead_pitch, lead_rleads, bends = {}, {}, {}, {}, {}
    pool_lead = dict(pool_p, **{k: v for k, v in hub.items() if k not in ("tape",)})
    for name, (pts, s0, s1) in runs.items():
        core = trim(pts, s0, s1); w = line(core)
        best = (99., None)
        for n, t in pool_lead.items():
            if n in own_skip[name] or not C._hit(C._box(w), C._box(t), D.LEAD_R + 4.):
                continue
            d = C.distance(w, t) - D.LEAD_R
            if d < best[0]: best = (d, n)
        lead_static[name] = (round(best[0], 3), best[1])
        best = (99., None, None); bestl = (99., None, None)
        for roll in rolls:
            wr = line(rot_pts(core, m.ROLL_AXIS, -roll))
            for n, t in pools["R"].items():
                if not C._hit(C._box(wr), C._box(t), D.LEAD_R + 3.):
                    continue
                d = C.distance(wr, t) - D.LEAD_R
                if d < best[0]: best = (d, n, roll)
            for n, (p, rad) in rleads.items():
                wl = line(p)
                if not C._hit(C._box(wr), C._box(wl), D.LEAD_R + rad + 3.):
                    continue
                d = C.distance(wr, wl) - D.LEAD_R - rad
                if d < bestl[0]: bestl = (d, n, roll)
            if name != "w47":
                lp = line(H.servo_loop(roll, (0, m.ROLL_AXIS.position.Y, m.ROLL_AXIS.position.Z)))
                d = C.distance(w, lp) - D.LEAD_R - 1.5
                if d < bestl[0]: bestl = (d, "SERVO_ROLL_LOOP", roll)
        lead_roll[name] = (round(best[0], 3), best[1], best[2])
        lead_rleads[name] = (round(bestl[0], 3), bestl[1], bestl[2])
        best = (99., None, None)
        for q in pitches:
            wq = line(rot_pts(core, m.PITCH_AXIS, q))
            for n, t in pools["Y"].items():
                if not C._hit(C._box(wq), C._box(t), D.LEAD_R + 3.):
                    continue
                d = C.distance(wq, t) - D.LEAD_R
                if d < best[0]: best = (d, n, q)
        lead_pitch[name] = (round(best[0], 3), best[1], best[2])
        bends[name] = round(bend_radius(pts), 3)
    ok = all(v[0] >= LEAD_MIN for v in lead_static.values()) and all(v[0] >= LEAD_MIN for v in lead_roll.values()) \
        and all(v[0] >= LEAD_MIN for v in lead_pitch.values()) and all(v[0] >= LEAD_MIN for v in lead_rleads.values())
    r.check("lead_centrelines_clear", ok, static_pitch_frame=lead_static, rolling_parts=lead_roll,
            rolling_leads_and_loop=lead_rleads, yaw_frame=lead_pitch, radius_mm=D.LEAD_R,
            note="own servo nozzle (first 4.5 mm), own coil and own plug excluded; static dressed leads, not flexing")
    r.check("lead_bend_radius", min(bends.values()) >= BEND_MIN, minimum_mm=BEND_MIN, radii=bends,
            note="E: static bends of 26 AWG servo leads at the plug exits; not a flexing run")
    slack = {k: D.slack_needed(runs_) for k, runs_ in (("PITCH", (p_in, p_out)), ("ROLL", (r_in, r_out)))}
    vol = {k: (lambda b: (b[1] - b[0]) * (b[3] - b[2]) * (b[5] - b[4]))(D.SLACK[k]) for k in D.SLACK}
    need = {k: slack[k] * math.pi * D.LEAD_R ** 2 / D.SLACK_PACKING for k in slack}
    r.check("leads_reach_with_coiled_excess", all(slack[k] >= 10. and vol[k] >= need[k] for k in slack),
            lead_mm=D.LEAD_LENGTH, routed_mm={k: D.LEAD_LENGTH - D.NOZZLE_PROUD - slack[k] for k in slack},
            excess_mm=slack, coil_envelope_mm3=vol, coil_needs_mm3=need, packing=D.SLACK_PACKING)
    s_pt, _ = D.point_back_from_end(w47, D.SPLICE_FROM_PLUG)
    from_anchor = D.path_length(w47) - D.SPLICE_FROM_PLUG
    r.check("splice_on_static_pitch_frame_run", from_anchor >= 15. and D.SPLICE_FROM_PLUG >= D.SPLICE_SLEEVE["length"] / 2 + 5.,
            splice_centre=s_pt.tolist(), from_roll_loop_anchor_mm=from_anchor, from_plug_mm=D.SPLICE_FROM_PLUG,
            w47_pitch_frame_run_mm=D.path_length(w47), old_run_to_pitch_servo_mm=D.path_length(H.SERVO_P_PATH_D107),
            note="tail 26 AWG E: about 20 mV loop drop at 2.8 A double stall")

    # --- Through the droid entry ------------------------------------------------
    from inspection_scene import parts_scene
    head = Compound(label="Head v1", children=[*parts_scene(parts).children]).moved(Location(entry.HEAD_ORIGIN_IN_CHASSIS))
    tree = entry._apply_droid_cuts(Compound(label="t", children=[head]), strict=False)
    found = {}

    def walk(n):
        kids = list(n.children) if getattr(n, "children", None) else []
        if not kids:
            found[n.label] = n
        for k in kids:
            walk(k)
    walk(tree)
    want = {"D131_SCS_Y4_SERVO_BUS_HUB_WITH_SOCKETS", "D131_HUB_FOAM_TAPE_E"} | {f"D131_HUB_MATED_5264_PLUG_{k}_E" for k in D.SOCKETS}
    sad = found.get("connected_pitch_frame_roll_servo_saddle")
    grew = (C.volume(sad) - C.volume(saddle)) if sad is not None else 0.
    r.check("droid_entry_applies_d131", want <= set(found) and abs(grew - (C.volume(fused) - C.volume(saddle))) < 1.,
            missing=sorted(want - set(found)), saddle_volume_added_mm3=grew)

    # --- Mass rows (head-local centres, pitch frame) -------------------------------
    def centre(s):
        b = C._box(s); return [(b[0] + b[3]) / 2, (b[1] + b[4]) / 2, (b[2] + b[5]) / 2]
    added = fused - saddle
    rows = [("SCS-Y4 board with sockets", 1.6, centre(board)), ("three mated 5264 plugs", .75, centre(board)),
            ("foam tape", .1, centre(tape)), ("splice and Feetech tail", .6, s_pt.tolist()),
            ("printed pocket on the saddle", D.DENSITY["pla"] * C.volume(added), centre(added))]
    r.check("mass rows", True, rows=[(n, round(g, 3), [round(v, 2) for v in c], "P") for n, g, c in rows],
            total_g=sum(g for n, g, c in rows),
            note="E: board/plug/tape/splice estimates; pocket = fused minus source saddle × PLA 1.24. Servo leads already in the 34.8 g servo mass; W47 inside its 15 g allowance")
    r.finish()


if __name__ == "__main__":
    main()
