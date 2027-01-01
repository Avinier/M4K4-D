# Body prints

The printed parts of [body v1](../../../archive/build-records/body/BOM.md): 22 STLs in [`stl/`](stl/), one [part card](cards/) each, and two Bambu Studio projects for an A1 in [`slicer/`](slicer/).

**2026-12-14: B1–B3 printed by Gaurav Bohra Designs from `body_a1_petg.3mf` as sent, and received (₹1,442).** All 14 PETG parts arrived and match the current CAD; the ASA plates S1–S2 aren't printed yet. Findings, expected weights and the fit tests to do now are in [receipt-2026-12-14.md](receipt-2026-12-14.md); the print log is [log.md](log.md). Before assembly, clear the neck shelf's slot (drawn for PCB-08; a plastic card goes there now, [D-157](../../03-build/decisions.md#d-157)) and the camera-ribbon passage on the frame, and sand the gear's tooth-root ring flat. The drive hub has the known counterbore fault and will likely be reprinted.

**2026-12-31: shell and rear panel exported again ([D-158](../../03-build/decisions.md#d-158)), before the ASA plates print.** The rear panel has no charge ports and no pad behind its skin. The shell's four microphone notches are 3.8 mm wide, for jumper wires. `body_a1_asa` is rebuilt with both; send this version to Gaurav, not an older copy.

**2026-12-05: body print-release review ([03-build/02-body/v1/print-release-review.md](../../../archive/build-records/body/print-release-review.md)).** The 2026-12-04 export came before the release steps, so they were run afterwards:
- [D-129](../../03-build/decisions.md#d-129) fixes two body-frame defects found there. The rear-right J13 bolt couldn't be keyed with the frame on, so a Ø3.5 key slot goes through the neck shelf's corner. The keeper's M2 pilot had 0.2 mm of wall, so the boss and keeper grow 1.4 mm.
- The uprights get their own BOM row (BO-074).
- BO-025 and BO-054 are re-exported and the projects re-sliced; nothing else changed.
- **Print-ready, strictly:** only the foot, arch pods and trims. Every other print fits a bought part that hasn't been measured yet; the review lists what each one waits for.
- **Builder's decision, 2026-12-05: the body gets the nominal-CAD exception** ([workflow.md](../workflow.md#body-batch-exception--2026-12-05)). All five plates can be printed now, B3 and S1 included. Fits are checked during assembly, and anything that doesn't fit is reprinted.

**2026-12-04: exported again and sliced for a Bambu A1.**
- **Exported again.** The body frame had picked up the D-119 rear-beam change on 2026-11-20, after the 2026-11-18 export.
- **New exports:** the yaw stage, the neck shelf keeper, the amber button bezel and the two C3 carrier uprights (BO-074 since 2026-12-05).
- **Changed orientations.** The orientations were chosen by slicing each candidate (see [orientation](#orientation)).
- **Checks.** `final/v1/cad/export_body_prints_stl.py` passes 90/90 checks: closed mesh, CAD volume, on the bed, fits the A1, and the solid zones land on the frame. CH-108 comes from `export_d095_prints_stl.py` and is unchanged since 2026-11-07.

The neck shelf, the W47 saddle (BO-069) and the B0091 cradle (BO-070) are part of the body-frame print, not separate parts. The audio hub cradle no longer exists in the CAD.

Materials and colours are from the [print guide](../../03-build/final/v1/printguide.md#4-colour-scheme) and the [filament log](../filament-log.md):
- **ASA:** 3Idea white, painted after printing.
- **PETG:** Sunlu Oak. These parts are hidden and not painted.

## A1 project files

There are two projects, one per material, so each plate runs on a single spool. Each `.3mf` is the editable project; the `.gcode.3mf` beside it is the same project already sliced, with every plate's G-code and preview, ready to send to an A1.

The sliced files are git-ignored and rebuilt by the tool, as shown under "Rebuild" below.

| File | Plate | Parts | Time | Filament | Of which support |
|---|---|---|---|---|---|
| [`body_a1_petg.3mf`](slicer/body_a1_petg.3mf) | **B1** | Body frame (upside down), rear-bay plate, C3 uprights ×2, front-left foot, neck shelf keeper | 10 h 03 m | 174.9 g | 41.1 g |
| | **B2** | Compute tray; yaw cartridge housing, clamp ring, hub gear, rotor, servo drive hub | 3 h 53 m | 64.0 g | 3.9 g |
| | **B3** | Pinion sprung half, yaw spring seat | 18 m | 2.6 g | 0 |
| [`body_a1_asa.3mf`](slicer/body_a1_asa.3mf) | **S1** | Body shell (roof down) | 6 h 58 m | 153.5 g | 17.2 g |
| | **S2** | Front and rear service panels (standing), wheel-arch pods ×2, trims ×2, button bezel | 4 h 28 m | 84.0 g | 11.0 g |
| | | **All five plates** | **25 h 39 m** | **479 g** (242 g PETG, 238 g ASA) | 73 g |

Times, weights and support are from the Bambu Studio 2.9.2 CLI (re-sliced 2026-12-05 after D-129), using the system presets "Generic PETG @BBL A1" and "Generic ASA @BBL A1". Support weight is counted from the G-code. A service slicing with its own filament profiles will get slightly different numbers.

**Former hold plates.** They were on hold until 2026-12-05 and now print under the exception. They skip a check, so they are the likeliest reprints:
- **B3:** drawn round the MISUMI spring's catalogue free angle and coil height ([D-127](../../03-build/decisions.md#d-127)), and the spring hasn't arrived. If the received spring differs, reprint both parts (18 m, 2.6 g).
- **S1:** printed before the adhesive-clip/W27 shell mock-up and the four-mic overlay bench test ([TODO](../../03-build/TODO.md)). Do both on the first shell. If either fails, the shell is reprinted (7 h, 153.5 g of ASA), the costliest reprint in the set.

**CH-108 (B1):** its cradle rims are drawn round unmeasured board outlines. Under the exception it prints as drawn; check it against the power switch when it arrives. The INA226 cradle stays empty (D-157).

**Don't send `body_a1_asa.3mf` yet (1 January 2027).** Its 14 insert holes (8 in the shell, 6 in the wheel-arch pods) leave only 0.5 mm for the melted plastic, the same fault that blocked the battery hatch's inserts. They get redrawn first ([D-161](../../03-build/decisions.md#d-161)).

### Settings

All presets are Bambu Lab A1 0.4 nozzle, 0.20 mm Standard, on the textured PEI plate. The values below are set per object in the project.

| Group | Parts | Layer | Walls | Infill | Supports | Brim | Other |
|---|---|---|---|---|---|---|---|
| Structure | Body frame, foot, uprights, rear-bay plate, keeper, compute tray | 0.20 mm | 4 | 35 % gyroid | Tree (auto) on the frame and foot only | 5 mm outer, frame only | **Frame: five solid-infill modifier zones (100 %)**, see below |
| Yaw stage | Housing, clamp ring, hub gear, rotor, drive hub, pinion half, spring seat | 0.16 mm | 4 | 35 % gyroid | Tree (auto) on housing, gear, rotor, hub | — | Slower walls (outer 60, inner 120 mm/s) for the gear teeth and bearing seats; no hole compensation (these first prints are the fit test, [rule 5](../README.md#rules)) |
| Skins | Shell, panels, pods, trims, bezel | 0.20 mm | 4 | 35 % gyroid | Tree (auto) on the shell and panels | 5 mm outer; 8 mm on the shell and the standing panels | ASA slot: part fan max 40 % (preset 80 %), min 10 %, overhang fan 60 %; nozzle 260 °C, bed 100 °C (preset) |

**D-107 solid zones.** [d107-corrections.md](../../../archive/build-records/head/d107-corrections.md) asks for solid infill at the neck shelf's hanger web, its plate root, the rear and front beams, the upper tie and its rear-crossrail root, and the W47 saddle gusset. The 35 % sparse infill must not be used there.
- **Where they come from.** The export writes the five zones into the body-frame row of `stl/manifest.json` as boxes in STL coordinates. The project tool adds them to the frame as modifier parts at 100 % infill.
- **Checked in the G-code.** Infill inside the zones is 1.3 to 2.2 times heavier than without them, and the plate gains 1.4 g. The rear beam is 3.2 mm thick, so it is almost all walls anyway.
- **Bambu labels this infill "Sparse infill" even at 100 %**, so the feature name in the preview doesn't show the zones.
- **First-print proof.** Load the complete cradle with 100 N in the connector directions, and the saddle with a 100 N cable pull, for 10 s each. Pass means no cracking and no permanent set.

**ASA on an open A1.** Bambu ships ASA presets for the A1, but the printer has no enclosure, so ASA can warp and split between layers.
- Print **S2 first**: it is small and shows whether the setup holds.
- Keep the printer out of draughts. A cardboard box over it helps.
- Leave the part on the bed until the bed has cooled.
- The shell (S1) is the riskiest plate. Print it on an enclosed Bambu (P1S, X1C) if one is available: change the printer in Studio and keep the same plates.
- **2026-12-19 (builder): S1 and S2 go to Gaurav Bohra Designs, on his enclosed P1S, in white ASA** (agreed with him). When Studio switches the printer, keep the transferred settings so the per-object modifiers stay.

**Not used:**
- **Fuzzy skin.** The print guide's housing grain asks for fuzzy skin on the outer walls, but kept off mating faces, seams, bosses and the mic and grille openings. A whole-object setting can't do that. The parts are primed and painted anyway. If wanted, paint fuzzy skin onto the outer faces in Studio.
- **Ironing.** Not used on any part.

**Filament:** dry both spools for 4–6 h at 60 °C before printing ([workflow](../workflow.md)).

### Orientation

Every STL is exported in its print orientation; the project only places parts and never rotates them. The candidates were sliced with the settings above, as single-part plates:

| Part | Chosen | Alternative | Why |
|---|---|---|---|
| Body shell BO-019 | Roof down | Open rim down (the old export) | 6 h 55 m, 153 g (18 g support) against 11 h 00 m, 204 g (70 g support). The flat roof prints on the textured plate. The supports sit under the waist step and the window frames, and are sanded before painting |
| Body frame BO-025 | Yaw plate down | Feet down (the old export) | 9 h 00 m, 156 g (40 g support) against 10 h 10 m, 175 g (59 g support). The plate's mounting face prints flat on the bed. Layer direction, and so cradle strength, is the same either way |
| Front panel BO-020 | Standing on its bottom edge | Outer face down (the old export) / inner face down | 1 h 36 m (3 g support) against 2 h 38 m (9 g) / 3 h 04 m (13 g). The outer face is faceted, so face-down put the whole visible face on supports; standing, every facet is a wall |
| Rear panel BO-021 | Standing on its bottom edge | Outer face down / inner face down | 1 h 55 m (7 g) against 3 h 32 m (13 g) / 4 h 05 m (17 g), for the same reason |
| Hub gear BO-045 | Upside down (teeth and disc bosses on the bed) | As installed | Same time and support. Upside down, the bearing spigot and shoulder print free of support, and the faces the head disc sits on print flat on the bed |
| Rotor BO-058, pinion half BO-046 | Upside down | As installed | Upside down leaves almost no overhang (13 and 0 mm² against 1716 and 1025 mm²) |
| Housing BO-057, drive hub BO-056 | As installed | Upside down | Less support (2.2 g against 3.6 g; 0.1 g against 0.4 g) |
| C3 uprights | Lying on the +X side | Standing (59 mm on an 8 × 11 mm foot) | No overhang. Lying flat, the layers run along the post |
| Button bezel BO-024 | Glue face down | Visible face down | The glue face prints flat; the visible face is a clean top surface |

The other parts keep their 2026-11-18 orientation: pods and trims outer face down with no overhang, the tray and foot as installed, CH-108 on its back.

### Rebuild

From `04-print/tools`:

```
python3 make_bambu_project.py --visit body_a1_petg --check /tmp/body_petg
python3 make_bambu_project.py --visit body_a1_asa  --check /tmp/body_asa
```

Each writes `slicer/<name>.3mf`. With `--check`, it slices every plate with the Bambu Studio CLI, writes `slicer/<name>.gcode.3mf`, and prints time, grams and support per plate (also saved as `summary.json` in the check folder).

After a CAD change, run `final/v1/cad/export_body_prints_stl.py` first, using the legacy runtime and PYTHONPATH from `final/v1/README.md`; it takes about 2 min.

## Parts

Each row is the part card ([workflow](../workflow.md#part-card)). For the first-part checks, see each [card](cards/). The 2026-12-04 projects are B1–B3 (PETG) and S1–S2 (ASA).

| ID | Label in the CAD | Qty | Material, colour | Printer | Orientation | Critical | Settings | Status |
|---|---|---|---|---|---|---|---|---|
| BO-025 | `BODY_FRAME_MAIN_PRINT` (with the neck shelf, BO-069 saddle and BO-070 B0091 cradle; D-129 J13 key slot and keeper boss) | 1 | PETG, Sunlu Oak | A1, B1 | Upside down: yaw plate on the bed; tree supports | Feet, yaw plate and its inserts, shell joints; D-107 cradle and saddle 100 N proof | Structure + 5 solid zones, 5 mm brim | PRINTED (B1, received 2026-12-14; clear the neck shelf's slot and the camera-ribbon passage, [receipt](receipt-2026-12-14.md)) |
| BO-026 | `BODY_FRAME_FRONT_LEFT_FOOT_CASSETTE` | 1 | PETG, Sunlu Oak | A1, B1 | As installed; tree supports | Captive M4 nut, slide, side screws | Structure | PRINTED (B1, received 2026-12-14) |
| BO-074 (row added by D-129; CH-047 is their screws and inserts) | `BODY_FRAME_C3_CARRIER_UPRIGHT_1`, `_2` | 2 | PETG, Sunlu Oak | A1, B1 | Lying on the +X side, no supports | Hook over the dot board's top edge, pin-tail reliefs; the insert holes are not used (D-157) | Structure | PRINTED (B1, received 2026-12-14) |
| CH-108 | `REAR_BAY_MODULE_PLATE` (D-095: power switch behind the rear panel) | 1 | PETG, Sunlu Oak | A1, B1 | On its back (−X) face: counterbores on the bed; no supports | Two Ø3.4 M3 holes with Ø6.4 counterbores; cradle rims 0.25 mm round the boards (UNMEASURED outlines: check on the received switch) | Structure | PRINTED (B1, received 2026-12-14; export 2026-11-07, [D-099](../../03-build/decisions.md#d-099)) |
| BO-054 | `D107_PCB08_REMOVABLE_KEEPER` (1.4 mm wider, D-129) | 1 | PETG, Sunlu Oak | A1, B1 | As installed, no supports | Holds the plastic card in the neck shelf; M2 hole | Structure | PRINTED (B1, received 2026-12-14) |
| BO-033 | `COMPUTE_TRAY` | 1 | PETG, Sunlu Oak | A1, B2 | As installed, no supports | Pi and cooler clearance, three tray supports | Structure | PRINTED (B2, received 2026-12-14) |
| BO-057 | `YAW_CARTRIDGE_HOUSING` | 1 | PETG, Sunlu Oak | A1, B2 | As installed; tree supports | Bearing seat, hard-stop bumps, M3 insert holes, spring-seat notch | Yaw stage | PRINTED (B2, received 2026-12-14) |
| BO-049 | `YAW_BEARING_CLAMP_RING` | 1 | PETG, Sunlu Oak | A1, B2 | Flat, no supports | Flat clamp face, three M2 holes | Yaw stage | PRINTED (B2, received 2026-12-14) |
| BO-045 | `YAW_HUB_DRIVEN_GEAR_M1_Z37` | 1 | PETG, Sunlu Oak | A1, B2 | Upside down; tree supports under the disc rim only | m1 z37 teeth, bearing spigot and shoulder, R13.15 bore, three insert bosses | Yaw stage | PRINTED (B2, received 2026-12-14; sand the tooth-root ring flat, [receipt](receipt-2026-12-14.md)) |
| BO-058 | `YAW_ROTOR_CLAMP_DRUM_AND_STOP_DOG` | 1 | PETG, Sunlu Oak | A1, B2 | Upside down | Inner-ring clamp, stop dog, liner seat, M2.5 screw holes | Yaw stage | PRINTED (B2, received 2026-12-14) |
| BO-056 | `YAW_DRIVE_HUB_ON_ST3215_HS_HORN` | 1 | PETG, Sunlu Oak | A1, B2 | Horn face down | Four M3 holes on the 14 mm circle, 14 mm D-socket, collar ([D-152](../../03-build/decisions.md#d-152)) | Yaw stage | **REPRINT**: new STL 2026-12-28, plate F1 of [head-fit-test](../03-head/README.md). Old hub PRINTED (B2, received 2026-12-14); counterbore fault in TODO: reprint expected after the horn screws are measured |
| BO-046 | `YAW_DRIVE_SCISSOR_PINION_SPRUNG_HALF` (PETG half; the fixed half is 7075, [04-cnc](../04-cnc/README.md)) | 1 | PETG, Sunlu Oak | A1, B3 | Upside down, no supports | m1 teeth, spring counterbore and groove | Yaw stage | PRINTED (B3, received 2026-12-14; printed before the spring arrived, D-127) |
| BO-073 | `D127_YAW_SPRING_SEAT` | 1 | PETG, Sunlu Oak | A1, B3 | As installed, no supports | D-bore on the shaft flat, spring-arm lug and post | Yaw stage | PRINTED (B3, received 2026-12-14; printed before the spring arrived, D-127) |
| BO-019 | `BODY_SHELL` (with both internal panel frames, D-045) | 1 | ASA, white; ivory paint | A1 (enclosed Bambu better), S1 | Roof down; tree supports | Shell lowering, mic bosses, arch seats, panel openings | Skins, 8 mm brim | Exception: printed before the clip mock-up and mic test |
| BO-020 | `FRONT_SERVICE_PANEL_EXPOSED_SPEAKER` | 1 | ASA, white; taupe paint | A1, S2 | Standing on its bottom edge; tree supports | Speaker cup, gasket land, panel fasteners | Skins, 8 mm brim | SLICED |
| BO-021 | `REAR_SERVICE_PANEL_OCTAGONAL` | 1 | ASA, white; taupe paint | A1, S2 | Standing on its bottom edge; tree supports | Button well, removal; plain since [D-158](../../03-build/decisions.md#d-158), no charge ports | Skins, 8 mm brim | SLICED |
| BO-024 | `REAR_PANEL_BUTTON_AMBER_BEZEL` (separate trim, glued on) | 1 | ASA, white; signal-amber paint | A1, S2 | Glue face down | Fit round the button well, flat glue face | Skins | SLICED |
| BO-008 | `WHEEL_ARCH_POD_L`, `_R` | 2 | ASA, white; ivory paint | A1, S2 | Outer face down, no supports | Top Ø4.10 pilot, inserts, tyre running gap | Skins | SLICED |
| BO-009 | `WHEEL_ARCH_UPPER_TRIM_L`, `_R` | 2 | ASA, white; amber paint | A1, S2 | Outer face down, no supports | Glue land, tyre radial gap | Skins | SLICED |

`stl/manifest.json` lists each file, its orientation, size and volume, and the frame's solid zones.
