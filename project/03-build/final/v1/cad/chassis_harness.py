"""Visible, nominal chassis leads for the D-106 harness corridors.

World coordinates, millimetres.  These are insulated wire/cable envelopes, not
cut-length or bend-radius proofs.  D106_ROUTES in the final assembly
remains the routing authority; their translucent boxes are inspection reserves.
"""

from build123d import Box, Compound, Cylinder, Location, Plane, Solid, Sphere, Vector

import d148_driver_leads as _d148
import d156_battery_tray as _d156
import d157_no_custom_boards as _d157


def _tube(points, radius):
    """Connected cable envelope with rounded sample joints."""
    pieces = []
    for a, b in zip(points, points[1:]):
        a, b = Vector(*a), Vector(*b)
        delta = b - a
        if delta.length > 1e-7:
            pieces.append(Solid.make_cylinder(
                radius, delta.length, Plane(origin=a, z_dir=delta)))
    pieces.extend(Sphere(radius).moved(Location(tuple(p))) for p in points[1:-1])
    return Compound(children=pieces)

# HN-006: two WAGO 221-415 five-conductor connectors, each with one AWG16
# input and four AWG18 outputs. Manufacturer dimensions 30 x 18.6 x 8.4 mm;
# fine-stranded 24–12 AWG, 32 A/450 V nominal. The boxes lie above the tub
# modules, under the compute tray, with 2.9 mm separation between polarities.
TUB_SPLICES = {"POS": (35., 65., 1.5, 20.1, 74.5, 82.9),
               "NEG": (35., 65., -20., -1.4, 74.5, 82.9)}
TUB_SPLICE_PORT_X = {"IN": 38., "M2": 44., "M3": 50., "LEFT": 56., "RIGHT": 62.}

# D-157: the chassis signal wires end at the five body-lift plugs hanging in front of the controller's dot board
# (d157_no_custom_boards.PLUGS). Each keeps its checked D-106/D-148 run and is re-routed over the last stretch;
# centrelines in d157-routes.json. Clips, exits and lift slack remain E.
SIGNAL_CABLES = (
    ("W29", "W29_MOTION_SENSOR_TO_MOTION_PLUG_4XAWG28", 1.2, "#65a7b5"),
    ("W30", "W30_SPEED_L_TO_SPEED_PLUG_4XAWG26", 1.1, "#9bba71"),
    ("W31", "W31_SPEED_R_TO_SPEED_PLUG_4XAWG26", 1.1, "#709f6d"),
    ("W32", "W32_DRIVER_L_TO_MOTORS_PLUG_5XAWG26", 1.3, "#71a4ca"),
    ("W33", "W33_DRIVER_R_TO_MOTORS_PLUG_5XAWG26", 1.3, "#6b86b9"),
)


def _mid(box):
    return tuple((box[2 * i] + box[2 * i + 1]) / 2 for i in range(3))


def _through_boxes(boxes):
    """Join consecutive convex route boxes through their shared region."""
    if len(boxes) == 1:
        x0, x1, y0, y1, z0, z1 = boxes[0]
        return [(x0 + 2, (y0 + y1) / 2, (z0 + z1) / 2),
                (x1 - 2, (y0 + y1) / 2, (z0 + z1) / 2)]
    points = [_mid(boxes[0])]
    for a, b in zip(boxes, boxes[1:]):
        overlap = tuple(v for i in range(3) for v in
                        (max(a[2 * i], b[2 * i]), min(a[2 * i + 1], b[2 * i + 1])))
        if any(overlap[2 * i] > overlap[2 * i + 1] + 0.01 for i in range(3)):
            raise ValueError(f"disconnected chassis route boxes: {a} -> {b}")
        points.append(_mid(overlap))
    points.append(_mid(boxes[-1]))
    return points


def _path(entry, chain):
    return _through_boxes([entry.D106_ROUTES[name] for name in chain])


def _offset(points, dz):
    return [(x, y, z + dz) for x, y, z in points]


def _shift(points, dx=0., dy=0., dz=0.):
    return [(x + dx, y + dy, z + dz) for x, y, z in points]


LAST_PATHS = {}   # label -> centreline points of the last build (harness_cut_list.py)


