# To-do list of 03-build, as it was on 31 December 2026

> **Archived 2026-12-31.** The to-do list as it stood before the cleanup, with its finished items: rewritten. Now: [to-do list](../../project/03-build/TODO.md).

| Field | Value |
|---|---|
| Status | **Open.** Started 2026-11-08 for D-093 procurement |
| Register | [BOM.csv](../../project/03-build/BOM.csv) is the parts record; this list only tracks actions. Tick a box here, then update the row's `procurement` / `received_measurements` |
| Plan | [simplification-plan.md §7](simplification-plan.md#7-levels-of-work) |

**Chassis, what's left to finish it (2026-12-23):** [01-chassis/v1/chassis-todo.md](../../project/03-build/01-chassis/v1/chassis-todo.md)

**Assembly audit (2026-12-27):** [final/v1/assembly-path-audit.md](../../project/03-build/final/v1/assembly-path-audit.md): build order, seven traps, metal parts to test now. The builder's answers (28 Dec): hub redrawn ([D-152](../../project/03-build/decisions.md#d-152)), head fit test ready to print ([04-print/03-head](../../project/04-print/03-head/README.md)), balance bar left for later, phase 7 page corrected.

**Home-build audit, closed 2026-12-31 ([D-157](../../project/03-build/decisions.md#d-157), [D-158](../../project/03-build/decisions.md#d-158)):** [home-build-audit.md](../../project/03-build/home-build-audit.md): every live part can be made or joined at home; one small shop job is left (pinion shaft).
- [x] **No custom circuit boards** (builder, 2026-12-31, [D-157](../../project/03-build/decisions.md#d-157)). Design, CAD, parts list and wiring guide updated the same day: [04-hand-wired](../../project/03-build/04-hand-wired/README.md)
- [ ] **Order the hand-wired parts** ([list](../../project/03-build/04-hand-wired/README.md#10-to-buy), about ₹750): six Relimate pairs with wires on both halves, 2 dot boards, MAX485 DIP-8, yellow 3 mm LED, one 40-pack of 40 cm jumper wires, camera ribbon 0.5 m + 2 straight HDMI plugs, 3 × M2×4 grub screws
- [ ] **Test 5, camera ribbon on the desk** ([04-hand-wired §7](../../project/03-build/04-hand-wired/README.md#7-tests-in-this-order)): when the camera, both adapter boards, the ribbon and a microSD card are here. No neck part of the head prints before it passes
- [ ] **Pinion shaft:** send one spare 60 mm D-shaft to Super Cut; the message is in [D-158](../../project/03-build/decisions.md#d-158). Not urgent: needed when the yaw stage goes together
- [ ] **Send Gaurav the new `body_a1_asa.3mf`** (rebuilt 31 Dec), not an older copy: plain rear panel, wider microphone notches
- [x] The rest of the audit in CAD, BOM and docs (2026-12-31): no rear joints, no charge ports, camera ribbon and neck wall, mic jumper wires, yaw booster on its posts, screws and pins uncut, wheel weights instead of the bar
- [ ] **Test 1:** all three servos on one line from the Mac, adapter on 3V3, 7.0 V (everything in hand)
- [ ] **Test 2:** the same from the ESP32 with one 1 kΩ resistor, no adapter (everything in hand). Claude: write the program
- [ ] Test 3 (freeze the program, motors must stop) and test 4 (Pi link and sound with the motors running; needs a microSD card): [04-hand-wired §7](../../project/03-build/04-hand-wired/README.md#7-tests-in-this-order)
- [ ] When the dot board and plugs arrive: measure them against the CAD sizes in `final/v1/cad/d157_no_custom_boards.py`

## Order

- [ ] **Fasteners and inserts for the whole robot: 297 pieces, listed in [fastener-count.md](../../project/03-build/fastener-count.md) (2026-12-17).** Counted from the CAD and BOM against the builder's in-hand list (only two orders were ever placed: OnlyScrews 29 Oct and 29 Nov). The biggest lines: 55 × M2 × 3 inserts (OD 3.6, head), 34 × M2 × 6 pan heads, 22 × M3 × 6 inserts, 18 × M2 × 5 and 17 × M2 × 4 pan heads, 16 × M3 × 6 button heads. For the chassis build now: 6 × M4 × 8 inserts (phase 1), the M2 × 6 pan heads (IMU, wear shoe), 7 × M3 × 30 socket heads (keel), 9 × M3 × 3 grubs and 5 × M3 × 10 (phase 6). Check the four items flagged in that file before buying them.
- [ ] **Battery ([D-155](../../project/03-build/decisions.md#d-155), [D-156](../../project/03-build/decisions.md#d-156)).** Holder and 5 A slow-blow glass fuses ordered (builder, 2026-12-30), not received; not needed for the first drive. USB-C to C cable in hand; no charging bag (builder). Steps, tests and fitting: [Battery guide](https://claude.ai/artifact/S5SxjYwu9TENKFtit7YoHK)
- [ ] **When the holder arrives:** guide step A3, five measurements. They release or change the battery tray CH-118 (HOLD, 3.1 mm per squeezed contact)
- [ ] **Full-robot fuse and holder:** choose after the first drive shows the current
- [x] ~~CH-103 / PCB-17 balance-tap fuse cards~~, dropped by [D-155](../../project/03-build/decisions.md#d-155). Was: **designed ([D-117](../../project/03-build/decisions.md#d-117)).** Boards go in the D-064 batch, panelled with PCB-11/15. Order 3 × Littelfuse 0466001.NRHF + 2 spares. On receipt of the TIFPS0629: check pad corners and full height (re-place the cards and reliefs if needed). Close the [PCB-17 review gates](../custom-pcbs/04-pcbs/pcb-17-balance-fuse-cards/review.md), including fault-current/clearing coordination and complete installed stack height. Then pot the cards, do the strap check at pack build, and run the clarified N5 (D-116) before connecting W02P
- [x] **CH-080 + BO-037 M2.5 × 4 brass heat-set inserts (OD 3.9, Ø3.5 pilot), 8 + spares.** Out of stock at OnlyScrews (builder, 2026-11-19). **Ordered from OnlyScrews, back in stock (builder, 2026-11-29; quantity not stated).** **Received (builder, 2026-12-08).** Still to do: measure the OD; re-size the pilots only if it is not about 3.9
- [x] ~~BO-065 Pi standoffs~~ (3 ordered 2026-11-20): not needed, [D-157](../../project/03-build/decisions.md#d-157). Spares
- [ ] **~~OnlyScrews second order (builder, 2026-11-20)~~: never ordered (builder, 2026-12-17).** The cart paste was recorded as an order; nothing from it is in hand. Its BOM rows now say NOT IN HAND, and [fastener-count.md](../../project/03-build/fastener-count.md) replaces it. Original note: Recorded in the BOM.csv `procurement` column for HD-006/010/011/014/032/033/007, BO-048/068 and CH-034/036/055/059/095. It also covers the first order's shortfalls: M3 × 6 button head ×10 (8 short), M3 × 16 button head ×5 (1 short), M3 × 6 brass inserts ×30 (23 short; slant or plain not stated). **Lines with no BOM row (ask the builder what they are for):** M2 × 25 socket head 12.9 ×8, M3 × 50 socket head ×10, M4 × 6 button head ×5, M2.5 × 5 socket head ×10 (possibly the BO-061 horn screws), M2 × 8 countersunk SS ×10, M2 × 8 pan head ×10, M2 × 5 pan head ×5, M2 plain washers (ID 2.1, OD 5; quantity cut off in the paste). **Screws received (builder, 2026-12-08: "all screws have come").** Not yet confirmed: the M4 nut, the M4 × 8 and M3 × 6 inserts, and the washers
- [ ] **Ordered elsewhere (builder, 2026-11-20; seller not named): not on the builder's 2026-12-17 in-hand list, so counted as not in hand in [fastener-count.md](../../project/03-build/fastener-count.md).** Original note: 6 more M2.5 washers (OD 6 preferred; HD-007/BO-068 need 16); M3 × 5 socket head ×2 (HD-003); M3 × 5 cup-point grub ×1 (HD-012); M2 × 3 heat-set inserts (HD-016, plus the inserts for HD-010/011/024); up to 4 × M3 × 8 button head; M2 × 10 screw (CH-069). **Screws and grub received (builder, 2026-12-08).** M2 × 3 inserts and washers not yet confirmed
- [x] **Thread-forming rows: decided 2026-11-20, machine screws accepted (builder):** BO-013, CH-039, CH-062, CH-069, CH-110, BO-049. They specify plastic thread-forming screws, but the M2 pan and countersunk screws ordered are machine screws. Pull-test one on a coupon at first assembly. CH-110's M2 × 5 demand (about 14) is more than the 5 ordered: use M2 × 6 spares where the thread depth allows
- [x] **Mechanical stock, ordered 2026-11-21 (builder):** 5 mm D-shaft (BO-047), 6 mm hardened rod (HD-009 + new HD-034 roll spindle), 696ZZ bearings (new HD-035), copper flat for CH-013. Cutting, flats and tapping go with the made parts (another session). D-shaft received 2026-12-05: 4.50 across the flat, so the BO-046 fixed half is cut as drawn
- [ ] **Machined parts ([04-cnc §8](../../project/04-print/04-cnc/README.md#8-quotes-and-orders)), builder 2026-12-12.** Received: roll spindle × 1, pinion shaft × 2, pitch pin × 1 (Super Cut, ₹905); bearing caps × 2 + fixed pinion half (S.S. Wirecut, ₹6,000, **arriving Monday 2026-12-14**); 2 axle stubs and 1 roll hub collar turned, no spares (₹1,500), **their M2/M3 holes drilled and tapped Monday 2026-12-14**. On Monday: take the roll horn if it has come, to check the collar's M2 holes before drilling; the stub must not be clamped on its bearing seats or spigot. The fixed half is 1.5 mm ([D-136](../../project/03-build/decisions.md#d-136); only 1.5 mm sheet was to be had): measure 1.45–1.55, and press the peg 0.5 mm proud of its top face, not flush. Then measure every part per [04-cnc §5](../../project/04-print/04-cnc/README.md#5-receiving-checks). **Still to buy: the Ø2 × 4 pre-wind dowel (BO-072, not ordered)**, needed to check the fixed half's peg hole and to assemble the pinion
- [ ] **BO-048 torsion spring: CAD done ([D-127](../../project/03-build/decisions.md#d-127)); ordered from MISUMI India 2026-12-09 (builder).** Part: MISUMI economy C-UA90R6-4-1 (SUS304, ID 6, wire 1.0, OD 8, 4 coils, 90° arms, right-hand), about 0.053 N·m preload; assumed from the cart list (ACCURATE T047A was the fallback and fits the same CAD, so check which arrives). The first attempt (2026-11-29) failed because MISUMI wouldn't supply one piece. The droid CAD carries the new BO-073 spring seat, the BO-056 collar cut, the sprung-half groove/lip and mirrored slot, and the BO-057 flange notch (`check_d127_yaw_spring.py` 13/13). **On receipt:** confirm right-hand, ID 6 / wire 1.0 / 4 coils; measure the free arm angle and the coil height, enter them in `final/v1/cad/d127_yaw_catalogue_spring.py` `SPRING` and re-run the check **before printing BO-046 (sprung half) and BO-073**; trim both arms to 4.8 mm from the coil axis (Dremel cut-off disc). Assemble the pre-wound unit on a D-shaft offcut (D-127). Firmware: cap yaw acceleration for tracking near 1,000°/s² (ST3215 register 41 ≈ 115)
- [ ] **CH-066 nose return springs: 2 × MISUMI C-UY3-15 ordered from MISUMI India 2026-12-09 ([D-134](../../project/03-build/decisions.md#d-134)).** On receipt: measure OD (3.0; must drop into the Ø3.3 pockets, drill a small print to Ø3.3), free length (15 ± 1.5) and rate; then the item 19 bench sweep (trip 0.4–1.2 mm, release below trip; `01-chassis/v1/research/nose-hall-board.md`)
- [ ] **BO-068 DIN 9021 M2 washers (Ø6), 8.** Clamp the INMP441 edges under the BO-013 screws. Skip if they came with the screw order
- [x] **CH-110 non-screw items:** 4 standoffs (S13V30F5 modules) and VHB foam tape. VHB foam tape ordered 2026-11-21. **Standoffs: 4 × OnlyScrews M2 × 6 F-F brass hex ordered (builder, 2026-11-29)** in place of the unobtainable M2 × 5 F-F round; CAD moved to 6 mm hex, `check_bay_tray.py` passes (boards 1 mm lower, 6.4 mm over the motor cables; nearest 0.85 mm to the frame). Same M2 × 5 top / M2 × 4 bottom screws

- [x] ~~SN65HVD31DR, TPS3436 and the Samtec Pi sockets~~ (Mouser, ordered 2026-11): spares since [D-157](../../project/03-build/decisions.md#d-157). Just note that they arrived
- [x] ~~Board design files~~: archived, [D-157](../../project/03-build/decisions.md#d-157)

## Order after the 05-harness review (part B)

- [x] CH-101 charge port (**dropped by [D-158](../../project/03-build/decisions.md#d-158)**; the pairs are used for the power plugs, the adapters go with the charger): 3 × AMASS XT30 pairs + 2 × HOTA XT60F→XT30M adapters, fioparts, ordered 2026-11-21. On receipt: XT30 (not XT30U) body vs the rear-panel opening; PD60 output must be XT60 male
- [x] CH-102 balance break: hobby JST-PH 2.0 3-pin set (female with silicone leads + loose male header), one pack of 2 sets, ordered 2026-11-21 ([D-123](../../project/03-build/decisions.md#d-123); replaces JST PA, MOQ 100). On receipt: click, cavity order, measure the mated pair with soldered tails, refit the CAD envelope and run `check_balance_channel.py`
- [x] CH-102 rear balance port: 7 × 2S JST-XH balance extension leads, 20 cm (XHP-3 end kept) + 3 × AB buckle 2S protectors, fioparts, ordered 2026-11-21
- [x] HN-004 JST GH pre-crimped cables: **one 70-pc pack, 300 mm, ordered and received 2026-12-08** (Anubis RC, 28AWG silicone double-ended, GH-compatible, no housings; about ₹500; the 2026-11-21 "ordered" entry was wrong): 56 of 70 wires used per `final/v1/cad/harness-cut-list.csv` (see BOM HN-004). On receipt: wire ≥ 290 mm end to end, pin click and latch on a genuine JST header
- [x] ~~HN-004 GH housings~~ (Mouser, 2026-12-08): no GH socket is left, [D-157](../../project/03-build/decisions.md#d-157). Spares
- [x] HN-006 tub pair: WAGO 221-415 ordered 2026-11-21 ([D-113](../../project/03-build/decisions.md#d-113)); qty not reported (3 advised). **Received (builder, 2026-12-08)**; count not reported
- [x] ~~HN-006 rear splices~~: gone, [D-158](../../project/03-build/decisions.md#d-158). Every rear wire solders into its own hole on the power switch or the shared 5 V regulator ([table](../../project/03-build/04-hand-wired/README.md#5a-rear-power-no-joints)). The star sleeve is a spare
- [x] ~~CH-099 shunt~~ (ordered 2026-11-21): not used, [D-157](../../project/03-build/decisions.md#d-157). Spare
- [ ] XT30 pairs for `J-PK`, `J-BAT`, `J-CHASSIS` ([D-144](../../project/03-build/decisions.md#d-144), 2026-12-15; replaced the Micro-Fit+ pairs of D-123 after element14 India cancelled the 223794-0201 plug housings and the 215953-0041 male terminals stayed out of stock): 2 F + 3 M from the fioparts CH-101 lot (not yet arrived) + 1 AMASS XT30U female + 1 spare male added to a Robu cart 2026-12-15 (HN-002). Female on the live side. Ask element14 to cancel the 215759-1002 receptacles and 206460-0041 females if not shipped. J6 rear break: JST-XH 5S extension lead cut in half, Robu ₹88, ordered 2026-12-15 (HN-012).
- [x] ~~Micro-Fit 3.0 housings and terminals~~ (received 2026-12-08): not used, [D-157](../../project/03-build/decisions.md#d-157). Every plug that was Micro-Fit is now half of a 2S balance lead or gone with its board
- [x] Crimping: **none left on the robot** ([D-157](../../project/03-build/decisions.md#d-157)). No tool, no shop
- [ ] AWG16 UL1061 red/black wire (joints: WAGO at the tub, D-113; none at the rear since [D-158](../../project/03-build/decisions.md#d-158)); — HN-007 wire, heat-shrink and sleeve reported ordered 2026-11-21, but **never placed** (builder 2026-12-07: not in the Lamington Road, fioparts or Robu orders). Buy locally: [lamington-road-shopping.md](harness/lamington-road-shopping.md) §2. Heat-shrink: 164-piece 2:1 kit (1.0–14 mm) **ordered from Robu 2026-12-08, ₹239**; no 3:1 adhesive (D-124 amended). **2026-12-08 (builder): AWG18 "I think done"** (seller, colours, lengths and whether it is in hand not stated: confirm). **AWG22 "from fioparts"**: taken to be the HD-021 silicone order (22AWG red 1 m + black 1 m, 2026-11-20), which covers the head power pair plus both motor leads; receipt not confirmed. Still open: thin-wall AWG16 for the Micro-Fit+ runs and thin AWG20 for W13/W17
- [ ] **D-132 power modules (2026-12-07):** ~~order **1 × Pololu #2572 S18V20ALV** for the head 6.3 V rail~~ **ordered from Fab.to.Lab 2026-12-08** (ALV option, ₹3,026.70; order total ₹4,691.98); on receipt check the label says ALV and set 6.3 V before connecting servos. Yaw rail is the in-hand **U3V70A** (CH-116): set 11.1 V in bench Lesson 3, measure its two hole positions, then draw its CH-106 mount (VHB, adapter or reprint) in final/v1, re-run `check_bay_tub.py` and change `M3_POLOLU_2572` (7.5 g) to 3.9 g in `check_d095_mass.py`
- [ ] **Lamington Road trip** ([05-harness/lamington-road-shopping.md](harness/lamington-road-shopping.md)): ~~AWG16 thin-wall teflon OD ≤ 2.0 mm~~ (not needed since D-144: the AWG16 runs end in soldered XT30s), HN-010 right-angle USB-C cable, cable clips, VHB, 9.5 mm heat-shrink, M2.5 × 4 inserts, BO-065 and CH-110 standoffs. **2026-11-24 (builder): AWG16 red + black 2 m each and the right-angle USB-C cable bought**; the wire is normal PVC, so it covers the solder-only runs only; still open: thin-wall AWG16 (OD ≤ 2.0 mm) for the Micro-Fit+ crimped runs, ~1 m red + 1 m black. **M2.5 × 4 inserts and CH-110 standoffs ordered from OnlyScrews, BO-048 spring from MISUMI, instead (2026-11-29)**
- [ ] Sample each connector first: confirm mate/key, pull-test three per wire/contact combination ([05-harness §9](../../project/03-build/05-harness/README.md#9-open-and-acceptance))

## D-123 CAD changes (droid edits in `final/v1/cad`)

- [x] ~~PH balance break envelope~~: no break ([D-156](../../project/03-build/decisions.md#d-156))
- [ ] **J-BAT gender label.** D-123 puts the receptacle on J-BAT's chassis half. Rename `J_BAT_MICROFIT_PLUS_1X2_RECEPTACLE_HALF` (body side) to the plug half and the chassis side to the receptacle in `makad-v1.step.py`, `body_harness_endpoints.py` and the chassis harness labels; geometry unchanged. J-PK (pack half receptacle) and J-CHASSIS (body half receptacle) already match; confirm while editing
- [ ] Rebuild `makad-v1.step` after both edits; run `check_balance_channel.py`, `check_chassis_harness.py`, `check_d106_harness.py` and the three `check_bay_*.py` rather than the full check_layout

## On receipt (ordered 2026-11-08)

- [ ] Record seller, price and exact article in `BOM.csv` for CH-021, CH-096–CH-100, CH-104, CH-105, CH-109, CH-110, BO-007, BO-013, BO-016, BO-066, BO-067. **CH-104 received 2026-12-08** (builder); its article still needs recording
- [x] ~~CH-099 INA226~~: not used, [D-157](../../project/03-build/decisions.md#d-157). The ESP32 reads battery voltage. Spare when it arrives
- [x] CH-100: ISDT PD60 in hand (2026-12-30); set LiPo 4.20 V/cell, never LiHV
- [ ] BO-016 adapter: BIS CRS number on the label and a 15 V PDO
- [ ] Measure outlines of M8 (BO-007) and M9 (BO-066) and compare with the D-095 UNMEASURED envelopes
- [ ] CH-039 (old 2 × M2 × 5 IMU screw row): check whether CH-110 covers it, then retire or order
- [ ] D-121 M2 pan heads (HD-006/010/011/032): heads ≤ Ø4.0 × 1.6 and machine thread; HD-032 horn hub ≤ Ø9.6; taller HD-006 heads clear beside the ear slots. Nothing is cut (D-158)

## Feetech release order (moved from the retired feetech-migration-status.md, 2026-10-07)

Bench protocol: [03-head/v1/feetech-bench-protocol.md](head/feetech-bench-protocol.md). Some steps may already be closed by D-048/D-049/D-095; tick them against `decisions.md`.

- [ ] Verify the provisional yaw packaging against the received ST3215-HS
- [ ] Complete the cradle, BO-056 hub and compute tray
- [ ] Redesign the head mounts/horns against the received STS3045M horn, coupler and thread fits
- [ ] Solve the head mass/axes and verify all mechanical clearances
- [ ] Regenerate body/chassis stability and §11.3/P07
- [ ] Run B1–B6, then freeze the electrical/firmware thresholds from those results
- [ ] Add the yaw servo to the AR-61 mic noise test (gate 3.10)

## D-107 physical integration (current)

- [x] ~~HD-028 HDMI plug vs the Ø18 liner~~: no plug passes the neck any more, only a flat ribbon ([D-158](../../project/03-build/decisions.md#d-158)); test 5 above
- [x] **Camera chain ordered 2026-11-20:** B0091 pack of 2 (HD-023), 150 mm 15-pin FFC (HD-026), Arducam B0210 (HD-027), 50 cm HDMI (HD-028), W47 silicone wire (HD-021). Seller/price still to record on receipt

CAD/electrical implementation is recorded in [d107-execution.md](head/d107-execution.md). Before release: receive and measure the slim HDMI plugs, B0091 adapters, the neck plugs; verify the servo pin order; identify the display's power and RS-485 sockets; run C0–C4 camera gates, head-link/servo-bus/rail checks, strain-relief pull checks and first-hour wear inspection. The moved servo-wire anchor has at least1.54mm nominal screw clearance in the CAD sweep; verify actual wire dress before motion. Weigh printed parts and the cable; confirm tipping. No board, cable or print has been ordered by this work.

Whole STEP topology follow-up: both unchanged wheel-arch pods are valid in source but fail STEP round trip; the purchased ST3215-HS case has an already-documented invalid solid. D107 geometry passes. Evidence: [full validity](../../project/03-build/final/v1/cad/d107-assembly-validity.json), [independent reproduction](../../project/03-build/final/v1/cad/d107-unchanged-topology.json). Resolve before treating the whole robot as a clean fabrication solid set.


D1072026-11-14 corrections are implemented; fabrication stays HOLD: buy/measure HDMI before closed inserts, verify two150mm static FPCs/contact dress, tape clamp to6.8±0.05mm, qualify solid PETG support roots and100N first-print proof. Weigh actual cable/robot and validate tipping: original-register all10g-in-head sensitivity gives2.38%, below3% buffer, though moving-frame sensitivity gives3.47%. Retain camera C0–C4, N2(b) temperature/voltage, first-motion/wear and existing contact/driver/inlet gates. [Record](head/d107-corrections.md).

Camera chain review: [verification](head/d107-camera-verification.md) fails3/5 additional checks. Correct the head HDMI plug approach, replace the head's five ribbon slabs with a credible continuous cable, and dress the body ribbon's65.035mm surplus before camera release. The jacket-stripped HDMI section has no manufacturer qualification; bench-test the received cable through motion before printing or ordering closed inserts.

## Body print release (D-129, 2026-12-05)

The review is in [02-body/v1/print-release-review.md](body/print-release-review.md); the A1 projects are in 04-print/02-body.

- [x] **Builder: choose whether the body prints wait for parts, or print from the nominal CAD as the chassis batch did.** 2026-12-05: nominal-CAD exception for all five plates, S1 and B3 included ([04-print/workflow.md](../../project/04-print/workflow.md#body-batch-exception--2026-12-05))
- [ ] On receipt, measure ~~the 6810 bearing (BO-044)~~ (done 2026-12-08: 50 × 65 × 7, NSK 6810ZZ, matches the CAD) and the ST3215-HS (BO-043) and its horn. ~~Then redraw BO-056's horn-screw counterbores~~ (done, [D-152](../../project/03-build/decisions.md#d-152)) and re-check the frame's yaw-servo cradle (0.2–0.6 mm walls round the mount screws)
- [ ] Measure the speaker in hand (BO-001) against the BO-020 cup, and the enclosure fan (BO-040) against the frame web and shell grille
- [ ] Order the BO-018 mushroom button (the rear panel and BO-024 bezel fit it), and the M3 screws and inserts listed in the review §4
- [x] Harness: route boxes T2_M5_TO_S5 and T2_W10_FROM_M4 moved off the standoffs under the tray (2026-12-31)
- [ ] **PETG plates B1–B3 printed, received 2026-12-14** ([receipt](../../project/04-print/02-body/receipt-2026-12-14.md)). Clean up first: clear the neck shelf's slot, where the plastic card goes (one lip by the USB relief looks torn) and the camera-ribbon passage on the frame; sand the neck gear's tooth-root ring flat (the pinion runs 0.6 mm above it). Then weigh the parts, try the bearing, pinion shaft, M4 nut, inserts, Pi and DevKitC fits, and run the D-107 100 N proofs. Printed by Gaurav Bohra Designs from body_a1_petg.3mf as sent, ₹1,442

## D-109 body harness (current)

CAD Levels 0–6 done ([review](harness/body-design-review.md)). Remaining:

- [x] Service sweeps: tray, panel and body lift pass
- [x] Shell lift: W27 shell-dressed (16/16, service 13/13)
- [ ] Shell mock-up: adhesive cable clips on PETG and W27 dress. Since the 2026-12-05 body exception the shell prints first, so do it, and the four-mic overlay bench test, on the first printed shell
- [x] Body wires vs head harness, HDMI and camera FPC (31/31)
- [x] Tie lugs: none qualify; frame runs tie to each other/module cradles, shell runs use adhesive clips
- [x] ~~2-way header at the button buffer~~: no buffer and no plug ([D-157](../../project/03-build/decisions.md#d-157)); the red button's wires end in its own screw terminals
- [x] Adhesive cable clips for the shell-dressed W27: 20 ordered 2026-11-21
- [x] Order samples: Molex C-Grid III 2×3 latching headers/housings ×4 + spares, 2-way speaker inline pair (the Micro-Fit 3.0 1×6 J6 pair and AWG26–30 contacts were ordered 2026-11-21, D-123) — ordered 2026-11-21: 6 × 90142-0006 housings + 30 × 28–26 AWG C-Grid III female terminals; speaker and W40 breaks are 2 × 43645-0200 + 2 × 43640-0201 (HN-003). Hub-side mating header PN still to confirm on receipt
- [ ] Weigh the built harness and re-run `MAKAD_D109_MASS=1 check_d107_mass.py`; the tip test decides about the balance weights (CH-013)
- [x] Rebuild `makad-v1.step` (inspection)
- [x] Rebuild the presentation STEP

