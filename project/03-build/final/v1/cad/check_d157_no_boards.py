"""D-157: no custom circuit boards, checked board by board on the droid tree (body + chassis; about 2 min).

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md. The head's two boards (PCB-11,
PCB-12) are in check_d157_head.py; the wires themselves in check_body_harness, check_chassis_harness and
check_d107_body. Electrical rows are arithmetic on datasheet and E values, not measurements.
"""
import math
import re

import d157_no_custom_boards as D
import module_checks as C

# Printed parts and bought parts that keep an old board number in their name.
KEPT_NAMES = re.compile(r"D107_PCB08_(REMOVABLE_KEEPER|KEEPER_M2X4)|BATTERY_BMS_PCB01_PACK_PROTECTION")
OLD = re.compile(r"PCB[-_]?(0[2-9]|1[0-7])|KICAD|THVD|C0_J9_|C3_J10_|YAW_JUNCTION|INA226|GHR\d\d|MICROFIT|C3_CARRIER_PCB|PCB10")
USABLE = {1, 2, *range(4, 19), 21, 38, 39, 40, 41, 42, 47, 48}      # N8R8 DevKitC: not strapping, USB or PSRAM pins
GPIO = {   # name: pin
    "left motor IN1": 40, "left motor IN2": 39, "right motor IN1": 42, "right motor IN2": 41, "motor sleep": 21, "motor fault": 18,
    "left speed A": 15, "left speed B": 16, "right speed A": 6, "right speed B": 7, "motion SCL": 8, "motion SDA": 9,
    "floor LED": 4, "floor sensor": 5, "nose distance": 1, "nose touch": 2, "from Pi": 13, "to Pi": 14,
    "servo send": 11, "servo hear": 12, "display data": 17, "battery": 10,
}
ADC1 = set(range(1, 11))


