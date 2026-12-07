#!/usr/bin/env python3
"""Creality copy of a visit project, keeping every per-part setting.

    python3 make_creality_project.py jiyasingh_2dec

Reads 01-chassis/slicer/<name>.3mf (built by make_bambu_project.py) and writes
<name>_creality.3mf: the same parts, layout and per-part settings, with the printer, process and
filament switched to OrcaSlicer's Creality K1C 0.4 / 0.16mm Optimal / CR-PETG profiles (220 x 220
bed). The bed-wide defaults are set to our base (4 walls, 35 % gyroid, 0.16 mm, 240 C, bed 70 C)
so nothing falls back to Creality's 2 walls / 15 %. Opens in Creality Print and OrcaSlicer; in
Creality Print another Creality printer can be picked and the per-part settings stay.

Needs OrcaSlicer installed (its Creality profiles). Lab, 2026-12-01: the frames went through a
settings-free file and printed on Creality defaults; this file is the fix.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

SLICER = Path(__file__).resolve().parent.parent / "01-chassis" / "slicer"
ORCA = Path("/Applications/OrcaSlicer.app/Contents/MacOS/OrcaSlicer")
PROFILES = Path("/Applications/OrcaSlicer.app/Contents/Resources/profiles/Creality")
MACHINE, PROCESS, FILAMENT = "Creality K1C 0.4 nozzle", "0.16mm Optimal @Creality K1C 0.4 nozzle", "CR-PETG @K1C-all"
BASE = {  # visit plan base settings (lab PETG practice)
    "layer_height": "0.16", "initial_layer_print_height": "0.2", "wall_loops": "4",
    "sparse_infill_density": "35%", "sparse_infill_pattern": "gyroid", "top_shell_layers": "5",
    "bottom_shell_layers": "3", "brim_type": "auto_brim",
    "nozzle_temperature": ["240"], "nozzle_temperature_initial_layer": ["240"],
    "hot_plate_temp": ["70"], "hot_plate_temp_initial_layer": ["70"],
    "textured_plate_temp": ["70"], "textured_plate_temp_initial_layer": ["70"],
}


def resolve(kind: str, name: str) -> dict:
    d = json.loads((PROFILES / kind / f"{name}.json").read_text())
    base = resolve(kind, d["inherits"]) if d.get("inherits") else {}
    base.update(d)
    return base


def project_config() -> dict:
    m, p, f = resolve("machine", MACHINE), resolve("process", PROCESS), resolve("filament", FILAMENT)
    cfg = {**m, **p, **f}
    for k in ("name", "inherits", "instantiation", "setting_id", "type",
              "compatible_printers", "compatible_printers_condition"):
        cfg.pop(k, None)
    cfg.update(BASE)
    cfg.update(printer_settings_id=MACHINE, print_settings_id=PROCESS, filament_settings_id=[FILAMENT],
               **{"from": "project"})
    return cfg


def convert(name: str) -> Path:
    src, out = SLICER / f"{name}.3mf", SLICER / f"{name}_creality.3mf"
    cfg = json.dumps(project_config(), indent=1).encode()
    with zipfile.ZipFile(src) as zi, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zo:
        for it in zi.infolist():
            data = zi.read(it.filename)
            if it.filename == "Metadata/project_settings.config":
                data = cfg
            elif it.filename == "Metadata/model_settings.config":
                data = data.replace(b'key="extruder" value="2"', b'key="extruder" value="1"')  # one PETG
            elif it.filename == "3D/3dmodel.model":
                data = re.sub(rb"BambuStudio-[0-9.]+", b"OrcaSlicer-2.4.2", data)
            zo.writestr(it, data)
    return out


def check(path: Path) -> None:
    """Slice in OrcaSlicer and confirm the printer, the walls and every part made it."""
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([str(ORCA), "--slice", "0", "--outputdir", tmp, str(path)],
                           capture_output=True, text=True, timeout=900)
        g = Path(tmp) / "plate_1.gcode"
        assert r.returncode == 0 and g.exists(), f"Orca slice failed ({r.returncode})"
        text = g.read_text(errors="ignore")
    n = len(set(re.findall(r"EXCLUDE_OBJECT_DEFINE NAME=(\S+)", text)))
    head = {k: re.search(rf"^; {k} = (.*)$", text, re.M).group(1)
            for k in ("printer_settings_id", "wall_loops", "sparse_infill_density", "nozzle_temperature")}
    t = re.search(r"estimated printing time \(normal mode\) = (.*)", text).group(1)
    w = re.search(r"total filament used \[g\] = ([\d.]+)", text).group(1)
    print(f"  checked in OrcaSlicer: {n} parts, {t}, {w} g, {head}")


if __name__ == "__main__":
    for name in sys.argv[1:] or ["jiyasingh_1dec", "jiyasingh_2dec", "chassis-frame-reprint"]:
        out = convert(name)
        print("wrote", out)
        check(out)
