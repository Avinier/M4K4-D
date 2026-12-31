"""D-109 Level 0: every body-harness endpoint, resolved from the live droid tree.

Each endpoint is a label regex (must match exactly one leaf, or the first of a
named group for multi-leaf parts) and the world direction a wire leaves the
part in (its plug's rear / pad edge). Later D-109 scripts read endpoints from
here, never from copied coordinates.
"""

import re

# name: (label regex, exit direction, wires)
ENDPOINTS = {
    # D-157: the neck plugs, yaw splices, dot board and Pi pins (d157_no_custom_boards.py)
    "NECK_SERVO": (r"D157_NECK_SERVO_XH_3WAY_BODY_HALF_E", (-1, 0, 0), "W13 W49"),
    "NECK_DISPLAY": (r"D157_NECK_DISPLAY_RMC_4WAY_BODY_HALF_E", (-1, 0, 0), "W14 W49"),
    "YAW_SPLICES": (r"D157_YAW_SERVO_THREE_SPLICES_E", (-1, 0, 0), "W17"),
    "DOT_BOARD": (r"D157_CONTROLLER_DOT_BOARD_5X7", (0, 1, 0), "W11 W25 W48 W49"),
    "PI_PINS": (r"D157_PI_JUMPER_SOCKETS_E", (0, 0, 1), "W25 W26 W40"),
    # rear-bay power
    "J_BAT_BODY": (r"J_BAT_XT30U_1X2_BODY_HALF", (-1, 0, 0), "W03r"),
    "J_CHASSIS_BODY": (r"J_CHASSIS_XT30U_1X2_BODY_HALF", (-1, 0, 0), "W05c"),
    "J_S18_H_BODY": (r"J_S18_H_XH_3WAY_BODY_HALF", (-1, 0, 0), "W13"),
    "J_S18_Y_BODY": (r"J_S18_Y_XH_3WAY_BODY_HALF", (-1, 0, 0), "W17"),
    "M1": (r"M1_POLOLU_2813_PUSHBUTTON_POWER_SWITCH_HP_STEP", (0, 1, 0), "W40"),   # power holes: the M1_* pads below
    "MUSHROOM": (r"POWER_BUTTON_MUSHROOM_(LEFT|RIGHT)_TERMINAL_SCREW_HEAD", (1, 0, 0), "W40"),   # the two NO terminals, not the whole button (2026-11-17)
    # tray
    "M4": (r"M4_POLOLU_4082_S13V30F5_\w+_STEP", (0, 0, -1), "W10"),
    "M5": (r"M5_POLOLU_4082_S13V30F5_\w+_STEP", (0, 0, -1), "at the M5_PADS below"),
    "PI_USBC": (r"PI5_POWER_USBC_RIGHT_ANGLE_PLUG_RESERVE", (0, 0, -1), "W10"),
    "FAN": (r"ENCLOSURE_FAN_3010\w*", (1, 0, 0), "W41"),
    # audio
    "HUB_MIC_HEADERS": (r"D158_MIC_JUMPER_SOCKETS_\d_E", (-1, 0, 0), "W27"),
    "HUB_W26_PADS": (r"D109_AUDIO_HUB_V2_PERFBOARD", (0, 0, 1), "W26"),
    # D-109 Level 2 parts
    "SS34": (r"D109_W11_SS34_POTTED_JOINT_ENVELOPE", (0, 0, 1), "W11"),
    "AMP": (r"M8_\w*BOARD\w*", (0, 0, -1), "W12"),
    "AMP_TERMINAL": (r"M8_SPEAKER_SCREW_TERMINAL_UNMEASURED", (1, 0, 0), "W28"),
    "SPEAKER": (r"SPEAKER_K50WP_MAGNET", (-1, 0, 0), "W28"),
    "MIC_FRONT_L": (r"M9_INMP441_FRONT_L_PIGTAIL_RESERVE", (0, -1, 0), "W27"),
    "MIC_FRONT_R": (r"M9_INMP441_FRONT_R_PIGTAIL_RESERVE", (0, 1, 0), "W27"),
    "MIC_REAR_L": (r"M9_INMP441_REAR_L_PIGTAIL_RESERVE", (0, -1, 0), "W27"),
    "MIC_REAR_R": (r"M9_INMP441_REAR_R_PIGTAIL_RESERVE", (0, 1, 0), "W27"),
}

FIXED = {}


# W27 skin exits (shell-dressed leads, study_d109_mic_leads.py): 3 mm cubes at the exit points.
def _skin_exits():
    import json
    from pathlib import Path
    path = Path(__file__).resolve().with_name("d109-mic-leads.json")
    if not path.exists():
        return {}
    out = {}
    for name, d in json.loads(path.read_text()).items():
        x, y, z = d["skin_exit"]
        out[f"SKIN_EXIT_{name}"] = ((x - 1.5, y - 1.5, z - 1.5, x + 1.5, y + 1.5, z + 1.5), (1, 0, 0), "W27")
    return out


FIXED.update(_skin_exits())


# D-158: solder pads on the power switch and the two hanging 5 V regulators (3 mm cubes at the hole groups).
def _pads():
    from d158_home_build import PADS
    return {n: ((x - 1.5, y - 1.5, z - 1.5, x + 1.5, y + 1.5, z + 1.5), d, w) for n, ((x, y, z), d, w) in PADS.items()}


FIXED.update(_pads())


def mouth(box, direction):
    """Centre of the box face the wire leaves through."""
    x0, y0, z0, x1, y1, z1 = box
    c = [(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]
    lo, hi = (x0, y0, z0), (x1, y1, z1)
    for i, d in enumerate(direction):
        if d:
            c[i] = hi[i] if d > 0 else lo[i]
    return tuple(round(v, 3) for v in c)


def resolve(leaves):
    """{name: dict(label, box, mouth, direction, wires)}; missing endpoints get box None."""
    out = {}
    for name, (pattern, d, wires) in ENDPOINTS.items():
        hits = [lf for lf in leaves if re.fullmatch(pattern, lf.label)]
        if not hits:
            out[name] = dict(label=pattern, box=None, mouth=None, direction=d, wires=wires, matches=0)
            continue
        boxes = [lf.box for lf in hits]
        box = tuple(min(b[i] for b in boxes) for i in range(3)) + tuple(max(b[i] for b in boxes) for i in range(3, 6))
        out[name] = dict(label=hits[0].label, box=box, mouth=mouth(box, d), direction=d, wires=wires, matches=len(hits))
    for name, (box, d, wires) in FIXED.items():
        out[name] = dict(label=f"FIXED:{name}", box=box, mouth=mouth(box, d), direction=d, wires=wires, matches=1)
    return out
