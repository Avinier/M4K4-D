"""Head fit test (2026-12-28) and the D-152 yaw drive hub: STLs for the `head-fit-test` print project.

The axle's bearing seats, drawn at Ø16.0, printed at 15.6-15.9 and needed Ø16.3 in the file. The head's
seats and D-holes are drawn the same way (0.1 mm over the metal part), so before any head part is printed
these blocks find the allowance for each filament, with the real bearings, spindle and pin:

- HEAD_FIT_PLA (frames: cradle, pitch frame, bearing block): Ø15 roll-bearing seats, Ø6 D-holes and Ø2 pin
  holes, both upright and lying (a sideways hole sags differently), M2 insert pilots Ø3.2 / Ø3.4;
- HEAD_FIT_PLACF (yoke legs): Ø10 pivot-bearing seats and the +Y leg's real horn pad;
- LEG_BAR_PLACF: the D-049 stiffness bar, 120 x 10 x 4 (1 kg at mid of a 100 mm span: sag <= 1.20 mm);
- BO-056, the redrawn yaw drive hub (d152_yaw_drive_hub.py), through its own module.

Run from this folder with the legacy runtime and PYTHONPATH of ../README.md. Seconds. Then
04-print/tools/make_bambu_project.py --visit head-fit-test --check DIR.
"""
import json
import math
import struct

import numpy as np
from build123d import Align, Axis, Box, Cylinder, Location, Text, export_stl, extrude

import d152_yaw_drive_hub as H
import feetech as fe
import module_checks as C
from export_chassis_front_stl import mesh_closed, mesh_volume, read_stl

PRINT = C.HERE.parents[2].parent / "04-print"
STEP_MM = (.1, .2, .3, .4)                      # added to the metal part's diameter


def cyl(r, h, x, y, z0):
    return Cylinder(r, h).moved(Location((x, y, z0 + h / 2)))


def block(x0, x1, y0, y1, z0, z1):
    return Box(x1 - x0, y1 - y0, z1 - z0).moved(Location(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)))


def label(text, x, y, top, size=4.0):
    """Engraved 0.6 mm deep, centred on (x, y)."""
    return extrude(Text(text, font_size=size, align=(Align.CENTER, Align.CENTER)), 1.0).moved(Location((x, y, top - .6)))


def d_hole(d, h, x, y, z0):
    """Ø6 shaft with the 0.5 mm flat: hole `d`, flat moved out by the same radial allowance."""
    r, flat = d / 2, 2.5 + (d - 6) / 2
    return cyl(r, h, x, y, z0) - block(x - r - 1, x + r + 1, y + flat, y + r + 1, z0 - 1, z0 + h + 1)


def lying(tool, x, y, z):
    """A tool built upright at the origin, laid along +Y with its flat up, mouth at (x, y, z)."""
    return tool.rotate(Axis.X, -90).moved(Location((x, y, z)))


def pla_block():
    t, rib = 6.4, 10.0
    s = block(0, 84, 0, 42, 0, t) + block(0, 84, 42, 54, 0, rib)
    for i, a in enumerate(STEP_MM):
        x = 11 + 20.5 * i
        s -= cyl((15 + a) / 2, 6, x, 10.5, t - 5.2) + cyl(6, t + 2, x, 10.5, -1)
        s -= label(f"{15 + a:.1f}", x, 21.8, t)
        x = 7 + 11 * i
        s -= d_hole(6 + a, t + 2, x, 30, -1) + label(f"{6 + a:.1f}", x, 37.2, t, 3.6)
        flat_up = d_hole(6 + a, 14, 0, 0, 0).rotate(Axis.Z, 180)
        s -= lying(flat_up, x, 41, 5.0) + label(f"{6 + a:.1f}", x, 48, rib, 3.6)
    for x, d in ((50, 3.2), (58.5, 3.4)):
        s -= cyl(d / 2, 6, x, 30, t - 4.5) + label(f"{d:.1f}", x, 37.2, t, 3.6)
    for x, d in ((66, 2.0), (72.5, 2.1), (79, 2.2)):
        s -= cyl(d / 2, t + 2, x, 30, -1) + label(f"{d:.1f}", x, 37.2, t, 3.2)
        s -= lying(cyl(d / 2, 14, 0, 0, 0), x, 41, 5.0) + label(f"{d:.1f}", x, 48, rib, 3.2)
    return s


