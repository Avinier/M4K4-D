"""D-157 (2026-12-31): no custom circuit boards. What stands in for each one, world mm.

Base controller (was PCB-10): the received ESP32-S3-DevKitC-1 on a plain 5 x 7 cm dot board, one hole
  row snapped off the long edge, under the hooks of the two uprights printed on 2026-12-14. The dot
  board also carries the servo line's resistors and the display's MAX485 (DIP-8). Five latching
  pre-wired plugs, each a different size, join the chassis wires so the body still lifts off.
Pi adapter (was PCB-09): jumper wires straight on the Pi's 40 pins; the Pi gets its own screws back.
Yaw junction (was PCB-08): two neck plugs of different sizes and three yaw splices on a plastic card
  in the printed cradle. The cradle and its keeper are printed; they keep their old names.
Head controller (was PCB-12): nothing in the head. The ESP32 drives the servo line itself.
Status light (was PCB-11): an amber 3 mm LED is the window itself, on the display's own pin (optional).
Nose board (was PCB-15): the bare touch chip glued in the slot (D-154).

All sizes of bought parts here are E until received. check_d157_no_boards.py measures the fit.
"""
import json
from pathlib import Path

from build123d import Box, Compound, Cylinder, Location

HERE = Path(__file__).resolve().parent


def blk(x0, x1, y0, y1, z0, z1):
    return Box(x1 - x0, y1 - y0, z1 - z0).moved(Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)))


def ycyl(r, y0, y1, x, z):
    return Cylinder(r, y1 - y0, rotation=(90, 0, 0)).moved(Location((x, (y0 + y1) / 2, z)))


# --- the two uprights, AS PRINTED (BO-074, received 2026-12-14); drawn for PCB-10 (D-068) ---------------
UPRIGHT = dict(
    x=((-12.0, -4.0), (20.0, 28.0)), face=-58.4, front=-56.8, top=125.5,   # board plane they were cut for
    rows=(98.92, 121.78), relief=(3.0, 3.7, 1.75),    # depth; below and above each header row
    lip=(0.1, 1.7, 123.6), bridge=(-60.0, 0.1, 128.0),
    jp1=(-8.52, -5.92, -61.4, -58.4, 89.2, 95.8),     # a cut made for PCB-10's service jumper; harmless
)


def upright_edits():
    u = UPRIGHT
    depth, below, above = u["relief"]
    gap, thick, lip_z = u["lip"]
    rail_y, over, roof = u["bridge"]
    cuts, adds = [], []
    for k, (x0, x1) in enumerate(u["x"], start=1):
        label = rf"BODY_FRAME_C3_CARRIER_UPRIGHT_{k}"
        cuts += [(label, (x0, x1, u["face"] - depth, u["face"], z - below, z + above)) for z in u["rows"]]
        adds += [(label, (x0, x1, u["front"] + gap, u["front"] + gap + thick, lip_z, u["top"] + over)),
                 (label, (x0, x1, rail_y, u["front"] + gap + thick, u["top"] + over, roof))]
    cuts.append((r"BODY_FRAME_C3_CARRIER_UPRIGHT_1", u["jp1"]))
    return cuts, adds


# --- controller dot board -------------------------------------------------------------------------------
# 70 x 50 x 1.6 mm, holes on 2.54: 26 x 18, first hole 3.25 / 3.41 mm in from the edges (E: the usual
# 5 x 7 board; measure). The bottom hole row is snapped off, so the board clears the right motor
# driver's screw terminal (chassis, X 43.5-50.5, top Z 76.1) when the body goes down over it.
DOT = dict(board=(-14.0, 56.0, -58.4, -56.8, 78.91, 125.5), pitch=2.54, col0=-10.75, row0=122.09, cols=26, rows=17)
DEVKIT = dict(pin1_x=45.13, pitch=2.54, pins=22, rows=(99.23, 122.09), header=2.5, pcb=1.6, tail=1.5, pin=0.64)
MAX485_DIP8 = (36.8, 44.7, -56.8, -52.3, 86.6, 96.4)       # DIP-8, legs 7.62 apart, pins down into the holes
DIP14_SPOT = (45.0, 53.0, -56.8, -52.3, 77.9, 97.4)        # free for a 74HC125 if the plain servo line fails
RESISTORS = (-13.0, 35.0, -56.8, -54.4, 80.0, 97.0)        # quarter-watt resistors lying flat, 2.4 mm
TIES = ((-14.9, -3.13), (17.19, 29.89))                    # insulated wire round each upright, X of its two legs
TIE_Z, TIE_R = 83.99, 0.5


