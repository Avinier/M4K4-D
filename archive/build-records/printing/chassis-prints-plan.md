# Chassis prints: the plan and its notes, as they were on 31 December 2026

> **Archived 2026-12-31.** The chassis print plan: plates, order of work and dated notes: everything on it is printed. Now: [chassis prints](../../../project/04-print/01-chassis/README.md).

> **CH-107 redrawn for the MPU-6050 (2026-12-02, [D-126](../../../project/03-build/decisions.md#d-126) amendment).** The board variant isn't known, so `CH-107_IMU_ADAPTER_MPU6050_CRADLE.stl` doesn't use its holes. It's a pedestal on the same J15A pilots. The board sits on 1 mm VHB foam tape on a raised island and is held by one 2.5 mm cable tie along Y. Any board up to 18 × 26 mm fits. Thread the tie through the groove under the base **before** screwing the pedestal down. Solder the wires from the top, and clip the tails under 3 mm. The LSM6DSOX STL is removed. On P-W `jiyasingh_2dec`.
>
> **CH-106 card pockets for an assumed 4.0 mm BMS (2026-12-02, [D-117](../../../project/03-build/decisions.md#d-117) amendment).** The builder put the tub-bay plate on today's bed (`jiyasingh_2dec`) without waiting for the received HW-391. Its listing gives 3.4 mm; the plate now assumes 4.0. The two underside card pockets go from 0.8 to **1.5 mm deep** (floor Z 57.5, **1.0 mm roof**), and card B's pocket stops at X 49.0, 0.5 mm from the M2 pilot at X 50.3. A 4.0 mm board with its heat-shrink still clears the plate by 0.7 mm. `check_ch103_protection` 12/12, `export_d095_prints_stl` 29/29. **Print this CH-106, not the 2026-11-18 one.**
>
> **Fuse cards dropped ([D-155](../../../project/03-build/decisions.md#d-155)); the pockets stay as wire room.** Was: **CH-103 fuse-card reliefs (2026-11-18, [D-117](../../../project/03-build/decisions.md#d-117)).** `CH-106_TUB_BAY_MODULE_PLATE.stl` is re-exported with two 0.8 mm relief pockets under the plate (1.8 mm roof left) over the PCB-17 cards (7 × 10 mm at X 40.5–47.5, Y 14.5–24.5 and 10.5 × 11 mm at X 38.8–49.3, Y −24.5…−13.5) over the balance-fuse cards on the BMS. They bridge on the bed face like the ballast reliefs. If the received BMS is taller than the pack-to-plate gap allows under a card, these reliefs get deeper (D-116), so print CH-106 after that check if you can. **Print this CH-106, not the 2026-11-13 one.** No other chassis print changed, and the tub splices (D-113) don't touch printed parts.

> **D-130 fuse shelf as its own print (2026-12-05, [D-130](../../../project/03-build/decisions.md#d-130)).** The main-fuse bracket's 2 mm shelf printed on support 15 mm above the deck, and on the P-F print the bracket tore off with that support. The body's foot cassette sits 1 mm under it, so it can't be braced. The front module keeps the column, now with a 4 × 6 mm key on top. The shelf is a new flat print, `CH-114_MAIN_FUSE_SHELF.stl`, with a socket that drops over the key. The fuse holder's cable tie through the column holds column, shelf and holder together, as before. Both are on the reprint bed `chassis-frame-reprint`, with both frame modules and the keel wear shoe.

> **D-128 inner driver posts (2026-12-03, [D-128](../../../project/03-build/decisions.md#d-128)).** The +Y inner driver post snapped off the P-F front module at the deck: it stood half over the battery opening. `CH-001_CHASSIS_FRAME_FRONT_MODULE.stl` is re-exported with a 45° corbel under each inner post, so both stand on plastic and print without support; nothing else on the part changed. Reprint from `slicer/chassis-frame-reprint_creality.3mf` (Creality) or `chassis-frame-reprint.3mf` (Bambu; was `jiyasingh_3dec.3mf`, renamed 2026-12-07). That bed holds both modules at the P-F settings. **2026-12-05 (builder):** the P-F front module is scrapped, both modules are reprinted, and the bed also carries the keel wear shoe (the P-W one was lost) and the D-130 fuse shelf. **2026-12-06/07:** the lost battery hatch and the nose touch cap (PETG, was ASA) joined it.

> **D-106 harness features (2026-11-13, [D-106](../../../project/03-build/decisions.md#d-106)).** The chassis harness is now routed in CAD and checked (`check_d106_harness.py` 134/134). `CH-001_CHASSIS_FRAME_FRONT_MODULE.stl` and `CH-106_TUB_BAY_MODULE_PLATE.stl` are re-exported with what it needed: the nose-wire tunnel under the front crossmember (the D-076 fill had buried the run), a deck slot for the J-PK-to-fuse leads (W03a), a tie tunnel through the fuse bracket column, two deck tie lugs and a tie lug on each CH-106 arm. Orientations are unchanged; the front module's supports are 1109 mm². Print these two files, not the 2026-11-07 ones. The tub splices and cell-end balance fuses are not placed yet and could still change these two parts.

> **D-095 front module regenerated (2026-11-07, [D-099](../../../project/03-build/decisions.md#d-099)).** `CH-001_CHASSIS_FRAME_FRONT_MODULE.stl` and its manifest row are re-exported from `final/v1/cad/makad-v1.step.py` by `final/v1/cad/export_chassis_front_stl.py`, with the D-095 balance-lead Ø5 deck hole and the tub-bay plate's insert pilots (two M3 × 4 through the deck strip at X 21, two M3 × 6 in the front crossmember at X 83). The script checks both the B-rep and the mesh (13/13): hole open, pilots open with walls over the insert depth, mesh closed, volume within 0.0001 % of the B-rep. Orientation and supports are unchanged; the new holes are vertical. No other existing chassis print changed in D-095. The two new chassis-side prints, the tub-bay plate (CH-106) and the IMU adapter (CH-107), are exported by `final/v1/cad/export_d095_prints_stl.py` (rows below); the body-side rear-bay plate (CH-108) is in [02-body](../../../project/04-print/02-body/README.md).

The printed parts of [chassis v1](../chassis/BOM.md): the
frame, the axle stack, the wheels, the nose and the rear keel. Most are PETG.
The tyres are TPU. The nose touch cap is PETG too (it was ASA until 2026-12-07). The steps and the status
values are in the [workflow](../../../project/04-print/workflow.md). The wheels have their own page,
[wheels/](../../../project/04-print/01-chassis/wheels/README.md): parts, printing, how each joint holds, assembly,
service and the 2026-10-29 gap review (D-070). So does the axle stack,
[axle/](../../../project/04-print/01-chassis/axle/README.md), including the motor-alignment step and the 2026-10-30
gap review (D-071). The frame has its own page, [frame/](../../../project/04-print/01-chassis/frame/README.md): parts, joints, printing,
assembly, service and the 2026-10-30/31 gap review (D-075 to D-078). The combined
[nose](../../../project/04-print/01-chassis/nose/README.md) and [keel](../../../project/04-print/01-chassis/keel/README.md) review covers J07–J10 (D-079 to D-081).

> **Second lab visit 2026-11-30 to 2026-12-03**, replanned on the evening of 2026-11-30: Monday's day bed (P-B) was not printed, and the overnight bed P-N ran on the lab's Creality (wheel 2, housings and plugs at alternative values, keel body, hatch; bezel, shoes, shims, hub caps and pod lid not printed). Tuesday: P-F (frame modules) by day, then P-W overnight (wheel 1, hub caps, pod lid, bezel, shoe, shims, housings with the seat drawn at Ø16.3 and plugs at Ø16.26), collected Thursday. Every chassis print except the IMU adapter, tub-bay plate and nose cap: [visit-2026-11-30.md](visit-2026-11-30.md).

> **First lab visit 2026-11-26** (moved from the 25th: printers not free). Both tyres (lab TPU, A1), plus one PETG plate: motor carriers, bearing housings, pod seat and two alignment plugs, with bearing, motor and caster fit tests. Frame modules wait for a later visit. Plan, settings and result table: [visit-2026-11-26.md](visit-2026-11-26.md).

## Parts

Materials and colours are from the [print guide](../../../project/03-build/final/v1/printguide.md#4-colour-scheme).
Orientation, critical dimensions and settings are filled in when each part is exported.

| ID | Label in the CAD | Qty | Material, colour | Printer | Orientation | Critical | Settings | Status |
|---|---|---|---|---|---|---|---|---|
| CH-001 | `CHASSIS_FRAME_FRONT_MODULE` (deck, battery tub, front rails, crossmember, fuse bracket column) | 1 | PETG, deep slate | A1 or Guider II | Tub bottom down, as it sits (D-076); tree supports under the deck's X 17–24 ledge and the corner pockets; nothing above the deck needs support since D-128 and D-130 | J04 rail ends and inserts; tub; J13 holes; D-095 balance hole Ø5 at (52, 47.4) and four tub-plate insert pilots; D-106 nose tunnel (push a 2.5 mm rod through after printing), W03a deck slot, column tie tunnel, two deck tie lugs | | PRINTED (P-R, Gaurav Bohra Designs, received 2026-12-08: clean in the photo; fits pending). Was REPRINT (P-F print scrapped 2026-12-05: supports tore off the fuse bracket and a driver post). Re-exported 2026-12-05 (D-128 corbels under the inner driver posts; D-130 shelf off, key on the column); on P-R `chassis-frame-reprint` |
| CH-001 | `CHASSIS_FRAME_REAR_MODULE` (deck, rear rails, skid crossmember) | 1 | PETG, deep slate | A1 or Guider II | Deck top down (D-076); supports only under the four crossmember ends (194 mm²); drill the rear pin hole Ø4.1 | J04 rail ends; keel insert bores | | PRINTED (P-R, received 2026-12-08: clean in the photo; fits pending). Was REPRINT (builder, 2026-12-06). The P-F print (2026-12-01, Creality, likely its defaults: 2 walls, 15 %) looks right in photos but wasn't tested, so it is reprinted with our settings; on P-R `chassis-frame-reprint` |
| CH-001 | `AXLE_MOTOR_CARRIER_L`, `_R` (plate and cheeks, keyed; mirror images) | 2 | PETG, deep slate | A1 | Outboard plate face down; supports only under the square plate's corners (2.5 mm up) | Plate face flat (the housing seats on it); Ø7.6 pilot; 4 insert holes Ø4.0; face-screw counterbores; J04 keys and cheek faces; set-screw notch (D-071) | | FITTED (P-A 2026-11-26): the motors fit (2026-11-28; carrier tests done 2026-12-05). Seating in the frame waits for the front-module reprint |
| CH-011 | `BATTERY_TUB_BOTTOM_HATCH` | 1 | PETG, deep slate | A1 | Outer face down, no supports (D-076) | Strap slots; four screw holes | | PRINTED (P-R, received 2026-12-08); the P-N hatch was lost 2026-12-06 |
| CH-051 | `AXLE_BEARING_HOUSING_L`, `_R` (mirror images) | 2 | PETG, deep slate | A1 | Inboard face down, no supports (D-071) | Ø16 seat, tried with the real bearings; shoulder; 4 × Ø3.2 holes (close fit, D-071); key slots | 2026-11-26 P-A (no compensation): seat line-to-line, 688 tight. Reprint 2026-11-30 overnight on the lab's Creality: pairs at **X-Y hole compensation +0.02 and +0.07** (bracket); none fitted (seats 15.6–15.9, bearing 15.9), so the 2026-12-01 overnight bed carries a pair with the **seat drawn at Ø16.3** (`_SEAT16.3` STLs from `final/v1/cad/export_axle_fit_stl.py`), no compensation; sand if tight ([visit](visit-2026-11-30.md)) | FITTED (P-W Ø16.3 pair, 2026-12-05): the 688 goes in by hand with a slight rock, accepted because the cap clamps the outer rings. The P-A and P-N pairs are rejected (tight) |
| CH-089 | `AXLE_ALIGNMENT_PLUG` (a tool, `PRINT_TOOLS`; not in the robot) | 1 (print 2) | PETG, structure (Sunlu Oak) (builder 2026-11-25: no PLA taken; the 2026-11-24 PLA choice is dropped) | On the bearing housings' plate, same settings (D-072); provisional until tried in a seat that passed ([visit 2026-11-26](visit-2026-11-26.md)) | Outboard end down, no supports | Ø4.05 bore slides on the motor shaft; Ø15.96 body slides into the tuned housing seat (D-072) | 2026-11-26 plug equals the untuned seat. Reprint 2026-11-30 (Creality, overnight): +0.02 and +0.06; two with the **body drawn at Ø16.26** (`_BODY16.26` STL) on the 2026-12-01 overnight bed, to match the Ø16.3 seat; never hole compensation; must go in with no rock ([visit](visit-2026-11-30.md)) | FITTED (P-W Ø16.26, 2026-12-05): no rock in the Ø16.3 seat |
| CH-004 | `WHEEL_L_RIM_PETG` (one STL serves both sides) | 2 | PETG, slate blue | A1 | Lip side down; tree supports inside the dish under the spoke backs and hub web, PLA interface on the web | Ø10 bore; web underside flat (seats on the stub flange); Ø74 seat and 12 ribs; 6 insert holes (1.0 mm wall to the seat); two hub pegs | Structure PETG (Sunlu Oak); paint slate blue; [log #4](../../../project/04-print/filament-log.md#4-wheels-2026-11-16) | FITTED ×2 (wheel 2 P-N, wheel 1 P-W): tyre and clamp ring fit; web flat on glass (2026-12-05). One rim is missing a clocking peg: accepted |
| CH-004 | `WHEEL_L_CLAMP_RING_PETG` (both sides) | 2 | PETG, slate blue | A1 | Flat inboard face down, no supports | Clamp face flat; Ø63.4 bore on the rim spigot; screw holes | Structure PETG (Sunlu Oak); paint slate blue; [log #4](../../../project/04-print/filament-log.md#4-wheels-2026-11-16) | FITTED ×2: seated, no gap (2026-12-05) |
| CH-058 | `WHEEL_L_HUB_CAP_PETG` (both sides) | 2 | PETG, gunmetal | A1 | Underside down, no supports (D-070) | Drops onto the hub pegs without play; centre counterbore | Structure PETG (Sunlu Oak); paint gunmetal; [log #4](../../../project/04-print/filament-log.md#4-wheels-2026-11-16) | FITTED ×2 (P-W): the caps fit the hubs, but both lost the cylinder the pegs locate in; accepted, since the centre screw holds the cap (2026-12-05) |
| CH-005 | `WHEEL_L_TYRE_TPU95A_L` in its print state, `PRINT_STATES` (both sides, D-070) | 2 | TPU 95A, black | A1 (direct drive) | On a side face, axis vertical, no supports | Bore Ø73.6 and 12 slots; width 19.3; fit with the V at the top forward | Lab TPU 95A, black; [log #4](../../../project/04-print/filament-log.md#4-wheels-2026-11-16) | FITTED ×2 (lab A1, blue TPU): bore Ø73.5, width 19.2; fit on both rims |
| CH-002 | `BALL_POD_PRINTED_SEAT` | 1 | PETG, deep slate | A1 | Caster seat down (−Z), no supports (D-080) | Caster seat; Ø4 insert bores; sensor floor; Hall slot; crossmember face | | FITTED (P-A 2026-11-26): the pod lid slides on (2026-12-05); frame fit waits for the front-module reprint |
| CH-003 | `BALL_POD_SENSOR_LID` | 1 | PETG, deep slate | A1 | Front end down (+X); brim; 89 mm² support inside the hump (D-080) | Tongue; hump interior; countersink | | FITTED (P-W): fits the pod seat well (2026-12-05) |
| CH-007 | `BALL_NOSE_TOUCH_CAP` | 1 | PETG, ivory (paint) | A1 or lab Creality | Top down (+Z); 33 mm² support at the visor underside; keep finger slits free (D-080) | Snap fingers/slits; slide; magnet pocket; visor | Structure PETG (Sunlu Oak) primed and painted matte ivory (builder 2026-12-07: PETG, not ASA, because print services don't print ASA); 0.16 mm, 4 walls, 30 % gyroid, 5 top/bottom, tree support, 5 mm brim; no fuzzy skin; see [nose §1.4](../../../project/04-print/01-chassis/nose/README.md#14-filament-and-finish-2026-11-16) | PRINTED (P-R, received 2026-12-08; PETG). On P-R `chassis-frame-reprint` from 2026-12-07. The slice puts support only under the visor's top edge, none in the finger slits or the magnet pocket. Not qualified in PETG: flex-test the fingers and check the slide when fitting |
| CH-008 | `REAR_KEEL_FACETED_BODY` | 1 | PETG, taupe | A1 | Crossmember seat down (+Z); 312 mm² supports in upper cavity/end recesses (D-080) | Mounting face; insert/screw paths; sensor pocket and shoe groove | Painted taupe (panel paint) over primer; mask mating faces; see [keel §1.3](../../../project/04-print/01-chassis/keel/README.md#13-filament-and-finish-2026-11-16) | PRINTED (P-N 2026-11-30): support scars are cosmetic; clean the lump out of the sensor window. The fits wait for the shoe and bezel |
| CH-009 | `REAR_KEEL_REPLACEABLE_WEAR_SHOE` | 1 | PETG, deep slate | A1 | Sole down (−Z), no supports (D-080) | Sliding tongue; Ø1.6 pilot; sole | | PRINTED (P-R, received 2026-12-08); the P-W shoe was lost 2026-12-05 |
| CH-010 | `REAR_TCRT_BEZEL_WITH_GUARDS` | 1 | PETG, taupe | A1 | Guard lips down (−Z); 26 mm² support under bezel plate (D-080) | Contoured sensor cradles; optical window; screw/pin fits | Painted taupe (panel paint) over primer; keep paint out of the optical window and cradles; see [keel §1.3](../../../project/04-print/01-chassis/keel/README.md#13-filament-and-finish-2026-11-16) | PRINTED (P-W): matches the CAD by eye (2026-12-05); slide and screw fits pending |
| CH-068 | `REAR_TCRT_HEIGHT_SHIM_*` | 2 (print 4) | PETG, deep slate | A1 | Flat (±Z), no supports (D-080) | 1.2 ±0.05 mm thickness; two fitted preserve face Z 10 (D-079); three/four need requalification | | PRINTED ×2 (P-W): printed cleanly (2026-12-05); thickness not measured yet |
| CH-106 | `TUB_BAY_MODULE_PLATE` (D-095: carries both S18V20ALV over the tub) | 1 | PETG, deep slate | A1 | Bottom down, as it sits; no supports. The Ø6.8 × 0.6 ballast-head reliefs and the two 1.5 mm CH-103/PCB-17 card pockets (D-117, 4.0 mm BMS assumed) on the underside bridge | Four Ø3.4 fixing holes; eight Ø1.6 M2 pilots in the 2.5 mm bosses; D-106 tie lugs on both arms (tunnels open) | | PRINTED (P-W): whole, passes by eye, rough finish accepted (2026-12-05). Re-exported 2026-12-02 with a 4.0 mm BMS assumed; fit waits for the front-module reprint. Its regulator bosses are still the two S18V20ALV; **builder 2026-12-07: keep this plate as printed** and decide the U3V70A mount (D-132) later |
| CH-107 | `IMU_ADAPTER_MPU6050_CRADLE` (D-126: MPU-6050 pedestal on the J15A pilots, foam tape + one tie) | 1 | PETG, deep slate | A1 | Bottom down, as it sits; no supports. The tie groove on the bed face bridges 3.2 mm | Two Ø2.2 J15A holes; two 3.2 × 1.2 tie slots open | | PRINTED (P-W): looks good, rough finish accepted (2026-12-05). The M2 fit waits for the front-module reprint (J15A pilots in its deck). **Builder 2026-12-07: the IMU is the MPU-6050, which is in hand**; the Fab.to.Lab LSM6DSOX is not used |
| CH-114 | `MAIN_FUSE_SHELF` (D-130: the fuse bracket's shelf, off the front module) | 1 | PETG, deep slate | A1 | Flat on its underside, as installed; no supports; 0.20 mm layers give exactly 2.0 mm | 4.4 × 6.4 mm socket slides over the column's 4 × 6 mm key without forcing; holder seat (top) | | PRINTED (P-R, received 2026-12-08); fit on the column key pending |

The body's wheel-arch pods and trims are in the chassis CAD file but belong to
the body BOM, so they print with the body skins.

## Plates (proposed)

Grouped by filament, because each plate is one spool unless it uses the AMS.
The lab lays the STLs out on the plate; this list is what to ask for together.

| Plate | Parts | Filament | Notes |
|---|---|---|---|
| P01 | Front and rear frame modules | PETG deep slate | One or two plates, decided at export by their footprint |
| P02 | Motor carriers, bearing housings, alignment plug, hatch, pod seat, lid, wear shoe, shims | PETG deep slate | The plug can be any PETG colour |
| P03 | Rims and clamp rings | PETG slate blue | |
| P04 | Hub caps | PETG gunmetal | Small; can share an AMS plate with P03 |
| P05 | Keel body and TCRT bezel | PETG taupe | |
| P06 | Both tyres | TPU 95A black | Batch together per builder sequencing below; fit and grip checked during assembly |
| P07 | Touch cap | PETG, painted ivory | On the P-R reprint bed `chassis-frame-reprint` (2026-12-07; was ASA with the body skins) |

## Order

**Builder revision, 2026-11-01: minimise lab visits.** Prepare the full chassis
STL package and request the complete quantities, including both tyres. Use the
reviewed CAD nominal interfaces; unrecorded motor, bearing and insert
measurements do not hold up export or the batch request. This does not record
physical fit acceptance. The builder prioritises fewer visits and accepts the
possibility of corrective reprints.

1. Export and validate all reviewed parts, recording any unresolved geometry
   separately. The battery restraint route remains unresolved if adapting the
   proposed 20 × 2 mm strap; no wider-slot redesign is implemented or implied.
2. Submit all released parts together with quantities, materials, orientations,
   supports and critical surfaces. Use the recorded lab machines; the lab applies
   its actual machine/filament profiles. OrcaSlicer is installed on the builder's Mac.
3. Run PETG groups on available A1/Guider II machines, TPU on a separate A1,
   subject to lab allocation and supervised starts. (The touch cap was ASA on the
   X1E until 2026-12-07; it is now PETG on the reprint bed.) Do not reserve a separate visit for a first tyre
   or first housing, or gate the other parts on those checks.
4. Inspect fits while removing supports and assembling at home or during the
   scheduled visit. Obtain missing screws/inserts and fabricate the metal axle
   parts in parallel. Correct a demonstrated mismatch if one occurs; physical
   acceptance is still required before operating the assembled chassis.

## Hardware order and inserts

The [2026-11-01 order reconciliation](hardware-order.md) records the builder's actual list, shared pools and remaining items. It includes 25 bearings (four installed), 35 M3 × 4 inserts (20 installed), 15 selected slant-knurled M3 × 6 inserts plus 10 other M3 × 6 inserts (21 positions total). Both M3 × 6 listings give OD 4.4, but the other article needs qualification before sharing the reviewed positions. The builder reports motors, bearings and 1.5 mm EVA foam received on 2026-11-01; measurements remain open. The hatch straps are purchased hook-and-loop material threaded through the print, not printed themselves.

Inserts needed for one chassis:

| Article | Used in | Qty |
|---|---|---|
| M3 × 4 heat-set | Rims (CH-049, 6 per rim), motor plates (CH-054) | 20 |
| M3 × 6 heat-set, OD 4.4 (selected slant-knurled article; see order reconciliation) | J04 rail ends (CH-061), hatch bosses (CH-077), pod seat (CH-063), front pod pilots (CH-033), keel pilots (CH-067); Ø4.0 throughout | 21 |
| M2.5 × 4 heat-set, OD 3.9 (CH-080, not bought) | Driver posts on the deck, Ø3.5 pilots (D-075) | 4 |
| M4 × 8 heat-set, OD 5.9 (CH-095, not bought) | J13 body bolts in the deck, Ø5.5 pilots (D-077) | 3 |

## Before the first export

**Current sequencing:** the batch plan above supersedes the earlier staged
first-part/second-visit proposal and the earlier deferral of export planning.
ASA is assumed allowed for planning. Use the existing lab record and nominal
CAD specifications; do not add a separate measurement or proof visit before
preparing the lab package. Exact lab profiles are not stored in this repository.

- An export script, kept in `final/v1/cad` with the other droid scripts, that
  builds the chassis tree, applies the droid edits with
  `_apply_droid_cuts(tree, strict=False)` from `makad-v1.step.py`, picks each
  leaf above by label, swaps in the print state for labels in `PRINT_STATES`
  (the tyre, D-070), adds the tools in `PRINT_TOOLS` (the axle alignment
  plug, D-071), and writes its STL in print orientation to
  `04-print/01-chassis/stl/`. One STL per wheel part serves both sides; the
  carriers and housings need one each for left and right. It needs the legacy CAD runtime (cadgen 0.4.28); see the
  [final v1 README](../../../project/03-build/final/v1/README.md).
- **Frame insert pilots: fixed ([D-075](../../../project/03-build/decisions.md#d-075)).**
  The J04 rail-end and hatch-boss pilots are Ø4.0 (were Ø4.3) for the OD 4.4
  M3 × 6, the J04 ones 7 mm deep; the driver posts Ø3.5 (were Ø3.9) for the
  M2.5 × 4; the IMU gets Ø1.6 pilots. Droid edits, checked by
  `final/v1/cad/check_frame_print.py`. Check the M3 × 6 installation during assembly
  ([frame page](../../../project/04-print/01-chassis/frame/README.md)); it does not gate the module batch.
- **Nose/keel insert positions resolved (D-079).** The in-hand M3 × 6 replaces all nine
  CNC Kitchen positions (CH-033/063/067). Seat bores are through 6 mm; crossmember pilots
  7 mm. Check the pod seat insert fit during assembly; no coupons or separate visit.
- **Shims resolved (D-079).** 1.2 mm shims, sensor flat recessed 0.4 mm: two retain optical
  face Z 10. Print four, fit two; three/four lose shoe-first contact on tip-back and need
  requalification before running.
- **Nose/keel assembly acceptance:** obtain the specified M2 thread-formers; check
  fit, cable slack, sensing and floor contact during assembly. ASA is assumed
  allowed for planning. These checks do not impose a separate first-part visit;
  see the two review pages §8 for the acceptance details.
