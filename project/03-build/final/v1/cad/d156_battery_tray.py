"""D-156: the two loose 25R cells in the robot, no welding (follows D-155, 2026-12-30).

Two places for the same cells, protection board and plugs:

1. CHASSIS ALONE: the bought two-cell holder (CH-117) lies lengthwise on the regulator plate, the board
   taped to its +Y side, one strap round holder and plate. `holder_block()`. Not in the droid tree:
   the body's speaker and the two S18V20 boards take that space later.
2. WHOLE ROBOT: a printed tray (CH-118) in the battery tub, let in from below and held up by the hatch,
   carrying the holder's own four metal contacts. `inserts()`, in the droid tree in place of the welded pack.

The tray drops the contact problem into one number. Tub 70.0 between the end walls, cell 65.0 max. Each cell
has a flat contact on its - end, against a 1.0 mm tray wall, and a spring contact on its + end, in an open
window so it bears on the tub's own wall. Room left for one squeezed spring: SPRING_ROOM (3.1 mm).
MEASURE THE RECEIVED HOLDER'S CONTACTS BEFORE PRINTING THE TRAY (CONTACT is E, not measured).

Springs go on the + ends because a flat-top cell's + face is ringed by its own - can; a flat plate could
touch both. Cell A + spring faces the tub's solid -Y wall; cell B + spring sits at X 56, beside the +Y service window
(X 26.9-49.5), so both springs have wall behind them.

Chassis frame, mm: +X forward, +Y left, Z 0 floor."""

import math

from build123d import Box, Compound, Cylinder, Location, Plane, Polygon, Solid, Sphere, Vector, extrude

# --- the cells and the tub (body_chassis_model.py) ------------------------------------------------
CELL_R, CELL_L = 9.2, 65.0                      # 18.33 +-0.07 and 64.85 +-0.15 (Samsung), taken at 18.4 x 65.0
CELL_X = {"A": 36.5, "B": 56.0}
CELL_Z = 41.2                                   # lying on the hatch (top Z 32.0)
TUB_X, TUB_HY, TUB_Z = (25.5, 67.0), 35.0, (32.0, 52.0)
PLATE_Z = 56.0                                  # underside of the regulator plate CH-106

# --- the tray CH-118 (prints roof down, no supports) ------------------------------------------------
TRAY_X, TRAY_HY, TRAY_Z = (25.9, 66.6), 34.6, (32.2, 51.4)
SIDE_WALL, END_WALL, ROOF = 1.2, 1.0, 0.8
FIN = (45.85, 46.65, 22.0, 37.0)                # between the cells: x0, x1, half-Y, lower edge
HALF_W = 5.6                                    # half width of a contact window or slot
WINDOW_Z = 34.0                                 # spring windows open from here to the top
FLAT_SLOT = 0.9                                 # roof slot in front of a flat contact
EXIT = (42.5, 48.9, 43.6)                       # wires out through the +Y wall: x0, x1, lower edge
ROOF_HOLE = (42.5, 49.5, 25.0, 31.0)            # wires from the board down between the cells, both ends

# --- contacts: from the CH-117 holder. ALL E until it arrives ---------------------------------------
CONTACT = dict(t=0.3, w=10.0, flat=0.5, foot=5.0)   # metal, width, flat contact with its solder skin, foot on the roof
SPRING_ROOM = 2 * TUB_HY - 2 * (TUB_HY - TRAY_HY) / 2 - END_WALL - CONTACT["flat"] - CELL_L   # 3.1

# --- protection board CH-023, component side up, 4.2V end at +Y --------------------------------------
BOARD = dict(x=(36.3, 56.2), hy=24.0, z=51.6, pcb=1.6, tall=3.8)   # 0.2 mm tape under it
# Pads from the received board (bench Lesson 5): component side up puts 0V and P- toward +X.
PADS = {"0V": (53.75, -21.6), "8.4V": (38.75, -21.6), "4.2V": (46.25, 22.85), "P+": (43.7, 17.0), "P-": (48.8, 17.0)}

# --- balance lead for the charger (half of a CH-102 XH lead), parked where the PA break was ------------
XH_PLUG = (57.0, 66.8, 41.2, 47.0, 39.7, 49.5)  # JST XHP-3, 9.8 x 5.8 x 9.8
J_PK = (27.0, 49.0, 40.85, 46.45, 40.0, 50.2)   # D-144: unchanged; the pack half's cups face -X

