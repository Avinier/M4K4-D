"""D-158 (2026-12-31): the rest of the home-build audit, world mm unless a name ends in _LOCAL (head frame).

Rear power: no joints. Pololu #2813's own terminals are the star: each node has one large hole and two
  0.1-inch holes a side (pololu.com/product/2813), so pack +/-, J-CHASSIS +/- and both 5 V regulators
  solder straight to it; the three shared 5 V pairs solder to M5's own output holes (one large + one
  small VOUT, two large + two small GND). The charge splices, the switched stars, the shared 5 V splices
  and the rear charge and balance ports are gone.
Rear panel: plain. The PCB-13 / charge-port pad and its holes go.
Yaw booster: the U3V70A (D-132) rests on the four posts already printed on CH-106, on foam tape.
Mics: five ready-made jumper sockets a mic, taped into one block, on pin strips on the audio hub.
Head: stop pins, pivot cover screws and display screws all fit as bought.
Balance weight: stick-on wheel weights on the tub's front wall, from below; only if the robot tips.
Camera ribbon and its strain-relief wall: d107_umbilical.py.

check_d158_home_build.py measures all of it. Sizes marked E are not measured on received parts.
"""
import json
from pathlib import Path

from build123d import Box, Cylinder, Location

HERE = Path(__file__).resolve().parent


def blk(x0, x1, y0, y1, z0, z1):
    return Box(x1 - x0, y1 - y0, z1 - z0).moved(Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)))


# --- rear power: where the wires leave the switch and the regulators -------------------------------------------
# M1 stands on its edge: board face X -44.53, big holes in a row at Y -3.8 (VIN top, GND, GND, VOUT bottom),
# small holes down both short sides. Wires come off the component side. Pad centres from the Pololu drawing.
M1_IN = (-42.0, -3.8, 87.4)          # VIN + GND, large holes: 2 x AWG16 from J-BAT
M1_OUT = (-42.0, -3.8, 77.3)         # VOUT + GND, large holes: 2 x AWG16 to J-CHASSIS
M1_SMALL = (-42.0, -9.0, 74.0)       # the two small VOUT and two small GND holes beside them: M4, M5
M4_PADS = (-7.5, 18.5, 77.9)         # hole rows of the hanging regulators, seen from below
M5_PADS = (-7.5, -32.3, 77.9)
PADS = {  # endpoint name: (mouth, direction, wires)
    "M1_IN": (M1_IN, (1, 0, 0), "W03r"), "M1_OUT": (M1_OUT, (1, 0, 0), "W05c"), "M1_SMALL": (M1_SMALL, (1, 0, 0), "W05b"),
    "M4_PADS": (M4_PADS, (0, 0, -1), "W05b W10"), "M5_PADS": (M5_PADS, (0, 0, -1), "W05b W11 W12 W14 W48"),
}
# chain: (label, radius, colour, class, group, g/m). Class and group as body_harness.WIRES.
WIRES = {
    "W03r": ("W03r_JBAT_TO_POWER_SWITCH_2XAWG16", 2.0, "#cf413a", "power", "Rear-bay power", 28),
    "W05c": ("W05c_POWER_SWITCH_TO_JCHASSIS_2XAWG16", 2.0, "#a8322c", "power", "Rear-bay power", 28),
    "W05b M4": ("W05b_POWER_SWITCH_TO_M4_2XAWG20", 1.8, "#c25a3a", "power", "Tray 5 V", 12),
    "W05b M5": ("W05b_POWER_SWITCH_TO_M5_2XAWG20", 1.8, "#c25a3a", "power", "Tray 5 V", 12),
    "W48": ("W48_M5_INPUT_30K_TO_DOT_BOARD_BATTERY_AWG28", 0.8, "#c25a3a", "signal", "Compute signals", 1.2),
}
POLY_ENDS = {"W03r": ("J_BAT_BODY", "M1_IN"), "W05c": ("M1_OUT", "J_CHASSIS_BODY"), "W05b M4": ("M1_SMALL", "M4_PADS"),
             "W05b M5": ("M1_SMALL", "M5_PADS"), "W48": ("M5_PADS", "DOT_BOARD")}


