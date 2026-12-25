"""D-150: the rear keel takes the floor sensor as the builder made it (2026-12-25).

The TCRT5000, both 1.2 mm shims and the bezel are one piece now, joined by hard putty: 15 mm tall above
the top shim, a skirt almost as wide as the shim at its foot, and a blob over one short edge. It cannot
go up the old 10.8 x 7.6 pocket, so that pocket opens to the whole 14 x 15 outline. The piece goes in
turned 180 deg about Z (blob to the rear, pin to robot-right), slides up until the shim's four bare
corners meet ledges at the old Z 12.4, and is held by putty pressed through a window in each side wall.
No bezel screw, no pin hole. The optical face stays at Z 10 and the guard lips at Z 7; the sensor moves
2.5 mm rearward (X -54 -> -56.5). The tail's top is a 45 deg slope, which prints without support, seat down.

The putty sizes are read from two photos (holder as the scale), not measured: PIECE is an envelope.
Chassis frame, mm: +X forward, +Y left, Z 0 floor."""

from build123d import Align, Box, Cylinder, Location, Plane, Polygon, extrude

PLATE_X = (-63.0, -49.0)          # the 14 mm side after the turn (old centre X -54.5 -> -56.0)
PLATE_HY = 7.5
FACE_Z, STOP_Z, LIP_Z = 8.5, 12.4, 7.0   # bezel plate underside, top of the shims, guard lips
SOCKET = (-63.4, -48.6, 7.9)      # x0, x1, half-Y: 0.4 a side round the plate
BLOB = (-65.2, 5.4)               # rear end and half-Y of the bay for the blob (2.2 past the plate)
CORNER = 3.0                      # legs of the four corner ledges, from the socket's corners
BELLY_Z = 8.6                     # collar underside: above the lips, so they still touch first
OUT_HY, OUT_X = 10.2, (-67.2, -46.4)
WIDE_TOP = 28.0                   # wider than the old 9.5 only below this (shell floor Z 30)
SLOPE = (-57.0, 28.5)             # a point on the 45 deg top of the tail
WINDOW = (-58.5, -53.5, 10.0, 12.2)  # putty window in each side wall: X, Z
TURN = ((-110.5, 0.0, 0.0), (0.0, 0.0, 180.0))   # old stack position -> new one, as Location arguments


def _blk(x0, x1, y0, y1, z0, z1):
    return Box(x1 - x0, y1 - y0, z1 - z0, align=(Align.MIN,) * 3).moved(Location((x0, y0, z0)))


def _prism_xy(points, z0, z1):
    return extrude((Plane.XY * Polygon(*points, align=None)).moved(Location((0, 0, z0))), amount=z1 - z0)


def _above_slope(y=30.0):
    """Everything above the tail's 45 deg top."""
    x, z = SLOPE
    face = Plane.XZ * Polygon((x - 40, z - 40), (x + 5.5, z + 5.5), (x + 5.5, z + 40), (x - 40, z + 40), align=None)
    return extrude(face, amount=y, both=True)


def pocket():
    """The empty space: full socket below the stop, the same less four corners above it, open at the top."""
    x0, x1, h = SOCKET
    bx, bh = BLOB
    c = CORNER
    low = _blk(x0, x1, -h, h, 0.0, STOP_Z) + _blk(bx, x0 + 1, -bh, bh, 0.0, STOP_Z)
    # The front corners are a straight diagonal; at the rear the diagonal ends at the blob bay.
    up = _prism_xy([(x1, -h + c), (x1, h - c), (x1 - c, h), (x0 + c, h), (x0, h - c), (bx, bh), (bx, -bh),
                    (x0, -h + c), (x0 + c, -h), (x1 - c, -h)], STOP_Z - 0.01, 40.0)
    return low + up


def windows():
    x0, x1, z0, z1 = WINDOW
    return _blk(x0, x1, -20, 20, z0, z1)


def collar(screw_points, counterbore_r=3.25, bore_r=1.75, seat_z=12.0):
    """Material added round the socket, already cut for the pocket, windows, screws and slope."""
    x0, x1 = OUT_X
    h = OUT_HY
    body = _prism_xy([(x1, -h + 1.4), (x1, h - 1.4), (x1 - 1.4, h), (x0 + 3.0, h), (x0, h - 3.2),
                      (x0, -h + 3.2), (x0 + 3.0, -h), (x1 - 1.4, -h)], BELLY_Z, WIDE_TOP)
    top = _blk(-56.5, -47.9, -9.5, 9.5, WIDE_TOP - 0.01, 34.0)
    out = body + top - _above_slope() - pocket() - windows()
    for x, y in screw_points:
        out -= Cylinder(counterbore_r, seat_z).moved(Location((x, y, seat_z / 2)))
        out -= Cylinder(bore_r, 40).moved(Location((x, y, 20)))
    return out


def piece():
    """The builder's sensor piece in its new place, as an envelope read from the photos."""
    x0, x1 = PLATE_X
    h = PLATE_HY
    plate = _blk(x0, x1, -h, h, FACE_Z, STOP_Z)
    lips = _blk(-61.5, -49.0, -6.85, -4.35, LIP_Z, FACE_Z) + _blk(-61.5, -49.0, 4.35, 6.85, LIP_Z, FACE_Z)
    c = 2.4
    skirt = _prism_xy([(x1, -h + c), (x1, h - c), (x1 - c, h), (x0 + c, h), (x0, h - c), (x0, -h + c), (x0 + c, -h), (x1 - c, -h)],
                      STOP_Z, STOP_Z + 4.5)
    column = Cylinder(5.2, 10.5).moved(Location((-56, 0, STOP_Z + 4.5 + 5.25)))
    blob = _blk(x0 - 1.5, x0, -4.7, 4.2, 10.0, STOP_Z + 3)
    return dict(plate=plate, lips=lips, skirt=skirt, column=column, blob=blob)


KEEL = r"REAR_KEEL_FACETED_BODY"
REMOVES = [r"REAR_TCRT_BEZEL_M2X10_SCREW"]
CUTS = [(KEEL, _above_slope()), (KEEL, pocket()), (KEEL, windows())]
# The lead (TCRT_REAR_J10_10_PIGTAIL) stays: it bends forward out of the putty and rises behind the crossmember.
MOVES = [(r"REAR_TCRT_BEZEL_WITH_GUARDS|TCRT5000_REAR_STEP|TCRT_REAR_LEAD_JOINTS_HEATSHRINK", TURN)]


def adds(screw_points):
    return [(KEEL, collar(screw_points))]


def inserts(body):
    p = piece()
    putty = p["skirt"] + p["column"] + p["blob"]
    # The 1.2 mm shims are inserted by nose_keel_edits() at the old pose, so they are turned there: see turned().
    return [(r"REAR_KEEL_FLOOR_INTERFACE", body._paint(putty, "TCRT_REAR_BUILDER_PUTTY", "#2E3336", 0.6))]


def turned(nose_keel_inserts):
    """The D-079 inserts with the two shims turned like the rest of the piece."""
    out = []
    for pattern, shape in nose_keel_inserts:
        if (shape.label or "").startswith("REAR_TCRT_HEIGHT_SHIM_"):
            label, color = shape.label, shape.color
            shape = shape.moved(Location(*TURN))
            shape.label, shape.color = label, color
        out.append((pattern, shape))
    return out