# --- the holder on the chassis alone ------------------------------------------------------------------
HOLDER = dict(x=(36.5, 114.5), hy=20.0, z=62.0, tall=15.0, tab=4.0, pitch=20.0, axis=10.2)
HOLDER_BOARD = dict(x=(66.0, 114.0), y=20.8, z=(61.8, 81.7), pcb=1.6, tall=3.8)
HOLDER_STRAP = dict(x=(46.0, 66.0), t=2.0)      # the 20 cm x 20 mm LiPo strap in hand


def _blk(x0, x1, y0, y1, z0, z1):
    return Box(x1 - x0, y1 - y0, z1 - z0).moved(Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)))


def _tube(points, r):
    out = []
    for a, b in zip(points, points[1:]):
        a, b = Vector(*a), Vector(*b)
        d = b - a
        out.append(Solid.make_cylinder(r, d.length, Plane(origin=a, z_dir=d)))
    out += [Sphere(r).moved(Location(tuple(p))) for p in points[1:-1]]
    return Compound(children=out)


def cell_y(name):
    """(y0, y1) of a cell: pushed by its spring onto the flat contact."""
    face = TRAY_HY - END_WALL - CONTACT["flat"]
    return (face - CELL_L, face) if name == "A" else (-face, CELL_L - face)


def tray():
    x0, x1 = TRAY_X
    hy, (z0, z1) = TRAY_HY, TRAY_Z
    inner = hy - END_WALL
    body = _blk(x0, x1, -hy, hy, z0, z1) - _blk(x0 + SIDE_WALL, x1 - SIDE_WALL, -inner, inner, z0 - 1, z1 - ROOF)
    fx0, fx1, fhy, fz = FIN
    body += _blk(fx0, fx1, -fhy, fhy, fz, z1 - ROOF + 0.01)
    for name, flat in (("A", 1), ("B", -1)):
        cx = CELL_X[name]
        a, b = cx - HALF_W, cx + HALF_W
        body -= _blk(a, b, *sorted((flat * (inner - FLAT_SLOT), flat * inner)), z1 - ROOF - 0.1, z1 + 1)       # flat contact comes up
        body -= _blk(a, b, *sorted((-flat * (inner - 0.05), -flat * (hy + 1))), WINDOW_Z, z1 + 1)                # spring window
    ex0, ex1, ez = EXIT
    body -= _blk(ex0, ex1, inner - 0.05, hy + 1, ez, z1 + 1)
    hx0, hx1, hy0, hy1 = ROOF_HOLE
    for s in (1, -1):
        body -= _blk(hx0, hx1, *sorted((s * hy0, s * hy1)), z1 - ROOF - 0.1, z1 + 1)
    return body


def contacts():
    """{name: shape}: 0.3 mm strips drawn from E sizes; the springs as a bowed leaf filling SPRING_ROOM."""
    t, w, foot = CONTACT["t"], CONTACT["w"], CONTACT["foot"]
    top = TRAY_Z[1]
    out = {}
    for name, flat in (("A", 1), ("B", -1)):
        cx = CELL_X[name]
        face = flat * (TRAY_HY - END_WALL)                       # flat: against the tray wall
        strip = _blk(cx - w / 2, cx + w / 2, *sorted((face, face - flat * t)), 36.0, top + t)
        strip += _blk(cx - w / 2, cx + w / 2, *sorted((face, face - flat * foot)), top, top + t)
        out[f"{name}_MINUS_FLAT"] = strip
        wall = -flat * TUB_HY                                    # spring: against the tub wall
        end = cell_y(name)[0 if flat > 0 else 1]
        base = _blk(cx - w / 2, cx + w / 2, *sorted((wall, wall + flat * t)), WINDOW_Z + 0.5, top + t)
        base += _blk(cx - w / 2, cx + w / 2, *sorted((wall, wall + flat * (foot + 1.4))), top, top + t)
        pts = [(wall + flat * t, 35.0), (end, CELL_Z), (wall + flat * t, 47.4), (wall + flat * 0.02, 47.4), (end - flat * t * 1.2, CELL_Z), (wall + flat * 0.02, 35.0)]
        leaf = extrude((Plane.YZ.offset(cx - w / 2 + 1)) * Polygon(*pts, align=None), amount=w - 2, dir=(1, 0, 0))
        out[f"{name}_PLUS_SPRING"] = base + leaf
    return out


