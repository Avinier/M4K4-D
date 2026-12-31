"""Export the body prints from the final droid geometry, each in its print orientation.

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md; about 2 min.
Writes 04-print/02-body/stl/<BOM>_<LABEL>.stl, a card per part and the manifest rows.

2026-12-04 (A1 project files, 04-print/02-body/README.md):
- re-export: the body frame had gained the D-119 rear-beam change (2026-11-20) since 2026-11-18;
- orientations chosen by slicing the candidates in Bambu Studio 2.9.2 (A1, 4 walls, 35 % gyroid,
  tree supports): body frame and shell are printed upside down (9.0 h / 156 g against 10.2 h /
  175 g for the frame; 6.9 h / 153 g against 11.0 h / 204 g for the shell); the two service
  panels stand on their bottom edge, as installed (their faceted outer faces were on supports when
  laid face down: 1.6 h against 2.6 h for the front panel);
- new: the yaw stage (BO-045, 046, 049, 056, 057, 058, 073), the PCB-08 keeper (BO-054), the amber
  button bezel (BO-024) and the two C3 carrier uprights. The rotating yaw parts (BO-045 hub gear,
  BO-058 rotor) live in the head tree (yaw_drive_moving_local), so they are built here at the head
  origin with the droid edits applied;
- 2026-12-05 (D-129, body print-release review): the frame has the J13 rear-right key bore and the
  wider keeper pilot boss, the PCB-08 keeper is 1.4 mm wider; the uprights get their own BOM row
  (BO-074, was filed under the CH-047 hardware row);
- the body-frame manifest row carries the D-107 solid-infill zones (beams, web, roots; d107-corrections.md)
  as boxes in STL coordinates, for the slicer project to apply as modifiers.
"""

import json
import struct
from pathlib import Path

import numpy as np
from build123d import Axis, Box, Compound, Location, export_stl

import d107_umbilical as U
import module_checks as C
from export_chassis_front_stl import mesh_closed, mesh_volume, read_stl


OUT = C.HERE.parents[2].parent / "04-print" / "02-body"
PETG = "PETG, Sunlu Oak (structure spool, hidden: no paint)"
FLIP = (("X", 180),)
# (BOM, label, material, rotations, bed face, first-part checks)
PARTS = (
    ("BO-025", "BODY_FRAME_MAIN_PRINT", PETG, FLIP, "Yaw plate (top, +Z) on the bed: printed upside down",
     "Frame feet, yaw plate, inserts and shell joints; D-107 cradle and saddle proof loads"),
    ("BO-026", "BODY_FRAME_FRONT_LEFT_FOOT_CASSETTE", PETG, (), "Bottom (-Z)", "Captive M4 nut, slide and side screws"),
    ("BO-033", "COMPUTE_TRAY", PETG, (), "Bottom (-Z)", "Pi and cooler clearance, three tray supports"),
    ("BO-074", "BODY_FRAME_C3_CARRIER_UPRIGHT_1", PETG, (("Y", 90),), "Side (+X) face down, lying flat",
     "Hook over the DevKitC top edge, M2.5 insert hole, pin-tail reliefs"),
    ("BO-074", "BODY_FRAME_C3_CARRIER_UPRIGHT_2", PETG, (("Y", 90),), "Side (+X) face down, lying flat",
     "Hook over the DevKitC top edge, M2.5 insert hole, pin-tail reliefs"),
    ("BO-057", "YAW_CARTRIDGE_HOUSING", PETG, (), "Bottom (-Z), as installed",
     "Bearing seat, hard-stop bumps, M3 insert holes, spring-seat notch"),
    ("BO-049", "YAW_BEARING_CLAMP_RING", PETG, (), "Bottom (-Z)", "Flat clamp face on the bearing outer ring, three M2 holes"),
    ("BO-045", "YAW_HUB_DRIVEN_GEAR_M1_Z37", PETG, FLIP, "Gear teeth and disc bosses (top, +Z) on the bed: upside down",
     "m1 z37 teeth, bearing spigot and shoulder (printed free of supports), R13.15 bore, three insert bosses"),
    ("BO-058", "YAW_ROTOR_CLAMP_DRUM_AND_STOP_DOG", PETG, FLIP, "Top (+Z) on the bed: upside down",
     "Inner-ring clamp, stop dog, liner seat at the top, M2.5 screw holes"),
    ("BO-056", "YAW_DRIVE_HUB_ON_ST3215_HS_HORN", PETG, (), "Horn face (-Z), as installed",
     "Four M3 holes on the horn's 14 mm circle, 14 mm D-socket, collar top (D-152)"),
    ("BO-046", "YAW_DRIVE_SCISSOR_PINION_SPRUNG_HALF", PETG, FLIP, "Top (+Z) on the bed: upside down",
     "m1 teeth, spring counterbore and groove (D-127)"),
    ("BO-073", "D127_YAW_SPRING_SEAT", PETG, (), "Bottom (-Z), as installed", "D-bore on the pinion-shaft flat, spring-arm lug and post"),
    ("BO-054", "D107_PCB08_REMOVABLE_KEEPER", PETG, (), "Bottom (-Z)", "Fit on the PCB-08 edge cradle, M2 hole"),
    ("BO-019", "BODY_SHELL", "ASA, white; ivory finish", FLIP, "Roof (top, +Z) on the bed: printed upside down",
     "Shell lowering, microphone bosses, arch seats and panel openings"),
    ("BO-020", "FRONT_SERVICE_PANEL_EXPOSED_SPEAKER", "ASA, white; taupe finish", (), "Bottom edge (-Z), standing as installed",
     "Speaker cup, gasket land and panel fasteners"),
    ("BO-021", "REAR_SERVICE_PANEL_OCTAGONAL", "ASA, white; taupe finish", (), "Bottom edge (-Z), standing as installed",
     "Button well and removal; plain, no charge ports (D-158)"),
    ("BO-024", "REAR_PANEL_BUTTON_AMBER_BEZEL", "ASA, white; signal-amber finish", (("Y", 90),),
     "Back (+X, glue) face down; the visible face prints on top", "Fit round the button well, flat glue face"),
    ("BO-008", "WHEEL_ARCH_POD_L", "ASA, white; ivory finish", (("X", -90),), "Outer face (+Y)", "Top Ø4.10 pilot, inserts, tyre running gap"),
    ("BO-008", "WHEEL_ARCH_POD_R", "ASA, white; ivory finish", (("X", 90),), "Outer face (-Y)", "Top Ø4.10 pilot, inserts, tyre running gap"),
    ("BO-009", "WHEEL_ARCH_UPPER_TRIM_L", "ASA, white; amber finish", (("X", -90),), "Outer face (+Y)", "Glue land and tyre radial gap"),
    ("BO-009", "WHEEL_ARCH_UPPER_TRIM_R", "ASA, white; amber finish", (("X", 90),), "Outer face (-Y)", "Glue land and tyre radial gap"),
)
MOVING = {"YAW_HUB_DRIVEN_GEAR_M1_Z37", "YAW_ROTOR_CLAMP_DRUM_AND_STOP_DOG"}

