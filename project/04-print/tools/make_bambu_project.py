#!/usr/bin/env python3
"""Build a Bambu Studio project for a lab visit (``--visit``, default m4k4-d).

m4k4-d, 2026-11-26 visit (01-chassis/visit-2026-11-26.md); all A1 0.4, textured PEI:
  1  T1   tyre 1, lab TPU 95A (filament 1), placed as sliced on 2026-11-24
  2  T2   tyre 2, same
  3  P-A  motor carriers L/R, bearing housings L/R, ball pod seat, alignment plug x2,
          Sunlu PETG Oak (filament 2, Generic PETG profile)

Lab visit 2026-11-30 / 2026-12-01 (01-chassis/visit-2026-11-30.md), three projects, one per session
(builder 2026-11-28). Day beds are time-boxed and carry exact quantities at one chosen value; the
overnight bed has no time or material limit, so it carries the spares and the alternative values.
Tyres are not here: already in the lab's print queue.

jiyasingh_30nov, Mon 12:00-16:00:
  1  P-B  bearing housings L/R at X-Y hole compensation +0.04 (the 688 seat printed line-to-line on
          P-A, fit test 2026-11-28), plugs x2 at contour +0.04 (same growth as the seat; back on the
          day bed, builder 2026-11-30, ~3 h 50 m); wheel 1: rim + clamp ring at 0.20 mm, 20 % infill

jiyasingh_30nov_1, Mon 16:30 overnight, collected Tue morning:
  1  P-N  wheel 2 (rim, ring) and hub caps x2 + 1 spare at wheel 1's settings; housings L/R at +0.02
          and at +0.07, plugs at contour +0.02 / +0.06 (P-A settings + compensation);
          pod lid, tub hatch, keel body, TCRT bezel, wear shoes x2, shims x4 with slow walls;
          shims at 0.10 mm

jiyasingh_1dec, Tue 09:30-17:00:
  1  P-F  frame front + rear modules, 0.20 mm (0.16 would run 7 h 31 m, past the session)

What happened on 2026-11-30: P-B was not printed; P-N ran overnight on the lab's Creality (our 3MF in
Creality Print, ~7.3 h) without the keel body, bezel, shoes and shims. Replan (builder 2026-11-30):

jiyasingh_1dec, Tue day (unchanged, fits a 220 bed too):  P-F  frame front + rear modules
jiyasingh_2dec, Wed 2 Dec (the frames took Tuesday night):
  1  P-W  wheel 1 (rim, ring), hub caps x2, pod lid; housings L/R with the seat drawn at Ø16.3 + plugs x2 at Ø16.26
          (no P-N pair fitted, 2026-12-01; no compensation);
          bezel, shoe, shims x2 (keel body printed on P-N; no spares, builder 2026-12-01), laid out within 220 x 220
          + tub-bay plate CH-106 (added 2026-12-02, card pockets for an assumed 4.0 mm BMS)
          + IMU pedestal CH-107 for the MPU-6050 (added 2026-12-02)
jiyasingh_3dec, Thu 3 Dec:
  1  P-R  frame front + rear modules reprinted with our settings; front module with the D-128 corbels
          under the inner driver posts (the P-F +Y post snapped off)

Project files are named jiyasingh_<day><month>, e.g. jiyasingh_30nov (builder 2026-11-28);
m4k4-d is the droid's name, kept only for the 2026-11-26 file.

To add parts to a visit, append rows to its parts list (same tuple as PARTS) and,
for a new plate, a name in its plate names. STLs are already in print
orientation (workflow.md), so parts are only translated, never rotated.

The project settings start from bambu_a1_tpu_base_settings.json (the 2026-11-24
Bambu Studio 2.9.2 session: A1 0.4, 0.20mm Standard, Bambu TPU 95A, textured PEI)
and gain a second filament from the system "Generic PETG @BBL A1" preset.
Run with ``--check DIR`` to slice every plate with the Bambu Studio CLI.
"""
from __future__ import annotations

import argparse
import json
import os
import struct
import subprocess
import sys
import uuid
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PRINT = HERE.parent
STL = PRINT / "01-chassis" / "stl"
SLICER = PRINT / "01-chassis" / "slicer"
BASE = HERE / "bambu_a1_tpu_base_settings.json"
BAMBU = Path("/Applications/BambuStudio.app/Contents/MacOS/BambuStudio")
SYSTEM = Path.home() / "Library/Application Support/BambuStudio/system/BBL"

