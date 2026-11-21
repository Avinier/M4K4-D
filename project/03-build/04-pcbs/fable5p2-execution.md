# Fable 5.2 review execution — updated 2026-11-21

Work proceeds in review order. Physical checks are not represented as completed by file changes. See the [action-by-action closeout](fable5p2-closeout.md) for every recommendation and the [hardware acceptance record](fable5p2-hardware-acceptance.md) for the tests deferred by the builder until parts arrive.

## PCB-08

Selected option B (fixed sockets) for the existing service interface. Schematic pin maps and connector placements are unchanged.

- [x] Yaw pair rerouted away from Micro-Fit clips; real two-face rule areas added to the source footprint and both board instances.
- [x] Servo test branch moved clear of J3's clip; edge-limit ground route replaced by an interior route.
- [x] Harness names, J6 polarity, pin-1 marks, test-point names and board revision printed at 1 mm / 0.16 mm.
- [x] Four nested RS-422 lanes preserved. The final outer-power reroute requires eight signal vias again; this supersedes the interim all-top routing. Both inner layers now contain fills only.
- [x] W17 tie anchor: one 3.5 × 1.5 mm rounded slot behind J3, revised after visual inspection found the initial hole pair too close to its body. Cradle ledge locally relieved beneath J6; explicit solder/stub envelopes added to the check.
- [x] Nominal 1 oz copper preference replaces the ≥35 µm finished-copper gate; 24.9/17.5/11.4 µm sensitivity cases recorded.
- [x] §4.4 outer-layer reroute implemented, with an explicit width deviation: 1.5 mm trunks and four 1.0 mm connector-gap sections (3.5/2.8/6.5/6.0 mm). No routed traces remain on In1/In2. Calculated loops including the stated via scenario: C2 25.7 mΩ, display 35.8 mΩ at 24.9 µm / 60 °C. This is not a uniformly 1.5 mm layout; display current K3 remains a hardware gate.
- [x] Stale connector/workflow text and assembly order corrected; MII panel note added.
- [x] Fresh ERC: 0 violations. Parity DRC: 0 errors, 0 unconnected, 0 parity, six existing library-copy warnings.
- [x] Netlist 12/12, W47 5/5, pad patterns 9/9 and power-copper audits pass. Gerbers, drill, BOM, CPL, schematic PDF and STEP regenerated.
- [x] Cradle/source check: 33/33, including solder clearance, PCB-10 insertion clearance, camera ribbon and PCB-08 removal. Support/retention screens: 10/10; the slotted beam screen is 8.78 MPa against a 10 MPa assumed allowable. Printed proof loads remain required.
- [x] Final PCB-08 STEP visual review and geometry validation (38 occurrences, zero failures).
- [x] Both whole-robot STEPs rebuilt after the final cradle correction.
- [x] Final exported inspection STEP integration passes all six boards (SHA-256 `06717b5f4f2c90403dec86b8e7dc270bceb1adcdbb93059ff46893221db35266`). The separate PCB-10 installation sweep also passes.
- [ ] Received J4 access, AWG20 fit, tie dress, head ground-current/bus checks, and other physical release gates.

CAD brief: modify the existing final/v1 cradle in world millimetres, keeping the board at Z112. Cut X −10.5…−1.9, Y −46.2…−42.5, Z109.5…112.1 for J6 solder stubs. Check two 1.4 mm radius, 1.5 mm deep envelopes at (−8.5,−44) and (−3.9,−44), retain one valid frame solid, and recheck whole-robot clearance. These solder envelopes are conservative design assumptions, not measurements of received joints.

## PCB-09

- [x] Added R13 100 Ω in service 3V3 and R14/R15 220 Ω in SDA/SCL; Pi-side pull-ups retained. R13 procurement requires ≥0.25 W nominal and ≥0.14 W after enclosure-temperature derating (0.109 W nominal ground-short dissipation).
- [x] GPIO16/26 software I²C retained to preserve the agreed pin map.
- [x] Socket pads reduced to 1.5 mm around unchanged 1.0 mm drills; 0.25 mm nominal annular ring.
- [x] R7 DNP in schematic/layout/BOM/CPL; C5 remains DNP. Functional harness, rail, TP and service labels added (TP1/TP2 net legend on the back).
- [x] ERC 0; netlist audit PASS, 124 connected pins; DRC 0 violations / 0 unconnected / 0 parity. Fabrication outputs and STEP regenerated and visually reviewed.
- [x] Regenerated-STEP fit 8/8 and mount 7/7.
- [ ] Received button-buffer topology and Pi/socket/firmware checks remain physical release gates.

## PCB-12 / PCB-11