def placf_block():
    t = 6.0
    s = block(0, 56, 0, 21, 0, t) + cyl(fe.LEG_PAD_R + 1.0, t, 69, 12.2, 0) + block(55, 62, 4, 20, 0, t)
    for i, a in enumerate(STEP_MM):
        x = 7.5 + 13.5 * i
        s -= cyl((10 + a) / 2, 4, x, 7.5, t - 3.0) + cyl(4, t + 2, x, 7.5, -1) + label(f"{10 + a:.1f}", x, 16.8, t, 3.8)
    # The +Y leg's horn pad from its own constants: pocket up, screw heads underneath.
    s -= cyl(fe.LEG_HORN_POCKET_R, 2, 69, 12.2, t - fe.HORN_POCKET_DEPTH) + cyl(fe.LEG_CENTRE_HOLE_R, t + 2, 69, 12.2, -1)
    for deg in fe.HORN["holes_deg"]:
        x, y = 69 + fe.HORN["pcd_r"] * math.cos(math.radians(deg)), 12.2 + fe.HORN["pcd_r"] * math.sin(math.radians(deg))
        s -= cyl(fe.M3_CLEAR_R, t + 2, x, y, -1) + cyl(fe.M3_HEAD_CBORE_R, fe.M3_HEAD_CBORE_D + 1, x, y, -1)
    return s


def write(shape, target):
    """STL on the bed (z 0), first corner at the origin."""
    b = C._box(shape)
    s = C.moved(shape, (-b[0], -b[1], -b[2]))
    target.parent.mkdir(parents=True, exist_ok=True)
    export_stl(s, str(target), tolerance=.003, angular_tolerance=.08)
    data = bytearray(target.read_bytes())
    low = read_stl(target).reshape(-1, 3).min(0)
    for i in range(struct.unpack_from("<I", data, 80)[0]):
        for j in range(3):
            off = 96 + 50 * i + 12 * j
            struct.pack_into("<3f", data, off, *(v - low[k] for k, v in enumerate(struct.unpack_from("<3f", data, off))))
    target.write_bytes(data)
    return s, read_stl(target)


def main():
    r = C.Report("export_head_fit_test")
    head, body = PRINT / "03-head" / "stl", PRINT / "02-body" / "stl"
    files = {
        head / "HEAD_FIT_PLA.stl": (pla_block(), "PLA, eSUN ePLA-Matte dark grey", "Flat face down, numbers up"),
        head / "HEAD_FIT_PLACF.stl": (placf_block(), "PLA-CF, 3Idea black", "Flat face down, numbers up"),
        head / "LEG_BAR_PLACF.stl": (block(0, 120, 0, 10, 0, 4), "PLA-CF, 3Idea black", "Flat, as the legs' layers run"),
        body / "BO-056_YAW_DRIVE_HUB_ON_ST3215_HS_HORN.stl": (H.hub(), "PETG, Sunlu Oak (structure spool, hidden: no paint)", "Horn face (-Z), as installed"),
    }
    rows = []
    for path, (shape, material, bed) in files.items():
        solid, tri = write(shape, path)
        lo, hi = tri.reshape(-1, 3).min(0), tri.reshape(-1, 3).max(0)
        edges, _ = mesh_closed(tri)
        vm, vc = mesh_volume(tri), C.volume(solid)
        r.check(path.stem, shape.is_valid and len(shape.solids()) == 1 and edges == 0 and abs(vm - vc) / vc < .003 and np.allclose(lo, 0, atol=.02),
                size_mm=[round(float(v), 2) for v in hi], volume_mm3=round(vc, 1), open_edges=edges, solids=len(shape.solids()))
        rows.append(dict(file=path.name, bom="BO-056" if path.parent == body else "fit test", cad_label=path.stem.split("_", 1)[1] if path.parent == body else path.stem,
                         quantity=1, material=material, bed_down=bed, size_mm=[round(float(v), 2) for v in hi - lo],
                         volume_mm3=round(vm, 2), source="final/v1/cad/export_head_fit_test.py"))
    (head / "manifest.json").write_text(json.dumps([x for x in rows if x["bom"] != "BO-056"], indent=1) + "\n")
    m = json.loads((body / "manifest.json").read_text())
    hub = next(x for x in rows if x["bom"] == "BO-056")
    k = next(i for i, x in enumerate(m) if x["bom"] == "BO-056")
    m[k] = {**m[k], **{a: hub[a] for a in ("size_mm", "volume_mm3", "source")}}
    raw = (body / "manifest.json").read_text()
    (body / "manifest.json").write_text(json.dumps(m, indent=1 if raw.startswith("[\n {") else 2) + ("\n" if raw.endswith("\n") else ""))
    r.finish()


if __name__ == "__main__":
    main()
