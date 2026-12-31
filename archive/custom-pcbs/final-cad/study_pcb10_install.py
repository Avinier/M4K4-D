"""Locate the PCB-10 installation clash before changing frame or procedure."""
import json
from pathlib import Path
from build123d import Location, Compound
import module_checks as C
import pcb_integration as P

def main():
    entry, tree, leaves = C.droid_tree()
    frame = C.find(leaves, "BODY_FRAME_MAIN_PRINT").shape
    loc = P.placements(10, entry._body, entry.HEAD_ORIGIN_IN_CHASSIS)[0][1]
    board = P.installed_board(10, "MAIN", loc)
    module = [p for p in board.children if p.label.endswith("__U1")]
    assert len(module) == 1, [p.label for p in board.children]
    rows = []
    for dz in (-2., -3., -4., -5., -6.):
        hits = []
        for dy in (0., .5, 1., 1.5, 2., 2.5, 3.):
            for part in module:
                moved = Compound(part.solids()).moved(Location((0, dy, dz)))
                if not C._hit(C._box(moved), C._box(frame)):
                    continue
                common = moved & frame
                vol = C.volume(common) if common else 0.0
                if vol > 1e-4:
                    hits.append(dict(part=part.label, dy=dy, volume_mm3=vol,
                                     intersection_bbox=C._box(common)))
        rows.append(dict(dz=dz, frame_hits=hits))
        print(json.dumps(rows[-1]), flush=True)
    report = dict(scope="DevKitC/frame-only translation screen; not a validated full installation path", rows=rows)
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2)+"\n")

if __name__ == "__main__": main()