MACHINE = "Bambu Lab A1 0.4 nozzle"
PROCESS = "0.20mm Standard @BBL A1"
FILAMENTS = [  # (system preset, colour shown in Studio)
    ("Bambu TPU 95A @BBL A1", "#262626"),   # lab TPU 95A, black
    ("Generic PETG @BBL A1", "#B07D4B"),    # Sunlu PETG Oak
]

# Plate stride in Bambu Studio: bed size * (1 + 1/5 gap); 3 plates -> 2 columns.
BED = 256.0
STRIDE = BED * 1.2
COLS = 2

TYRE_XY = (134.060517, 130.043243)  # where the tyre sat on 2026-11-24
TYRE_SETTINGS = {  # per-object settings from the 2026-11-24 session (plan: 3 walls, 25 % gyroid)
    "enable_support": "0",
    "wall_loops": "3",
    "sparse_infill_density": "25%",
    "sparse_infill_pattern": "gyroid",
    "skeleton_infill_density": "25%",
    "skin_infill_density": "25%",
}
PETG = {  # visit plan: 0.16 mm, 4 walls, 30-40 % gyroid, no XY compensation
    "layer_height": "0.16",
    "wall_loops": "4",
    "sparse_infill_density": "35%",
    "sparse_infill_pattern": "gyroid",
    "enable_support": "0",
}
CARRIER = {**PETG, "enable_support": "1", "support_type": "tree(auto)"}
PLUG = {**PETG, "sparse_infill_density": "100%"}

# (plate, label, stl, centre x, centre y, extruder, settings) - centres in plate coordinates.
# Plate 3 is spread out so the viewer scene (m4k4-d-plates.step.py) has room for labels.
PARTS = [
    (1, "T1 Tyre 1 - CH-005 (lab TPU)", "CH-005_WHEEL_L_TYRE_TPU95A_L.stl", *TYRE_XY, 1, TYRE_SETTINGS),
    (2, "T2 Tyre 2 - CH-005 (lab TPU)", "CH-005_WHEEL_L_TYRE_TPU95A_L.stl", *TYRE_XY, 1, TYRE_SETTINGS),
    (3, "Motor carrier L - CH-001", "CH-001_AXLE_MOTOR_CARRIER_L.stl", 60.0, 160.0, 2, CARRIER),
    (3, "Motor carrier R - CH-001", "CH-001_AXLE_MOTOR_CARRIER_R.stl", 120.0, 160.0, 2, CARRIER),
    (3, "Bearing housing L - CH-051", "CH-051_AXLE_BEARING_HOUSING_L.stl", 60.0, 95.0, 2, PETG),
    (3, "Bearing housing R - CH-051", "CH-051_AXLE_BEARING_HOUSING_R.stl", 120.0, 95.0, 2, PETG),
    (3, "Ball pod seat - CH-002", "CH-002_BALL_POD_PRINTED_SEAT.stl", 190.0, 158.0, 2, PETG),
    (3, "Alignment plug 1 - CH-089", "CH-089_AXLE_ALIGNMENT_PLUG.stl", 172.0, 95.0, 2, PLUG),
    (3, "Alignment plug 2 - CH-089 (spare)", "CH-089_AXLE_ALIGNMENT_PLUG.stl", 210.0, 95.0, 2, PLUG),
]
PLATE_NAMES = {1: "T1 Tyre 1 (TPU)", 2: "T2 Tyre 2 (TPU)", 3: "P-A Axle + pod (PETG)"}

