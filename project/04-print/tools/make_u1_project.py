#!/usr/bin/env python3
"""Build an OrcaSlicer project for the builder's own Snapmaker U1 (here since 2027-01-02).

    python3 make_u1_project.py head-fit-test --check DIR

Parts, plates and per-part settings work as in make_bambu_project.py (same tuples, same 3MF writer). Printer,
process and filaments come from OrcaSlicer's own U1 profiles (Snapmaker U1 0.4 nozzle, 0.16 Optimal), which must be
installed. The bed-wide defaults are set to our base (4 walls, 35 % gyroid), so nothing falls back to the
profile's 2 walls / 15 %. Filament slot n is tool head n; the U1 has four, so a project always has four slots.
``--check`` slices every plate in OrcaSlicer.

OrcaSlicer 2.4.2's U1 PETG profile has 0 degrees for the textured plate; 70 (its smooth plate value, and ours on
the Bambu) is set here.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import zipfile
from pathlib import Path

import make_bambu_project as M

ORCA = Path("/Applications/OrcaSlicer.app/Contents/MacOS/OrcaSlicer")
PROFILES = Path("/Applications/OrcaSlicer.app/Contents/Resources/profiles/Snapmaker")
MACHINE, PROCESS = "Snapmaker U1 (0.4 nozzle)", "0.16 Optimal @Snapmaker U1 (0.4 nozzle)"
BASE = {"layer_height": "0.16", "initial_layer_print_height": "0.2", "wall_loops": "4", "sparse_infill_density": "35%",
        "sparse_infill_pattern": "gyroid", "outer_wall_speed": "60", "inner_wall_speed": "120",
        "xy_hole_compensation": "0", "xy_contour_compensation": "0", "curr_bed_type": "Textured PEI Plate"}
PLATE_70 = {"textured_plate_temp": "70", "textured_plate_temp_initial_layer": "70"}
PLA_BLACK = ("Snapmaker PLA SnapSpeed @U1", "#1E1E1E", {})      # comes in the U1's box
PETG_OAK = ("Snapmaker PETG @U1", "#B07D4B", PLATE_70)          # Sunlu PETG Oak (filament log #3)
# Orca's own defaults for the keys only one of the profiles sets
DEFAULTS = {"enable_pressure_advance": "0", "pressure_advance": "0.02", "filament_shrink": "100%",
            "filament_shrinkage_compensation_z": "100%", "filament_notes": "", "idle_temperature": "0"}

# head-fit-test: D-163 (builder 2027-01-02), frames and yoke legs in normal PLA on the U1; the hub stays PETG.
# The STL names are older than that decision. Was a Bambu A1 project until then (make_bambu_project.py, D-162).
HEAD = M.PRINT / "03-head"
PARTS_HEAD_FIT = [
    (1, "Head fit block, frames (PLA)", "HEAD_FIT_PLA.stl", 135.0, 147.0, 1, M.YAW),
    (1, "Head fit block, yoke legs (PLA)", "HEAD_FIT_PLACF.stl", 135.0, 100.0, 1, M.YAW),
    (1, "Leg stiffness bar (PLA)", "LEG_BAR_PLACF.stl", 135.0, 187.0, 1, {**M.YAW, "sparse_infill_density": "100%"}),
    (2, "Yaw drive hub - BO-056 (D-152)", "../../02-body/stl/BO-056_YAW_DRIVE_HUB_ON_ST3215_HS_HORN.stl", 135.0, 135.0, 2, M.YAW_TREE),
]
PROJECTS = {
    "head-fit-test": dict(parts=PARTS_HEAD_FIT, stl=HEAD / "stl", out=HEAD / "slicer",
                          plates={1: "F1 Head fit blocks and stiffness bar (PLA, tool head 1)",
                                  2: "F2 Neck drive hub (PETG, tool head 2)"},
                          filaments=[PLA_BLACK, PETG_OAK, PLA_BLACK, PLA_BLACK]),
}


def resolve(kind: str, name: str) -> dict:
    d = json.loads((PROFILES / kind / f"{name}.json").read_text())
    base = resolve(kind, d["inherits"]) if d.get("inherits") else {}
    base.update(d)
    return base


def project_settings(filaments, overrides=None) -> dict:
    drop = {"name", "inherits", "instantiation", "setting_id", "filament_id", "type", "from", "description",
            "compatible_printers", "compatible_printers_condition", "compatible_prints", "compatible_prints_condition"}
    cfg = {k: v for d in (resolve("machine", MACHINE), resolve("process", PROCESS)) for k, v in d.items() if k not in drop}
    presets = []
    for name, _, extra in filaments:
        f = {k: (v[0] if isinstance(v, list) else v) for k, v in resolve("filament", name).items() if k not in drop and v != []}
        presets.append({**f, **extra})
    missing = set()
    for k in sorted(set().union(*presets)):
        if any(k not in p for p in presets) and k not in DEFAULTS:
            missing.add(k)          # Orca fills these with its default for every slot
            continue
        cfg[k] = [p.get(k, DEFAULTS.get(k)) for p in presets]
    if missing:
        print("  left to Orca's defaults (only in one profile):", ", ".join(sorted(missing)))
    cfg.update(BASE)
    colours = [c for _, c, _ in filaments]
    cfg.update({"from": "project", "name": "project_settings", "version": "2.4.2.0", "printer_settings_id": MACHINE,
                "print_settings_id": PROCESS, "filament_settings_id": [n for n, _, _ in filaments],
                "filament_colour": colours,
                # without these two Orca reads temperature, flow and speed limit of slot 1 for every slot
                "filament_self_index": [str(i + 1) for i in range(len(filaments))],
                "filament_extruder_variant": ["Direct Drive Standard"] * len(filaments)})
    return cfg


def build(name: str) -> Path:
    pj = PROJECTS[name]
    out = pj["out"] / f"{name}.3mf"
    M.BED, M.STRIDE, M.project_settings = 270.0, 270.0 * 1.2, project_settings      # the writer's bed and settings
    M.build_input(out, pj["parts"], pj["plates"], name, stl_dir=pj["stl"], filaments=pj["filaments"])
    with zipfile.ZipFile(out) as z:
        files = {i.filename: z.read(i) for i in z.infolist()}
    files["3D/3dmodel.model"] = re.sub(rb"BambuStudio-[0-9.]+", b"OrcaSlicer-2.4.2", files["3D/3dmodel.model"])
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f, data in files.items():
            z.writestr(f, data)
    print("wrote", out)
    return out


def check(project: Path, out: Path, plates: dict, filaments: list) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("plate_*.gcode"):
        old.unlink()
    r = subprocess.run([str(ORCA), "--slice", "0", "--outputdir", str(out), str(project)], capture_output=True, text=True, timeout=1800)
    if r.returncode:
        raise SystemExit(f"Orca slice failed ({r.returncode})\n" + (r.stdout + r.stderr)[-3000:])
    for n, title in plates.items():
        text = (out / f"plate_{n}.gcode").read_text(errors="ignore")
        t = re.search(r"estimated printing time \(normal mode\) = (.*)", text).group(1)
        g = re.search(r"total filament used \[g\] = ([\d.]+)", text).group(1)
        tool = re.search(r"^T(\d)", text, re.M).group(1)
        heats = re.findall(r"^; nozzle_temperature = (.*)$", text, re.M)[0].split(",")
        want = resolve("filament", filaments[int(tool)][0])["nozzle_temperature"][0]
        assert heats[int(tool)] == want and f"S{want}" in text, f"plate {n}: nozzle {heats} but the profile says {want}"
        print(f"  plate {n}: {t}, {g} g, tool head {int(tool) + 1} at {want} C, {title}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("project", choices=sorted(PROJECTS))
    ap.add_argument("--check", metavar="DIR", help="also slice every plate into DIR with OrcaSlicer")
    a = ap.parse_args()
    path = build(a.project)
    if a.check:
        check(path, Path(a.check).resolve(), PROJECTS[a.project]["plates"], PROJECTS[a.project]["filaments"])
