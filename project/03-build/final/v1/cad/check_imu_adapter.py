"""D-126 amendment (2026-12-02): the MPU-6050 breakout on its printed pedestal at the J15A holes.

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md; about 2 min.
The board variant is not identified, so the pedestal holds any board up to IMU["max_board"] on VHB
foam with one cable tie; the board may overhang the D-106 harness runs. Measures: the cradle seated on the deck, coaxial with the
D-075 J15A pilots, J15A screw engagement, the screw heads below the island, room for solder tails
under the board, the largest board clear of the robot, the tie groove and slots open, the nominal
board, pad, tie and screws clear of the robot (tub-bay plate included), wire room over the pin row,
and the board going on from above (body off).
"""

import module_checks as C

OWN = ("IMU_ADAPTER_MPU6050_CRADLE", "M7 IMU")
PCB07_CHIP = (21.0, 0.0)


def main():
    entry, tree, leaves = C.droid_tree()
    m, t = entry.IMU, entry.IMU["tie"]
    r = C.Report("check_imu_adapter")
    adapter = C.find(leaves, "IMU_ADAPTER_MPU6050_CRADLE").shape
    deck = C.find(leaves, "CHASSIS_FRAME_FRONT_MODULE").shape
    ov = C.common(adapter, deck)
    r.check("adapter_on_deck", ov < 0.01 and C.distance(adapter, deck) < 0.01, overlap_mm3=ov)
    for x, y in m["j15a"]:
        pilot_open = C.common(entry._z_cyl(0.75, 52.1, 55.9, x, y), deck)
        wall = C.frac_inside(entry._z_cyl(2.0, 52.05, 55.95, x, y) - entry._z_cyl(0.8, 51, 57, x, y), deck)
        r.check(f"j15a_pilot_{y:+.1f}", pilot_open < 0.01 and wall > 0.97, material_in_pilot=pilot_open, wall_fraction=wall)
        hole = C.common(entry._z_cyl(1.0, m["base"][4] + 0.05, m["base"][5] - 0.05, x, y), adapter)
        r.check(f"j15a_clearance_hole_open_{y:+.1f}", hole < 0.01, material_in_hole=hole)
    floor = m["base"][5]
    tip = floor - m["j15a_screw"]
    r.check("j15a_screw_engagement", 56.0 - tip >= 3.5 and tip >= 51.9, engaged=round(56.0 - tip, 2), tip_z=tip)
    head_top = floor + entry.M2_HEAD[1]
    island_top = m["island"][4]
    r.check("j15a_heads_below_island", island_top - head_top >= 1.0, head_top=head_top, island_top=island_top)
    ix0, ix1, iy0, iy1, _ = m["island"]
    head_gap = min(abs(x - ix1) if x > ix1 else abs(ix0 - x) for x, _ in m["j15a"]) - entry.M2_HEAD[0]
    r.check("j15a_heads_clear_island_side", head_gap >= 0.25, gap_mm=round(head_gap, 2))
    tails = entry.IMU_BOARD_Z - floor
    r.check("solder_tail_room_under_board", tails >= 3.0, room_mm=round(tails, 2))

    mx, my = m["max_board"]
    bx, by, bt = m["board"]
    r.check("nominal_board_covers_island_y", by >= iy1 - iy0, board=(bx, by), island=(ix1 - ix0, iy1 - iy0))
    cx, cy = m["board_c"]
    biggest = C.blk((cx - mx / 2, cx + mx / 2, cy - my / 2, cy + my / 2, entry.IMU_BOARD_Z, entry.IMU_BOARD_Z + bt))
    hits = C.clashes(biggest, leaves, skip=OWN)
    gap, near = C.min_gap(biggest, leaves, skip=OWN)
    r.check("largest_board_clear_of_robot", not hits and gap >= 0.2, clashes=hits, min_gap=gap, nearest=near,
            board=(mx, my))
    sy0 = t["slot_y"][0]
    r.check("tie_passes_nominal_board_ends", sy0 - by / 2 >= 0.5, gap_mm=round(sy0 - by / 2, 2))
    hx0, hx1 = t["x"] - t["width"] / 2, t["x"] + t["width"] / 2
    sy0, sy1 = t["slot_y"]
    z0 = m["base"][4]
    groove = C.common(C.blk((hx0 + 0.05, hx1 - 0.05, -sy1 + 0.05, sy1 - 0.05, z0 + 0.05, z0 + t["depth"] - 0.05)), adapter)
    r.check("tie_groove_open", groove < 0.01, material=groove)
    for s in (-1, 1):
        ya, yb = sorted((s * (sy0 + 0.05), s * (sy1 - 0.05)))
        slot = C.common(C.blk((hx0 + 0.05, hx1 - 0.05, ya, yb, z0 + 0.05, floor + 2.0)), adapter)
        r.check(f"tie_slot_open_{'+' if s > 0 else '-'}Y", slot < 0.01, material=slot)
    roof = floor - (z0 + t["depth"])
    r.check("groove_roof_at_least_1mm", roof >= 1.0, roof_mm=round(roof, 2))
    gx = min(abs(x - hx1) for x, _ in m["j15a"]) - 1.1
    r.check("groove_clear_of_j15a_holes", gx >= 0.8, wall_mm=round(gx, 2))

    chip = C.find(leaves, "M7_MPU6050_QFN24").box
    ccx, ccy = (chip[0] + chip[3]) / 2, (chip[1] + chip[4]) / 2
    off = ((ccx - PCB07_CHIP[0]) ** 2 + (ccy - PCB07_CHIP[1]) ** 2) ** 0.5
    r.check("chip_offset_from_pcb07_noted", True, chip_xy=(round(ccx, 2), round(ccy, 2)), offset_mm=round(off, 2),
            note="board position varies with the variant; informational")

    subjects = [lf for lf in C.own(leaves, *OWN) if C.is_part(lf.path)]
    for lf in subjects:
        skip = OWN + (("CHASSIS_FRAME_FRONT_MODULE",) if lf.label.startswith(("IMU_ADAPTER", "M7_J15A", "M7_CABLE_TIE")) else ())
        hits = C.clashes(lf.shape, leaves, skip=skip)
        gap, near = C.min_gap(lf.shape, leaves, skip=skip)
        r.check(f"clear_{lf.label}", not hits and gap >= 0.2, clashes=hits, min_gap=gap, nearest=near)
    board_top = entry.IMU_BOARD_Z + bt
    x = cx + bx / 2 - 1.27
    band = C.blk((x - 1.5, x + 1.5, cy - by / 2 + 1.0, cy + by / 2 - 1.0, board_top + 0.05, board_top + 6.0))
    hits = [h for h in C.clashes(band, leaves) if not h[0].startswith("M7_")]
    r.check("wire_room_over_pin_row", not hits, clashes=hits)
    chassis_side = [lf for lf in leaves if any(k in "/".join(lf.path) for k in ("CHASSIS_V1_REFERENCE", "M2 head", "M3 yaw", "M12_JST_PA_3P"))]
    hit = C.sweep([(lf.label, lf.shape) for lf in subjects if lf.label.startswith("M7_") and "J15A" not in lf.label and "TIE" not in lf.label],
                  chassis_side, (0, 0, 1), [0.5 + k for k in range(30)], skip=OWN)
    r.check("board_goes_on_from_above", hit is None, first_hit=hit)
    r.finish()


if __name__ == "__main__":
    main()
