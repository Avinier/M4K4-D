"""D-148 (bench Lesson 7, 2026-12-22): the #3297 driver boards' leads and the CH-104 protection block.

World frame (X forward, Y left, Z up), millimetres. Board geometry from Adafruit's Eagle board
(Adafruit-DRV8833-Motor-Driver-Breakout-PCB @ dda79a8): droid X = 54.004 - Eagle x, left board
Y = 55.63 - Eagle y, right board Y = -32.77 - Eagle y (both boards translated, not mirrored, so
the screw terminal sits at the -Y end of each); board top Z 67.6.

- W06/W07 power (AWG16 PVC from Lamington Road): tub WAGO ports (chassis_harness.TUB_SPLICE_PORT_X
  LEFT 56 / RIGHT 62, mouths Y +-20, Z 78.7) into the Vmotor screw terminal, not the VM pad (the
  1.0 mm hole does not take the wire). Board R's terminal faces outboard: its leads run under the
  board, over the frame wall at Y -57..-58 (top Z 62.7) and loop back +Y into the terminal.
- W08/W09 motor: the D-031 Micro-Fit 3.0 inline pair is dropped (its reserve sat 2 mm over the board
  with the board end facing forward, leaving the outputs no route). Y legs from the paralleled outputs
  are lap-joined behind the board to the motor cable's own white/blue; the motor still unplugs at its
  encoder-board socket.
- CH-104: 100 uF can (6.3 x 11) on its legs in VM/GND, SMBJ8.5A across the spread legs, 0.1 uF below,
  the block jogged 1.5 mm toward the terminal end: upright over the pads, board L's spread legs and
  diode would reach the main-fuse shelf (Y 39, Z 71-73).
All E: string-route and record the lengths on the built robot (bench/lesson7_lead_lengths.py prints
the cut list from the same paths).
"""

from build123d import Axis, Box, Cylinder, Location

BOARD_TOP = 67.6
X_ROW, X_OUT = 54.004 - 0.254, 54.004 - 12.954          # 1x8 row (VM, GND, ...) and output row
Y_OF = {"L": lambda ye: 55.63 - ye, "R": lambda ye: -32.77 - ye}
TB_X = {"+": 54.004 - 5.312, "-": 54.004 - 8.812}         # Vmotor terminal entries (PWRIN, GND)
TB_Z = BOARD_TOP + 2.8
TB_FACE = {"L": Y_OF["L"](23.92), "R": Y_OF["R"](23.92)}  # entry face, wires travel +Y into it
R16, R22, R_CABLE, R_JOINT = 1.25, 0.8, 0.6, 1.6


P, M = TB_X["+"], TB_X["-"]
POWER = {
    # Crossovers behind the WAGOs at X 31.6 (W06- Z 82.7, W07+ Z 79), between W05c/W05t's X 33 crossing and
    # the body's W12 riser at X 29.5.
    "W06_TUB_TO_DRIVER_L_POS": [(56, 20.1, 78.7), (56, 23.3, 78.5), (55.0, 25.6, 76.6), (52.8, 27.0, 73.6),
                                (50.4, 27.8, 71.3), (P, 28.9, 70.5), (P, TB_FACE["L"], TB_Z)],
    "W06_TUB_TO_DRIVER_L_NEG": [(56, -20.0, 78.7), (56, -23.5, 79.5), (52, -27.6, 81.8), (34, -27.6, 82.7),
                                (31.6, -24, 82.7), (31.6, 23, 82.7), (34.5, 27.2, 81.4), (39.5, 28.4, 77.6),
                                (43.0, 28.4, 73.6), (44.7, 28.6, 71.2), (M, 29.6, 70.5), (M, TB_FACE["L"], TB_Z)],
    # Board R (D-148 rev 3, after the full-droid checks): the body frame's lower bar fills Y -60..-66 at
    # Z 61-69 past the board's end, PCB-10 with J10-1 sits over the terminal, and the body's W11 drops to
    # J10-1 in front of the board. W07+ crosses behind the WAGOs at X 31.6 (Z 79), W07- leaves the -Y mouth
    # over the tub plate; both run along -Y above the rear edge of board R (X 37.0 / 39.6, Z 73.4, over the
    # motor legs and under J10-6 and PCB-10), loop out over the frame bar and enter the outboard terminal +Y.
    "W07_TUB_TO_DRIVER_R_POS": [(62, 20.1, 78.7), (62, 22.6, 79.0), (59, 28.6, 81.0), (36, 28.6, 81.0), (32.4, 25.5, 80.2),
                                (31.6, 22, 79.0), (31.6, -23, 79.0), (32.2, -27.5, 76.5), (34.6, -29.6, 75.0), (37.0, -32.2, 73.6),
                                (37.0, -56.0, 73.2), (37.6, -61.5, 72.4), (39.4, -65.2, 71.6), (42.5, -65.8, 71.3), (46.5, -65.4, 71.0),
                                (48.4, -63.2, 70.7), (P, -60.4, 70.5), (P, -58.2, TB_Z), (P, TB_FACE["R"], TB_Z)],
    "W07_TUB_TO_DRIVER_R_NEG": [(62, -20.0, 78.7), (62, -22.6, 78.2), (58.5, -26.2, 76.6), (52, -28.4, 75.0), (46, -29.6, 74.0),
                                (42.0, -31.2, 73.6), (39.6, -34.0, 73.4), (39.6, -56.0, 73.2), (39.6, -60.5, 72.4), (40.42, -62.48, 71.9),
                                (42.4, -63.3, 71.4), (44.38, -62.48, 71.0), (M, -60.5, 70.6), (M, -58.6, TB_Z), (M, TB_FACE["R"], TB_Z)],
}


