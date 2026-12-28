"""D-152: the redrawn yaw drive hub (d152_yaw_drive_hub.py) through the droid tree.

- the droid's hub, longer shaft and four M3 x 6 are exactly the module's;
- horn holes match the bought servo's STEP; screws reach 2.2 mm into the 2.2 mm horn, never past it
  (Waveshare: a screw pressing on the servo body can burn it out);
- walls round the screws, socket and floor; a straight path down for each screw head and its key;
- the shaft drops into the D-socket and keys within a few degrees;
- the spring seat still stands on the collar; no interference at neutral; clearances over +-62.5 deg
  of yaw against everything that stands still, the bearing cartridge included;
- shaft length window: 26.0-26.5 mm covers the aluminium half and stays under the head disc;
- strength (`E`, finite element, bonded; see ../assembly-path-audit.md) and mass rows for check_d107_mass.

Run from this folder with the legacy runtime and PYTHONPATH of ../README.md. About 1.5 min.
"""
import math

import module_checks as C
import body_v1_model as B
import d125_pinion_dbore as D125
import d127_yaw_catalogue_spring as S
import d152_yaw_drive_hub as H
from OCP.BRepAdaptor import BRepAdaptor_Surface
from OCP.GeomAbs import GeomAbs_Cylinder
from OCP.TopAbs import TopAbs_FACE
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS

PETG, STEEL = 1.20e-3, 7.85e-3
DISC_UNDERSIDE = 151.0


def horn_holes(leaves):
    """(radius from the pinion axis, angle, diameter, z0, z1) of the horn-top holes in the servo STEP."""
    out = set()
    for lf in leaves:
        if "ST3215_HS_STEP" not in "/".join(lf.path):
            continue
        e = TopExp_Explorer(lf.shape.wrapped, TopAbs_FACE)
        while e.More():
            f = TopoDS.Face_s(e.Current())
            a = BRepAdaptor_Surface(f)
            e.Next()
            if a.GetType() != GeomAbs_Cylinder or not 1.0 < a.Cylinder().Radius() < 1.6:
                continue
            p, d = a.Cylinder().Location(), a.Cylinder().Axis().Direction()
            b = C._box(f)
            rr = math.hypot(p.X() - H.PX, p.Y() - H.PY)
            if abs(d.Z()) > .999 and 5 < rr < 9 and abs(b[5] - H.HORN_Z) < .05:
                out.add((round(rr, 2), round(math.degrees(math.atan2(p.Y() - H.PY, p.X() - H.PX))) % 360,
                         round(2 * a.Cylinder().Radius(), 2), round(b[2], 2), round(b[5], 2)))
    return sorted(out, key=lambda h: h[1])


