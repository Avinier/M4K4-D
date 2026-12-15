# 03-build TODO

| Field | Value |
|---|---|
| Status | **Open.** Started 2026-11-08 for D-093 procurement |
| Register | [BOM.csv](BOM.csv) is the parts record; this list only tracks actions. Tick a box here, then update the row's `procurement` / `received_measurements` |
| Plan | [simplification-plan.md §7](simplification-plan.md#7-levels-of-work) |

## Order

- [ ] **CH-103 / PCB-17 balance-tap fuse cards — designed ([D-117](decisions.md#d-117)).** Boards go in the D-064 batch, panelled with PCB-11/15. Order 3 × Littelfuse 0466001.NRHF + 2 spares. On receipt of the TIFPS0629: check pad corners and full height (re-place the cards and reliefs if needed). Close the [PCB-17 review gates](04-pcbs/pcb-17-balance-fuse-cards/review.md), including fault-current/clearing coordination and complete installed stack height. Then pot the cards, do the strap check at pack build, and run the clarified N5 (D-116) before connecting W02P
- [x] **CH-080 + BO-037 M2.5 × 4 brass heat-set inserts (OD 3.9, Ø3.5 pilot), 8 + spares.** Out of stock at OnlyScrews (builder, 2026-11-19). **Ordered from OnlyScrews, back in stock (builder, 2026-11-29; quantity not stated).** **Received (builder, 2026-12-08).** Still to do: measure the OD; re-size the pilots only if it is not about 3.9
- [x] **BO-065 PCB-09 standoffs, 2 (+1): Mouser India RAF M2106-2545-N, 3 ordered 2026-11-20** (M2.5 M-F nylon hex, 4.5 mm A/F; confirm the listing says 11 mm body and about 6 mm male). Hole 3 as bought; **file the hole-4 standoff's corners round to Ø ≤ 4.6** (cooler is 2.495 mm from its axis; probe 2026-11-20). OnlyScrews had no 11 mm; 12 mm is rejected (the socket half-engages)
- [x] **OnlyScrews second order (builder, 2026-11-20).** Recorded in the BOM.csv `procurement` column for HD-006/010/011/014/032/033/007, BO-048/068 and CH-034/036/055/059/095. It also covers the first order's shortfalls: M3 × 6 button head ×10 (8 short), M3 × 16 button head ×5 (1 short), M3 × 6 brass inserts ×30 (23 short; slant or plain not stated). **Lines with no BOM row (ask the builder what they are for):** M2 × 25 socket head 12.9 ×8, M3 × 50 socket head ×10, M4 × 6 button head ×5, M2.5 × 5 socket head ×10 (possibly the BO-061 horn screws), M2 × 8 countersunk SS ×10, M2 × 8 pan head ×10, M2 × 5 pan head ×5, M2 plain washers (ID 2.1, OD 5; quantity cut off in the paste). **Screws received (builder, 2026-12-08: "all screws have come").** Not yet confirmed: the M4 nut, the M4 × 8 and M3 × 6 inserts, and the washers
- [x] **Ordered elsewhere (builder, 2026-11-20; seller not named):** 6 more M2.5 washers (OD 6 preferred; HD-007/BO-068 need 16); M3 × 5 socket head ×2 (HD-003); M3 × 5 cup-point grub ×1 (HD-012); M2 × 3 heat-set inserts (HD-016, plus the inserts for HD-010/011/024); up to 4 × M3 × 8 button head; M2 × 10 screw (CH-069). **Screws and grub received (builder, 2026-12-08).** M2 × 3 inserts and washers not yet confirmed
- [x] **Thread-forming rows: decided 2026-11-20, machine screws accepted (builder):** BO-013, CH-039, CH-062, CH-069, CH-110, BO-049. They specify plastic thread-forming screws, but the M2 pan and countersunk screws ordered are machine screws. Pull-test one on a coupon at first assembly. CH-110's M2 × 5 demand (about 14) is more than the 5 ordered: use M2 × 6 spares where the thread depth allows
- [x] **Mechanical stock, ordered 2026-11-21 (builder):** 5 mm D-shaft (BO-047), 6 mm hardened rod (HD-009 + new HD-034 roll spindle), 696ZZ bearings (new HD-035), copper flat for CH-013. Cutting, flats and tapping go with the made parts (another session). D-shaft received 2026-12-05: 4.50 across the flat, so the BO-046 fixed half is cut as drawn
- [ ] **Machined parts ([04-cnc §8](../04-print/04-cnc/README.md#8-quotes-and-orders)), builder 2026-12-12.** Received: roll spindle × 1, pinion shaft × 2, pitch pin × 1 (Super Cut, ₹905); bearing caps × 2 + fixed pinion half (S.S. Wirecut, ₹6,000, **arriving Monday 2026-12-14**); 2 axle stubs and 1 roll hub collar turned, no spares (₹1,500), **their M2/M3 holes drilled and tapped Monday 2026-12-14**. On Monday: take the roll horn if it has come, to check the collar's M2 holes before drilling; the stub must not be clamped on its bearing seats or spigot. The fixed half is 1.5 mm ([D-136](decisions.md#d-136); only 1.5 mm sheet was to be had): measure 1.45–1.55, and press the peg 0.5 mm proud of its top face, not flush. Then measure every part per [04-cnc §5](../04-print/04-cnc/README.md#5-receiving-checks). **Still to buy: the Ø2 × 4 pre-wind dowel (BO-072, not ordered)**, needed to check the fixed half's peg hole and to assemble the pinion
- [ ] **BO-048 torsion spring: CAD done ([D-127](decisions.md#d-127)); ordered from MISUMI India 2026-12-09 (builder).** Part: MISUMI economy C-UA90R6-4-1 (SUS304, ID 6, wire 1.0, OD 8, 4 coils, 90° arms, right-hand), about 0.053 N·m preload; assumed from the cart list (ACCURATE T047A was the fallback and fits the same CAD, so check which arrives). The first attempt (2026-11-29) failed because MISUMI wouldn't supply one piece. The droid CAD carries the new BO-073 spring seat, the BO-056 collar cut, the sprung-half groove/lip and mirrored slot, and the BO-057 flange notch (`check_d127_yaw_spring.py` 13/13). **On receipt:** confirm right-hand, ID 6 / wire 1.0 / 4 coils; measure the free arm angle and the coil height, enter them in `final/v1/cad/d127_yaw_catalogue_spring.py` `SPRING` and re-run the check **before printing BO-046 (sprung half) and BO-073**; trim both arms to 4.8 mm from the coil axis (Dremel cut-off disc). Assemble the pre-wound unit on a D-shaft offcut (D-127). Firmware: cap yaw acceleration for tracking near 1,000°/s² (ST3215 register 41 ≈ 115)
- [ ] **CH-066 nose return springs: 2 × MISUMI C-UY3-15 ordered from MISUMI India 2026-12-09 ([D-134](decisions.md#d-134)).** On receipt: measure OD (3.0; must drop into the Ø3.3 pockets, drill a small print to Ø3.3), free length (15 ± 1.5) and rate; then the item 19 bench sweep (trip 0.4–1.2 mm, release below trip; `01-chassis/v1/research/nose-hall-board.md`)
- [ ] **BO-068 DIN 9021 M2 washers (Ø6), 8.** Clamp the INMP441 edges under the BO-013 screws. Skip if they came with the screw order
- [x] **CH-110 non-screw items:** 4 standoffs (S13V30F5 modules) and VHB foam tape. VHB foam tape ordered 2026-11-21. **Standoffs: 4 × OnlyScrews M2 × 6 F-F brass hex ordered (builder, 2026-11-29)** in place of the unobtainable M2 × 5 F-F round; CAD moved to 6 mm hex, `check_bay_tray.py` passes (boards 1 mm lower, 6.4 mm over the motor cables; nearest 0.85 mm to the frame). Same M2 × 5 top / M2 × 4 bottom screws

- [ ] **SN65HVD31DR (D-122), ordered from Mouser India 2026-11-20.** On receipt: check the HVD31 marking and SOIC-8 package, then record qty and price on CH-044/CH-084/CH-086.
- [x] **D-122 design-source regeneration (2026-11-20).** PCB-09/10/12 values and MPN tables now use SN65HVD31DR; schematics, netlists, ERC/DRC, fab BOM/position data and Gerbers regenerated. Copper, placement, connections and rev letters unchanged; [audit](04-pcbs/d122-regeneration-audit.json) passes.

## Order after the 05-harness review (part B)

- [x] CH-101 charge port: 3 × AMASS XT30 pairs + 2 × HOTA XT60F→XT30M adapters, fioparts, ordered 2026-11-21. On receipt: XT30 (not XT30U) body vs the rear-panel opening; PD60 output must be XT60 male
- [x] CH-102 balance break: hobby JST-PH 2.0 3-pin set (female with silicone leads + loose male header), one pack of 2 sets, ordered 2026-11-21 ([D-123](decisions.md#d-123); replaces JST PA, MOQ 100). On receipt: click, cavity order, measure the mated pair with soldered tails, refit the CAD envelope and run `check_balance_channel.py`
- [x] CH-102 rear balance port: 7 × 2S JST-XH balance extension leads, 20 cm (XHP-3 end kept) + 3 × AB buckle 2S protectors, fioparts, ordered 2026-11-21
- [x] HN-004 JST GH pre-crimped cables: **one 70-pc pack, 300 mm, ordered and received 2026-12-08** (Anubis RC, 28AWG silicone double-ended, GH-compatible, no housings; about ₹500; the 2026-11-21 "ordered" entry was wrong): 56 of 70 wires used per `final/v1/cad/harness-cut-list.csv` (see BOM HN-004). On receipt: wire ≥ 290 mm end to end, pin click and latch on a genuine JST header
- [x] **HN-004 GH housings: ordered from Mouser India (builder, 2026-12-08); not received.** Part numbers and quantities were not reported. On receipt, count them against the list below, which includes a 3-way the 2026-11-21 record lacked. List (fitted + 1 spare each): GHR-02V-S 3 (W41, PCB-12 J2), -03V-S 2 (PCB-12 J3), -04V-S 4 (W30, W31, W36), -05V-S 2 (W34), -06V-S 9 (W24 ×2, W25 ×2, W32, W33, J6 lead, J8-10), -07V-S 2 (PCB-12 J1), -08V-S 2 (W29), -10V-S 2 (W26). GH-compatible housings must take the Anubis contacts; test one click + latch on a board header first
- [x] HN-006 tub pair: WAGO 221-415 ordered 2026-11-21 ([D-113](decisions.md#d-113)); qty not reported (3 advised). **Received (builder, 2026-12-08)**; count not reported
- [ ] HN-006 rear splices (charge ±, switched star ±, shared 5 V ±), [D-124](decisions.md#d-124): soldered inline splices under two layers of plain 2:1 heat-shrink with collars and ties (**no adhesive, D-124 amended 2026-12-08**); make one practice splice and measure its OD against the CAD envelopes (charge Ø6.5, shared 5 V Ø5.0) before building. **Star sleeve ordered 2026-11-21: WOER HST 10 mm (2:1, no adhesive), builder's choice instead of 9.5 mm 3:1 adhesive**: it is the star splices' outer layer over a 6 mm 2:1 inner
- [x] CH-099 shunt: Littelfuse WPC2512QLR004FWR 4 mΩ 3 W, ordered 2026-11-21 ([D-112](decisions.md#d-112))
- [ ] XT30 pairs for `J-PK`, `J-BAT`, `J-CHASSIS` ([D-144](decisions.md#d-144), 2026-12-15; replaced the Micro-Fit+ pairs of D-123 after element14 India cancelled the 223794-0201 plug housings and the 215953-0041 male terminals stayed out of stock): 2 F + 3 M from the fioparts CH-101 lot (not yet arrived) + 1 AMASS XT30U female + 1 spare male added to a Robu cart 2026-12-15 (HN-002). Female on the live side. Ask element14 to cancel the 215759-1002 receptacles and 206460-0041 females if not shipped. J6 rear break: JST-XH 5S extension lead cut in half, Robu ₹88, ordered 2026-12-15 (HN-012).
- [x] Micro-Fit 3.0 housings and terminals for J8-1, J8-9, J10-1, motor and S18 pairs and the J6 break, ordered 2026-11-21 ([D-123](decisions.md#d-123)): 3 × 43025-0600, 7 × 43645-0200, 6 × 43640-0201, 2 × 43645-0600, 2 × 43640-0601, 30 × 43030-0007, 15 × 43031-0007, 20 × 43030-0010, 15 × 43031-0010. **Received (builder, 2026-12-08)**; not yet counted against these lines. Still to do: measure W47 silicone AWG26 OD (≤1.27 mm for 43030-0010)
- [x] Crimp tools: **not buying** (Molex 213309-4400 ≈ ₹60k, builder 2026-11-21). Crimp the ordered Micro-Fit+/3.0 contacts later at a Lamington Road harness shop (or the lab's tool) during the harness build; pull-test per 05-harness §9 (HN-008/HN-009)
- [ ] AWG16 UL1061 red/black wire (splices settled: WAGO tub D-113, soldered rear D-124); — HN-007 wire, heat-shrink and sleeve reported ordered 2026-11-21, but **never placed** (builder 2026-12-07: not in the Lamington Road, fioparts or Robu orders). Buy locally: [lamington-road-shopping.md](05-harness/lamington-road-shopping.md) §2. Heat-shrink: 164-piece 2:1 kit (1.0–14 mm) **ordered from Robu 2026-12-08, ₹239**; no 3:1 adhesive (D-124 amended). **2026-12-08 (builder): AWG18 "I think done"** (seller, colours, lengths and whether it is in hand not stated: confirm). **AWG22 "from fioparts"**: taken to be the HD-021 silicone order (22AWG red 1 m + black 1 m, 2026-11-20), which covers the head power pair plus both motor leads; receipt not confirmed. Still open: thin-wall AWG16 for the Micro-Fit+ runs and thin AWG20 for W13/W17
- [ ] **D-132 power modules (2026-12-07):** ~~order **1 × Pololu #2572 S18V20ALV** for the head 6.3 V rail~~ **ordered from Fab.to.Lab 2026-12-08** (ALV option, ₹3,026.70; order total ₹4,691.98); on receipt check the label says ALV and set 6.3 V before connecting servos. Yaw rail is the in-hand **U3V70A** (CH-116): set 11.1 V in bench Lesson 3, measure its two hole positions, then draw its CH-106 mount (VHB, adapter or reprint) in final/v1, re-run `check_bay_tub.py` and change `M3_POLOLU_2572` (7.5 g) to 3.9 g in `check_d095_mass.py`
- [ ] **Lamington Road trip** ([05-harness/lamington-road-shopping.md](05-harness/lamington-road-shopping.md)): ~~AWG16 thin-wall teflon OD ≤ 2.0 mm~~ (not needed since D-144: the AWG16 runs end in soldered XT30s), HN-010 right-angle USB-C cable, cable clips, VHB, 9.5 mm heat-shrink, M2.5 × 4 inserts, BO-065 and CH-110 standoffs. **2026-11-24 (builder): AWG16 red + black 2 m each and the right-angle USB-C cable bought**; the wire is normal PVC, so it covers the solder-only runs only; still open: thin-wall AWG16 (OD ≤ 2.0 mm) for the Micro-Fit+ crimped runs, ~1 m red + 1 m black. **M2.5 × 4 inserts and CH-110 standoffs ordered from OnlyScrews, BO-048 spring from MISUMI, instead (2026-11-29)**
- [ ] Sample each connector first: confirm mate/key, pull-test three per wire/contact combination ([05-harness §9](05-harness/README.md#9-open-and-acceptance))

## D-123 CAD changes (droid edits in `final/v1/cad`)

- [ ] **PH balance break envelope.** When the PH set arrives, measure the mated pair with the soldered W02B tails (L × W × H) and the lead OD. Replace `M12_JST_PA_3P_BALANCE_BREAK_MATED_PAIR` in `makad-v1.step.py` (DROID_CUTS area, PA comment near line 845) with a `M12_JST_PH_3P_BALANCE_BREAK_MATED_PAIR` of the measured size; update its mass row in `check_d095_mass.py` (was 0.5 g E) and the name in every check that matches it: `check_balance_channel.py`, `check_chassis_harness.py` (W02P/W02B patterns), `check_bay_rear.py`, `check_bay_tray.py`, `check_bay_tub.py`. Run `check_balance_channel.py`; if it fails, re-turn the pair in the 13.5 mm channel before touching the walls
- [ ] **J-BAT gender label.** D-123 puts the receptacle on J-BAT's chassis half. Rename `J_BAT_MICROFIT_PLUS_1X2_RECEPTACLE_HALF` (body side) to the plug half and the chassis side to the receptacle in `makad-v1.step.py`, `body_harness_endpoints.py` and the chassis harness labels; geometry unchanged. J-PK (pack half receptacle) and J-CHASSIS (body half receptacle) already match; confirm while editing
- [ ] Rebuild `makad-v1.step` after both edits; run `check_balance_channel.py`, `check_chassis_harness.py`, `check_d106_harness.py` and the three `check_bay_*.py` rather than the full check_layout

## On receipt (ordered 2026-11-08)

- [ ] Record seller, price and exact article in `BOM.csv` for CH-021, CH-096–CH-100, CH-104, CH-105, CH-109, CH-110, BO-007, BO-013, BO-016, BO-066, BO-067. **CH-104 received 2026-12-08** (builder); its article still needs recording
- [ ] CH-099 INA226: record the received shunt marking, resistance, power rating, trace layout and I²C address. **Do not install an R010/≥1 W board in the full switched-bus path.** Screen a lower-value shunt/module (5 mΩ ≥2 W is a candidate, not selected), measure current peaks with an independent current probe, then choose the value with range and thermal margin and calibrate against a meter. An R010 board may be used only on an isolated, current-limited bench load below its measured limits
- [ ] CH-100: note whether the ISDT PD60 or a fallback charger arrived; set LiPo 4.20 V/cell, never LiHV
- [ ] BO-016 adapter: BIS CRS number on the label and a 15 V PDO
- [ ] Measure outlines of M6 (CH-099), M8 (BO-007) and M9 (BO-066) and compare with the D-095 UNMEASURED envelopes
- [ ] CH-039 (old 2 × M2 × 5 IMU screw row): check whether CH-110 covers it, then retire or order
- [ ] D-121 M2 pan heads (HD-006/010/011/032): heads ≤ Ø4.0 × 1.6 and machine thread; HD-032 horn hub ≤ Ø9.6; taller HD-006 heads clear beside the ear slots; cut 3–4 of the M2 × 6 pan heads to 3.0 ± 0.1 mm for HD-010 (nut on while cutting; no M2 × 3 sold locally)

## Feetech release order (moved from the retired feetech-migration-status.md, 2026-10-07)

Bench protocol: [03-head/v1/feetech-bench-protocol.md](03-head/v1/feetech-bench-protocol.md). Some steps may already be closed by D-048/D-049/D-095; tick them against `decisions.md`.

- [ ] Verify the provisional yaw packaging against the received ST3215-HS
- [ ] Complete the cradle, BO-056 hub, compute tray and PCB-09 source integration
- [ ] Redesign the head mounts/horns against the received STS3045M horn, coupler and thread fits
- [ ] Solve the head mass/axes and verify all mechanical clearances
- [ ] Regenerate body/chassis stability and §11.3/P07
- [ ] Run B1–B6, then freeze the electrical/firmware thresholds from those results
- [ ] Add the yaw servo to the AR-61 mic noise test (gate 3.10)

## D-107 physical integration (current)

- [ ] **HD-028 HDMI plug vs the Ø18 liner (2026-11-20).** No slim HDMI-A cable surveyed publishes a plug that clears Ø18: Kramer C-HM/HM/PICO is 16 × 8 mm (17.9 mm diagonal, 0.05 mm spare) and Lindy CROMO Slim is 19 × 7 mm. The fdealz 50 cm 2-pack being bought is a bench/measurement cable (flat). On receipt, measure plug W × T and boot; if the diagonal is over about 17.3 mm, design split inserts for the bare Ø21 bore ([d107-corrections.md](final/v1/d107-corrections.md)). Buy a round thin 0.5 m A–A cable for the neck before the motion tests
- [x] **Camera chain ordered 2026-11-20:** B0091 pack of 2 (HD-023), 150 mm 15-pin FFC (HD-026), Arducam B0210 (HD-027), 50 cm HDMI (HD-028), W47 silicone wire (HD-021). Seller/price still to record on receipt

CAD/electrical implementation is recorded in [d107-execution.md](final/v1/d107-execution.md). Before release: receive and measure the slim HDMI plugs, B0091 adapters, GH/Micro-Fit housings and gauge-compatible contacts; verify all cavity and servo pin orders; identify D1 power inlet (K3) and PCB11 LED driver (K2); run C0–C4 camera gates, head-link/servo-bus/rail checks, strain-relief pull checks and first-hour wear inspection. The moved servo-wire anchor has at least1.54mm nominal screw clearance in the CAD sweep; verify actual wire dress before motion. Weigh printed parts and the cable; confirm tipping. No board, cable or print has been ordered by this work.

Whole STEP topology follow-up: both unchanged wheel-arch pods are valid in source but fail STEP round trip; the purchased ST3215-HS case has an already-documented invalid solid. D107 geometry passes. Evidence: [full validity](final/v1/cad/d107-assembly-validity.json), [independent reproduction](final/v1/cad/d107-unchanged-topology.json). Resolve before treating the whole robot as a clean fabrication solid set.


D1072026-11-14 corrections are implemented; fabrication stays HOLD: buy/measure HDMI before closed inserts, verify two150mm static FPCs/contact dress, tape clamp to6.8±0.05mm, confirm >=35µm finished inner copper with fab, qualify solid PETG support roots and100N first-print proof. Weigh actual cable/robot and validate tipping: original-register all10g-in-head sensitivity gives2.38%, below3% buffer, though moving-frame sensitivity gives3.47%. Retain camera C0–C4, N2(b) temperature/voltage, first-motion/wear and existing contact/driver/inlet gates. [Record](final/v1/d107-corrections.md).

Camera chain review: [verification](final/v1/d107-camera-verification.md) fails3/5 additional checks. Correct the head HDMI plug approach, replace the head's five ribbon slabs with a credible continuous cable, and dress the body ribbon's65.035mm surplus before camera release. The jacket-stripped HDMI section has no manufacturer qualification; bench-test the received cable through motion before printing or ordering closed inserts.

## Body print release (D-129, 2026-12-05)

The review is in [02-body/v1/print-release-review.md](02-body/v1/print-release-review.md); the A1 projects are in 04-print/02-body.

- [x] **Builder: choose whether the body prints wait for parts, or print from the nominal CAD as the chassis batch did.** 2026-12-05: nominal-CAD exception for all five plates, S1 and B3 included ([04-print/workflow.md](../04-print/workflow.md#body-batch-exception--2026-12-05))
- [ ] On receipt, measure ~~the 6810 bearing (BO-044)~~ (done 2026-12-08: 50 × 65 × 7, NSK 6810ZZ, matches the CAD) and the ST3215-HS (BO-043) and its horn. Then redraw BO-056's horn-screw counterbores (Ø3.6 fits neither an M2 nor an M2.5 socket head, and breaks the hub wall) and re-check the frame's yaw-servo cradle (0.2–0.6 mm walls round the mount screws)
- [ ] Measure the speaker in hand (BO-001) against the BO-020 cup, and the enclosure fan (BO-040) against the frame web and shell grille
- [ ] Order the BO-018 mushroom button (the rear panel and BO-024 bezel fit it), and the M3 screws and inserts listed in the review §4
- [ ] Harness: nudge the D-109 route boxes T2_M5_TO_S5 and T2_W10_FROM_M4 off the M2 × 6 hex standoffs under the tray (`check_d109_routes` 98/100 since the 2026-11-29 standoff change)
- [ ] **PETG plates B1–B3 printed, received 2026-12-14** ([receipt](../04-print/02-body/receipt-2026-12-14.md)). Clean up first: clear the PCB-08 board slot (one lip by the USB relief looks torn) and the camera-ribbon passage on the frame; sand the neck gear's tooth-root ring flat (the pinion runs 0.6 mm above it). Then weigh the parts, try the bearing, pinion shaft, M4 nut, inserts, Pi and DevKitC fits, and run the D-107 100 N proofs. Printed by Gaurav Bohra Designs from body_a1_petg.3mf as sent, ₹1,442

## D-109 body harness (current)

CAD Levels 0–6 done ([review](05-harness/body-design-review.md)). Remaining:

- [x] Service sweeps (10/13): tray, panel, body lift and PCB-08 pass
- [x] Shell lift: W27 shell-dressed (16/16, service 13/13)
- [ ] Shell mock-up: adhesive cable clips on PETG and W27 dress. Since the 2026-12-05 body exception the shell prints first, so do it, and the four-mic overlay bench test, on the first printed shell
- [x] Body wires vs head harness, HDMI and camera FPC (31/31)
- [x] Tie lugs: none qualify; frame runs tie to each other/module cradles, shell runs use adhesive clips
- [x] J10-1 lead exit: the J101 box is its own lead reserve
- [ ] 2-way header at the button buffer for the W40 mushroom lead
- [x] Adhesive cable clips for the shell-dressed W27: 20 ordered 2026-11-21
- [x] Order samples: Molex C-Grid III 2×3 latching headers/housings ×4 + spares, 2-way speaker inline pair (the Micro-Fit 3.0 1×6 J6 pair and AWG26–30 contacts were ordered 2026-11-21, D-123) — ordered 2026-11-21: 6 × 90142-0006 housings + 30 × 28–26 AWG C-Grid III female terminals; speaker and W40 breaks are 2 × 43645-0200 + 2 × 43640-0201 (HN-003). Hub-side mating header PN still to confirm on receipt
- [ ] Weigh the built harness; re-run `MAKAD_D109_MASS=1 check_d107_mass.py`; keep copper ballast until steel shows ≥ 3 %
- [x] Rebuild `makad-v1.step` (inspection)
- [x] Rebuild the presentation STEP