def devkitc():
    """Espressif ESP32-S3-DevKitC-1 v1.1 from its dimension drawing, soldered through the dot board."""
    m, d = DEVKIT, DOT["board"]
    p1, pitch, n = m["pin1_x"], m["pitch"], m["pins"]
    p22 = p1 - pitch * (n - 1)
    y0 = d[3] + m["header"]
    y1 = y0 + m["pcb"]
    zc = sum(m["rows"]) / 2
    def t(shape, label):
        shape.label = label
        return shape
    parts = [t(blk(p22 - 8.0, p1 + 1.4, y0, y1, zc - 12.7, zc + 12.7), "C3_DEVKITC_V11_PCB"),
             t(blk(p1 + 1.4 + 6.4 - 25.5, p1 + 1.4 + 6.4, y1, y1 + 3.1, zc - 9, zc + 9), "C3_DEVKITC_V11_ESP32_S3_WROOM_1")]
    for name, dz in (("UART", 5.7), ("USB", 19.4)):
        z = zc - 12.7 + dz
        parts.append(t(blk(p22 - 8.0, p22 - 8.0 + 7.35, y1, y1 + 3.26, z - 4.47, z + 4.47), f"C3_DEVKITC_V11_USB_{name}"))
    for row, z in zip(("J1", "J3"), m["rows"]):
        parts.append(t(blk(p22 - pitch / 2, p1 + pitch / 2, d[3], y0, z - 1.27, z + 1.27), f"C3_DEVKITC_V11_HEADER_{row}"))
        tails = [blk(p1 - k * pitch - m["pin"] / 2, p1 - k * pitch + m["pin"] / 2, d[2] - m["tail"], y1 + 1.0,
                     z - m["pin"] / 2, z + m["pin"] / 2) for k in range(n)]
        parts.append(Compound(label=f"C3_DEVKITC_V11_PINS_{row}", children=tails))
    return Compound(label="C3_ESP32_S3_DEVKITC_1_V11_ESPRESSIF", children=parts)


# --- the five body-lift signal plugs ----------------------------------------------------------------------
# Relimate (RMC) 2.54 mm pairs with wires on both halves, hanging on their wires in front of the dot board's
# foot. Mated envelope E: 2.54 n + 2 wide, 6.5 thick, 24 long. Every size is different, so none can be swapped.
PLUG_T, PLUG_L, PLUG_Y = 6.5, 24.0, (-54.4, -47.9)   # clear of the Pi's power plug at Y -47.8
def plug_w(n):
    return 2.54 * n + 2.0
PLUGS = {   # name: (ways, X min, Z min, chassis wires, pin order)
    "MOTORS": (8, -17.6, 72.5, "W32 W33", ("IN1 left", "IN2 left", "IN1 right", "IN2 right", "SLP", "FLT", "GND", "GND")),
    "SPEED": (6, 5.4, 72.5, "W30 W31", ("3V3", "GND", "A left", "B left", "A right", "B right")),
    "MOTION": (4, 23.3, 72.5, "W29", ("3V3", "GND", "SCL", "SDA")),
    "FLOOR": (3, 54.0, 75.0, "W36", ("LED", "GND", "sensor")),
    "NOSE": (5, 64.4, 75.0, "W34", ("5V", "GND", "distance", "3V3", "touch")),
}


def plug_box(name):
    n, x0, z0 = PLUGS[name][:3]
    return (x0, x0 + plug_w(n), *PLUG_Y, z0, z0 + PLUG_L)