- [x] Documented conditional D1 J6 pin 1 3V3 / pin 2 GND / pin 3 GPIO6 ownership of the status LED from the manufacturer's schematic. No PCB-12 LED wire is added.
- [x] Documented Type_C1 VBUS/GND as the display-power candidate; J5 battery VBAT is not a 5 V input. See [head wiring record](head-review-wiring.md).
- [x] Calculated return sharing including R1/R10 and contact/length sensitivity; [script](tools/head_return_screen.py) and [results](head-return-screen.json) retained. R7 = 0 Ω yields about 0.75–0.99 A in the screened thin reference branch. This is not a measurement or a released resistor selection.
- [x] Removed obsolete active FFC/PCB-14 assembly instructions in favour of W47; added a mirrored two-face PCB-11 [wire-pad key](pcb-11-status-led/wire-pad-assembly.png).
- [x] Fresh PCB-11/12 netlists and ERC: zero violations; PCB-12 netlist audit 13/13; W47 5/5. Fresh parity DRC: PCB-12 0/0/0, PCB-11 two library-copy warnings only; PCB-15 four library-copy warnings only, no errors.
- [ ] K2/K3 received-board, LED firmware/supply and display current/cavity checks; measured R7 current and bus levels. Leave PCB-12 R7 unchanged until those measurements.

## PCB-10

- [x] J12/J10-12 DNP in schematic and layout; removed from the assembly BOM/CPL. Internal READY, R42/R43 and motor-present pull-down retained.
- [x] Added harness names, TP nets and power polarity; moved the clipped J1 outline to Fab. Back legends identify the crowded connectors and board revision.
- [x] DRC: zero electrical errors, unconnected or parity issues; 57 existing library-copy warnings, no silk warnings. ERC: zero violations.
- [x] Regenerated Gerbers/drills, BOM (29 rows / 65 parts), position/CPL, schematic PDF, netlist and STEP. Raw KiCad STEP includes optional/DNP models; final integration filters them from board DNP flags.
- [x] Corrected active M5/W11 source and retired connector instructions.
- [ ] N8 D1-only loaded-voltage and USB-service/back-feed test. Purchased W11 SS34 and its CAD envelope remain until it passes; no unverified diode deletion.
- [x] D-106 motor-plug/harness recheck: 134/134 pass.
- [x] Repaired the newly found PCB-10 installation obstruction at the PCB-08 rear beam. Fresh fit passes **7/7**, including the 2.5 mm approach and slide. DevKitC-to-cradle clearance at the required insertion pose is **0.313 mm**. Actual wire bends and printed/received part tolerances remain physical checks.

## PCB-15

- [x] Added [front/back wire-pad assembly key](pcb-15-nose-hall/wire-pad-assembly.png), solder-before-seating and strain-relief instructions; W34 pad-to-J10-8 mapping documented.
- [ ] Bought wire diameter, pad wetting/pull, received sensor identity and final nose seating need physical checks.
- [x] Fresh PCB-15 ERC: zero violations; parity DRC has no errors/unconnected/parity issues (four library-copy warnings).

## Release status

**Not ready to order as a completed review.** PCB-08 §4.4 is implemented with the documented connector-width exceptions; the remaining checklist items require hardware evidence. PCB-10’s installation obstruction is corrected and verified in CAD. K2/K3, R7 current/servo-bus checks, W11 N8 and received-wire checks require hardware evidence. No physical test has been marked complete from a file or CAD check.

## Review artifacts

CAD geometry validation passes for the changed PCB-08/09/10 STEPs (`cad/review-refs.json` and `cad/review-validate.json` under each board). Snapshots: [PCB-08](pcb-08-yaw-junction/cad/review-slot-verified_20261119T151927Z.png), [PCB-09](pcb-09-c0-link-adapter/cad/review-fixed_20261119T061101Z.png), [PCB-10 raw STEP including DNP options](pcb-10-c3-carrier/cad/review-fixed_20261119T152502Z.png).