# D-107 corrections: no ordinary sparse infill at the structural roots. World boxes round the
# d107_umbilical blocks (pcb08_cradle, body_clamp), grown 1 mm and run into the plate/crossrail.
SOLID = {"sparse_infill_density": "100%"}
MODIFIERS = {"BODY_FRAME_MAIN_PRINT": (
    ("D-107 hanger web and plate root", (27.8, 39.4, -47.5, -28.0, 109.5, 137.5)),
    ("D-107 rear beam", (-27.0, 39.4, -47.0, -41.8, 101.0, 113.0)),
    ("D-107 front beam", (4.6, 39.4, -21.8, -17.0, 108.0, 118.0)),
    ("D-107 upper tie and rear-crossrail root", (-37.0, 39.4, -34.0, -29.0, 125.0, 135.5)),
    ("D-107 saddle and gusset", (21.0, 39.4, -33.0, -11.0, 110.5, 136.2)),
)}


def rot_matrix(turns):
    m = np.eye(3)
    for axis, deg in turns:
        a = np.radians(deg)
        c, s = np.cos(a), np.sin(a)
        r = {"X": [[1, 0, 0], [0, c, -s], [0, s, c]], "Y": [[c, 0, s], [0, 1, 0], [-s, 0, c]]}[axis]
        m = np.array(r) @ m
    return m


def moving_yaw_leaves(entry):
    """The droid-edited rotating yaw parts, placed as in the whole robot (head origin)."""
    tree = Compound(children=[entry.yaw_drive_moving_local()]).moved(Location(entry.HEAD_ORIGIN_IN_CHASSIS))
    tree = entry._apply_droid_cuts(tree, strict=False)
    return {p[-1]: C.place(n, l) for p, n, l in C._leaves(tree) if p[-1] in MOVING}