def motor(side):
    """Legs (pin -> lap joint), the motor cable's white/blue (plug -> joint), and the two joint centres."""
    y = Y_OF[side]
    pins = {n: (X_OUT, y(ye), BOARD_TOP) for n, ye in (("AOUT1", 5.08), ("AOUT2", 7.62), ("BOUT2", 10.16), ("BOUT1", 12.70))}
    red, blk = ((29.0, 47.6, 66.6), (23.0, 45.4, 64.2)) if side == "L" else ((30.0, -41.0, 65.4), (30.0, -43.8, 62.6))
    # Board R: both joints at X 30, side by side, clear of the W13/W17 run to J-S18 (X 16-22) and low enough
    # to keep 5 mm from the W29 IMU cable (Z 73.5).
    legs = {}
    for n, j in (("AOUT1", red), ("BOUT1", red), ("AOUT2", blk), ("BOUT2", blk)):
        x, py, z = pins[n]
        jx, jy, jz = j
        legs[n] = [(x, py, z + 1.2), (x - 1.2, py, z + 1.35), (38.4, (3 * py + jy) / 4, z + 1.6),
                   (36.0, (py + jy) / 2, (z + 1.6 + jz) / 2 + 0.3), (jx + 4, jy + (0.45 if py > jy else -0.45), jz)]
    if side == "L":
        run = [(-13, 13.3, 42), (-14.6, 13.3, 46), (-14.6, 13.3, 56), (-10, 14.6, 59.5), (-1, 16, 59.5), (15.25, 16, 59.5),
               (15.25, 40, 60), (21, 40, 61), (24, 41.5, 61.5)]
    else:
        run = [(-13, -13.3, 42), (-14.6, -13.3, 46), (-14.6, -13.3, 56), (-10, -14.6, 59.5), (-1, -16, 59.5), (14.25, -16, 59.5),
               (14.25, -30.5, 58.6), (15.25, -36.8, 58.0), (17.3, -40, 59.6), (21, -40, 61), (24, -41.75, 61.5)]
    white = run + [(24.5, (run[-1][1] + red[1]) / 2, 63.5), (red[0] - 4, red[1], red[2])]
    blue = run[:-1] + [(blk[0] - 4, blk[1] * 0.98, blk[2] - 0.5), (blk[0] - 4, blk[1], blk[2])]
    return legs, white, blue, red, blk


def block_parts(side):
    """CH-104 block envelopes for one board. Legs/diode/104 zone above the board's own C1 (Z 69-73.5),
    jogged 1.5 mm toward the terminal end (-Y on both boards). Board L: the can stands upright (the main
    fuse shelf and holder start at Y 39). Board R: PCB-10's J10-1 header is 5 mm over the VM corner, so
    the can is bent over flat toward the board's middle (Y -45.5..-34.5, X 48.35-54.65, Z 73.35-79.65)."""
    y = Y_OF[side]
    vm, gnd = y(20.32), y(17.78)
    c = (vm + gnd) / 2 - 1.5
    y0, y1 = min(c - 2.9, vm - 0.4, gnd - 0.4), max(c + 2.9, vm + 0.4, gnd + 0.4)
    zone = Box(55.7 - 50.6, y1 - y0, 73.5 - 69.0).moved(Location(((50.6 + 55.7) / 2, (y0 + y1) / 2, (69.0 + 73.5) / 2)))
    if side == "L":
        can = Cylinder(3.15, 11.0).moved(Location((X_ROW, c, 73.5 + 5.5)))
    else:
        can = Cylinder(3.15, 11.0).rotate(Axis.X, 90).moved(Location((51.5, -40.0, 76.5)))
    return [(f"CH104_VM_PROTECTION_LEGS_DIODE_ZONE_{side}_E", zone, "#c9b27a"), (f"CH104_VM_PROTECTION_100UF_CAN_{side}_E", can, "#2a2e35")]


def inserts(entry):
    """DROID_INSERTS: the CH-104 blocks into each driver-board group."""
    out = []
    for side, group in (("L", r"ADAFRUIT_3297_DRV8833_LEFT"), ("R", r"ADAFRUIT_3297_DRV8833_RIGHT")):
        out += [(group, entry._tag(shape, label, colour)) for label, shape, colour in block_parts(side)]
    return out


def harness(entry, wire):
    """Chassis harness leads (called from chassis_harness.build_chassis_harness)."""
    for stem, pts in POWER.items():
        wire("Drive and motor", f"{stem}_AWG16", pts, R16, "#cf413a" if stem.endswith("POS") else "#30343a")
    for side, w in (("L", "W08"), ("R", "W09")):
        legs, white, blue, red, blk = motor(side)
        for n, pts in legs.items():
            wire("Drive and motor", f"{w}_DRIVER_{side}_LEG_{n}_AWG22", pts, R22, "#cf413a" if n.endswith("1") else "#30343a")
        wire("Drive and motor", f"{w}_MOTOR_{side}_CABLE_WHITE_POS", white, R_CABLE, "#e8e8e4")
        wire("Drive and motor", f"{w}_MOTOR_{side}_CABLE_BLUE_NEG", blue, R_CABLE, "#2d63c4")
        for n, (x, yy, z) in (("RED_WHITE", red), ("BLACK_BLUE", blk)):
            wire("Drive and motor", f"{w}_LAP_JOINT_{side}_{n}_E", [(x - 7, yy, z), (x + 7, yy, z)], R_JOINT, "#171819")