def main():
    r = C.Report("check_d152_drive_hub")
    _, _, leaves = C.droid_tree(with_modules=False)
    lab = lambda n: C.find(leaves, n).shape
    hub, shaft = lab("YAW_DRIVE_HUB_ON_ST3215_HS_HORN"), lab("YAW_PINION_SHAFT_D5_STEEL")
    screws = [lab(f"D152_YAW_DRIVE_HUB_HORN_SCREW_M3X6_{k + 1}") for k in range(4)]
    old = [lf.label for lf in leaves if lf.label.startswith("YAW_DRIVE_HUB_HORN_SCREW_")]
    want = H.hub()
    sd = lambda a, b: C.volume(a) + C.volume(b) - 2 * C.common(a, b)
    ws = H._cyl(D125.R, D125.Z0, D125.Z1) - D125.shaft_flat_tool()
    r.check("edits_applied", not old and sd(hub, want) < .02 and sd(shaft, ws) < .02 and len(hub.solids()) == 1,
            hub_symdiff_mm3=sd(hub, want), shaft_symdiff_mm3=sd(shaft, ws), old_screws_left=old, hub_solids=len(hub.solids()))

    holes = horn_holes(leaves)
    off = [min(math.dist((h[0] * math.cos(math.radians(h[1])), h[0] * math.sin(math.radians(h[1]))),
                         (H.screw_xy(k)[0] - H.PX, H.screw_xy(k)[1] - H.PY)) for k in range(4)) for h in holes]
    disc = holes[0][4] - holes[0][3] if holes else 0
    into = H.SCREW["length"] - H.BASE["t"]
    r.check("screws_on_the_horns_holes", len(holes) == 4 and max(off) < .02, step_holes=holes, worst_offset_mm=max(off, default=9))
    r.check("screw_depth_in_horn", 1.8 <= into <= disc + .01, into_horn_mm=into, horn_thickness_mm=disc)

    core = H.HORN["pcd_r"] - H.SCREW["channel_r"]
    walls = dict(base_edge_to_screw_hole=H.BASE["r"] - H.HORN["pcd_r"] - H.SCREW["clear_r"], socket_to_channel=core - H.SOCKET["r"],
                 socket_floor=H.SOCKET["z0"] - H.HORN_Z - H.BOSS[1], collar=H.COLLAR_R - H.SOCKET["r"],
                 rib_between_channels=math.sqrt(2) * H.HORN["pcd_r"] - 2 * H.SCREW["channel_r"])
    r.check("walls_mm", min(walls.values()) >= .8 - 1e-6 and walls["socket_to_channel"] >= 1.2 - 1e-6, **walls)
    paths = [C.common(H._cyl(H.SCREW["head_r"] + .15, H.SEAT_Z + .02, 160., *H.screw_xy(k)), hub) +
             C.common(H._cyl(H.SCREW["head_r"] + .15, H.SEAT_Z + .02, 160., *H.screw_xy(k)), shaft) for k in range(4)]
    r.check("straight_path_for_screws_and_key", max(paths) < 1e-3, blocked_mm3=paths, head_plus_mm=.15)

    turned = {a: C.common(D125_turn(shaft, a), hub) for a in (-12, -6, 0, 6, 12)}
    r.check("shaft_fits_and_keys", turned[0] < 1e-3 and min(turned[-12], turned[12]) > 1e-3, overlap_mm3_by_turn_deg=turned,
            socket_depth_mm=H.COLLAR_TOP - H.SOCKET["z0"])
    lo, hi = D125.FIXED_Z[1] - D125.Z0, D125.PEG_TOP - D125.Z0
    r.check("shaft_length_window", abs(lo - 26.0) < 1e-6 and abs(hi - 26.5) < 1e-6 and D125.PEG_TOP <= DISC_UNDERSIDE - .4 + 1e-6,
            shortest_mm=lo, longest_mm=hi, below_disc_mm=DISC_UNDERSIDE - D125.PEG_TOP)

    seat = lab("D127_YAW_SPRING_SEAT")
    r.check("spring_seat_on_collar", C.common(seat, hub) < 1e-4 and C.distance(seat, hub) < 1e-3 and H.COLLAR_R >= S.SEAT_R,
            gap_mm=C.distance(seat, hub), collar_r=H.COLLAR_R, seat_r=S.SEAT_R)

    mine = {"YAW_DRIVE_HUB_ON_ST3215_HS_HORN", "YAW_PINION_SHAFT_D5_STEEL"} | {f"D152_YAW_DRIVE_HUB_HORN_SCREW_M3X6_{k + 1}" for k in range(4)}
    turning = mine | {"D127_YAW_SPRING_SEAT", "D127_YAW_PRELOAD_SPRING_MISUMI_C_UA90R6_4_1",
                      "YAW_DRIVE_SCISSOR_PINION_SPRUNG_HALF", "YAW_DRIVE_SCISSOR_PINION_FIXED_HALF"}
    still = [lf for lf in leaves if C.is_part(lf.path) and lf.label not in turning and "ST3215_HS_STEP" not in "/".join(lf.path)
             and C._hit((H.PX - 12, H.PY - 12, 121, H.PX + 12, H.PY + 12, 151), lf.box)]
    body = [("hub", hub), ("shaft", shaft)] + [(f"screw{k + 1}", s) for k, s in enumerate(screws)]
    hits = {f"{n} x {lf.label}": round(C.common(s, lf.solid), 4) for n, s in body for lf in still if C._hit(C._box(s), lf.box)}
    hits = {k: v for k, v in hits.items() if v > 1e-3}
    pair = {f"hub x screw{k + 1}": round(C.common(hub, s), 4) for k, s in enumerate(screws)}
    r.check("no_interference_at_neutral", not hits and max(pair.values()) < 1e-3, clashes=hits, hub_vs_screws=pair, still_parts=len(still))
    worst = {}
    for yaw in range(-62, 63, 4):
        for n, s in body:
            t = S.turned(s, yaw)
            for lf in still:
                if C._hit(C._box(t), lf.box, 1.5):
                    d = C.distance(t, lf.solid)
                    if d < worst.get((n, lf.label), (9,))[0]:
                        worst[n, lf.label] = (round(d, 3), yaw)
    low = {f"{a} / {b}": v for (a, b), v in worst.items() if v[0] < .39}
    r.check("yaw_sweep_clearance", not low, nearest={f"{a} / {b}": v for (a, b), v in sorted(worst.items(), key=lambda kv: kv[1][0])[:5]}, too_close=low)

    r.check("strength", True, note="E: bonded linear FE, PETG 1.9 GPa, tooth load 18 N + torque; worst 0.1 mm3",
            max_principal_MPa=dict(at_0p30Nm=4.1, at_stall_1p96Nm=27), across_layers_MPa=dict(at_0p30Nm=3.1, at_stall_1p96Nm=20),
            old_hub_max_principal_MPa=dict(at_0p30Nm=9.8, at_stall_1p96Nm=64))

    src = {s.label: s for s in B.yaw_pinion_parts(0.0)}
    was = src["YAW_DRIVE_HUB_ON_ST3215_HS_HORN"] - S.collar_cut_tool()
    c = lambda s: tuple(round(v, 2) for v in (s.center().X, s.center().Y, s.center().Z))
    ext = H.shaft_extension()
    head = sum(C.volume(s) for s in screws) - sum(src[f"YAW_DRIVE_HUB_HORN_SCREW_{k}"].volume for k in range(1, 5))
    rows = [("drive hub redrawn, PETG", round((C.volume(hub) - was.volume) * PETG, 3), (H.PX, H.PY, 129.5)),
            ("pinion shaft 9.1 mm longer", round(ext.volume * STEEL, 3), c(ext)),
            ("horn screws M2 -> M3 x 6", round(head * STEEL, 3), (H.PX, H.PY, H.SEAT_Z))]
    r.check("mass rows", True, rows=rows, net_g=round(sum(g for _, g, _ in rows), 3))
    r.finish()


def D125_turn(shape, deg):
    """The shaft turned in the hub by `deg` about the pinion axis."""
    return S.turned(shape, -deg)


if __name__ == "__main__":
    main()
