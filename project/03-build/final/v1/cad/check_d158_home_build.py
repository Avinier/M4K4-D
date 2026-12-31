"""D-158, body and chassis: no rear joints or ports, plain rear panel, yaw booster on its posts, mic blocks, weight slot.

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md; about 1.5 min.
check_d158_head.py measures the head's pins, screws and neck wall. Geometry and arithmetic only: nothing is built.
"""
import math
import re

import module_checks as C
import d158_home_build as D

# Holes on the boards (Pololu drawings 0J9255 and 0J12777): node -> (large, small). Wires per node below.
SWITCH = {"VIN": (1, 2), "GND": (2, 4), "VOUT": (1, 2)}
SWITCH_WIRES = {"VIN": [("J-BAT +", 1.31, "large")], "VOUT": [("J-CHASSIS +", 1.31, "large"), ("M4 +", .5, "small"), ("M5 +", .5, "small")],
                "GND": [("J-BAT -", 1.31, "large"), ("J-CHASSIS -", 1.31, "large"), ("M4 -", .5, "small"), ("M5 -", .5, "small")]}
M5 = {"VIN": (1, 1), "GND": (2, 2), "VOUT": (1, 1)}
M5_WIRES = {"VIN": [("from the switch", .5, "large"), ("30 k to the ESP32", .2, "small")],
            "GND": [("from the switch", .5, "large"), ("amp + display", .65, "large"), ("dot board", .33, "small")],
            "VOUT": [("amp + display, twisted together", .65, "large"), ("dot board, through the diode", .33, "small")]}
HOLE_D = {"switch": dict(large=2.18, small=1.0), "M5": dict(large=1.52, small=1.02)}


def strand_d(mm2):
    """Outside diameter of a twisted stranded conductor, 70 % full."""
    return 2 * math.sqrt(mm2 / .7 / math.pi)