Live CAD Viewer: [PCB-08](http://127.0.0.1:3245/Users/avinier/robotics/makad/project/03-build?file=04-pcbs/pcb-08-yaw-junction/cad/pcb-08-yaw-junction-revB.step), [PCB-09](http://127.0.0.1:3245/Users/avinier/robotics/makad/project/03-build?file=04-pcbs/pcb-09-c0-link-adapter/cad/pcb-09-c0-link-adapter-revB.step), [PCB-10](http://127.0.0.1:3245/Users/avinier/robotics/makad/project/03-build?file=04-pcbs/pcb-10-c3-carrier/cad/pcb-10-c3-carrier-revA.step), [inspection assembly](http://127.0.0.1:3245/Users/avinier/robotics/makad/project/03-build?file=final/v1/cad/makad-v1.step.py), [presentation assembly](http://127.0.0.1:3245/Users/avinier/robotics/makad/project/03-build?file=final/v1/cad/makad-v1-presentation.step.py).

[Rebuilt inspection-assembly snapshot](../final/v1/cad/snapshots/pcb-review-assembly-final_20261120T154700Z.png). The view confirms assembly presence/placement; electrical routing and installation sweeps are checked separately.

[Rebuilt presentation-assembly snapshot](../final/v1/cad/snapshots/pcb-review-presentation-final_20261120T154806Z.png).

**PCB-10 installation repair verified:** move the PCB-08 rear beam inward to Y −46…−42.8 and widen it to 3.2 × 10 mm. Move the hanger's outer face to Y −46.5 (9.6 × 17.5 mm nominal section). Relieve the rear seat/lip at X −16.8…−8.8, Y −48.6…−46.5, Z101.7…114.8 for the USB housing. Add the FFC passage at X31…38.5, Y−46.1…−42.65, Z108.6…110, retaining a 2 mm roof and 6.6 mm lower web. Board locations are unchanged. Measured nominal insertion clearance is 0.313 mm; camera-ribbon clearance is 0.294 mm, with zero overlap. The complete frame remains one valid solid; PCB-08 capture and removal still pass.

The [cradle review generator](../final/v1/cad/pcb08-cradle-review.step.py) is an inspection subset of the integral frame, **not a separately printable part**. Whole-assembly CLI geometry inspection hit an obsolete imported-STEP cache; its stale report is discarded. Validation relies on the changed-board checks, the fresh cradle geometry check, the one-solid frame check and the hash-bound exported-assembly integration check.

Cradle inspection: one valid solid, 70.4 × 30 × 33.2 mm bounds; STEP hash `89979b2939edde1b4f478bb22b1c0d74899f3cbfdf5aee7c04ef89103a47bbe3`. [Cradle snapshot](../final/v1/cad/snapshots/pcb-review-cradle-final_20261120T154700Z.png) · [live cradle inspection](http://127.0.0.1:3245/Users/avinier/robotics/makad/project/03-build?file=final/v1/cad/pcb08-cradle-review.step.py).

**D-122 regeneration (2026-11-20):** PCB-09 U1/U2, PCB-10 U2 and PCB-12 U2 now use SN65HVD31DR in schematic values, manifests and export MPN sources. Regenerated schematic PDFs, netlists and fabrication outputs. All three ERCs have zero messages; PCB-09/12 DRCs are clean, PCB-10 retains 57 existing library-footprint warnings only. All netlist connections and PCB bytes (apart from value strings) match the pre-change baseline. Four VCC pins remain 3.3 V; PCB-10 R18/R19 remain DNP. Mechanical STEP geometry is unchanged. [Audit](d122-regeneration-audit.json). The subsequent PCB-08 routing work is recorded below.

**PCB-08 outer routing (2026-11-21):** promoted the hand-routed layout after the production `.kicad_dru` check (not just the scratch defaults): zero errors/unconnected/parity, six unchanged library-copy warnings. Fresh ERC and all four electrical/pad audits pass; fabrication files, schematic PDF and STEP regenerated. The four permitted pin-gap necks are enforced by the power audit. [Copper plots](pcb-08-yaw-junction/design/routing-review/) and [new STEP snapshot](pcb-08-yaw-junction/cad/review-outer-routing_20261121T071228Z.png) reviewed. [Fresh CAD comparison](pcb-08-yaw-junction/cad/outer-routing-geometry-comparison.json) finds identical component geometry and placements to the STEP used in the prior whole-robot integration check; only two imported colours differ. The mechanical STEP export does not include routed copper/vias, so no whole-robot geometry change is implied by this copper-only revision.

Fresh post-routing `check_d107_body.py` (2026-11-21): **33/33 PASS**, including the connector pull and 52-pose PCB-08 removal sweep. Fresh imported board geometry validation: **38 occurrences, zero failures**. Remaining unchecked items in this execution record require received parts, firmware/bench observations or printed proof loads; no physical result has been inferred from CAD.

**Final design dispositions (2026-11-21):** PCB-08 R1 changed to 100 Ω / ERJP06J101V; TP1/TP2 enlarged to Ø1.5 mm and TP2 shifted 0.2 mm inward. PCB-09 two unconstrained HEAD_TX bay sections widened to 0.2 mm; tightly spaced base/audio/SCL sections retained after a wider-track DRC trial failed. Optional hardware-I²C remapping and yaw bulk-cap footprint explicitly considered and not selected; the reasons and all width/via/clearance deviations are in the closeout matrix. Builder reports hardware is not yet available and requested the prepared A01–A08/B01–B11 acceptance checklist; every physical test remains NOT RUN.

Closeout verification: PCB-08 ERC zero messages, DRC zero errors/unconnected/parity with six library-copy warnings; netlist **13/13** (32 connected pins), W47 **5/5**, pads **9/9**, power audit PASS. PCB-09 DRC **0/0/0**, 124-pin netlist audit PASS. Final BOM/position checks confirm PCB-08 R1=100 Ω / ERJP06J101V and all four D-122 SN65HVD31DR parts. CAD components/transforms remain identical; fresh validation **38 occurrences / zero failures**. [Closeout audit](fable5p2-closeout-audit.json), [latest snapshot](pcb-08-yaw-junction/cad/review-closeout_20261121T142504Z.png).
