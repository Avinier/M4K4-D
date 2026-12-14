"""Expected mass of each part in a sliced Bambu project, for weighing received prints.

    python3 part_masses.py ../02-body/slicer/body_a1_petg.gcode.3mf

Reads every plate's G-code in a `.gcode.3mf` written by `make_bambu_project.py --check`
(label_object_enabled must be on; our projects have it). Extrusion is summed per object
between the "; start/stop printing object" markers and split by "; FEATURE:" into part,
support and brim. Only moves with X or Y count: the un-retract moves (E alone) would add
about 55 % to the total. Grams use the plate's own used_g / used_m, so the per-plate sum
matches the slicer's plate weight.

"part" is what the scale should read once supports and brim are off. A service that
re-slices with its own profiles will differ by a few percent; much lighter usually
means fewer walls or lower infill.
"""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict

MOVE = re.compile(r" E(-?[\d.]+)")


def plate_masses(z, plate):
    idx = plate.find("metadata[@key='index']").get("value")
    names = {o.get("identify_id"): o.get("name") for o in plate.findall("object")}
    fil = plate.find("filament")
    g_per_mm = float(fil.get("used_g")) / (float(fil.get("used_m")) * 1000.0)
    acc = defaultdict(lambda: defaultdict(float))
    obj, feat = None, ""
    for line in z.read(f"Metadata/plate_{idx}.gcode").decode().splitlines():
        if line.startswith("; start printing object"):
            obj = line.rsplit(":", 1)[1].strip()
        elif line.startswith("; stop printing object"):
            obj = None
        elif line.startswith("; FEATURE:"):
            feat = line.split(":", 1)[1].strip()
        elif line.startswith(("G1 ", "G2 ", "G3 ")) and (" X" in line or " Y" in line):
            m = MOVE.search(line)
            if m and float(m.group(1)) > 0:
                acc[obj][feat] += float(m.group(1))
    rows = []
    for o, feats in acc.items():
        if o is None:
            continue
        sup = sum(v for k, v in feats.items() if "upport" in k)
        brim = sum(v for k, v in feats.items() if k in ("Brim", "Skirt"))
        part = sum(feats.values()) - sup - brim
        rows.append((names.get(o, o), part * g_per_mm, sup * g_per_mm, brim * g_per_mm))
    return idx, float(plate.find("metadata[@key='weight']").get("value")), rows


def main(path):
    z = zipfile.ZipFile(path)
    cfg = ET.fromstring(z.read("Metadata/slice_info.config"))
    for plate in cfg.findall("plate"):
        idx, weight, rows = plate_masses(z, plate)
        print(f"Plate {idx} (slicer weight {weight:.1f} g)")
        for name, part, sup, brim in rows:
            print(f"  {name[:58]:58s} part {part:6.1f} g   support {sup:5.1f} g   brim {brim:4.1f} g")
        print(f"  {'parts on this plate':58s} part {sum(r[1] for r in rows):6.1f} g")


if __name__ == "__main__":
    main(sys.argv[1])