# 2026-11-30: housing reprint. The builder's callipers read seat = bearing = plug (15.6 each,
# 2026-11-28), so the seat is line-to-line and needs only ~0.05-0.10 more on diameter.
# Hole compensation goes on the housings only (it would also grow the plug's 4.05 shaft bore).
# Bambu offsets each side, so +0.04 grows the seat ~0.08. Plugs get contour compensation
# (outside only) by the same amount, keeping P-A's plug-to-seat relation (it slid evenly).
HOUSING_004 = {**PETG, "xy_hole_compensation": "0.04"}
LID = {**PETG, "enable_support": "1", "support_type": "tree(auto)", "brim_type": "outer_only"}  # D-080
RIM = {**PETG, "enable_support": "1", "support_type": "tree(auto)"}  # supports inside the dish only
# Wheel parts: fit faces are vertical walls, so 0.20 mm costs nothing there (~47 min saved); loads are
# tiny (~17 N per hub screw), so 20 % infill with the 4 walls kept (~30 min more, builder 2026-11-28).
# The housings and plugs keep P-A's settings: their compensation is tuned to them.
WHEEL_020 = {**PETG, "layer_height": "0.20", "sparse_infill_density": "20%"}
RIM_020 = {**RIM, "layer_height": "0.20", "sparse_infill_density": "20%"}
PLUG_004 = {**PLUG, "xy_contour_compensation": "0.04"}
HL, HR = "CH-051_AXLE_BEARING_HOUSING_L.stl", "CH-051_AXLE_BEARING_HOUSING_R.stl"
PLUG_STL, LID_STL = "CH-089_AXLE_ALIGNMENT_PLUG.stl", "CH-003_BALL_POD_SENSOR_LID.stl"
RIM_STL, RING_STL, CAP_STL = ("CH-004_WHEEL_L_RIM_PETG.stl", "CH-004_WHEEL_L_CLAMP_RING_PETG.stl",
                              "CH-058_WHEEL_L_HUB_CAP_PETG.stl")
HOUSING_002 = {**PETG, "xy_hole_compensation": "0.02"}
HOUSING_007 = {**PETG, "xy_hole_compensation": "0.07"}
PLUG_002 = {**PLUG, "xy_contour_compensation": "0.02"}
PLUG_006 = {**PLUG, "xy_contour_compensation": "0.06"}

# jiyasingh_30nov: Monday 12:00-16:00, the new fit parts that can be tested at 16:00 (with the tyres)
PARTS_E = [
    (1, "Bearing housing L - CH-051 (hole +0.04)", HL, 180.0, 205.0, 2, HOUSING_004),
    (1, "Bearing housing R - CH-051 (hole +0.04)", HR, 220.0, 205.0, 2, HOUSING_004),
    (1, "Alignment plug 1 - CH-089 (contour +0.04)", PLUG_STL, 180.0, 165.0, 2, PLUG_004),
    (1, "Alignment plug 2 - CH-089 (contour +0.04)", PLUG_STL, 220.0, 165.0, 2, PLUG_004),
    (1, "Wheel 1 rim - CH-004", RIM_STL, 60.0, 180.0, 2, RIM_020),
    (1, "Wheel 1 clamp ring - CH-004", RING_STL, 60.0, 90.0, 2, WHEEL_020),
]
PLATE_NAMES_E = {1: "P-B Housings + plugs + wheel 1 (PETG)"}

# jiyasingh_30nov_1, P-N: the overnight bed (started 16:30, collected Tuesday morning). No time or
# material limit (builder 2026-11-28), so spares and alternative values come back here. Slower walls
# for accuracy on the parts with no tuned fit; walls, shells and infill as on the day plates so the
# parts get no heavier (builder). Housings and plugs keep P-A's settings + compensation (the values
# are tuned to them); wheel 2 keeps wheel 1's settings so the two wheels match.
NIGHT = {**PETG, "outer_wall_speed": "60", "inner_wall_speed": "120"}
NIGHT_SUP = {**NIGHT, "enable_support": "1", "support_type": "tree(auto)",
             "support_interface_top_layers": "3"}
