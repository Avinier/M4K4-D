# First fabrication batch — lab handoff

Prepared 2026-11-23. **For quotation and supplier CAM/DFM review; no order has been placed.** This is a first hardware batch, not evidence of completed functional or battery-protection qualification.

**PCB-08: no hold; its last check, the received yaw servo plug against J5, passed on 2026-12-13 (D-138). PCB-12: no hold; its two checks, the yaw servo on the 3.3 V bus and the builder's ESP32-S3-Zero, passed on 2026-12-20 (D-147). PCB-10 is rev B (D-142): its left motor lines moved from GPIO37/36 to GPIO40/39 so the builder's N8R8 DevKitC fits; no hold: its last check, the DevKitC's v1.1 layout (header rows 22.86 mm apart, pin labels in order), passed on 2026-12-14 (D-143). Quote rev B only; rev A is superseded. No board in this handoff is authorized for production.** See `release-status.csv` and each board folder’s `QUOTE-ONLY.txt`. PCB-12 R7 stays off the lab assembly; the builder fits it at bring-up (D-147).

For comparative pricing only, quote **three sets**: three each of PCB-08/09/10/11/12/15, plus three PCB-17 card A and three card B. Quote setup, fabrication, two-sided SMT where required, THT soldering, consignment handling, panel engineering, separation, electrical bare-board test, inspection and delivery separately. Quantities may be adjusted after the quote; do not assume already ordered components cover three sets.

## Files to use

Each `boards/PCB-xx-revX/` directory contains its unchanged individual-board Gerber ZIP and **lab-specific** BOM, position and CPL files. Use either `lab-pos.csv` or the equivalent `lab-cpl-jlcpcb.csv`, according to the assembler's convention. Do not mix position files from different exports. `file-manifest.json` contains their SHA-256 hashes.

The individual-board coordinates are not panel coordinates. PCB-15 uses an absolute KiCad origin; the other designs use board-local origins. All are internally consistent. The supplier must transform copper, drills, mask, paste and placements together when panelizing, and provide a reannotated panel BOM/CPL and top/bottom placement preview.

**PCB-10 IMU decision:** the GPIO8/9 copper is unchanged in rev B; use GPIO8/SCL and GPIO9/SDA through the existing 33 Ω resistors at 100 kHz. Identifying the breakout's supply and pull-ups and passing N10 are acceptance after arrival since D-141; no outcome changes PCB-10 copper. See [the wiring conditions](imu-mpu6050-decision.md).

**PCB-12 exception:** its lab BOM/CPL deliberately omit U1 (builder-installed castellated module) and R7 (leave empty until the return-current measurement selects its value). The design BOM retains U1 and the draft 0 Ω R7. Do not use that unfiltered BOM for this lab assembly order. PCB-12 is not ready for servo commissioning with R7 unpopulated; the builder must complete that selection first.

## Fabrication specification

| Board / revision | Layers | Thickness | Copper | Outline | Assembly |
|---|---|---|---|---|---|
| PCB-08 B | 4 | 1.6 mm | 1 oz outer and inner | 34 × 25 mm, internal slot | Top SMT + THT J1/J3/J5 |
| PCB-09 B | 4 | 1.6 mm | 1 oz outer, 0.5 oz inner | 89 × 22.7 mm overall, stepped | Both SMT faces + J1 socket |
| PCB-10 B | 4 | 1.6 mm | 1 oz outer, 0.5 oz inner | 70 × 49.5 mm, notched | Top SMT + THT J1/JP1 |
| PCB-11 A | 2 | 0.8 mm ±10% | 1 oz outer | 5 × 5 mm | Both faces; panel |
| PCB-12 A | 2 | 0.8 mm ±10% | 1 oz outer | 30 × 43.5 mm | Top SMT, excluding U1/R7 |
| PCB-15 A | 2 | 0.8 mm ±10% | 1 oz outer | 6 × 4.6 mm | Both faces; panel |
| PCB-17 A | 2 | 0.8 mm ±10% | 1 oz outer | A: 6 × 9 mm; B: 9.5 × 10 mm | Top fuses; panel |

FR-4, lead-free processing; **ENIG requested** for flat small-component and castellated lands. Black solder mask on the shared PCB-11/15/17 panel; green acceptable on the other boards. Preserve the exported mask openings and tented vias. PCB-11 has no silkscreen. Do not add order numbers, fiducials or marking to finished small-board faces; place them on removable rails. No impedance-controlled order is requested. Preserve all finished outlines, holes and the PCB-08 slot.