def build_chassis_harness(entry):
    groups = {name: [] for name in (
        "Pack and balance", "Fused and switched distribution", "Drive and motor",
        "Head supply from tub", "Chassis control signals", "Chassis sensors")}

    def wire(group, label, points, radius, colour):
        LAST_PATHS[label] = [tuple(map(float, p)) for p in points]
        groups[group].append(entry._tag(_tube(points, radius), label, colour))

    def pair(group, stem, chain, awg, radius, colours=("#cf413a", "#30343a")):
        points = _path(entry, chain)
        spacing = radius + .10
        for suffix, dz, colour in (("POS", spacing, colours[0]), ("NEG", -spacing, colours[1])):
            wire(group, f"{stem}_{suffix}_AWG{awg}", _offset(points, dz), radius, colour)

    # D-156: wires that ride on the battery tray: output to J-PK, cell links, and the short charge lead.
    for label, points, radius, colour in _d156.wires():
        wire("Pack and balance", label, points, radius, colour)

    wire("Fused and switched distribution", "W03a_JPK_TO_FUSE_POS_AWG16",
         _shift(_path(entry, entry.D106_CHAINS["W03a+"]), dy=-1.2, dz=1.0), .85, "#cf413a")
    negative = _path(entry, entry.D106_CHAINS["W03a-"])
    negative = [(x, y + (1.2 if i < 3 else -1.0),
                 z + (0.0 if i < 3 else (0.0 if i == 3 else -.7 if i == 4 else -1.0)))
                for i, (x, y, z) in enumerate(negative)]
    wire("Fused and switched distribution", "W03a_JPK_TO_JBAT_NEG_AWG16",
         negative, .85, "#30343a")
    fused = _path(entry, entry.D106_CHAINS["W03b"])
    fused = [(x, y + (-1.0 if i == 4 else 1.0), z + 1.0)
             for i, (x, y, z) in enumerate(fused)]
    wire("Fused and switched distribution", "W03b_FUSE_TO_JBAT_POS_AWG16",
         fused, .9, "#cf413a")
    feeder = _path(entry, entry.D106_CHAINS["W05c"])
    feeder = feeder[:-2] + [(31., 28., 62.35), (32.2, 25., 61.)]
    for polarity, box in TUB_SPLICES.items():
        x0,x1,y0,y1,z0,z1=box
        block=Box(x1-x0,y1-y0,z1-z0).moved(Location(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)))
        groups["Fused and switched distribution"].append(entry._tag(
            block,f"HN006_TUB_{polarity}_WAGO_221_415_INSULATED",
            "#a22b2b" if polarity=="POS" else "#22282e"))
        colour="#cf413a" if polarity=="POS" else "#30343a"
        mouth=y1 if polarity=="POS" else y0
        outside=26. if polarity=="POS" else -26.
        z=(z0+z1)/2
        port=lambda name:(TUB_SPLICE_PORT_X[name],mouth,z)
        if polarity=="POS":
            source=[*_shift(feeder,dy=-1.,dz=1.1),(32.,26.,70.),(38.,26.,70.),(38.,outside,z),port("IN")]
        else:
            source=[*_shift(feeder,dy=1.,dz=-1.1),(33.,26.,67.),(33.,26.,82.7),(33.,-26.,82.7),(38.,-26.,z),port("IN")]
        wire("Fused and switched distribution",f"W05c_JCHASSIS_TO_TUB_{polarity}_AWG16",source,1.,colour)
        for module,x in (("M2",40.),("M3",64.)):
            if polarity=="POS":
                pts=[port(module),(TUB_SPLICE_PORT_X[module],26.,z),(x,26.,z),(x,26.,70.),(x,23.,64.)]
            else:
                pts=[port(module),(TUB_SPLICE_PORT_X[module],-26.,z),(33.,-26.,z),
                     (33.,-26.,82.7),(33.,26.,82.7),(x,26.,82.7),(x,23.,64.)]
            wire("Fused and switched distribution",f"W05t_TUB_TO_{module}_{polarity}_AWG18",pts,.83,colour)
    # D-148: W06/W07 into the Vmotor terminals, W08/W09 as Y legs lap-joined to the motor cable (no MF3 pair).
    _d148.harness(entry, wire)
    points = _path(entry, entry.D106_CHAINS["W13/W17"])
    for stem, dy, colour in (("W13_M2_TO_JS18H_HEAD_6V3", -1.5, "#d8a344"),
                             ("W17_M3_TO_JS18Y_YAW_11V1", 1.5, "#a77ac4")):
        for suffix, offset, c in (("POS", -.75, colour), ("NEG", .75, "#30343a")):
            wire("Head supply from tub", f"{stem}_{suffix}_AWG20",
                 _shift(points, dy=dy + offset), .75, c)
    # Signal cables are shown as outer envelopes: their cores are not falsely spaced in
    # the Ø5 nose bore or the rear keel tunnel.
    ends = _d157.routes()["chassis"]
    nose = _path(entry, entry.D106_CHAINS["W34 nose"])
    nose += [(86., -31., 34.5), (86., -31., 56.5), _mid(entry.D106_ROUTES["NOSE_RISER"])]
    wire("Chassis sensors", "W34_NOSE_SENSORS_TO_NOSE_PLUG_5XAWG28", nose + [tuple(p) for p in ends["W34"]], 1.0, "#55a8a9")
    wire("Chassis sensors", "W36_FLOOR_SENSOR_TO_FLOOR_PLUG_4XAWG28",
         _path(entry, entry.D106_CHAINS["W36 TCRT"]) + [tuple(p) for p in ends["W36"]], .9, "#6989b6")
    for key, label, radius, colour in SIGNAL_CABLES:
        wire("Chassis control signals", label, [tuple(p) for p in ends[key]], radius, colour)
    return Compound(label="Chassis wires", children=[
        Compound(label=name, children=parts) for name, parts in groups.items()])