NIGHT_BRIM = {"brim_type": "outer_only", "brim_width": "5"}  # long, tall parts: hold the corners down
# 1.2 mm shims: 0.20 first layer + 10 x 0.10 lands exactly on 1.2 (0.16 layers give 1.16 or 1.32)
SHIM = {**NIGHT, "layer_height": "0.10", "sparse_infill_density": "100%"}
LID_NIGHT = {**LID, "outer_wall_speed": "60", "inner_wall_speed": "120"}
SHOE, BEZEL = "CH-009_REAR_KEEL_REPLACEABLE_WEAR_SHOE.stl", "CH-010_REAR_TCRT_BEZEL_WITH_GUARDS.stl"
SHIM_STL = "CH-068_REAR_TCRT_HEIGHT_SHIM_1.stl"
PARTS_N = [
    (1, "Wheel 2 rim - CH-004", RIM_STL, 48.0, 205.0, 2, RIM_020),
    (1, "Wheel 2 clamp ring - CH-004", RING_STL, 48.0, 120.0, 2, WHEEL_020),
    (1, "Hub cap 1 - CH-058", CAP_STL, 30.0, 50.0, 2, WHEEL_020),
    (1, "Hub cap 2 - CH-058", CAP_STL, 70.0, 50.0, 2, WHEEL_020),
    (1, "Hub cap 3 - CH-058 (spare)", CAP_STL, 110.0, 40.0, 2, WHEEL_020),
    (1, "Bearing housing L - CH-051 (hole +0.02, alt)", HL, 115.0, 225.0, 2, HOUSING_002),
    (1, "Bearing housing R - CH-051 (hole +0.02, alt)", HR, 150.0, 225.0, 2, HOUSING_002),
    (1, "Bearing housing L - CH-051 (hole +0.07, alt)", HL, 185.0, 225.0, 2, HOUSING_007),
    (1, "Bearing housing R - CH-051 (hole +0.07, alt)", HR, 220.0, 225.0, 2, HOUSING_007),
    (1, "Alignment plug - CH-089 (contour +0.02, alt)", PLUG_STL, 127.0, 185.0, 2, PLUG_002),
    (1, "Alignment plug - CH-089 (contour +0.06, alt)", PLUG_STL, 149.0, 185.0, 2, PLUG_006),
    (1, "Pod sensor lid - CH-003", LID_STL, 192.0, 185.0, 2, LID_NIGHT),
    (1, "Battery tub hatch - CH-011", "CH-011_BATTERY_TUB_BOTTOM_HATCH.stl", 125.0, 120.0, 2, NIGHT),
    (1, "Rear keel body - CH-008", "CH-008_REAR_KEEL_FACETED_BODY.stl", 190.0, 140.0, 2, {**NIGHT_SUP, **NIGHT_BRIM}),
    (1, "TCRT bezel - CH-010", BEZEL, 190.0, 112.0, 2, NIGHT_SUP),
    (1, "Keel wear shoe 1 - CH-009", SHOE, 232.0, 140.0, 2, NIGHT),
    (1, "Keel wear shoe 2 - CH-009 (spare)", SHOE, 232.0, 118.0, 2, NIGHT),
    (1, "TCRT shim 1 - CH-068", SHIM_STL, 160.0, 60.0, 2, SHIM),
    (1, "TCRT shim 2 - CH-068", SHIM_STL, 185.0, 60.0, 2, SHIM),
    (1, "TCRT shim 3 - CH-068 (spare)", SHIM_STL, 210.0, 60.0, 2, SHIM),
    (1, "TCRT shim 4 - CH-068 (spare)", SHIM_STL, 235.0, 60.0, 2, SHIM),
]
PLATE_NAMES_N = {1: "P-N Overnight: wheel 2, alternatives, keel (PETG)"}

# jiyasingh_1dec, P-F: Tuesday 09:30-17:00, no drying wait. The frame modules at 0.20 mm (6 h 33 m;
# 0.16 is 7 h 31 m, past the session). Their fit faces (J04 rail ends, insert pilots, carrier keys)
# are vertical, so the layer height costs nothing there.
FRAME = {**PETG, "layer_height": "0.20", "enable_support": "1", "support_type": "tree(auto)", **NIGHT_BRIM}
PARTS_T = [
    (1, "Frame front module - CH-001", "CH-001_CHASSIS_FRAME_FRONT_MODULE.stl", 70.0, 128.0, 2, FRAME),
    (1, "Frame rear module - CH-001", "CH-001_CHASSIS_FRAME_REAR_MODULE.stl", 150.0, 128.0, 2, FRAME),
]
PLATE_NAMES_T = {1: "P-F Frame modules 0.20 mm (PETG)"}

