#!/usr/bin/env python3
"""Build a Bambu Studio project for a lab visit (``--visit``, default m4k4-d).

m4k4-d, 2026-11-26 visit (archive/build-records/printing/visit-2026-11-26.md); all A1 0.4, textured PEI:
  1  T1   tyre 1, lab TPU 95A (filament 1), placed as sliced on 2026-11-24
  2  T2   tyre 2, same
  3  P-A  motor carriers L/R, bearing housings L/R, ball pod seat, alignment plug x2,
          Sunlu PETG Oak (filament 2, Generic PETG profile)

Lab visit 2026-11-30 / 2026-12-01 (archive/build-records/printing/visit-2026-11-30.md), three projects, one per session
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
chassis-frame-reprint (was jiyasingh_3dec, renamed by the builder 2026-12-07), Thu 3 Dec:
  1  P-R  frame front + rear modules reprinted with our settings; front module with the D-128 corbels
          under the inner driver posts (the P-F +Y post snapped off)
          + keel wear shoe CH-009 (the P-W one was lost, builder 2026-12-05)
          + main-fuse shelf CH-114 (D-130: off the front module's bracket, printed flat)
          + battery tub hatch CH-011 (the P-N one was lost, builder 2026-12-06)
          + nose touch cap CH-007 in PETG (was ASA; builder 2026-12-07)

Project files are named jiyasingh_<day><month>, e.g. jiyasingh_30nov (builder 2026-11-28);
m4k4-d is the droid's name, kept only for the 2026-11-26 file. The P-R reprint bed was renamed
chassis-frame-reprint by the builder (2026-12-07); its Creality copy followed as chassis-frame-reprint_creality.

To add parts to a visit, append rows to its parts list (same tuple as PARTS) and,
for a new plate, a name in its plate names. STLs are already in print
orientation (workflow.md), so parts are only translated, never rotated.

The project settings start from bambu_a1_tpu_base_settings.json (the 2026-11-24
Bambu Studio 2.9.2 session: A1 0.4, 0.20mm Standard, Bambu TPU 95A, textured PEI)
and gain a second filament from the system "Generic PETG @BBL A1" preset.
Run with ``--check DIR`` to slice every plate with the Bambu Studio CLI.

Body projects (2026-12-04, not lab visits; 02-body/README.md#a1-project-files):
  body_a1_petg  B1 body frame + small structure, B2 compute tray + yaw stage, B3 HOLD pinion half + spring seat
  body_a1_asa   S1 HOLD body shell (roof down), S2 panels, arch pods, trims, button bezel
written to 02-body/slicer/; ``--visit body_a1_petg --check DIR`` also prints time, grams and support per plate.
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

# chassis-frame-reprint (was jiyasingh_3dec), P-R: the frame reprint (2026-12-03). P-F went through a settings-free file on Creality
# defaults (2 walls, 15 %) and its +Y inner driver post snapped off at the deck. The front module now has
# the D-128 corbels under both inner posts (final/v1/cad/export_chassis_front_stl.py); the rear module is
# unchanged. Same parts, places and settings as P-F; within 220 x 220, so use the _creality copy on the
# lab's Creality. 2026-12-05 (builder): the P-F front module is scrapped and both modules are reprinted
# (the P-F rear also printed on Creality defaults); the P-W wear shoe was lost, so one goes on this bed
# with its P-W settings, right of the rear module. D-130: the front module's fuse shelf is now its own
# flat print (CH-114) beside the shoe, and the module needs no support above the deck there.
# 2026-12-06 (builder): the P-N battery hatch was lost too and goes on this bed with its P-N settings. To
# fit its 54 x 93 inside 220 x 220 the bed is three columns (front module, rear module, hatch; brims 5-6 mm
# apart), with the shoe and the shelf below the hatch.
# 2026-12-07 (builder): the nose touch cap joins in PETG (Sunlu Oak, painted ivory), not ASA: services
# don't print ASA. Top face down as exported (145 mm² on the bed, D-080); part-card settings (0.16 mm,
# 4 walls, 30 % gyroid, 5 top/bottom layers), tree support for the visor underside only, 5 mm brim
# (24.5 mm tall on a 7.8 mm footprint). Placed in the free strip under the rear module.
PARTS_R = [
    (1, "Frame front module - CH-001", "CH-001_CHASSIS_FRAME_FRONT_MODULE.stl", 55.0, 128.0, 2, FRAME),
    (1, "Frame rear module - CH-001", "CH-001_CHASSIS_FRAME_REAR_MODULE.stl", 125.0, 128.0, 2, FRAME),
    (1, "Battery tub hatch - CH-011 (P-N one lost)", "CH-011_BATTERY_TUB_BOTTOM_HATCH.stl", 180.0, 128.0, 2, NIGHT),
    (1, "Keel wear shoe - CH-009 (P-W one lost)", SHOE, 162.0, 55.0, 2, NIGHT),
    # D-130 (builder, 2026-12-05): the fuse shelf off the bracket column, flat; 0.20 mm gives exactly 2.0
    (1, "Main-fuse shelf - CH-114 (D-130)", "CH-114_MAIN_FUSE_SHELF.stl", 190.0, 55.0, 2,
     {**NIGHT, "layer_height": "0.20"}),
    (1, "Nose touch cap - CH-007 (PETG, was ASA)", "CH-007_BALL_NOSE_TOUCH_CAP.stl", 120.0, 30.0, 2,
     {**NIGHT_SUP, **NIGHT_BRIM, "sparse_infill_density": "30%", "top_shell_layers": "5", "bottom_shell_layers": "5"}),
]
PLATE_NAMES_R = {1: "P-R Frame modules reprint, D-128 posts, D-130 shelf off, 0.20 mm; hatch, wear shoe, fuse shelf, nose touch cap (PETG)"}

# Body prints for an A1 (2026-12-04, 02-body/README.md#a1-project-files). Not a lab visit: two
# projects, one per material, so each plate runs one spool. STLs from final/v1/cad/export_body_prints_stl.py,
# already in print orientation (chosen by slicing the candidates; see that script). Settings follow the
# chassis prints: 0.20 mm, 4 walls, 35 % gyroid; the yaw stage at 0.16 mm with slower walls for its
# gear teeth and bearing seats; supports only on the parts that need them (tree, auto).
BODY_STL = PRINT / "02-body" / "stl"
BODY_SLICER = PRINT / "02-body" / "slicer"
PETG_OAK = ("Generic PETG @BBL A1", "#B07D4B")    # Sunlu PETG Oak (filament log #3)
ASA_WHITE = ("Generic ASA @BBL A1", "#F2F2F2")    # 3Idea white ASA, painted (filament log #1)
# The A1 is open: less part-cooling draught than the preset's 80 % keeps ASA layers bonded and corners down.
ASA_OPEN_A1 = {"fan_max_speed": "40", "fan_min_speed": "10", "overhang_fan_speed": "60"}
BODY = {"layer_height": "0.20", "wall_loops": "4", "sparse_infill_density": "35%",
        "sparse_infill_pattern": "gyroid", "enable_support": "0"}
TREE = {"enable_support": "1", "support_type": "tree(auto)"}
B_FRAME = {**BODY, **TREE, "brim_type": "outer_only", "brim_width": "5"}
B_TREE = {**BODY, **TREE}
YAW = {**BODY, "layer_height": "0.16", "outer_wall_speed": "60", "inner_wall_speed": "120"}
YAW_TREE = {**YAW, **TREE}
SKIN = {**BODY, "brim_type": "outer_only", "brim_width": "5"}
SHELL = {**SKIN, **TREE, "brim_width": "8"}
PANEL = {**SKIN, **TREE, "brim_width": "8"}   # standing 76-92 mm tall on a thin edge
PARTS_BODY_PETG = [
    (1, "Body frame - BO-025 (upside down, D-107 solid zones)", "BO-025_BODY_FRAME_MAIN_PRINT.stl", 72.0, 128.0, 1, B_FRAME),
    (1, "Rear-bay module plate - CH-108", "CH-108_REAR_BAY_MODULE_PLATE.stl", 160.0, 205.0, 1, BODY),
    (1, "C3 carrier upright 1 - BO-074", "BO-074_BODY_FRAME_C3_CARRIER_UPRIGHT_1.stl", 218.0, 228.0, 1, BODY),
    (1, "C3 carrier upright 2 - BO-074", "BO-074_BODY_FRAME_C3_CARRIER_UPRIGHT_2.stl", 218.0, 208.0, 1, BODY),
    (1, "Front-left foot cassette - BO-026", "BO-026_BODY_FRAME_FRONT_LEFT_FOOT_CASSETTE.stl", 200.0, 178.0, 1, B_TREE),
    (1, "PCB-08 keeper - BO-054", "BO-054_D107_PCB08_REMOVABLE_KEEPER.stl", 230.0, 178.0, 1, BODY),
    (2, "Compute tray - BO-033", "BO-033_COMPUTE_TRAY.stl", 70.0, 205.0, 1, BODY),
    (2, "Yaw cartridge housing - BO-057", "BO-057_YAW_CARTRIDGE_HOUSING.stl", 62.0, 95.0, 1, YAW_TREE),
    (2, "Yaw bearing clamp ring - BO-049", "BO-049_YAW_BEARING_CLAMP_RING.stl", 192.0, 205.0, 1, YAW),
    (2, "Yaw hub gear m1 z37 - BO-045 (upside down)", "BO-045_YAW_HUB_DRIVEN_GEAR_M1_Z37.stl", 162.0, 122.0, 1, YAW_TREE),
    (2, "Yaw rotor - BO-058 (upside down)", "BO-058_YAW_ROTOR_CLAMP_DRUM_AND_STOP_DOG.stl", 222.0, 122.0, 1, YAW_TREE),
    (2, "Yaw servo drive hub - BO-056", "BO-056_YAW_DRIVE_HUB_ON_ST3215_HS_HORN.stl", 162.0, 62.0, 1, YAW_TREE),
    (3, "Pinion sprung half - BO-046 (upside down)", "BO-046_YAW_DRIVE_SCISSOR_PINION_SPRUNG_HALF.stl", 108.0, 128.0, 1, YAW),
    (3, "Yaw spring seat - BO-073", "BO-073_D127_YAW_SPRING_SEAT.stl", 150.0, 128.0, 1, YAW),
]
PLATE_NAMES_BODY_PETG = {
    1: "B1 Body frame, rear-bay plate, C3 uprights, foot, keeper (PETG)",
    2: "B2 Compute tray and yaw stage (PETG)",
    3: "B3 HOLD: pinion sprung half and spring seat, after the spring is measured (PETG)",
}
PARTS_BODY_ASA = [
    (1, "Body shell - BO-019 (roof down)", "BO-019_BODY_SHELL.stl", 128.0, 128.0, 1, SHELL),
    (2, "Wheel-arch pod L - BO-008", "BO-008_WHEEL_ARCH_POD_L.stl", 66.0, 37.0, 1, SKIN),
    (2, "Wheel-arch pod R - BO-008", "BO-008_WHEEL_ARCH_POD_R.stl", 66.0, 104.0, 1, SKIN),
    (2, "Wheel-arch trim L - BO-009", "BO-009_WHEEL_ARCH_UPPER_TRIM_L.stl", 66.0, 166.0, 1, SKIN),
    (2, "Wheel-arch trim R - BO-009", "BO-009_WHEEL_ARCH_UPPER_TRIM_R.stl", 66.0, 222.0, 1, SKIN),
    (2, "Rear button bezel - BO-024", "BO-024_REAR_PANEL_BUTTON_AMBER_BEZEL.stl", 150.0, 40.0, 1, SKIN),
    (2, "Front service panel - BO-020 (standing)", "BO-020_FRONT_SERVICE_PANEL_EXPOSED_SPEAKER.stl", 198.0, 128.0, 1, PANEL),
    (2, "Rear service panel - BO-021 (standing)", "BO-021_REAR_SERVICE_PANEL_OCTAGONAL.stl", 232.0, 128.0, 1, PANEL),
]
PLATE_NAMES_BODY_ASA = {
    1: "S1 HOLD: body shell, roof down, after the clip mock-up and mic test (ASA)",
    2: "S2 Service panels, wheel-arch pods and trims, button bezel (ASA)",
}


def manifest_modifiers(stl_dir: Path) -> dict:
    """Solid-infill zones written by the export into the manifest: {stl: [(name, box, settings)]}."""
    rows = json.loads((stl_dir / "manifest.json").read_text())
    return {r["file"]: [(m["name"], tuple(m["box_mm"]), m["settings"]) for m in r["modifiers"]]
            for r in rows if r.get("modifiers")}


# keel-reprint (builder 2026-12-21): the first keel (P-N, on the lab's Creality) came out with its M3 x 30
# bores too tight; the CAD bores go Ø3.4 -> Ø3.5 (final/v1/cad/export_keel_stl.py). One keel on a Bambu
# A1, seat face down as exported, P-N's keel settings (slow walls, tree support, 5 mm brim), centre of bed.
PARTS_KEEL = [
    (1, "Rear keel body - CH-008 (Ø3.5 bores)", "CH-008_REAR_KEEL_FACETED_BODY.stl", 128.0, 128.0, 1,
     {**NIGHT_SUP, **NIGHT_BRIM}),
]
PLATE_NAMES_KEEL = {1: "Keel reprint, Ø3.5 screw bores (PETG)"}


# keel-sensor-socket (builder 2026-12-25, D-150): the same keel with its sensor pocket opened to take the
# whole puttied sensor piece (final/v1/cad/d150_floor_sensor_socket.py). Same settings as keel-reprint.
PARTS_KEEL_SOCKET = [
    (1, "Rear keel body - CH-008 (D-150 sensor socket)", "CH-008_REAR_KEEL_FACETED_BODY.stl", 128.0, 128.0, 1,
     {**NIGHT_SUP, **NIGHT_BRIM}),
]
PLATE_NAMES_KEEL_SOCKET = {1: "Keel with floor sensor socket (PETG)"}

# head-fit-test (builder 2026-12-28): graded holes for the head's bearings, spindle and pins, one block per
# head filament, plus the PLA-CF stiffness bar and the redrawn yaw drive hub (D-152). Nothing else of the head
# prints until these are read (03-head/README.md). One plate per filament; yaw-stage settings (0.16, slow walls).
HEAD_STL = PRINT / "03-head" / "stl"
HEAD_SLICER = PRINT / "03-head" / "slicer"
PLA_GREY = ("Generic PLA @BBL A1", "#5A5F63")      # eSUN ePLA-Matte dark grey (filament log #3a)
PLA_CF = ("Generic PLA-CF @BBL A1", "#2A2C2E")     # 3Idea PLA-CF black (filament log #8); hardened nozzle
PARTS_HEAD_FIT = [
    (1, "Yaw drive hub - BO-056 (D-152)", "../../02-body/stl/BO-056_YAW_DRIVE_HUB_ON_ST3215_HS_HORN.stl", 128.0, 128.0, 1, YAW_TREE),
    (2, "Head fit block, frames (PLA)", "HEAD_FIT_PLA.stl", 128.0, 128.0, 2, YAW),
    (3, "Head fit block, yoke legs (PLA-CF)", "HEAD_FIT_PLACF.stl", 128.0, 110.0, 3, YAW),
    (3, "Leg stiffness bar (PLA-CF)", "LEG_BAR_PLACF.stl", 128.0, 145.0, 3, {**YAW, "sparse_infill_density": "100%"}),
]
PLATE_NAMES_HEAD_FIT = {1: "F1 Yaw drive hub (PETG)", 2: "F2 Fit block for the head frames (PLA)",
                        3: "F3 Fit block and stiffness bar for the yoke legs (PLA-CF)"}

PROJECTS = {  # name -> options; not lab visits
    "head-fit-test": dict(parts=PARTS_HEAD_FIT, plates=PLATE_NAMES_HEAD_FIT, stl=HEAD_STL, out=HEAD_SLICER,
                          filaments=[PETG_OAK, PLA_GREY, PLA_CF], density=1.25),
    "keel-sensor-socket": dict(parts=PARTS_KEEL_SOCKET, plates=PLATE_NAMES_KEEL_SOCKET, stl=STL, out=SLICER,
                               filaments=[PETG_OAK], density=1.27),
    "keel-reprint": dict(parts=PARTS_KEEL, plates=PLATE_NAMES_KEEL, stl=STL, out=SLICER,
                         filaments=[PETG_OAK], density=1.27),
    "body_a1_petg": dict(parts=PARTS_BODY_PETG, plates=PLATE_NAMES_BODY_PETG, stl=BODY_STL, out=BODY_SLICER,
                         filaments=[PETG_OAK], density=1.27),
    "body_a1_asa": dict(parts=PARTS_BODY_ASA, plates=PLATE_NAMES_BODY_ASA, stl=BODY_STL, out=BODY_SLICER,
                        filaments=[ASA_WHITE], overrides={0: ASA_OPEN_A1}, density=1.07),
}

VISITS = {  # name -> (parts, plate names)
    "m4k4-d": (PARTS, PLATE_NAMES),
    "jiyasingh_30nov": (PARTS_E, PLATE_NAMES_E),  # not printed (2026-11-30); parts moved to P-W
    "jiyasingh_30nov_1": (PARTS_N, PLATE_NAMES_N),
    "jiyasingh_1dec": (PARTS_T, PLATE_NAMES_T),
    "jiyasingh_2dec": (PARTS_W, PLATE_NAMES_W),
    "chassis-frame-reprint": (PARTS_R, PLATE_NAMES_R),  # was jiyasingh_3dec (renamed 2026-12-07)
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


def project_settings(filaments=FILAMENTS, overrides=None) -> dict:
    """Base A1 project settings with one filament slot per entry of ``filaments``.

    The base file is the 2026-11-24 TPU session; a slot that names the base filament keeps the
    session's values, any other slot takes its system preset. ``overrides`` maps slot index (0-based)
    to per-filament values (e.g. a lower fan for ASA on the open A1).
    """
    cfg = json.loads(BASE.read_text())
    base_name = cfg["filament_settings_id"][0]
    assert base_name == FILAMENTS[0][0], base_name
    presets = [None if name == base_name else resolve("filament", name) for name, _ in filaments]
    skip = {"name", "from", "inherits", "instantiation", "type", "setting_id", "filament_id",
            "compatible_printers", "filament_settings_id"}
    keys = sorted(set().union(*(p.keys() for p in presets if p)))
    for k in keys:
        if k in skip or k not in cfg or not isinstance(cfg[k], list):
            continue
        base_v, new = cfg[k], []
        for p in presets:
            if p is None or k not in p:
                new += base_v
            else:
                new += p[k] if isinstance(p[k], list) else [p[k]]
        cfg[k] = new
    n = len(filaments)
    # per-filament keys the presets don't carry: repeat the base value per slot
    for k in ("filament_colour_type", "filament_is_mixed", "filament_mixed_components",
              "filament_mixed_gradient", "filament_mixed_gradient_curve",
              "filament_mixed_gradient_per_part", "filament_mixed_gradient_range",
              "filament_mixed_sublayer_ratios", "filament_nozzle_map",
              "filament_retract_length_toolchange", "filament_retract_restart_extra_toolchange",
              "filament_volume_map", "filament_diameter_map", "default_filament_colour"):
        cfg[k] = cfg[k][:1] * n
    for slot, values in (overrides or {}).items():
        for k, v in values.items():
            assert isinstance(cfg[k], list) and len(cfg[k]) == n, (k, cfg[k])
            cfg[k][slot] = v
    colours = [c for _, c in filaments]
    cfg["filament_settings_id"] = [name for name, _ in filaments]
    cfg["filament_colour"] = colours
    cfg["filament_multi_colour"] = colours
    cfg["filament_ids"] = [cfg["filament_ids"][0] if p is None else p["filament_id"] for p in presets]
    cfg["filament_self_index"] = [str(i + 1) for i in range(n)]
    cfg["filament_map"] = ["1"] * n
    cfg["flush_volumes_matrix"] = ["0" if i == j else "280" for i in range(n) for j in range(n)]
    bad = [k for k, v in cfg.items() if k.startswith("filament_") and isinstance(v, list) and len(v) == 1]
    assert n == 1 or not bad, f"filament keys left with one value: {bad}"
    return cfg


def box_mesh(box, c):
    """Vertices and triangles of an axis-aligned box (x0, x1, y0, y1, z0, z1), shifted by -c."""
    x0, x1, y0, y1, z0, z1 = box
    v = [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    v = [(x - c[0], y - c[1], z - c[2]) for x, y, z in v]
    t = [(0, 2, 3), (0, 3, 1), (4, 5, 7), (4, 7, 6), (0, 1, 5), (0, 5, 4),
         (2, 6, 7), (2, 7, 3), (0, 4, 6), (0, 6, 2), (1, 3, 7), (1, 7, 5)]
    return v, t


def build_input(path: Path, parts, plate_names, title: str, stl_dir: Path = STL, filaments=FILAMENTS,
                modifiers=None, overrides=None):
    """Write the project. ``modifiers`` maps an STL name to [(name, box, settings)] in STL coordinates."""
    model_items, resources, settings_objs, plates = [], [], [], {}
    modifiers = modifiers or {}
    obj_files = {}
    for n, (plate, label, stl, cx, cy, ext, opts) in enumerate(parts, start=1):
        verts, tris, lo, hi = read_stl(stl_dir / stl)
        c = [(lo[i] + hi[i]) / 2 for i in range(3)]
        h = hi[2] - lo[2]
        # check the part stays on the bed
        for i, centre in enumerate((cx, cy)):
            half = (hi[i] - lo[i]) / 2
            assert 5 <= centre - half and centre + half <= BED - 5, (label, "off the bed")
        mesh_id = n * 65536 + 1
        meshes = [(mesh_id, [(x - c[0], y - c[1], z - c[2]) for x, y, z in verts], tris)]
        mods = []
        for k, (mname, box, msettings) in enumerate(modifiers.get(stl, []), start=2):
            mv, mt = box_mesh(box, c)
            meshes.append((n * 65536 + k, mv, mt))
            mods.append((n * 65536 + k, mname, msettings))
        objs_xml = ""
        for mid, mv, mt in meshes:
            v_xml = "".join(f'<vertex x="{x:.5f}" y="{y:.5f}" z="{z:.5f}"/>' for x, y, z in mv)
            t_xml = "".join(f'<triangle v1="{a}" v2="{b}" v3="{d}"/>' for a, b, d in mt)
            objs_xml += (f'  <object id="{mid}" p:UUID="{uuid.uuid4()}" type="model"><mesh><vertices>{v_xml}</vertices>'
                         f'<triangles>{t_xml}</triangles></mesh></object>\n')
        obj_files[f"3D/Objects/object_{n}.model"] = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
            'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
            'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p">\n'
            ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n'
            f'{objs_xml} </resources>\n <build/>\n</model>\n'
        )
        comps = "".join(f'<component p:path="/3D/Objects/object_{n}.model" objectid="{mid}" p:UUID="{uuid.uuid4()}" '
                        f'transform="1 0 0 0 1 0 0 0 1 0 0 0"/>' for mid, _, _ in meshes)
        resources.append(f'  <object id="{n}" p:UUID="{uuid.uuid4()}" type="model"><components>{comps}</components></object>')
        ox, oy = plate_origin(plate)
        model_items.append(
            f'  <item objectid="{n}" p:UUID="{uuid.uuid4()}" '
            f'transform="1 0 0 0 1 0 0 0 1 {ox + cx:.6f} {oy + cy:.6f} {h / 2:.6f}" printable="1"/>'
        )
        meta = "".join(f'    <metadata key="{k}" value="{v}"/>\n' for k, v in opts.items())
        mod_xml = "".join(
            f'    <part id="{mid}" subtype="modifier_part">\n'
            f'      <metadata key="name" value="{mname}"/>\n'
            f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
            + "".join(f'      <metadata key="{k}" value="{v}"/>\n' for k, v in msettings.items())
            + '    </part>\n' for mid, mname, msettings in mods)
        settings_objs.append(
            f'  <object id="{n}">\n    <metadata key="name" value="{label}"/>\n'
            f'    <metadata key="extruder" value="{ext}"/>\n{meta}'
            f'    <part id="{mesh_id}" subtype="normal_part">\n'
            f'      <metadata key="name" value="{label}"/>\n'
            f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
            f'      <metadata key="source_file" value="{stl}"/>\n'
            f'    </part>\n{mod_xml}  </object>\n'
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
            f'    <metadata key="filament_maps" value="{" ".join(["1"] * len(filaments))}"/>\n{inst}  </plate>\n'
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
        z.writestr("Metadata/project_settings.config", json.dumps(project_settings(filaments, overrides), indent=4))


def summarise(out: Path, density: float, plate_names: dict) -> list:
    """Per plate: time, grams and the support share, from result.json and each plate's G-code."""
    import math
    import re
    res = json.loads((out / "result.json").read_text())
    rows = []
    for plate in res["sliced_plates"]:
        n = plate["id"]
        gcode = out / f"plate_{n}.gcode"
        feat, grams = "none", {}
        for line in gcode.open(errors="ignore"):
            if line.startswith("; FEATURE:"):
                feat = line.split(":", 1)[1].strip()
            elif line.startswith(("G1 ", "G2 ", "G3 ")) and " E" in line and (" X" in line or " Y" in line):
                e = float(re.search(r" E(-?[\d.]+)", line).group(1))
                if e > 0:
                    grams[feat] = grams.get(feat, 0.0) + e * math.pi * 0.875 ** 2 * density / 1000
        head = gcode.read_text(errors="ignore")[:4000]
        time = re.search(r"total estimated time: ([^\n;]+)", head).group(1).strip()
        weight = float(re.search(r"total filament weight \[g\] : ([\d.]+)", head).group(1))
        support = sum(v for k, v in grams.items() if k.startswith("Support"))
        rows.append(dict(plate=n, name=plate_names.get(n, ""), time=time, seconds=round(plate["main_predication"]),
                         grams=weight, support_g=round(support * weight / max(sum(grams.values()), 1e-9), 1),
                         objects=[o["name"] for o in plate["objects"]]))
        print(f"  plate {n}: {time:>12s}  {weight:6.1f} g  support {rows[-1]['support_g']:5.1f} g  {plate_names.get(n, '')}")
    (out / "summary.json").write_text(json.dumps(rows, indent=2) + "\n")
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--visit", default="m4k4-d", choices=sorted(VISITS) + sorted(PROJECTS),
                    help="a lab visit or a project name")
    ap.add_argument("--check", metavar="DIR", help="also slice all plates into DIR with the Bambu Studio CLI")
    a = ap.parse_args()
    if a.visit in PROJECTS:
        pj = PROJECTS[a.visit]
        out_3mf = pj["out"] / f"{a.visit}.3mf"
        out_3mf.parent.mkdir(parents=True, exist_ok=True)
        build_input(out_3mf, pj["parts"], pj["plates"], a.visit, stl_dir=pj["stl"], filaments=pj["filaments"],
                    modifiers=manifest_modifiers(pj["stl"]), overrides=pj.get("overrides"))
        plate_names, density = pj["plates"], pj["density"]
    else:
        out_3mf = SLICER / f"{a.visit}.3mf"
        out_3mf.parent.mkdir(parents=True, exist_ok=True)
        build_input(out_3mf, *VISITS[a.visit], a.visit)
        plate_names, density = VISITS[a.visit][1], None
    print("wrote", out_3mf)
    if a.check:
        out = Path(a.check).resolve()
        out.mkdir(parents=True, exist_ok=True)
        # Lab visits: no --export-3mf (in 2.9.2 the CLI hung after slicing while exporting the TPU visit's 3MF).
        # Projects: the sliced <name>.gcode.3mf (all plates, with previews) is exported and moved next to
        # the project; it took ~15 s for each body project on 2026-12-04.
        sliced = [] if a.visit not in PROJECTS else ["--export-3mf", f"{a.visit}.gcode.3mf"]
        r = subprocess.run([str(BAMBU), "--slice", "0", *sliced, "--outputdir", str(out), str(out_3mf)],
                           capture_output=True, text=True, timeout=1800)
        print("\n".join((r.stdout + r.stderr).strip().splitlines()[-10:]))
        print("CLI exit", r.returncode)
        if r.returncode == 0 and sliced:
            target = out_3mf.with_name(f"{a.visit}.gcode.3mf")
            (out / f"{a.visit}.gcode.3mf").replace(target)
            print("wrote", target)
        if r.returncode == 0 and density:
            summarise(out, density, plate_names)


if __name__ == "__main__":
    main()