def main():
    entry, _, leaves = C.droid_tree()
    B = entry._body
    r = C.Report("check_d158_home_build")
    parts = [lf for lf in leaves if C.is_part(lf.path)]

    # 1. Gone.
    gone = [lf.label for lf in leaves if re.match(r"CHARGE_SPLICE|SWITCHED_STAR|D109_(CHARGE|SHARED|W27)|M12_XT30|M12_JST_XHP_3_BALANCE|M12_XH|M3_POLOLU_2572|M3_M2X5|BALLAST_", lf.label)]
    r.check("joints_ports_and_bar_gone", not gone, left=gone)

    # 2. Every wire has its own hole that it fits.
    for board, holes, wires in (("switch", SWITCH, SWITCH_WIRES), ("M5", M5, M5_WIRES)):
        bad = []
        for node, ws in wires.items():
            for k, size in enumerate(("large", "small")):
                mine = [w for w in ws if w[2] == size]
                if len(mine) > holes[node][k]:
                    bad.append((node, size, len(mine), holes[node][k]))
                bad += [(node, n, round(strand_d(a), 2)) for n, a, _ in mine if strand_d(a) > HOLE_D[board][size]]
        r.check(f"{board}_has_a_hole_for_every_wire", not bad, problems=bad, wires={n: [w[0] for w in ws] for n, ws in wires.items()})
    # Pololu: over 5 A use the large hole; 5 V regulators draw at most 2.8 A each at a 6 V pack.
    r.check("small_switch_holes_stay_under_5_A", 5.0 * 3.0 / .9 / 6.0 < 5.0, worst_A=5.0 * 3.0 / .9 / 6.0)

    # 3. Rear panel: one plain skin where the inlet pad and the two ports were; the button well untouched.
    panel = C.find(leaves, "REAR_SERVICE_PANEL_OCTAGONAL").shape
    y0, y1, z0, z1 = B.PCB13_PAD
    patch = B._sloped_panel_band("REAR", -B.SHELL_THICKNESS, 0.0) & D.blk(-70.0, -40.0, y0, y1, z0, z1)
    behind = B._sloped_panel_band("REAR", 0.05, 9.0) & D.blk(-70.0, -40.0, y0 + .1, y1 - .1, z0 + .1, z1 - .1)
    r.check("rear_panel_closed_and_flat_inside", C.frac_inside(patch, panel) > .999 and C.common(behind, panel) < .01 and panel.is_valid and len(panel.solids()) == 1,
            skin_filled=C.frac_inside(patch, panel), material_behind_mm3=C.common(behind, panel), solids=len(panel.solids()), skin_mm=B.SHELL_THICKNESS)
    raw = next(p for p in B.body_panels().children if p.label == "REAR_SERVICE_PANEL_OCTAGONAL")
    zone = C.blk((-66.0, -40.0, -25.0, 25.0, 84.0, 128.0))
    a, b = C.common(raw, zone), C.common(panel, zone)
    r.check("button_well_unchanged", abs(a - b) < 1e-3, source_mm3=a, droid_mm3=b)

    # 4. Yaw booster: its four corners on the four printed posts, tape under the middle, clear of everything else.
    board = C.find(leaves, "M3_POLOLU_2890_U3V70A_11V1_YAW_BOARD")
    x0 = dict(entry.TUB_BAY["modules"])["M3"]
    posts = [(x, y) for x, y in entry.tub_bosses() if x > x0]
    land = {f"{x:.1f},{y:+.1f}": round(C.common(entry._z_cyl(entry.TUB_BAY["boss"][0], entry.TUB_BOARD_Z, entry.TUB_BOARD_Z + .5, x, y), board.shape) / .5, 1) for x, y in posts}
    r.check("booster_rests_on_four_posts", len(posts) == 4 and min(land.values()) >= 3.0 and abs(board.box[2] - entry.TUB_BOARD_Z) < .01, contact_mm2=land)
    tape = C.find(leaves, "M3_FOAM_TAPE_2P5_STACK")
    r.check("booster_tape_fills_the_gap", abs(tape.box[2] - entry.TUB_BAY["plate"][5]) < .01 and abs(tape.box[5] - board.box[2]) < .01,
            area_mm2=(tape.box[3] - tape.box[0]) * (tape.box[4] - tape.box[1]), gap_mm=tape.box[5] - tape.box[2])
    for lf in leaves:                                      # the mic blocks sit in a "harness" group, so is_part() skips them
        if lf.label.startswith("M3_") or lf.label.startswith("D158_MIC"):
            own = ("M3_", "TUB_BAY_MODULE_PLATE") if lf.label.startswith("M3_") else ("D158_MIC", "D109_AUDIO_HUB")
            hits, near = C.clashes(lf.shape, leaves, skip=own), C.min_gap(lf.shape, leaves, skip=own)
            r.check(f"clear_{lf.label}", not hits and near[0] >= .5, clashes=hits, nearest=near)

    # 5. Balance weight: the slot is open from below with only the hatch off; what fits in it.
    w = D.WEIGHTS
    strips = D.blk(*w)
    off = ("BATTERY_TUB_BOTTOM_HATCH", "J11A_HATCH_SCREW")
    seated, near = C.clashes(strips, leaves, min_vol=.01), C.min_gap(strips, leaves, skip=("CHASSIS_FRAME_FRONT_MODULE",))
    path = [(d, h) for d in range(1, 26, 2) if (h := C.clashes(strips.moved(entry.Location((.3, 0, -d))), leaves, skip=off, min_vol=.01))]
    frame = C.find(leaves, "CHASSIS_FRAME_FRONT_MODULE").shape
    wall = C.frac_inside(D.blk(67.6, 68.4, w[2] + 1, w[3] - 1, w[4] + 1, w[5] - 1), frame)
    steel = 2 * .060 * 570.0                                            # two layers x 60 mm of 19 x 4 strip at about 0.57 g/mm (60 g per 105 mm)
    r.check("weight_strips_go_in_from_below", not seated and not path and wall > .95, clashes=seated, path=path[:2], nearest=near, wall_behind=wall,
            steel_strip_g_E=round(steel), bar_was_g=round(B.BALLAST_BAR_G), note="hatch off, body and regulator plate stay on")
    r.finish()


if __name__ == "__main__":
    main()