The single-board DRC rules use 0.16 mm copper clearance (PCB-15: 0.15 mm), 0.2 mm minimum routed track, and 0.35 mm minimum drill. Most vias are 0.67 mm diameter; follow the Gerbers rather than resizing them. Supplier CAM must check its own mask-web, routing and separation tolerances. Route internal corners with the smallest practical tool while preserving fit; flag any change before manufacture.

## Assembly contract

- `assembly-responsibility.csv` names every fitted component and its sourcing responsibility. All passives now have exact MPNs. Stock and price are subject to the quote; no availability is claimed here. Request written approval for any substitute affecting package, rating, polarity or height.
- **PCB-09 R5/R13:** Vishay **CRCW0603100RFKEAHP**, 100 Ω ±1%, 0603, high-power HP family. Do not substitute a standard 0.1 W 0603. The existing requirement remains ≥0.25 W rated and ≥0.14 W available after thermal derating; assembled thermal performance is verified during bring-up.
- **PCB-11 LED1:** WS2812B-2020-**V6**, LCSC C52917434. Earlier variants are not approved. Observe the manufacturer's moisture/reflow handling requirements.
- **PCB-15 U1:** **DRV5055Z3QDBZR**, matching the builder's order. Do not source A3 from an old list. Same SOT-23 pad mapping: 1 VCC, 2 OUT, 3 GND. The builder has ordered **three** Z3 parts (2026-11-24, receipt unconfirmed): exactly one per fitted board, with no spare. State any attrition allowance the assembler needs for consigned SOT-23 parts in the quote.
- **PCB-09 J1 and the SN65HVD31DR transceivers (PCB-09 U1/U2, PCB-10 U2, PCB-12 U2):** builder consignment, exactly three sets' worth: 3 SSW-120-01-T-D and 12 SN65HVD31DR, in transit from Mouser India (2026-12-13), no spare. State any attrition allowance in the quote.
- **PCB-10 JP1:** Samtec **TMM-102-01-G-S**, 2 mm pitch, 0.50 mm square pins in the existing 0.8 mm holes. Supply a compatible 2 mm two-contact shunt loose; leave JP1 open in normal operation. A fitted shunt disables the watchdog and holds READY low.
- Preserve all existing DNP parts: notably PCB-09 R7/C5 and PCB-10 J12/R18/R19/R24–R27. No extra bias resistors are to be fitted for SN65HVD31DR.
- Builder installs PCB-10 U1 (the builder's genuine ESP32-S3-DevKitC-1 v1.1, N8R8; rev B fits any 3.3 V DevKitC-1 v1.1, D-142) after lab assembly; clip its tails to 1.5 mm. PCB-10 J1 retains the specified full tails. Builder installs PCB-12 U1 (Waveshare ESP32-S3-Zero SKU 25081, without headers) after reflow, then selects/fits R7 during bring-up.
- Lab fits all other BOM components, including THT connectors, and both faces of PCB-09/11/15. Consigned parts must be reconciled before scheduling. If consignment is insufficient, quote the shortfall explicitly rather than silently omitting components.
- Builder attaches all harness wires, the PCB-11/15 back-side wire pads, and PCB-17 balance wires, insulation and potting. Preserve bare wire pads with no stencil paste. The assembly drawings in `wire-pad-drawings/` control PCB-11/15 pad polarity.

## Supplier deliverables before production

1. Quote and CAM review against the supplied files and stackups.
2. Production panel tooling per `panel-brief.md`, with tab locations, tooling holes, fiducials, routing and finished-edge tolerances.
3. Reannotated panel BOM/CPL, top/bottom placement previews, and confirmation of consigned quantities and substitutions.
4. Reviewable final manufacturing files. The reference panel drawing is not production Gerber tooling and has no qualified breakaway tabs.

Functional checks (Pi/MCU boot, link communication, display/servo interface, R7 selection, Hall calibration, mechanical fit and PCB-17 fuse coordination) remain first-batch acceptance work. These checks do not by themselves identify an artwork defect. The PCB-12 hold and PCB-10's DevKitC layout check are closed (D-147, D-143); this package still authorizes no production. PCB-17 must not be connected to the battery system before its protection assessment/testing is completed.

## Reproduction

Run `python3 -B project/03-build/04-pcbs/tools/prepare_fab_handoff.py` from the repository root after any component/export update. Component selections live in the board's `design/assembly-parts.json`; PCB-09 and PCB-10's native exporters also read these manifests. This handoff does not change board revisions or copper. Refresh the independent validation after any design change.