# jiyasingh_2dec, P-W: Wednesday 2 Dec (replan 2026-11-30; the frames printed Tuesday night). Everything
# still unprinted after Monday: P-B never printed and P-N ran on a Creality without the keel set.
# Laid out inside 220 x 220 so the same file also works on the lab's Creality (via Creality Print).
# Housings and plugs (2026-12-01, builder): no P-N pair fitted (bearing reads 15.9, seats 15.6-15.9), so
# the seat itself is drawn 0.3 mm bigger (Ø16.3) and the plug body with it (Ø16.26), no compensation;
# STLs from final/v1/cad/export_axle_fit_stl.py. Sanded if still tight.
HL_FIT, HR_FIT = "CH-051_AXLE_BEARING_HOUSING_L_SEAT16.3.stl", "CH-051_AXLE_BEARING_HOUSING_R_SEAT16.3.stl"
PLUG_FIT = "CH-089_AXLE_ALIGNMENT_PLUG_BODY16.26.stl"
PARTS_W = [
    (1, "Wheel 1 rim - CH-004", RIM_STL, 50.0, 165.0, 2, RIM_020),
    (1, "Wheel 1 clamp ring - CH-004", RING_STL, 50.0, 67.0, 2, WHEEL_020),
    (1, "Bearing housing L - CH-051 (seat 16.3)", HL_FIT, 122.0, 172.0, 2, PETG),
    (1, "Bearing housing R - CH-051 (seat 16.3)", HR_FIT, 160.0, 172.0, 2, PETG),
    (1, "Alignment plug 1 - CH-089 (body 16.26)", PLUG_FIT, 122.0, 132.0, 2, PLUG),
    (1, "Alignment plug 2 - CH-089 (body 16.26)", PLUG_FIT, 160.0, 132.0, 2, PLUG),
    # hub caps: not printed on P-N after all (builder, 2026-12-01)
    (1, "Hub cap 1 - CH-058", CAP_STL, 122.0, 97.0, 2, WHEEL_020),
    (1, "Hub cap 2 - CH-058", CAP_STL, 160.0, 97.0, 2, WHEEL_020),
    # pod lid: not printed on P-N; keel body was (builder, 2026-12-01)
    (1, "Pod sensor lid - CH-003", LID_STL, 198.0, 172.0, 2, LID_NIGHT),
    (1, "TCRT bezel - CH-010", BEZEL, 198.0, 132.0, 2, NIGHT_SUP),
    (1, "Keel wear shoe 1 - CH-009", SHOE, 198.0, 97.0, 2, NIGHT),
    # shims moved beside the shoe to make room for the tub-bay plate (2026-12-02)
    (1, "TCRT shim 1 - CH-068", SHIM_STL, 198.0, 70.0, 2, SHIM),
    (1, "TCRT shim 2 - CH-068", SHIM_STL, 198.0, 48.0, 2, SHIM),
    # tub-bay plate added 2026-12-02 (builder): card pockets drawn for an assumed 4.0 mm BMS
    (1, "Tub-bay plate - CH-106", "CH-106_TUB_BAY_MODULE_PLATE.stl", 141.0, 37.0, 2, PETG),
    # IMU pedestal added 2026-12-02 (builder): MPU-6050, any board up to 18 x 26, foam tape + one tie
    (1, "IMU pedestal - CH-107 (MPU-6050)", "CH-107_IMU_ADAPTER_MPU6050_CRADLE.stl", 199.0, 20.0, 2, PETG),
]
PLATE_NAMES_W = {1: "P-W Wheel 1, housings seat 16.3, hub caps, pod lid, keel bits, tub plate, IMU pedestal (PETG)"}
SMALL_BED = 220.0  # lab Creality

# jiyasingh_3dec, P-R: the frame reprint (2026-12-03). P-F went through a settings-free file on Creality
# defaults (2 walls, 15 %) and its +Y inner driver post snapped off at the deck. The front module now has
# the D-128 corbels under both inner posts (final/v1/cad/export_chassis_front_stl.py); the rear module is
# unchanged. Same parts, places and settings as P-F; within 220 x 220, so use the _creality copy on the
# lab's Creality. Drop the rear module from the bed if the P-F rear passes its checks.
PARTS_R = [(1, name, stl, x, y, ext, cfg) for _, name, stl, x, y, ext, cfg in PARTS_T]
PLATE_NAMES_R = {1: "P-R Frame modules reprint, D-128 posts, 0.20 mm (PETG)"}

VISITS = {  # name -> (parts, plate names)
    "m4k4-d": (PARTS, PLATE_NAMES),
    "jiyasingh_30nov": (PARTS_E, PLATE_NAMES_E),  # not printed (2026-11-30); parts moved to P-W
    "jiyasingh_30nov_1": (PARTS_N, PLATE_NAMES_N),
    "jiyasingh_1dec": (PARTS_T, PLATE_NAMES_T),
    "jiyasingh_2dec": (PARTS_W, PLATE_NAMES_W),
    "jiyasingh_3dec": (PARTS_R, PLATE_NAMES_R),
}


