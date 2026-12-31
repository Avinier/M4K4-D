"""D-156: the battery tray in the tub (whole robot) and the holder on the regulator plate (chassis alone).

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md; about 1.5 min.
The contacts are E until the holder arrives: this proves the space they get, not that they work.
"""
import re

import chassis_harness as H
import d156_battery_tray as D
import module_checks as C

PACK = ("BATTERY_2S1P_18650_PACK",)
WITH_PACK = PACK + ("BATTERY_TUB_BOTTOM_HATCH", "J11A_HATCH_SCREW", "PACK_DISCONNECT", "M12_JST_XHP_3_PACK")


def main():
    entry, _, leaves = C.droid_tree()
    r = C.Report("check_d156_battery")
    get = lambda label: C.find(leaves, label).shape
    front, plate, hatch, tray = (get(n) for n in ("CHASSIS_FRAME_FRONT_MODULE", "TUB_BAY_MODULE_PLATE", "BATTERY_TUB_BOTTOM_HATCH", "BATTERY_TRAY_CH118"))
    board = get("BATTERY_BMS_PCB01_PACK_PROTECTION")
    pack = [lf for lf in leaves if any(p in "/".join(lf.path) for p in PACK)]

    r.check("pack_parts_present", len(pack) == 8, parts=[lf.label for lf in pack])
    gone = [lf.label for lf in leaves if re.match(r"PACK_STRAP|PACK_FOAM|BATTERY_END_STRAP|M12_CH103|M12_JST_PA|M12_BALANCE", lf.label)]
    r.check("old_pack_parts_gone", not gone, left=gone)
    r.check("tray_is_one_valid_solid", D.tray().is_valid and len(D.tray().solids()) == 1, volume_cm3=round(D.tray().volume / 1000, 2))
    for i, a in enumerate(pack):
        hits = C.clashes(a.shape, leaves, skip=PACK, min_vol=.01)
        own = [(b.label, round(C.common(a.shape, b.shape), 3)) for b in pack[i + 1:] if C._hit(a.box, b.box) and C.common(a.shape, b.shape) > .01]
        r.check(f"clear_{a.label}", not hits and not own, robot=hits, pack=own)
    plug = C.find(leaves, "M12_JST_XHP_3_PACK_BALANCE_PLUG_PARKED")
    r.check("parked_charge_plug_clear", not C.clashes(plug.shape, leaves, min_vol=.01, skip=("M12_JST_XHP_3_PACK",)))

    # The number that decides whether the tray works.
    for name in "AB":
        y0, y1 = D.cell_y(name)
        room = max(D.TUB_HY - y1, D.TUB_HY + y0)       # the + end
        r.check(f"spring_room_cell_{name}", abs(room - D.SPRING_ROOM) < 1e-6 and room >= 3.0, mm=round(room, 2), note="one squeezed contact, metal included; measure on receipt")
    for name, s in (("A", -1), ("B", 1)):       # solid tub wall behind each spring
        x = D.CELL_X[name]
        pad = C.blk((x - 5, x + 5, *sorted((s * (D.TUB_HY + .1), s * (D.TUB_HY + 1.4))), 36, 49))
        r.check(f"tub_wall_behind_spring_{name}", C.frac_inside(pad, front) > .999, solid=round(C.frac_inside(pad, front), 4))
    pad = C.blk((D.CELL_X["A"] - 5, D.CELL_X["A"] + 5, D.TRAY_HY - D.END_WALL + .05, D.TRAY_HY - .05, 36, 49))
    r.check("tray_wall_behind_flat_A_at_the_window", C.frac_inside(pad, tray) > .999)

    r.check("board_to_plate", C.distance(board, plate) >= .5, mm=round(C.distance(board, plate), 2))
    r.check("tray_side_clearance", .3 <= C.distance(tray, front) <= .8, mm=round(C.distance(tray, front), 2))
    r.check("tray_sits_on_hatch", C.distance(tray, hatch) <= .3, mm=round(C.distance(tray, hatch), 2))
    r.check("cells_kept_apart", D.CELL_X["B"] - D.CELL_X["A"] - 2 * D.CELL_R >= 1.0 and D.FIN[1] - D.FIN[0] >= .79, gap=1.1, fin=.8)

    wires = [(lb, D._tube(p, rad)) for lb, p, rad, _ in D.wires()]
    for i, (lb, w) in enumerate(wires):
        hits = [h for h in C.piece_clashes(w, leaves, min_vol=.05) if not re.match(r"BATTERY_BMS|PACK_DISCONNECT|M12_JST_XHP_3_PACK", h[0])]
        pads = {lb, *(m for m, _ in wires if m.startswith("W02_") or lb.startswith("W02_"))}   # soldered to the same pads
        near = [(m, round(C.piece_common(w, q), 2)) for m, q in wires[i + 1:] if m not in pads and C.piece_common(w, q) > .05]
        r.check(f"wire_{lb}", not hits and not near, parts=hits, wires=near)

    # Out through the hatch opening: hatch and screws off, output and charge plugs through the window first.
    moving = [(lf.label, lf.shape) for lf in pack]
    hit = C.sweep(moving, leaves, (0, 0, -1), [1.0 * i for i in range(1, 31)], skip=WITH_PACK)
    r.check("pack_drops_straight_out", hit is None, first_hit=hit, travel_mm=30)
    blocked = C.sweep(moving[:1], leaves, (0, 0, -1), [2.0], skip=PACK)
    r.check("planted_hatch_holds_it", blocked is not None, by=blocked)

    # Chassis alone: the holder on the plate, against what is on the chassis at that stage.
    stage = [lf for lf in leaves if "Bought modules" not in "/".join(lf.path) or "M7 IMU" in "/".join(lf.path)]
    keep = re.compile(r"CHASSIS_|AXLE_|MOTOR_|BALL_|GP2Y|IMU_|M7_|TUB_BAY|BATTERY_TUB|J11A|J04|DRV8833|DRIVER_|MAIN_FUSE_SHELF|BALLAST|WHEEL_")
    stage = [lf for lf in stage if keep.match(lf.label) and C.is_part(lf.path)]
    blk = D.holder_block()
    length = blk.pop("_strap_length")
    for name, (s, _) in blk.items():
        hits = C.clashes(s, stage, min_vol=.05)
        gap, near = C.min_gap(s, stage, reach=15)
        r.check(f"chassis_alone_{name}", not hits, clashes=hits, nearest_mm=round(gap, 1), to=near)
    r.check("chassis_alone_strap_closes", length <= 200 - 25, loop_mm=round(length), strap_mm=200, overlap_mm=round(200 - length))
    r.check("planted_whole_robot_blocks_holder", bool(C.clashes(blk["HOLDER_CH117"][0], leaves, min_vol=5.)), note="why the tray is needed at all")
    r.finish()


if __name__ == "__main__":
    main()