def plug_mouth(name, body):
    x0, x1, y0, y1, z0, z1 = plug_box(name)
    return ((x0 + x1) / 2, (y0 + y1) / 2, z1 if body else z0)


# --- neck: a plastic card in the printed cradle's board slot, two plugs and the yaw splices on it --------
SHELF_CARD = (-21.8, 11.8, -45.8, -21.3, 112.05, 113.55)   # 33.6 x 24.5, two 0.76 mm plastic cards glued together
NECK_SERVO = (-18.0, 2.0, -42.1, -32.3, 113.6, 119.6)      # JST-XH 3-way pair, half a 2S balance lead each side (E)
NECK_DISPLAY = (-20.0, 4.0, -31.9, -19.7, 113.9, 120.4)    # Relimate 4-way pair (E)
YAW_SPLICES = (8.0, 26.0, -46.4, -41.9, 115.0, 119.5)      # W17 + data to the yaw servo's own cable, three sleeved joints
NECK_PINS = {"NECK_SERVO": ("GND", "6.3 V", "data"), "NECK_DISPLAY": ("5 V", "GND", "A", "B")}


# --- Pi pins ------------------------------------------------------------------------------------------------
PI_PIN1 = (-2.93, 18.03)                                   # centre of the body model's old 2 x 20 socket, D-048 shift included
PI_JUMPERS = dict(z0=98.0, z1=112.5)                       # 14 mm jumper sockets standing on the 40 pins (E)
PI_PINS = {7: ("base link: Pi sends", "ESP32 GPIO13"), 29: ("base link: Pi hears", "ESP32 GPIO14"), 9: ("base link ground", "dot board GND"),
           17: ("sound 3.3 V", "hub 1"), 35: ("sound LRCLK", "hub 2"), 14: ("sound ground", "hub 3"), 12: ("sound BCLK", "hub 4"),
           39: ("sound ground", "hub 5"), 40: ("sound to amp", "hub 6"), 15: ("rear mics", "hub 7"), 38: ("front mics", "hub 8"),
           16: ("amp on/off", "hub 9"), 33: ("power off, 1 k in line", "power switch OFF"), 34: ("power off ground", "power switch GND")}


# --- head: an amber 3 mm LED in the crown's window hole ----------------------------------------------------------
# Behind the old board's place (X -8) stands the camera bracket, so the LED sits forward and replaces the printed
# amber window. Its flange stops in a counterbore; the crown's own Ø3.6 hole starts at X -3.5.
LED = dict(outer=(-8.0, -1.9, 11.8, 18.6, 88.4, 95.2), bore=(1.6, -6.45, -1.85), flange_bore=(2.05, -8.1, -6.4),
           body=(1.5, -6.4, -2.1), flange=(1.9, -7.4, -6.4))


def _x_axial(entry, r, x0, x1):
    m = entry.layout_model
    return m.axial(r, x1 - x0, ((x0 + x1) / 2, m.LED_Y, m.LED_Z))


def led_socket_local(entry):
    """Block fused inside the crown: the LED pushes in from behind up to its flange."""
    from build123d import Plane, Polygon, extrude
    m = entry.layout_model
    crown = extrude(Plane.YZ * Polygon(*m.CROWN_OUTER, align=None), amount=24).moved(Location((-24, 0, 0)))
    return (m.block(*LED["outer"]) & crown) - _x_axial(entry, *LED["bore"]) - _x_axial(entry, *LED["flange_bore"])


# --- nose chip (D-154) ----------------------------------------------------------------------------------------
NOSE_GLUE = (126.15, 126.99, 8.4, 11.6, 31.3, 34.4)        # Araldite behind the chip, in the old board's slot


