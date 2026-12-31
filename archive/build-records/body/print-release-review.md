# Body v1 print-release review — 2026-12-05

> **Archived 2026-12-31.** The check before the body was printed: closed 5 December; the PETG parts arrived on 14 December. Now: [body prints](../../../project/04-print/02-body/README.md), [what's left](../../../project/03-build/TODO.md).

> **2026-12-31 ([D-158](../../../project/03-build/decisions.md#d-158)):** the rear panel is plain (no XT30 or balance opening), the shell's microphone notches are 3.8 mm wide, and there is no ballast bar. Print the shell and panel only from the current `body_a1_asa.3mf`.

> **Since 2026-12-31 there are no custom circuit boards ([D-157](../../../project/03-build/decisions.md#d-157)).** Where this record speaks of PCB-08, 09, 10, 11, 12 or 15, or their J8, J9 and J10 plugs, read [04-hand-wired](../../../project/03-build/04-hand-wired/README.md) for what is built now.

The body STLs were exported and sliced for an A1 on 2026-12-04 ([04-print/02-body](../../../project/04-print/02-body/README.md)) **before** the body had been taken through the builder's release steps. This page takes it through them, in the builder's order:

1. list all the parts, with a dimensions and proportions check;
2. work each part;
3. check the assembly and disassembly;
4. finalise the BOM;
5. close the open items;
6. plan the printing and get the cost;
7. export the STLs.

It checks against the [print workflow](../../../project/04-print/workflow.md#print-ready-means) and the [release records](../../../project/03-build/README.md#what-a-version-means). Fixes are in [D-129](../../../project/03-build/decisions.md#d-129).

## Result

| Step | Status | What changed |
|---|---|---|
| 1. Parts, dimensions, proportions | **Done** | Every print has a BOM row (the uprights got one: **BO-074**). The shell matches the dimensional baseline. The wall sweep found **2 defects** in the body frame and keeper, both fixed (D-129) |
| 2. Each part | **Done in CAD**: 27 checks, 25 pass in full; the 2 with failures (J12, two tray route boxes) are not body prints | Physical fit is open: every body print fits a bought part that has not been measured |
| 3. Assembly and disassembly | **Done in CAD** | **J13 rear-right bolt** couldn't be reached with the frame on; fixed (D-129). The physical checks are open: shell mock-up, W40 header, the D-107 100 N proofs |
| 4. BOM | **Partly** | BO-074 added. The hardware rows needed to assemble the prints are listed below; the procurement columns wait for the Level 6 pass |
| 5. Open items | **Listed; none closable without parts** | — |
| 6. Print plan and cost | **Done** | Re-sliced after D-129 |
| 7. Export | **Re-exported after D-129** | BO-025 frame and BO-054 keeper changed; the uprights renamed BO-074 |

**Print-ready (workflow.md):** strictly, only the foot cassette, arch pods and trims are print-ready. Every other print fits a bought part that is not yet in hand and measured. §4 lists what each print waits for. **On 2026-12-05 the builder released all five plates under a nominal-CAD exception** (see [Decision](#decision-builder-2026-12-05)).

## 1. Parts, dimensions and proportions

**Parts list.** 22 STLs, one per CAD label (21 from `export_body_prints_stl.py` plus CH-108; the pods, trims and uprights are pairs), under 19 BOM IDs, checked against the [BOM](../../../project/03-build/BOM.csv) body rows and the printed labels in `finish_colours.py`:
- every printed body label has an STL;
- every printed BOM row has an STL, except BO-022/BO-023 (printed as part of the shell, D-045) and BO-069/BO-070 (part of the frame print).

The **C3 carrier uprights** had no row of their own (CH-047 lists only their screws and inserts), so **BO-074** is added. The PCB-08 keeper is BO-054. The amber bezel BO-024 is a separate glued trim and touches the panel without overlapping it (`export_body_prints_stl` check).

**Proportions** against the [dimensional baseline](../../../project/01-system/dimensional-baseline.md#body-neck-and-support-geometry):

| | Baseline | CAD | |
|---|---|---|---|
| Visible shell height | ~105–115 mm | 110.0 mm | ✅ |
| Visible body width | ~175–185 mm | 182.2 mm | ✅ |
| Visible body depth | ~150–163 mm | 162.2 mm | ✅ |
| Body-top / neck datum | 140 mm | shell top Z 140.0 | ✅ |
| Every print fits the A1 (256 mm) and the lab (250 mm) | | largest 162 × 182 × 110 | ✅ |

**Wall thickness.** The DfAM tool from the cad plugin (ray-cast sampling, 2000 samples a part) was run on all 22 STLs and compared with the FDM limit of 1.2 mm (the lab poster's minimum too). A finding is a 5th percentile below the limit, or a sampled minimum that isn't a known feature:

| Part | Thinnest | Where | Verdict |
|---|---|---|---|
| BO-025 frame | **0.2 mm** | PCB-08 keeper pilot to the front beam's +Y face | ❌ **fixed, D-129** (1.6 mm; 1.05 mm on the −Y side, against the board) |
| BO-054 keeper | **0.04 mm** (p05 0.49) | Ø2.2 hole broke out of its +Y face | ❌ **fixed, D-129** (keeper hole walls ≥ 0.9 mm) |
| BO-025 frame | 0.19–0.64 mm | yaw-servo cradle round the ST3215-HS mount screws | ⚠️ in the subsystem source. The cradle is provisional until the servo arrives (TODO "verify the provisional yaw packaging against the received ST3215-HS"); re-check then |
| BO-056 drive hub | 0.008 mm (p05 0.24) | the four horn-screw counterbores (r 1.8 at R 7.11) break 0.11 mm out of the R 8.8 hub | ⚠️ prints as four 1.2 mm slits; no function lost. **But the Ø3.6 counterbore fits neither an ISO 4762 M2 head (Ø3.8) nor M2.5 (Ø4.5)**, and the horn screw is still "TBD from the received horn". Redraw when the servo arrives |
| BO-057 housing | 0.04 mm | between the bearing seat (R 32.5) and the pinion opening | ⚠️ in the subsystem source; the slicer drops it, and the openings meet over about 3 mm. No function lost |
| BO-033 tray | 0.013 mm | one point beside the tray-to-frame screw 3 | ⚠️ the slicer drops it; no function lost |
| BO-026 foot | 0.24 mm; 0.95 mm | locating-pin hole beside the −Y face | ⚠️ 2 perimeters; a clearance hole for the Ø4 dowel, not a press fit. Accept |
| BO-019 shell | 0.8–1.0 mm | rim lips at the arch seats | ⚠️ 2 perimeters; accept |
| BO-045 gear, BO-046 pinion half | 1.08 mm | m1 tooth tips | ✅ expected for m1 teeth (1.57 mm at the pitch line) |
| BO-049 clamp ring, BO-058 rotor | 0.9 / 1.0 mm | lands beside holes / the stop dog | ✅ accept |
| All others | ≥ 1.2 mm | | ✅ |

All 22 meshes are closed, one body each, and match the CAD volume within 0.2 %. Overhangs and supports were judged by slicing (step 6).

## 2. Each part

Every final-v1 check that covers a body print was run again on the current CAD with D-129 (26 checks):

| Check | Result | Body prints it covers |
|---|---|---|
| `check_d129_body_print` (new) | **11/11** | BO-025 J13 key slot and keeper boss, BO-054 keeper |
| `check_frame_assembly` | **46/48** | J13: all three keys reach their bolts with the frame on. The 2 failures are the chassis J12 ballast screws (D-128), not the body |
| `check_d107_body` | 33/33 | BO-025 PCB-08 cradle, B0091 cradle, W47 saddle, removal paths |
| `check_d107_functional` | 10/10 | Cradle and saddle load screens, PCB-08 capture with the keeper |
| `check_d107_controller_mount` | 2/2 | PCB-08 / controller mount |
| `check_pcb08_step_fit`, `check_pcb08_servo_plug` | 33/33 each | PCB-08 board and plugs in the cradle |
| `check_d107_seating` | 7/7 | BO-058 rotor top with the liner and bushing |
| `check_d107_neck` | 13/13 | Neck harness through the yaw axis. It read 12/13 until its D-051 label list was updated for D-121's pan-head screws; a stale check, the geometry was fine |
| `check_d125_pinion_dbore`, `check_d127_yaw_spring` | 10/10, 13/13 | BO-046, BO-073, BO-056 collar cut, BO-057 notch |
| `check_pcb10_fit`, `check_pcb10_mount` | 8/8, 10/10 | BO-074 uprights with PCB-10 and the DevKitC, install path |
| `check_pcb09_fit`, `check_pcb09_mount` | 8/8, 7/7 | BO-033 tray, PCB-09 standoffs |
| `check_bay_rear` | 23/23 | CH-108 rear-bay plate |
| `check_amp_mount` | 10/10 | BO-025 amp cradle |
| `check_mic_bosses`, `check_d109_mic_leads` | 64/64, 20/20 | BO-019 mic bosses and lead notches |
| `check_rear_panel_ports` | 15/15 | BO-021 ports, BO-024 bezel |
| `check_d109_service` | 16/16 | Tray out, panels off, body lift, PCB-08 removal, shell lift |
| `check_d109_placements`, `check_body_endpoints`, `check_body_harness` | 8/8, 51/51, 77/77 | Body harness against the prints |
| `check_d109_routes` | **98/100** | 2 failures: route boxes T2_M5_TO_S5 and T2_W10_FROM_M4 under the tray graze the M2 × 6 hex standoffs (0.16 and 0.97 mm³). They date from the 2026-11-29 change from round to hex standoffs, not D-129. A harness-route reserve, not a print: nudge the routes before the harness is built |
| `check_body_vs_head` | 35/35 | Body prints against the moving head |
| `check_d096_bodylift` | 26/26 | Body-lift plugs |

Not re-run: the subsystem-only checks in `02-body/v1/cad` (`check_yaw_stage`, `check_shell_frame_fit` and the like), which don't see the droid edits. Gear mesh and backlash have no final-tree check; the D-044 mesh is unchanged since `check_yaw_stage`.

## 3. Assembly and disassembly

CAD evidence, all on the current tree:
- **Body onto the chassis (body assembly step 1).** The three top-driven J13 bolts take a 2.5 mm key from above with the frame on. Rear-right was blocked by the D-107 cradle and is **fixed (D-129)**. The front-left bolt goes in from below, past the notched hatch (`check_frame_assembly`, `check_d129_body_print`).
- **Service.** Tray out, panels off, body lift, PCB-08 removal, and shell lift with the shell-dressed W27 (`check_d109_service`, `check_d109_mic_leads`). The keeper still lifts straight off after D-129.
- **Yaw stage.** Cartridge, then pinion, then head disc from above (D-044). The pinion unit and spring seat go on the D-shaft (`check_d127_yaw_spring`, `check_d125_pinion_dbore`). The liner and bushing seat and come out upward (`check_d107_seating`, `check_d107_neck`).
- **Body-lift plugs** unmate before the lift (`check_d096_bodylift`).

Still open (physical):
- the shell mock-up: adhesive clips and W27 dress, before the shell is printed;
- the 2-way header at the button buffer for the W40 mushroom lead;
- the D-107 first-print proofs: the PCB-08 cradle at 100 N in the connector directions and the saddle at a 100 N pull, 10 s each;
- tray, panel and PCB-08 removal tried on the real prints.

Chassis-side, not the body: the J12 ballast screws must go in before the tub-bay plate (D-128); the ballast bar is deferred.

## 4. BOM

- **Added:** BO-074, the C3 carrier uprights (D-129).
- **Print rows:** BO-008/009/019–026/033/045/046/049/054/056/057/058/069/070/073/074 stay `DESIGN` until printed and fitted (BOM conventions).
- **Bought parts the prints must fit**, and their state:

| BOM | Part | State (BOM.csv / BOM-deliveries) | Prints that wait for it |
|---|---|---|---|
| BO-044 | 6810 yaw bearing | ordered 2026-11-19, not received | BO-057, BO-049, BO-045, BO-058 |
| BO-043 | ST3215-HS yaw servo | ordered 2026-11-19, not received | BO-025 servo cradle, BO-056 |
| BO-048 | MISUMI spring | **not ordered** (MISUMI won't supply one) | BO-046, BO-073 |
| BO-046 fixed half, BO-047 shaft | CNC 7075 half, Ø5 D-shaft | half ordered 2026-12-04; D-shaft received 2026-12-05, 4.50 across the flat (half cut released) | BO-046, BO-073 (assembly) |
| BO-034 / BO-035 | Pi 5 / Active Cooler | Pi received 2026-11-12; cooler ordered | BO-033 |
| CH-110 | M2 × 6 F-F standoffs | ordered 2026-11-29 | BO-033 |
| BO-037 / CH-080 | M2.5 × 4 inserts | ordered 2026-11-29 | BO-033, BO-074 |
| PCB-10 + DevKitC (CH-044/045) | custom board | not fabricated | BO-074 |
| PCB-08 rev B | custom board | not fabricated | BO-025 cradle, BO-054 |
| HD-023 | B0091 adapters | ordered 2026-11-20 | BO-025 (BO-070 cradle) |
| BO-040 | 3010 enclosure fan | bought 2026-10-04, **not measured** | BO-025 fan web, BO-019 grille |
| BO-007 / BO-066 | MAX98357A, INMP441 × 4 | ordered 2026-11-08 | BO-025 amp cradle, BO-019 mic bosses |
| BO-001 | Visaton K 50 WP speaker | **received** 2026-11-17, not measured | BO-020 |
| BO-018 | red mushroom button | **not ordered** | BO-021, BO-024 |
| CH-101 | XT30 charge port | ordered 2026-11-21 | BO-021 |
| CH-096 / CH-099 | power switch (M1) / INA226 (M6) | ordered 2026-11-08 | CH-108 |
| — | M3 × 4 and M3 × 6 slant inserts, M4 nut, Ø4 dowels | in hand | BO-026, BO-008, BO-025 |

- **Hardware still to order** to assemble the body prints (the rows are `CANDIDATE`, `NOT_ORDERED`): BO-010 pod screws, BO-027/029/031/038 M3 screws, BO-028/030/039/063 M3 × 6 inserts (the OnlyScrews stock was 23 short), BO-036 Pi screws, BO-041 fan screws, BO-060/061 yaw fasteners, BO-072 peg, BO-018 button.
- **Not done here:** the procurement and measurement columns are written in one pass when Level 6 closes ([BOM-deliveries.md](../../../project/03-build/BOM-deliveries.md)). The subsystem `BOM.md` snapshot predates D-093 and is not refreshed.

## 5. Open items that touch the body prints

None can be closed in CAD; each needs a part or a test.

| Item | Blocks | Source |
|---|---|---|
| Measure the 6810 bearing and the ST3215-HS; verify the provisional yaw packaging | Yaw stage (B2), frame servo cradle (B1), drive hub | [TODO](../../../project/03-build/TODO.md) Feetech release order |
| Horn screw size and counterbore (fits neither M2 nor M2.5 socket heads) | BO-056 | this review |
| BO-048 spring: order, then measure its free angle and coil height | B3 | TODO, D-127 |
| Shell mock-up (adhesive clips, W27 dress) and the four-mic overlay test | S1 | TODO D-109 |
| Measure the M6/M8/M9 outlines (INA226, MAX98357A, INMP441) against the UNMEASURED envelopes | CH-108, frame amp cradle, shell mic bosses | TODO "on receipt" |
| HDMI plug against the Ø18 liner | HD-025 liner (head), not the body set | TODO D-107 |
| D-107 100 N first-print proofs, and the solid roots | BO-025 acceptance | d107-corrections.md |
| Order the mushroom button | BO-021, BO-024 fit | TODO, BOM BO-018 |

## 6. Print plan and cost

Two A1 projects in [04-print/02-body/slicer](../../../project/04-print/02-body/README.md#a1-project-files), one per material. Orientations were chosen by slicing the candidates; settings and the reasons are in that README.

| Plate | Parts | Time | Filament | State |
|---|---|---|---|---|
| B1 (PETG) | Frame, rear-bay plate, uprights ×2, foot, keeper | 10 h 03 m | 174.9 g | released (exception); fit at assembly: servo, PCB-08, PCB-10, fan, amp |
| B2 (PETG) | Tray and yaw stage | 3 h 53 m | 64.0 g | released (exception); fit at assembly: bearing, servo, cooler |
| B3 (PETG) | Pinion half, spring seat | 18 m | 2.6 g | released (exception); spring not yet received |
| S1 (ASA) | Shell | 6 h 58 m | 153.5 g | released (exception); mock-up and mic test on the first shell |
| S2 (ASA) | Panels, pods, trims, bezel | 4 h 28 m | 84.0 g | pods and trims ready; panels released (exception), fit the button and XT30 at assembly |
| **All** | | **25 h 39 m** | **479 g** (242 g PETG, 238 g ASA; 73 g of it support) | |

**Cost** (sliced weights, supports included):

| Route | All five plates | B1 + B2 + S2 now |
|---|---|---|
| Own spools at the lab ([lab.md](../../../project/04-print/lab.md#cost) route C, academic): Sunlu PETG Oak ₹850/kg, 3Idea white ASA ₹1,349/kg | **≈ ₹530** of filament (PETG ₹205, ASA ₹320), about ₹800 with a 50 % allowance for failures | ≈ ₹350 |
| The outside A1 service's quoted rate (₹3,600 for 300 g, ₹12/g plus GST) | ≈ ₹5,750 + GST | ≈ ₹3,900 + GST |

Both spools are already bought, and each 1 kg spool covers the body several times over. Painting, primer and inserts are not included.

## 7. Export

`final/v1/cad/export_body_prints_stl.py` **90/90** after D-129, re-run on 2026-12-05. Against the 2026-12-04 export:

| STL | Changed? | Why |
|---|---|---|
| BO-025 body frame | **Yes** | D-129: J13 key slot and keeper pilot boss (volume 131 146.6 → 131 147.0 mm³ in CAD) |
| BO-054 PCB-08 keeper | **Yes** | D-129: 1.4 mm wider (22.1 → 32.1 mm³) |
| BO-074 uprights ×2 | Renamed only | Were `CH-047_*`; geometry identical |
| The other 18 | No | Byte-identical re-export (the yaw stage, tray, foot, shell, panels, pods, trims, bezel; CH-108 is from `export_d095_prints_stl.py`) |

The A1 projects are rebuilt and re-sliced (B1 10 h 03 m, 174.9 g; the other plates are unchanged within the slicer's noise).

## Decision (builder, 2026-12-05)

For the chassis, the builder waived the receiving measurements (workflow.md "Chassis batch exception", 2026-11-01). Printing went ahead from the nominal CAD, and fits were taken during assembly. Two options were put to the builder for the body:
- **(a) Wait:** print only what is ready now (foot, pods, trims; the front panel after measuring the speaker in hand), and the rest as each part arrives and is measured.
- **(b) The same exception for the body:** print B1, B2 and S2 from the nominal CAD now, and accept reprints where a received part doesn't fit. S1 (shell) and B3 (spring parts) would stay on hold.

**The builder chose the exception for the whole body, all five plates, S1 and B3 included** ([workflow.md "Body batch exception — 2026-12-05"](../../../project/04-print/workflow.md#body-batch-exception--2026-12-05)). Fits are checked during assembly, and anything that doesn't fit a received part is reprinted. The likeliest reprints, from this review:

| Part | Plate | Why it may not fit | Reprint |
|---|---|---|---|
| BO-056 servo drive hub | B2 | Ø3.6 horn-screw counterbores fit neither an M2 nor an M2.5 socket head (§2); redraw it with the received horn and screw | small |
| BO-025 body frame | B1 | Yaw-servo cradle has 0.2–0.6 mm walls round the servo mount screws, drawn before the servo arrived | 10 h, 175 g |
| BO-046 pinion half, BO-073 spring seat | B3 | Drawn round the MISUMI spring's catalogue free angle and coil height | 18 m, 2.6 g |
| BO-019 shell | S1 | Printed before the clip/W27 mock-up and the four-mic bench test; do both on the first shell | 7 h, 153.5 g ASA |
| Yaw housing, tray, uprights, rear panel | B2, B1, S2 | Bearing, cooler, PCB-08/PCB-10, button and XT30 not yet measured | as sliced |

None of these is marked ACCEPTED until it has been fitted.
