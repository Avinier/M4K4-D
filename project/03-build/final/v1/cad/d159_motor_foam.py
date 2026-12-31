"""D-159 (2026-12-31): foam cushions in front of and behind each drive motor, as the builder fitted them. World mm.

The motors hang from their two face screws alone (D-072), and those screws sit on one horizontal line, so a
loose clamp lets the rear end nod up and down. With the stub glued to the shaft the screws can't be reached.
The foam fills the space between the motor can and the frame's crossmembers and stops the rear end moving.
It carries no wheel load and must stay soft: the bearings already hold the shaft.

From the photo: strips about 5 mm thick, four layers behind (the CAD gap is 19.8 mm), three in front (11.8 mm,
squeezed). Lengths along Y are read from the photo, about 3 mm either way; the left rear stack really sits
about 4 mm further out. E: the height, because the photo is taken from straight below.
"""
from build123d import Box, Cylinder, Location

AXLE_Z = 42.0
CAN_R = 12.2                    # body_chassis_model.MOTOR_CAN_RADIUS
FRONT_FACE_X, REAR_FACE_X = 24.0, -32.0      # crossmember faces, measured on the CAD
FRONT_Y, REAR_Y = (21.0, 34.0), (18.0, 40.0)  # |Y|
Z = (35.0, 49.0)                # E
LAYERS = {"FRONT": 3, "REAR": 4}
DENSITY = 0.12                  # g/cm3, E (EVA foam)


def block(side, end):
    s = 1 if side == "L" else -1
    x0, x1 = (0.0, FRONT_FACE_X) if end == "FRONT" else (REAR_FACE_X, 0.0)
    y0, y1 = FRONT_Y if end == "FRONT" else REAR_Y
    box = Box(x1 - x0, y1 - y0, Z[1] - Z[0]).moved(Location(((x0 + x1) / 2, s * (y0 + y1) / 2, sum(Z) / 2)))
    can = Cylinder(CAN_R, 80.0).moved(Location((0, 0, 0), (90, 0, 0))).moved(Location((0, s * 30.0, AXLE_Z)))
    # What is left of the box on the crossmember's side of the can.
    return max((box - can).solids(), key=lambda q: q.volume)


def parts(tag):
    return [tag(block(side, end), f"MOTOR_{side}_FOAM_CUSHION_{end}", "#2b2b2e")
            for side in ("L", "R") for end in ("FRONT", "REAR")]