# --- droid tables -----------------------------------------------------------------------------------------------
REMOVES = [
    r"C3_CARRIER_PCB10_BOARD", r"C3_J10_\d+_(JST_GH_BM\d\dB_HEADER|GHR\d\d_MATED_PLUG)",
    r"C3_CARRIER_(TOP_ENTRY_SIGNAL_PLUG_LAYER|EDGE_CONNECTOR_J101)_RESERVE",
    r"C0_LINK_ADAPTER_\w+", r"YAW_JUNCTION_\w+",
    r"C2_ESP32_S3_Zero_23_5x18_footprint", r"status_LED_(PCB08_carrier_5x5|WS2812B_2020)", r"crown_status_light_diffuser",
    r"BALL_NOSE_HALL_CARRIER_PCB",
]


def parts(entry):
    """[(subgroup, [solids])] for the 'Hand-wired electronics' group."""
    t = entry._tag
    d = DOT["board"]
    kit = devkitc()
    ties = []
    for k, (xa, xb) in enumerate(TIES, start=1):
        y_back, y_front = -66.0 - 2 * TIE_R, d[3] + TIE_R
        ties.append(t(Compound(children=[
            ycyl(TIE_R, y_back, y_front, xa, TIE_Z), ycyl(TIE_R, y_back, y_front, xb, TIE_Z),
            Cylinder(TIE_R, xb - xa, rotation=(0, 90, 0)).moved(Location(((xa + xb) / 2, y_back, TIE_Z))),
            Cylinder(TIE_R, xb - xa, rotation=(0, 90, 0)).moved(Location(((xa + xb) / 2, y_front, TIE_Z)))]),
            f"D157_DOT_BOARD_WIRE_TIE_{k}", "#2f7fb5"))
    controller = [t(blk(*d), "D157_CONTROLLER_DOT_BOARD_5X7", "#C8A060"), t(kit, kit.label, "#26313a"),
                  t(blk(*MAX485_DIP8), "D157_MAX485_DIP8_DISPLAY_DATA_E", "#1f2326"),
                  t(blk(*RESISTORS), "D157_RESISTORS_FLAT_E", "#cdb58a", 0.45),
                  t(blk(*DIP14_SPOT), "D157_74HC125_DIP14_SPARE_SPOT_RESERVE", "#44BDD0", 0.2), *ties]
    plugs = []
    for name, spec in PLUGS.items():
        x0, x1, y0, y1, z0, z1 = plug_box(name)
        zm = (z0 + z1) / 2
        plugs += [t(blk(x0, x1, y0, y1, z0, zm), f"D157_PLUG_{name}_{spec[0]}WAY_CHASSIS_HALF_E", "#e9e2cf"),
                  t(blk(x0, x1, y0, y1, zm, z1), f"D157_PLUG_{name}_{spec[0]}WAY_BODY_HALF_E", "#f4f1e6")]
    neck = [t(blk(*SHELF_CARD), "D157_NECK_SHELF_PLASTIC_CARD", "#7fa7c4"),
            t(blk(*YAW_SPLICES), "D157_YAW_SERVO_THREE_SPLICES_E", "#22282e")]
    for name, b, n in (("SERVO_XH_3WAY", NECK_SERVO, 3), ("DISPLAY_RMC_4WAY", NECK_DISPLAY, 4)):
        xm = (b[0] + b[1]) / 2
        neck += [t(blk(b[0], xm, *b[2:]), f"D157_NECK_{name}_BODY_HALF_E", "#f4f1e6"),
                 t(blk(xm, b[1], *b[2:]), f"D157_NECK_{name}_HEAD_HALF_E", "#e9e2cf")]
    (x0, y0), (x1, y1) = pin_xy(1), pin_xy(40)
    jumpers = [t(blk(x0 - 1.27, x1 + 1.27, y0 - 1.27, y1 + 1.27, PI_JUMPERS["z0"], PI_JUMPERS["z1"]),
                 "D157_PI_JUMPER_SOCKETS_E", "#2E3336", 0.8)]
    o = Location(entry.HEAD_ORIGIN_IN_CHASSIS)
    led = [t(Compound(children=[_x_axial(entry, *LED["body"]), _x_axial(entry, *LED["flange"])]).moved(o),
             "D157_STATUS_LED_3MM", "#e39a2d")]
    nose = [t(blk(*NOSE_GLUE), "D157_NOSE_CHIP_ARALDITE_E", "#d9c27a", 0.7)]
    return [("Base controller on a dot board (was PCB-10)", controller), ("Five body-lift signal plugs (were PCB-10's)", plugs),
            ("Neck plugs and yaw splices (was PCB-08)", neck), ("Jumper wires on the Pi's pins (was PCB-09)", jumpers),
            ("Status LED (was PCB-11)", led), ("Bare nose chip (was PCB-15)", nose)]