def main():
    entry, _, leaves = C.droid_tree()
    r = C.Report("check_d157_no_boards")
    by = {}
    for lf in leaves:
        by.setdefault(lf.label, lf)
    new = [lf for lf in leaves if "Hand-wired electronics (D-157)" in "/".join(lf.path)]
    sub = lambda word: [lf for lf in new if word in "/".join(lf.path)]
    others = [lf for lf in leaves if lf not in new]

    names = {n for lf in leaves for n in (*lf.path, lf.label) if "(was" not in n and "(were" not in n}      # groups too
    left = sorted(n for n in names if OLD.search(n) and not KEPT_NAMES.fullmatch(n))
    r.check("ALL no custom board, header or plug left in the droid", not left, left=left)

    def clear(name, items, skip=(), gap=None):
        hits = []
        near = (9.0, None)
        for lf in items:
            pool = [o for o in leaves if o is not lf and o.path[:-1] != lf.path[:-1] and o not in items]
            h = [x for x in C.clashes(lf.shape, pool, min_vol=0.05, parts_only=False)
                 if not x[0].startswith("HARNESS") and not re.fullmatch("|".join(skip) or "$^", x[0])]
            hits += [(lf.label, *x) for x in h]
        r.check(name, not hits, hits=hits[:8])

    # --- PCB-10 -> dot board ---------------------------------------------------------------------------
    ctrl = sub("was PCB-10)")
    clear("PCB-10 dot board, ESP32 and parts clear of everything", ctrl, skip=("C3_DEVKITC_USB_SERVICE_CORRIDOR_KEEP_OUT",))   # its own USB corridor
    board = by["D157_CONTROLLER_DOT_BOARD_5X7"]
    ups = [by[f"BODY_FRAME_C3_CARRIER_UPRIGHT_{k}"] for k in (1, 2)]
    lips = [min(a for a, _ in C.ray(u.shape, (sum(x) / 2, -70.0, 124.5), (0, 1, 0))) for u, x in zip(ups, D.UPRIGHT["x"])]
    r.check("PCB-10 dot board sits on the printed uprights under their hooks",
            all(C.distance(board.shape, u.shape) < 0.11 and C.common(board.shape, u.shape) < 1e-3 for u in ups)
            and D.UPRIGHT["top"] + D.UPRIGHT["bridge"][1] - board.box[5] >= 0.05,
            gap_to_uprights=[C.distance(board.shape, u.shape) for u in ups], hook_slot_mm=1.6 + D.UPRIGHT["lip"][0], board_mm=1.6,
            note="uprights as printed 2026-12-14: no reprint, no screws")
    d = D.DOT
    cols = [d["col0"] + d["pitch"] * k for k in range(d["cols"])]
    rows = [d["row0"] - d["pitch"] * k for k in range(d["rows"])]
    p1 = D.DEVKIT["pin1_x"]
    off = [min(abs(p1 - D.DEVKIT["pitch"] * k - c) for c in cols) for k in (0, 21)] + [min(abs(z - w) for w in rows) for z in D.DEVKIT["rows"]]
    free = sum(1 for z in rows if z < D.DEVKIT["rows"][0] - 1)
    r.check("PCB-10 ESP32's two rows land on the dot board's holes", max(off) < 0.05, worst_offset_mm=max(off), free_rows_below=free,
            note="E: 5 x 7 cm board, 26 x 18 holes on 2.54, bottom row snapped off")
    tb = [lf for lf in leaves if "RIGHT_J1_TERMINAL_BLOCK" in lf.label]
    r.check("PCB-10 board clears the right driver's terminal when the body goes on", board.box[2] - max(t.box[5] for t in tb) >= 2.0,
            board_bottom_z=board.box[2], terminal_top_z=max(t.box[5] for t in tb), whole_5x7_board_bottom_z=75.5)
    chassis = [lf for lf in leaves if "CHASSIS_V1_REFERENCE" in "/".join(lf.path) and C.is_part(lf.path)]
    rigid = [(lf.label, lf.shape) for lf in ctrl if "TIE" not in lf.label]
    hit = C.sweep(rigid, chassis, (0, 0, 1), (1, 2, 3, 5, 8, 12, 20, 30, 45))
    r.check("PCB-10 controller comes down with the body past every chassis part", hit is None, first_hit=hit)
    frame = [lf for lf in others if C.is_part(lf.path) and not lf.vendor and "CHASSIS_V1_REFERENCE" not in "/".join(lf.path)]
    slide = [C.sweep(rigid, frame, (0, 0, -1), (0.5, 1.0, 1.5, 2.0))]
    r.check("PCB-10 board slides up 2 mm under the hooks", slide[0] is None, first_hit=slide[0])
    pins = [lf for lf in ctrl if "PINS_" in "/".join(lf.path)]
    gap = min(C.distance(p.shape, u.shape) for p in pins for u in ups if C._hit(p.box, u.box, 3.0))
    r.check("PCB-10 pin tails stay in the uprights' reliefs", gap >= 0.3, nearest_mm=gap)

    plugs = sub("body-lift signal plugs")
    clear("PCB-10 five signal plugs clear of everything", plugs, skip=("D157_.*",))
    ways = [p[0] for p in D.PLUGS.values()]
    r.check("PCB-10 five signal plugs all have different sizes", len(set(ways)) == len(ways) == 5, ways=dict(zip(D.PLUGS, ways)), wires=sum(ways))
    for n, (w, _, _, _, order) in D.PLUGS.items():
        r.check(f"PCB-10 plug {n} pin order fills its ways", len(order) == w, order=order)
    vals = list(GPIO.values())
    r.check("PCB-10 every ESP32 pin used once and usable", len(set(vals)) == len(vals) and set(vals) <= USABLE
            and all(GPIO[k] in ADC1 for k in ("floor sensor", "nose distance", "nose touch", "battery")),
            used=len(vals), usable=len(USABLE), spare=sorted(USABLE - set(vals)))

    # --- PCB-09 -> jumpers on the Pi --------------------------------------------------------------------
    clear("PCB-09 jumper sockets clear of everything but the Pi's own pins", sub("was PCB-09)"),
          skip=("C0_RASPBERRY_PI5_EXACT_STEP", "PI5_ACTIVE_COOLER_STEP"))
    j = by["D157_PI_JUMPER_SOCKETS_E"]
    cool = next(lf for lf in leaves if lf.vendor and "COOLER" in "/".join(lf.path))
    r.check("PCB-09 sockets clear the cooler's real faces", not [b for b in C.face_boxes(cool.shape) if C._hit(j.box, b)])
    r.check("PCB-09 the Pi is held by its own four screws again", all(f"PI5_M25X6_SCREW_{k}" in by for k in (1, 2, 3, 4)))
    r.check("PCB-09 no wire on a 5 V pin", not {2, 4} & set(D.PI_PINS), pins=sorted(D.PI_PINS), blocked=[2, 4])

    # --- PCB-08 -> neck plugs and splices ------------------------------------------------------------------
    neck = sub("was PCB-08)")
    clear("PCB-08 shelf card, plugs and splices clear of everything", neck)
    import d107_umbilical as U
    card = by["D157_NECK_SHELF_PLASTIC_CARD"]
    r.check("PCB-08 card slides into the printed slot", C.common(card.shape, U.neck_shelf()) < 1e-3 and card.box[5] - card.box[2] <= 1.6,
            card_mm=[round(card.box[k + 3] - card.box[k], 1) for k in range(3)], slot_mm=1.8, note="two bank-card thicknesses, 2 x 0.76 mm")
    w, h = (D.NECK_SERVO, D.NECK_DISPLAY), 18.0
    diag = [math.hypot(b[3] - b[2], b[5] - b[4]) for b in w]
    r.check("PCB-08 both neck plugs pass the 18 mm bore, and differ", max(diag) < h - 2 and len(D.NECK_PINS["NECK_SERVO"]) != len(D.NECK_PINS["NECK_DISPLAY"]),
            diagonals_mm=diag, bore_mm=h)
    import head_harness as H
    r.check("PCB-08 seven neck wires, down from twelve", len(H.WIRES) == 7, wires=[x[0] for x in H.WIRES])

    # --- PCB-15 -> bare chip ------------------------------------------------------------------------------------
    chip = by["BALL_NOSE_HALL_DRV5055A3_SOT23"]
    clear("PCB-15 bare chip and its glue clear of everything", [chip, *sub("was PCB-15)")], skip=("BALL_NOSE_HALL_.*",))
    mag = by["BALL_NOSE_MAGNET_D3X1P5_N35"]
    r.check("PCB-15 chip face where the board held it", abs(128.5 - chip.box[3] - 0.5) < 0.05 and mag.box[0] - 3.0 - chip.box[3] >= 0.3,
            chip_face_x=chip.box[3], pod_face_x=128.5, gap_to_magnet_at_3mm_press=mag.box[0] - 3.0 - chip.box[3])

    # --- electrical arithmetic ----------------------------------------------------------------------------------------
    batt = 8.4 * 10 / 40
    dist = 3.1 * 20 / 30
    r.check("E battery and distance signals stay under 3.3 V", batt < 2.9 and dist < 2.9, battery_v=batt, battery_wire_max_ma=8.4 / 30, distance_v=dist)
    led = (3.3 - 1.2 - 0.2) / 100 * 1e3
    r.check("E floor sensor light straight from a pin", led <= 20.0, ma=led, pin_rating_ma=40)
    # The ESP32 pulls the servo line low itself (open-drain pin); one 1 k resistor pulls it up to 3.3 V.
    rise = {f"{c * 1e12:.0f} pF": 1e3 * c * math.log(3.3 / 1.3) * 1e6 for c in (150e-12, 220e-12)}
    r.check("E servo line with a 1 k pull-up rises inside half a bit at 1 Mbps", max(rise.values()) < 0.5, rise_us=rise, half_bit_us=0.5,
            servo_sinks_ma=3.3, low_seen_by_esp32_v="0.44 normal, 0.68 with everything stalled", limit_v=0.825,
            note="E: 1 m of line and 3 servos; fallback a 74HC125 on the spare spot, or 250 kbps")
    # Motor edges (8.4 V in 180 ns) through 10 pF of stray coupling into each kind of line.
    edge = 10e-12 * 8.4 / 180e-9
    noise = {"driven wire": edge * 50, "wire through 220 ohm": edge * 270, "servo line resting on 1 k": edge * 1000}
    r.check("E motor noise stays inside each line's margin", noise["wire through 220 ohm"] < 0.42 and noise["servo line resting on 1 k"] < 3.3 - 2.475,
            picked_up_v=noise, margins_v={"links low": 0.42, "servo line high": 0.825}, note="E coupling; the desk test with motors running decides")
    r.check("E head and display current through the neck plugs", 2.4 <= 3.0 and 0.45 <= 1.0, servo_a=2.4, xh_contact_a=3.0, display_a=0.45, rmc_contact_a=1.0)
    r.finish()


if __name__ == "__main__":
    main()