def routes():
    path = HERE / "d158-routes.json"
    return json.loads(path.read_text())["body"] if path.exists() else {}


# --- rear panel: a plain skin where the ports were -----------------------------------------------------------------
def rear_panel_edits(body):
    """(cut, add) for REAR_SERVICE_PANEL_OCTAGONAL: the pad behind the skin off, every hole through the skin closed."""
    y0, y1, z0, z1 = body.PCB13_PAD
    seat = body.CHARGE_INLET_BOARD_SEAT_X
    behind = blk(-70.0, seat + 0.05, y0 - 0.05, y1 + 0.05, z0 - 0.05, z1 + 0.05) & body._sloped_panel_band("REAR", 0.0, 10.0)
    skin = body._sloped_panel_band("REAR", -body.SHELL_THICKNESS, 0.0) & blk(-70.0, -40.0, y0, y1, z0, z1)
    return behind, skin


# --- yaw booster on the printed posts ------------------------------------------------------------------------------
# Pololu #2890 U3V70A: 40.6 x 15.2 x 5.5 mm, 3.9 g (product page). Long side along Y, centred on the posts.
BOOSTER = dict(size=(15.24, 40.64, 1.57), height=5.5, mass=3.9)
TAPE_INSET = 2.4                     # the foam stays this far inside the posts


def booster_parts(entry):
    m = entry.TUB_BAY
    x0 = dict(m["modules"])["M3"]
    cx, z = x0 + 20.96 - (2.16 + 18.8) / 2.0, entry.TUB_BOARD_Z
    w, l, t = BOOSTER["size"]
    top = m["plate"][5]
    t_ = entry._tag
    return [t_(blk(cx - w / 2, cx + w / 2, -l / 2, l / 2, z, z + t), "M3_POLOLU_2890_U3V70A_11V1_YAW_BOARD", "#2D6B3F"),
            t_(blk(cx - w / 2 + 1, cx + w / 2 - 1, -l / 2 + 5, l / 2 - 5, z + t, z + BOOSTER["height"]),
               "M3_POLOLU_2890_U3V70A_PARTS_ENVELOPE", "#D38132", 0.55),
            t_(blk(cx - w / 2 + 1, cx + w / 2 - 1, -19.43 + 2.5 + TAPE_INSET, 19.43 - 2.5 - TAPE_INSET, top, z),
               "M3_FOAM_TAPE_2P5_STACK", "#E8E8E8")]


# --- mic leads: five jumper sockets a mic, taped 3 + 2 -----------------------------------------------------------------
# On the hub's -X face: four 2 x 3 blocks cut from a pin strip, the sixth pin pulled out. Top row 3V3, SD, GND;
# bottom row SCK, WS, none: turned round by mistake, the mic gets no supply and nothing is harmed.
# 2.5 mm of strip plastic + a 14 mm jumper socket (E). Paint a dot at the 3V3 corner.
MIC_PINS = dict(x=(46.6, 63.2), y=(41.0, 50.0), z=(101.5, 113.0), size=(7.7, 5.2))


def mic_pin_boxes():
    m = MIC_PINS
    w, h = m["size"]
    return [(*m["x"], y, y + w, z, z + h) for z in m["z"] for y in m["y"]]


# --- balance weight (fitted only if the front lifts) ----------------------------------------------------------------
# Self-adhesive wheel weights, the usual 19 mm wide 5 g / 10 g strip, two layers on the tub's outer front wall
# (X 68.5). The slot is open from below with the hatch off: no screws, the body and CH-106 stay on.
WEIGHT_SLOT = (68.6, 79.9, -30.0, 30.0, 32.2, 51.9)
WEIGHTS = (68.6, 77.0, -30.0, 30.0, 32.7, 51.7)


# --- head: fasteners as bought (head-local) -------------------------------------------------------------------------
PIN_LENGTH = 10.0                     # OnlyScrews' shortest O2 dowel; both stop pins use it whole
ROLL_BOSS_R = 2.4                     # round the roll pin's front end
PITCH_LUG_TO = -44.0                  # the pitch pin's lug grows from Y -46 to here
M2X20 = dict(seat=-1.7, tip=-21.7, clear_r=1.5, clear_from=-20.0, clear_to=-23.0)   # display screws: relief in the cradle behind the tabs
PIVOT_SCREW = dict(length=4.0, relief_r=1.1)                          # HD-010: M2 x 4 as bought