def pin_xy(n):
    """World X, Y of Pi header pin n (1-40): odd row inboard, even row at the board's edge, pin 1 at the -X end."""
    return PI_PIN1[0] + 2.54 * ((n - 1) // 2), PI_PIN1[1] + (0.0 if n % 2 else 2.54)


def group(entry):
    return Compound(label="Hand-wired electronics (D-157)",
                    children=[Compound(label=n, children=p) for n, p in parts(entry)])


# --- wires: polylines found by route_d157.py on the 1 mm occupancy grid, checked by check_d157_no_boards ---------
def routes():
    path = HERE / "d157-routes.json"
    return json.loads(path.read_text()) if path.exists() else dict(body={}, chassis={})


# chain: (label, radius, colour, class, group, g/m). Class and group as body_harness.WIRES.
WIRES = {
    "W11 dot": ("W11_SS34_TO_DOT_BOARD_5V_2XAWG22", 1.3, "#e0a13a", "power", "Tray 5 V", 8),
    "W25": ("W25_PI_PINS_TO_DOT_BOARD_3XAWG28", 1.1, "#6b86b9", "signal", "Compute signals", 3.6),
    "W26": ("W26_PI_PINS_TO_SOUND_HUB_9XAWG28", 1.7, "#8f7ac4", "audio", "Audio", 10.8),
    "W41": ("W41_FAN_TO_AMP_5V_PINS_2XAWG28", 0.9, "#55a8a9", "power", "Audio", 2.4),
    "W40 off": ("W40_PI_PIN33_TO_POWER_SWITCH_OFF_2XAWG28", 0.8, "#9bba71", "signal", "Compute signals", 2.4),
    "W40 switch": ("W40_RED_BUTTON_TO_POWER_SWITCH_2XAWG24", 0.9, "#9bba71", "signal", "Rear panel", 3.4),
    "W48": ("W48_PLUS_STAR_30K_TO_DOT_BOARD_BATTERY_AWG28", 0.8, "#c25a3a", "signal", "Compute signals", 1.2),
    "W49": ("W49_DOT_BOARD_TO_NECK_SERVO_DATA_AND_RS485_4XAWG28", 1.2, "#c59bd7", "signal", "Compute signals", 4.8),
}

# --- mass changes, E (check_d107_mass) ------------------------------------------------------------------------------
MASS = {   # name: (g, centre, why)
    "PCB-10 with its connectors out": (-20.0, None, "register row C3_CARRIER_PCB10"),
    "dot board, header strips, chip, resistors": (14.5, (21.0, -57.0, 100.0), "E 70 x 46.6 x 1.6 FR4 9.7 g + strips 3 + chip 1 + resistors 0.8"),
    "five signal plug pairs": (9.0, (25.0, -50.5, 86.0), "E 26 ways at 0.35 g"),
    "PCB-09 out": (-7.0, None, "register row C0_LINK_ADAPTER_PCB09"),
    "Pi jumper sockets": (2.5, (16.0, 20.0, 105.0), "E 14 single sockets"),
    "PCB-08 out": (-3.0, None, "register row YAW_JUNCTION_PCB08, 4 g, less the 1 g D-095 already took"),
    "neck shelf card, two plug pairs, yaw splices": (6.0, (-5.0, -33.0, 115.5), "E card 1.8 + XH pair 1.6 + RMC pair 1.6 + splices 1"),
}