def board(at_top=True):
    b = BOARD
    pcb = _blk(*b["x"], -b["hy"], b["hy"], b["z"], b["z"] + b["pcb"])
    fets = [_blk(cx - 3.3, cx + 3.3, cy - 3.0, cy + 3.0, b["z"] + b["pcb"] - 0.01, b["z"] + b["tall"])
            for cx in (41.0, 51.5) for cy in (-10.5, 1.0)]
    for f in fets:
        pcb += f
    return pcb


# Wires inside the pack: (label, points, radius, colour). AWG16 PVC taken at 2.4 mm over the insulation, XH lead at 1.4.
W16, W22 = 1.2, 0.7


def wires():
    zt = BOARD["z"] + BOARD["pcb"] + W16
    top = TRAY_Z[1] + CONTACT["t"]
    z1, z2 = 48.7, 45.9
    out = [
        ("W01_PLUS_TO_JPK_AWG16", [(43.7, 17.0, zt), (43.9, 23.4, zt), (43.8, 30.4, z1), (43.8, 37.9, z1), (24.0, 37.9, z1),
                                   (19.5, 40.8, z1 - 1), (24.0, 43.65, 47.4), (27.0, 43.65, 47.4)], W16, "#cf413a"),
        ("W01_MINUS_TO_JPK_AWG16", [(48.8, 17.0, zt), (48.4, 23.4, zt), (47.6, 30.4, z1), (47.6, 34.6, z1), (45.9, 37.9, 46.2),
                                    (24.0, 37.9, 46.2), (19.5, 40.8, 44.4), (24.0, 43.65, 42.6), (27.0, 43.65, 42.6)], W16, "#30343a"),
        ("W02_LINK_A_MINUS_TO_B_PLUS_AWG16", [(40.5, 32.0, top + W16), (52.0, 32.0, top + W16)], W16, "#e6be48"),
        ("W02_8V4_CELL_A_AWG16", [(36.9, -29.4, top + W16), (38.75, -21.6, zt)], W16, "#cf413a"),
        ("W02_0V_CELL_B_AWG16", [(55.6, -29.4, top + W16), (53.75, -21.6, zt)], W16, "#30343a"),
        ("W02_4V2_LINK_TO_BOARD", [(46.25, 31.0, top + 1.0), (46.05, 22.85, zt - 0.4)], W22, "#e6be48"),
        ("W02X_8V4_TO_XH_AWG22", [(38.75, -23.6, zt - 0.4), (43.6, -28.0, 52.6), (44.6, -29.6, 48.6), (44.75, -23.0, 48.4), (44.75, 23.0, 48.4), (44.75, 27.5, 46.9),
                                  (45.2, 35.4, z2), (44.6, 38.6, 41.6), (55.0, 38.6, 41.6), (57.0, 44.1, 42.1)], W22, "#cf413a"),
        ("W02X_0V_TO_XH_AWG22", [(53.75, -23.6, zt - 0.4), (48.8, -28.0, 52.6), (47.9, -29.6, 48.6), (47.75, -23.0, 48.4), (47.75, 23.0, 48.4), (47.7, 27.5, 46.9),
                                 (47.2, 35.4, z2), (47.4, 38.6, 43.4), (54.4, 38.6, 43.4), (56.4, 39.6, 47.1), (57.0, 44.1, 47.1)], W22, "#30343a"),
        ("W02X_4V2_TO_XH_AWG22", [(46.25, 22.85, zt - 0.4), (46.2, 25.6, 52.0), (46.2, 27.6, 46.0), (46.2, 30.5, 44.5), (46.2, 35.6, 44.5), (46.6, 37.2, 42.5),
                                  (55.4, 37.2, 42.5), (56.6, 40.0, 44.6), (57.0, 44.1, 44.6)], W22, "#e6be48"),
    ]
    return out


def pack_parts(tag):
    """The tray, cells, contacts and board: they leave together through the hatch."""
    parts = [tag(tray(), "BATTERY_TRAY_CH118", "#cba274")]
    for name, x in CELL_X.items():
        y0, y1 = cell_y(name)
        cell = Cylinder(CELL_R, CELL_L, rotation=(90, 0, 0)).moved(Location((x, (y0 + y1) / 2, CELL_Z)))
        parts.append(tag(cell, f"BATTERY_CELL_{name}_SAMSUNG_25R_ENVELOPE", "#3D9B62"))
    parts += [tag(s, f"BATTERY_CONTACT_{n}_UNMEASURED", "#d8b25a") for n, s in contacts().items()]
    parts.append(tag(board(), "BATTERY_BMS_PCB01_PACK_PROTECTION", "#1E6B45"))
    return parts


