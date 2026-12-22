"""Export CH-008 REAR_KEEL_FACETED_BODY to 04-print with every droid edit, including the Ø3.5 M3 x 30
clearance bores of 2026-12-21 (the first keel's Ø3.4 bores were too tight).

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md; about 1 min.
Writes the STL in print orientation (seat face, Z 34, down on the bed: rotated 180° about X; min
corner at the origin, as before), then checks the mesh: closed, volume against the B-rep, and each
of the four bores open on a vertical ray at Ø3.5 (a ray 1.70 mm off the axis finds no material
between the seat and the counterbore floor). Updates the manifest row and prints a JSON summary.
"""

import json

import numpy as np
from build123d import Axis, export_stl

import module_checks as C
from export_chassis_front_stl import OUT, mesh_closed, mesh_volume, ray_z_hits, read_stl

LABEL = "REAR_KEEL_FACETED_BODY"
FILE = "CH-008_REAR_KEEL_FACETED_BODY.stl"
BORE_R = 1.75
SEAT_Z = 34.0


def main():
    entry, tree, leaves = C.droid_tree(with_modules=False)
    r = C.Report("export_keel_stl")
    shape = C.find(leaves, LABEL).shape
    pts = entry._chassis_model().rear_keel_screw_points()

    # 1. Bores in the B-rep: no material within 1.70 mm of each axis down to the counterbore floor.
    for k, (x, y) in enumerate(pts, start=1):
        for dx, dy in ((1.70, 0), (-1.70, 0), (0, 1.70), (0, -1.70)):
            hits = C.ray(shape, (x + dx, y + dy, 0.0), (0, 0, 1))
            top_band = [h for h in hits if h[1] > SEAT_Z - 9.0]
            r.check(f"brep_bore_{k}_{dx:+.1f}_{dy:+.1f}", not top_band, material=hits)
        ring = C.ray(shape, (x + BORE_R + 0.4, y, 0.0), (0, 0, 1))
        r.check(f"brep_bore_{k}_has_wall", bool(ring), material=ring)

    # 2. Print orientation: seat down. Rotate 180° about X, then min corner to the origin.
    flipped = shape.rotate(Axis.X, 180)
    bb = C._box(flipped)
    placed = C.moved(flipped, (-bb[0], -bb[1], -bb[2]))
    path = OUT / FILE
    export_stl(placed, str(path), tolerance=0.01, angular_tolerance=0.2)
    tri = read_stl(path)
    lo, hi = tri.reshape(-1, 3).min(0), tri.reshape(-1, 3).max(0)
    vol_mesh, vol_brep = mesh_volume(tri), C.volume(shape)
    open_edges, degenerate = mesh_closed(tri)
    r.check("mesh_closed", open_edges == 0, open_edges=open_edges, degenerate_dropped=degenerate, triangles=len(tri))
    r.check("mesh_volume_matches_brep", abs(vol_mesh - vol_brep) / vol_brep < 0.002, mesh_mm3=vol_mesh, brep_mm3=vol_brep)

    # 3. Bores open in the mesh: rays 1.70 mm off each axis, mapped into the print frame.
    for k, (x, y) in enumerate(pts, start=1):
        px, py = x - bb[0], -y - bb[1]
        hits = ray_z_hits(tri, px + 1.70, py)
        r.check(f"mesh_bore_{k}_open_at_seat", not hits or min(hits) > 8.0, hits=hits)

    size = [round(float(v), 2) for v in (hi - lo)]
    man = OUT / "manifest.json"
    rows = json.loads(man.read_text())
    for row in rows:
        if row["file"] == FILE:
            row.update(size_mm=size, volume_mm3=round(vol_mesh, 3), bed_down="+Z",
                       source="final/v1/cad/export_keel_stl.py (Ø3.5 M3 x 30 bores, builder 2026-12-21)")
    man.write_text(json.dumps(rows, indent=2) + "\n")
    print(json.dumps(dict(file=str(path), size_mm=size, volume_mm3=round(vol_mesh, 1)), indent=1))
    r.finish()


if __name__ == "__main__":
    main()
