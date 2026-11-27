"""m4k4-d: the three plates of the 2026-11-26 lab visit, labelled, for the viewer.

Same layout as the Bambu Studio project m4k4-d.3mf (both read PARTS from
04-print/tools/make_bambu_project.py): plate 1 and 2 one tyre each in lab TPU,
plate 3 the axle and pod parts in Sunlu PETG Oak. Each part sits on its bed
face as exported (print orientation) with its name printed on the bed beside it.

A review scene only: the beds are 256 x 256 mm markers, not printer models.
Build with the legacy gen_step runtime (~/.venvs/text-to-cad/bin/python).
"""

import importlib.util
from pathlib import Path

from build123d import Box, Color, Compound, Location, Shape, Text, extrude
from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
from OCP.StlAPI import StlAPI_Reader
from OCP.TopoDS import TopoDS_Shape

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("mk", HERE.parents[1] / "tools" / "make_bambu_project.py")
mk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mk)

TPU = Color(0.15, 0.15, 0.15, 1)
PETG = Color(0.69, 0.49, 0.29, 1)
BED = Color(0.78, 0.79, 0.80, 1)
INK = Color(0.10, 0.20, 0.45, 1)
TITLE = {1: "PLATE 1  T1  Tyre 1  lab TPU 95A  A1  ~1h41m",
         2: "PLATE 2  T2  Tyre 2  lab TPU 95A  A1  ~1h41m",
         3: "PLATE 3  P-A  Axle + pod  PETG Oak  A1 / A1 mini  ~3h05m"}
SHORT = {  # bed label under each part
    "T1 Tyre 1 - CH-005 (lab TPU)": "Tyre 1",
    "T2 Tyre 2 - CH-005 (lab TPU)": "Tyre 2",
    "Motor carrier L - CH-001": "Motor carrier L",
    "Motor carrier R - CH-001": "Motor carrier R",
    "Bearing housing L - CH-051": "Housing L",
    "Bearing housing R - CH-051": "Housing R",
    "Ball pod seat - CH-002": "Ball pod seat",
    "Alignment plug 1 - CH-089": "Plug 1",
    "Alignment plug 2 - CH-089 (spare)": "Plug 2",
}


def _stl(path: Path) -> Shape:
    shape = TopoDS_Shape()
    StlAPI_Reader().Read(shape, str(path))
    unify = ShapeUpgrade_UnifySameDomain(shape, True, True, False)  # merge coplanar triangles
    unify.Build()
    return Shape.cast(unify.Shape())


def _label(text: str, x: float, y: float, size: float, name: str):
    t = extrude(Text(text, size), 0.4).moved(Location((x, y, 0)))
    t.label, t.color = name, INK
    return t


def gen_step():
    nodes = []
    for p in sorted(set(r[0] for r in mk.PARTS)):
        ox, oy = mk.plate_origin(p)
        bed = Box(mk.BED, mk.BED, 1).moved(Location((ox + mk.BED / 2, oy + mk.BED / 2, -0.5)))
        bed.label, bed.color = f"Plate_{p}_bed_256x256", BED
        nodes += [bed, _label(TITLE[p], ox + mk.BED / 2, oy + mk.BED - 14, 7, f"Plate_{p}_title")]
    for i, (p, name, stl, cx, cy, ext, _) in enumerate(mk.PARTS, start=1):
        ox, oy = mk.plate_origin(p)
        part = _stl(mk.STL / stl)
        bb = part.bounding_box()
        part = part.moved(Location((ox + cx - bb.center().X, oy + cy - bb.center().Y, -bb.min.Z)))
        part.label = name.replace(" ", "_")
        part.color = TPU if ext == 1 else PETG
        size = 7 if ext == 1 else 4
        nodes += [part, _label(SHORT[name], ox + cx, oy + cy - bb.size.Y / 2 - size - 2, size,
                               f"Label_{SHORT[name].replace(' ', '_')}")]
    return {"shape": Compound(label="m4k4-d_lab_visit_2026-11-26", children=nodes)}