def main():
    entry, _, leaves = C.droid_tree()
    moving = moving_yaw_leaves(entry)
    report = C.Report("export_body_prints_stl")
    out = OUT / "stl"
    cards = OUT / "cards"
    out.mkdir(parents=True, exist_ok=True)
    cards.mkdir(parents=True, exist_ok=True)
    manifest = []
    # the bezel is a separate trim print (BOM BO-024), not a land on the panel
    bezel = C.find(leaves, "REAR_PANEL_BUTTON_AMBER_BEZEL").shape
    panel = C.find(leaves, "REAR_SERVICE_PANEL_OCTAGONAL").shape
    report.check("bezel_separate_from_rear_panel", C.common(bezel, panel) < 0.01,
                 shared_mm3=round(C.common(bezel, panel), 4), gap_mm=round(C.distance(bezel, panel), 3))
    for bom, label, material, turns, bed, critical in PARTS:
        world = moving[label] if label in MOVING else C.find(leaves, label).shape
        shape = world
        for axis, deg in turns:
            shape = shape.rotate(Axis.X if axis == "X" else Axis.Y, deg)
        bb = C._box(shape)
        oriented = C.moved(shape, (-bb[0], -bb[1], -bb[2]))
        target = out / f"{bom}_{label}.stl"
        export_stl(oriented, str(target), tolerance=.003, angular_tolerance=.08)
        # Curved B-rep bounds can be loose; place the actual mesh on the bed.
        data = bytearray(target.read_bytes())
        shift = read_stl(target).reshape(-1, 3).min(0)
        for i in range(struct.unpack_from('<I', data, 80)[0]):
            for j in range(3):
                off = 84 + 50*i + 12 + 12*j
                xyz = struct.unpack_from('<3f', data, off)
                struct.pack_into('<3f', data, off, *(xyz[k]-shift[k] for k in range(3)))
        target.write_bytes(data)
        triangles = read_stl(target)
        lo = triangles.reshape(-1, 3).min(0)
        hi = triangles.reshape(-1, 3).max(0)
        open_edges, degenerate = mesh_closed(triangles)
        v_mesh = mesh_volume(triangles)
        v_cad = C.volume(shape)
        report.check(f"{label}_closed", open_edges == 0, open_edges=open_edges,
                     degenerate_dropped=degenerate, triangles=len(triangles))
        report.check(f"{label}_volume", abs(v_mesh-v_cad)/v_cad < .002,
                     mesh_mm3=round(v_mesh, 2), cad_mm3=round(v_cad, 2))
        report.check(f"{label}_bed", np.allclose(lo, 0, atol=.02), low_mm=lo.tolist())
        report.check(f"{label}_fits_A1", bool(np.all(hi <= [246, 246, 250])), size_mm=[round(float(v), 2) for v in hi])
        size = [round(float(v), 2) for v in hi-lo]
        row = dict(file=target.name, bom=bom, cad_label=label, quantity=1, material=material, bed_down=bed,
                   size_mm=size, volume_mm3=round(v_mesh, 2), source="final/v1/cad/export_body_prints_stl.py")
        mods = []
        r = rot_matrix(turns)
        for name, box in MODIFIERS.get(label, ()):
            x0, x1, y0, y1, z0, z1 = box
            corners = np.array([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]) @ r.T
            corners -= np.array(bb[:3]) + shift
            mlo, mhi = corners.min(0), corners.max(0)
            stl_box = [round(float(v), 3) for pair in zip(mlo, mhi) for v in pair]
            # the zone lands on the printed part (same transform as the mesh)
            zone = Box(*(mhi - mlo)).moved(Location(tuple((mlo + mhi) / 2 + shift)))
            inside = C.common(zone, oriented)
            report.check(f"{label}_solid_zone_{name.split()[1]}_{name.split()[2]}", inside > 20.0,
                         part_inside_zone_mm3=round(inside, 1), box_stl_mm=stl_box)
            mods.append(dict(name=name, box_mm=stl_box, settings=SOLID))
        if mods:
            row["modifiers"] = mods
        manifest.append(row)
        zones = f"\n- Solid-infill zones (D-107): {', '.join(m['name'] for m in mods)}; applied as slicer modifiers." if mods else ""
        (cards / f"{bom}_{label}.md").write_text(
            f"# {bom} — {label}\n\n"
            f"- Source: `03-build/final/v1/cad/makad-v1.step.py`, exported by `export_body_prints_stl.py`.\n"
            f"- STL: [`../stl/{target.name}`](../stl/{target.name}); one piece.\n"
            f"- Material and finish: {material}.\n"
            f"- Bed face: {bed}; mesh origin at bed corner, size {size} mm.\n"
            f"- Volume: {v_mesh:.1f} mm³; watertight mesh and CAD-volume match checked.{zones}\n"
            f"- First-part checks: {critical}.\n"
            f"- Slicer settings and plate: [02-body README](../README.md#a1-project-files).\n"
            f"- Assembly gate: verify the received hardware and the actual printed fits; this STL is not a measured part.\n")
    manifest_path = out / "manifest.json"
    old = json.loads(manifest_path.read_text()) if manifest_path.exists() else []
    old = [row for row in old if row.get("bom") not in {p[0] for p in PARTS}]
    manifest_path.write_text(json.dumps(old + manifest, indent=2) + "\n")
    report.finish()


if __name__ == "__main__":
    main()