def read_stl(path: Path):
    data = path.read_bytes()
    n = struct.unpack("<I", data[80:84])[0]
    verts, index, tris = [], {}, []
    for i in range(n):
        o = 84 + i * 50 + 12
        tri = []
        for k in range(3):
            v = struct.unpack("<3f", data[o + 12 * k: o + 12 * k + 12])
            key = tuple(round(c, 5) for c in v)
            if key not in index:
                index[key] = len(verts)
                verts.append(key)
            tri.append(index[key])
        if len(set(tri)) == 3:
            tris.append(tri)
    lo = [min(v[i] for v in verts) for i in range(3)]
    hi = [max(v[i] for v in verts) for i in range(3)]
    return verts, tris, lo, hi


def plate_origin(plate: int):
    i = plate - 1
    return (i % COLS) * STRIDE, -(i // COLS) * STRIDE


def resolve(kind: str, name: str) -> dict:
    d = json.loads((SYSTEM / kind / f"{name}.json").read_text())
    parent = d.get("inherits")
    if parent:
        merged = resolve(kind, parent)
        merged.update(d)
        d = merged
    return d


def project_settings() -> dict:
    """Base A1/TPU project settings plus the PETG preset as filament 2."""
    cfg = json.loads(BASE.read_text())
    assert cfg["filament_settings_id"] == [FILAMENTS[0][0]], cfg["filament_settings_id"]
    petg = resolve("filament", FILAMENTS[1][0])
    skip = {"name", "from", "inherits", "instantiation", "type", "setting_id", "filament_id",
            "compatible_printers", "filament_settings_id"}
    for k, v in petg.items():
        if k in skip or k not in cfg or not isinstance(cfg[k], list):
            continue
        cfg[k] = cfg[k] + (v if isinstance(v, list) else [v])
    # per-filament keys the preset doesn't carry: copy filament 1's value, then set the real ones
    for k in ("filament_colour_type", "filament_is_mixed", "filament_mixed_components",
              "filament_mixed_gradient", "filament_mixed_gradient_curve",
              "filament_mixed_gradient_per_part", "filament_mixed_gradient_range",
              "filament_mixed_sublayer_ratios", "filament_nozzle_map",
              "filament_retract_length_toolchange", "filament_retract_restart_extra_toolchange",
              "filament_volume_map", "filament_diameter_map", "default_filament_colour"):
        cfg[k] = cfg[k] * 2
    colours = [c for _, c in FILAMENTS]
    cfg["filament_settings_id"] = [n for n, _ in FILAMENTS]
    cfg["filament_colour"] = colours
    cfg["filament_multi_colour"] = colours
    cfg["filament_ids"] = [cfg["filament_ids"][0], petg["filament_id"]]
    cfg["filament_self_index"] = ["1", "2"]
    cfg["filament_map"] = ["1", "1"]
    cfg["flush_volumes_matrix"] = ["0", "280", "280", "0"]
    n = len(FILAMENTS)
    bad = [k for k, v in cfg.items() if k.startswith("filament_") and isinstance(v, list) and len(v) == 1]
    assert not bad, f"filament keys left with one value: {bad}"
    return cfg


def build_input(path: Path, parts, plate_names, title: str):
    model_items, resources, settings_objs, plates = [], [], [], {}
    obj_files = {}
    for n, (plate, label, stl, cx, cy, ext, opts) in enumerate(parts, start=1):
        verts, tris, lo, hi = read_stl(STL / stl)
        c = [(lo[i] + hi[i]) / 2 for i in range(3)]
        h = hi[2] - lo[2]
        # check the part stays on the bed
        for i, centre in enumerate((cx, cy)):
            half = (hi[i] - lo[i]) / 2
            assert 5 <= centre - half and centre + half <= BED - 5, (label, "off the bed")
        mesh_id = n * 65536 + 1
        v_xml = "".join(f'<vertex x="{x - c[0]:.5f}" y="{y - c[1]:.5f}" z="{z - c[2]:.5f}"/>' for x, y, z in verts)
        t_xml = "".join(f'<triangle v1="{a}" v2="{b}" v3="{d}"/>' for a, b, d in tris)
        obj_files[f"3D/Objects/object_{n}.model"] = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
            'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
            'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p">\n'
            ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n'
            f'  <object id="{mesh_id}" p:UUID="{uuid.uuid4()}" type="model"><mesh><vertices>{v_xml}</vertices>'
            f'<triangles>{t_xml}</triangles></mesh></object>\n </resources>\n <build/>\n</model>\n'
        )
        resources.append(
            f'  <object id="{n}" p:UUID="{uuid.uuid4()}" type="model"><components>'
            f'<component p:path="/3D/Objects/object_{n}.model" objectid="{mesh_id}" p:UUID="{uuid.uuid4()}" '
            f'transform="1 0 0 0 1 0 0 0 1 0 0 0"/></components></object>'
        )
        ox, oy = plate_origin(plate)
        model_items.append(
            f'  <item objectid="{n}" p:UUID="{uuid.uuid4()}" '
            f'transform="1 0 0 0 1 0 0 0 1 {ox + cx:.6f} {oy + cy:.6f} {h / 2:.6f}" printable="1"/>'
        )
        meta = "".join(f'    <metadata key="{k}" value="{v}"/>\n' for k, v in opts.items())
        settings_objs.append(
            f'  <object id="{n}">\n    <metadata key="name" value="{label}"/>\n'
            f'    <metadata key="extruder" value="{ext}"/>\n{meta}'
            f'    <part id="{mesh_id}" subtype="normal_part">\n'
            f'      <metadata key="name" value="{label}"/>\n'
            f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
            f'      <metadata key="source_file" value="{stl}"/>\n'
            f'    </part>\n  </object>\n'
        )
        plates.setdefault(plate, []).append(n)

    plate_xml = ""
    for p, objs in sorted(plates.items()):
        inst = "".join(
            f'    <model_instance>\n      <metadata key="object_id" value="{o}"/>\n'
            f'      <metadata key="instance_id" value="0"/>\n    </model_instance>\n' for o in objs
        )
        plate_xml += (
            f'  <plate>\n    <metadata key="plater_id" value="{p}"/>\n'
            f'    <metadata key="plater_name" value="{plate_names[p]}"/>\n'
            f'    <metadata key="locked" value="false"/>\n'
            f'    <metadata key="filament_map_mode" value="Auto For Flush"/>\n'
            f'    <metadata key="filament_maps" value="1 1"/>\n{inst}  </plate>\n'
        )

    model = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
        'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
        'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p">\n'
        ' <metadata name="Application">BambuStudio-02.09.02.62</metadata>\n'
        ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
        ' <metadata name="Title">' + title + '</metadata>\n'
        ' <resources>\n' + "\n".join(resources) + '\n </resources>\n'
        f' <build p:UUID="{uuid.uuid4()}">\n' + "\n".join(model_items) + '\n </build>\n</model>\n'
    )
    rels = '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n' + "".join(
        f' <Relationship Target="/{f}" Id="rel-{i}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
        for i, f in enumerate(obj_files, start=1)
    ) + "</Relationships>\n"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",
                   '<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
                   ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
                   ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
                   ' <Default Extension="png" ContentType="image/png"/>\n'
                   ' <Default Extension="gcode" ContentType="text/x.gcode"/>\n</Types>\n')
        z.writestr("_rels/.rels",
                   '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
                   ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
                   '</Relationships>\n')
        z.writestr("3D/3dmodel.model", model)
        z.writestr("3D/_rels/3dmodel.model.rels", rels)
        for name, text in obj_files.items():
            z.writestr(name, text)
        z.writestr("Metadata/model_settings.config",
                   '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n' + "".join(settings_objs) + plate_xml + "</config>\n")
        z.writestr("Metadata/project_settings.config", json.dumps(project_settings(), indent=4))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--visit", default="m4k4-d", choices=sorted(VISITS))
    ap.add_argument("--check", metavar="DIR", help="also slice all plates into DIR with the Bambu Studio CLI")
    a = ap.parse_args()
    out_3mf = SLICER / f"{a.visit}.3mf"
    out_3mf.parent.mkdir(parents=True, exist_ok=True)
    build_input(out_3mf, *VISITS[a.visit], a.visit)
    print("wrote", out_3mf)
    if a.check:
        out = Path(a.check).resolve()
        out.mkdir(parents=True, exist_ok=True)
        # no --export-3mf: in 2.9.2 the CLI hangs after slicing while exporting a 3MF
        r = subprocess.run([str(BAMBU), "--slice", "0", "--outputdir", str(out), str(out_3mf)],
                           capture_output=True, text=True, timeout=600)
        print("\n".join((r.stdout + r.stderr).strip().splitlines()[-10:]))
        print("CLI exit", r.returncode)


if __name__ == "__main__":
    main()