def _head_edits(entry):
    """{label: [('cut'|'add', head-local shape)]}."""
    import details as D
    import feetech as fe
    m = entry.layout_model
    a = m.axial
    roll_z = m.ROLL_Z + 10.5
    x0 = -40.8                                                         # the pin's tip, unchanged
    x1 = x0 + PIN_LENGTH
    old = x0 + D.ROLL_STOP_PIN["l"]
    boss = a(ROLL_BOSS_R, x1 - old + 0.5, ((x1 + old - 0.5) / 2, m.ROLL_Y, roll_z)) \
        - a(1.0, PIN_LENGTH + 1.0, ((x0 + x1) / 2, m.ROLL_Y, roll_z))
    lug = m.block(m.PITCH_X - 13, m.PITCH_X - 4, -46.01, PITCH_LUG_TO, m.PITCH_Z - 3, m.PITCH_Z + 3)
    pitch_bore = a(1.0, PIN_LENGTH, (m.PITCH_X - 10, -54 + PIN_LENGTH / 2, m.PITCH_Z), "y")
    s = M2X20
    reliefs = None
    for y, z in m.DISPLAY_FRAME_SCREWS:
        c = a(s["clear_r"], s["clear_from"] - s["clear_to"], ((s["clear_from"] + s["clear_to"]) / 2, y, z))
        reliefs = c if reliefs is None else reliefs + c
    fl = fe.TRUNNION["recess_floor_y"] + fe.TRUNNION["insert_pocket"]  # the insert pocket's floor, Y -52.3
    tips = None
    for x, z in m.trunnion_screw_points():
        c = m.yspan(PIVOT_SCREW["relief_r"], fl - 0.1, -fe.LEG_INNER_Y + 0.1, x, z)
        tips = c if tips is None else tips + c
    return {"connected_rolling_cradle_flange_ear_stalks": [("add", boss), ("cut", reliefs)],
            "connected_pitch_frame_roll_servo_saddle": [("add", lug - pitch_bore), ("cut", pitch_bore)],
            "yaw_yoke_leg_-55": [("cut", tips)]}


def head_table(entry, kind):
    loc = Location(entry.HEAD_ORIGIN_IN_CHASSIS)
    return [(label, shape.moved(loc)) for label, edits in _head_edits(entry).items() for k, shape in edits if k == kind]


def head_inserts(entry):
    """The two 10 mm pins and the four M2 x 20 in place of the cut ones."""
    import details as D
    m, paint, loc = entry.layout_model, entry._tag, Location(entry.HEAD_ORIGIN_IN_CHASSIS)
    a = m.axial
    out = [("Fasteners", paint(a(1.0, PIN_LENGTH, (-40.8 + PIN_LENGTH / 2, m.ROLL_Y, m.ROLL_Z + 10.5)).moved(loc), "D158_ROLL_STOP_PIN_2X10", "#cc5750")),
           ("Fasteners", paint(a(1.0, PIN_LENGTH, (m.PITCH_X - 10, -54 + PIN_LENGTH / 2, m.PITCH_Z), "y").moved(loc), "D158_PITCH_STOP_PIN_2X10", "#cc5750"))]
    for i, (y, z) in enumerate(m.DISPLAY_FRAME_SCREWS, start=1):
        out.append(("Fasteners", paint(m.button_screw(M2X20["seat"], y, z, "x", 1, 20).moved(loc), f"D158_DISPLAY_SCREW_M2X20_{i}", "#535957")))
    return out


# --- droid tables ---------------------------------------------------------------------------------------------------
HEAD_REMOVES = [r"roll_hard_stop_pin", r"pitch_hard_stop_pin", r"front_M2x18_[3-6]"]
REMOVES = [*HEAD_REMOVES, r"BALLAST_\w+"]     # the balance bar: weights are added after a tip test, if needed