REMOVES = [r"BATTERY_CELL_[AB]_SAMSUNG_25R_ENVELOPE", r"BATTERY_END_STRAP_\w+", r"BATTERY_BMS_PCB01_PACK_PROTECTION",
           r"BATTERY_RESTRAINT"]      # the welded pack, its two straps and foam pads


def inserts(entry):
    return [(r"BATTERY_2S1P_18650_PACK", p) for p in pack_parts(entry._tag)]


def port_parts(tag):
    """In the M12 group, in place of the CH-103 cards, the PA break and the balance-lead reserves."""
    return [tag(_blk(*XH_PLUG), "M12_JST_XHP_3_PACK_BALANCE_PLUG_PARKED", "#F4F1E6")]


# --- chassis alone ---------------------------------------------------------------------------------------
def holder_block():
    """{label: (shape, colour)}: holder, cells, board, fuse-free leads not drawn; strap."""
    h = HOLDER
    (x0, x1), hy, z = h["x"], h["hy"], h["z"]
    cz, r = z + h["axis"], CELL_R + 0.3
    xm = (x0 + x1) / 2
    body = _blk(x0, x1, -hy, hy, z, z + h["tall"])
    out = {}
    for name, y in (("A", h["pitch"] / 2), ("B", -h["pitch"] / 2)):
        body -= _blk(x0 + 1.6, x1 - 1.6, y - r, y + r, cz, z + 40)
        body -= Cylinder(r, x1 - x0 - 3.2, rotation=(0, 90, 0)).moved(Location((xm, y, cz)))
        cell = Cylinder(CELL_R, CELL_L, rotation=(0, 90, 0)).moved(Location((xm, y, cz)))
        out[f"HOLDER_CELL_{name}"] = (cell, "#3D9B62")
        for end, s, xe in (("REAR", -1, x0), ("FRONT", 1, x1)):
            leaf = _blk(*sorted((xe - s * 1.6, xe - s * 1.9)), y - 4, y + 4, z + 1.0, cz + 4)
            tab = _blk(*sorted((xe, xe + s * h["tab"])), y - 3.2, y + 3.2, z, z + 0.4)
            out[f"HOLDER_CONTACT_{name}_{end}"] = (leaf + tab, "#d8b25a")
    out["HOLDER_CH117"] = (body, "#26282b")
    b = HOLDER_BOARD
    pcb = _blk(*b["x"], b["y"], b["y"] + b["pcb"], *b["z"])
    for cx in (79.5, 91.0):
        for cz2 in (66.5, 77.0):
            pcb += _blk(cx - 3, cx + 3, b["y"] + b["pcb"] - 0.01, b["y"] + b["tall"], cz2 - 3.3, cz2 + 3.3)
    out["HOLDER_BOARD_HW391"] = (pcb, "#1E6B45")
    s = HOLDER_STRAP
    top = z + h["axis"] + CELL_R
    # section in YZ: under the plate, up its edges, in to the cell tops
    pts = [(-28.6, PLATE_Z - 0.1), (28.6, PLATE_Z - 0.1), (28.6, 58.8), (20.4, 77.2), (12.0, top + 0.2), (-12.0, top + 0.2), (-20.4, 77.2), (-28.6, 58.8)]
    t = s["t"]
    big = [(-28.6 - t, PLATE_Z - 0.1 - t), (28.6 + t, PLATE_Z - 0.1 - t), (28.6 + t, 59.2), (22.3, 78.4), (12.6, top + 0.2 + t), (-12.6, top + 0.2 + t), (-22.3, 78.4), (-28.6 - t, 59.2)]
    sec = lambda q: extrude(Plane.YZ.offset(s["x"][0]) * Polygon(*q, align=None), amount=s["x"][1] - s["x"][0], dir=(1, 0, 0))
    out["HOLDER_STRAP_20MM"] = (sec(big) - sec(pts), "#2B2F33")
    out["_strap_length"] = sum(math.dist(a, b) for a, b in zip(big, big[1:] + big[:1]))
    return out
