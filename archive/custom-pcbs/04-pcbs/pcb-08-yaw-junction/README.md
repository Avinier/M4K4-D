# PCB-08 — Yaw junction, rev B (D-107)

The stationary body junction for W47: three power pairs pass from J8-1 to J8-9; the C0 head link and servo bus leave on J8-10. The B0091 camera link bypasses this board. Rev A and its FFC fab package are historical and must not be ordered.

| Stage | State / evidence |
|---|---|
| Design | Rev B electrical draft: [design](design/), Nightly ERC 0 errors/0 warnings; exported pin audit 12/12 and W47/PCB-12 audit 5/5; DRC 0 errors, 0 unconnected, 0 parity differences, six explained library-copy warnings |
| Procure | **No pre-order gate left ([D-138](../../decisions.md#d-138)):** the received ST3215-HS plug passed the J5 check on 2026-12-13. Order with the D-064 batch; supplier DFM is part of the quote. The bench and fit checks below are acceptance after arrival, not order gates |
| Integrate | Rev B STEP selected by final/v1/cad/pcb_integration.py. Body/plug/mount checks: `check_d107_body.py`; whole-robot check: `check_pcb_integration.py`. First real board and mount fit remain open |

## Frozen interfaces

KiCad reference designators differ from harness names. Use marked contact numbers, never visual left-to-right guesses.

| KiCad | Harness | Part / pin order |
|---|---|---|
| J1 | J8-1 input | Molex 43045-0621 Micro-Fit 3.0 2×3 RA: 1 +6V3_HEAD_PR, 2 +5V_C2, 3 +5V_DISPLAY, 4 GND_HEAD, 5 GND_C2, 6 GND_DISPLAY |
| J3 | J8-9 W47 power | Same header and **same numbered map as J1**; mouth +X, opposed to J1's −X mouth |
| J2 | J8-4 W24 | JST BM06B-GHS-TBT GH6: 1 LINK_GND, 2 C0TX+, 3 C0TX−, 4 C2TX−, 5 C2TX+, 6 isolated |
| J4 | J8-10 W47 signals | GH6: 1 GND_SIG, 2 C0TX+, 3 C0TX−, 4 C2TX−, 5 C2TX+, 6 SERVO_DATA |
| J5 | J8-8 yaw | Molex 22-03-5035 / 5267-03A: 1 GND_SIG, 2 +11V1_YAW, 3 SERVO_DATA; match received Feetech lead |
| J6 | W17 solder pads | 1 +11V1_YAW, 2 GND_SIG; strain relieve before pads |
| R1 | current-limited reference | 100 Ω 0805, Panasonic ERJP06J101V (0.5 W nominal), LINK_GND to GND_SIG; common-mode/current checks remain required |

The three power returns stay separate on PCB-08. GND_SIG includes the yaw return, so the accepted W24/yaw loop and its ground-current/common-mode checks from D-100 remain. PCB-12 joins its local grounds through R1/R7/R10; W47 J8-9.4 and J8-10.6 branch to PCB-12 J2 in the head. Only three conductors cross the roll joint.

## Envelope and routing amendment

The six real connector courtyards do not fit the proposed 32×21 mm core. Rev B is **34×25×1.6 mm**, world X−22…12, Y−46…−21, Z112…113.6. The old FFC extension to X20 is removed. All parts are on the top. Placement is read back from the saved board, and the populated STEP is checked against the Pi's real face bounds and the complete edited body.

Rev B uses **four layers; nominal 1 oz (35 µm) inner foil, IPC-6012 Class 2 preferred**. Nominal foil is not a promise of 35 µm finished copper. The audit includes 35, 24.9, 17.5 and 11.4 µm calculation scenarios; these are sensitivity cases, not a certification of any fab's stack-up. The previous special written ≥35 µm finished-copper gate is removed.

Dedicated solid +6V3_HEAD_PR and GND_HEAD fills on In1/In2 carry the head rail; **no routed traces remain on either inner layer**. C2/display power is on F.Cu/B.Cu with **1.5 mm trunks and four audited 1.0 mm connector-gap sections** (3.5, 2.8, 6.5 and 6.0 mm long). The fixed 3 mm pin pitch and 1.5 mm pads leave no clearance for a 1.5 mm track between adjacent pads, so these are explicit exceptions to review §4.4, not a claim of uniform 1.5 mm width. Power layer changes use 1.0/0.5 mm vias. RS-422 retains nested 0.2 mm lanes with eight 0.67/0.35 mm vias to cross the power routes without cutting the inner fills. Yaw remains 1.5 mm throughout; its return changes faces through two power vias. Both Micro-Fit clip areas on both outer faces remain enforced keepouts.

The [power audit](design/power-copper-audit.json) estimates **25.7 mΩ C2 and 35.8 mΩ display loop resistance** at 60 °C using 24.9 µm outer copper and a stated 20 µm via-plating scenario. Contacts and solder are excluded; these are not current/temperature ratings. Display current K3 and loaded terminal-voltage checks remain required. The audit rejects inner traces, unauthorised narrow sections, undersized power vias and broken wide yaw-return paths. [Four-layer copper plots](design/routing-review/) record the final layout.

[Power copper audit](design/power-copper-audit.json) solves the actual filled copper on a 0.1 mm resistor grid. At 24.9 µm/60 °C, the head loop estimate is 16.5 mV and 39.6 mW at 2.4 A. C2/display trace-loop estimates are approximately 41.5/41.8 mΩ, excluding contacts, barrels and solder. N2(b) retains the loaded terminal-voltage check. This is not a thermal qualification.

PCB-08 seats in a droid-owned edge cradle, with a removable front keeper and one M2×4 screw. It does not gain unreviewed mounting holes. The corrected cradle has a broad9.6×17.5mm web, deep beams and second upper tie into the frame. The first actual solid-root PETG print must pass100N connector-direction proof without cracking or permanent set; the hand screen is not a strength certification. Remove plugs and keeper before board removal; the CAD assembly check owns the removal path.

The six DRC warnings are `lib_footprint_mismatch` on J2/J4/J5/R1/TP1/TP2: their board copies deliberately put silk/reference graphics on Fab (and use the recorded model copies). The [pad audit](design/footprint-pad-audit.json) confirms all nine footprint land patterns match their libraries. No clearance or connection violation is waived. The rounded 3.5 × 1.5 mm slot centred at KiCad (100.05,143.75) anchors a 2.5 mm W17 cable tie around the rear edge; it is not a mounting hole. Dress W17 from J6 toward the tie before it leaves the board; confirm tie-head and wire clearance with received parts. The cradle has a local solder-fillet relief and its check includes 1.4 mm radius, 1.5 mm deep stub envelopes. J6 is bare copper; KiCad's named wire model is absent and is not required to represent a populated component.

## Reproduce

Use the project Python for generators and KiCad **10.99 Nightly** for all electrical outputs. The documented headless kfile workflow is used; no autorouter.

```sh
rtk proxy .venv/bin/python project/03-build/04-pcbs/pcb-08-yaw-junction/design/build_schematic.py
rtk proxy .venv/bin/python project/03-build/04-pcbs/pcb-08-yaw-junction/design/layout_pcb08.py
rtk proxy .venv/bin/python project/03-build/04-pcbs/pcb-08-yaw-junction/design/export_revB.py
rtk proxy .venv/bin/python project/03-build/04-pcbs/pcb-08-yaw-junction/design/audit_netlist.py
rtk proxy .venv/bin/python project/03-build/04-pcbs/pcb-08-yaw-junction/design/audit_w47.py
```

ERC is run separately with `kicad-cli sch erc --severity-all`. The export script refuses electrical errors, then exports the netlist, schematic PDF, STEP, Gerbers, drill, BOM and placements. All fab coordinates use the same bottom-left origin, world(−22,−46). Review [fab/revB](fab/revB/README.md); [fab/revA](fab/revA/README.md) remains the superseded record.

## Before ordering ([D-138](../../decisions.md#d-138))

- **J5 against the received yaw servo: PASSED 2026-12-13.** The supplied 5264-3P cable latches into both sockets on the servo case. Held with the latch toward you and the open cavities down, its wires read white, red, black left to right (data, power, ground). Seen from J5's ramp side, pin 1 GND_SIG is on the right, so the copper stays as it is. Feetech's documents number this plug in opposite directions; go by the latch, not a pin number.
- **In the quote:** the supplier's DFM and stack-up review (four layers, 1 oz, IPC-6012 Class 2 preferred), as in [fab/revB](fab/revB/README.md).

PCB-12's open items (K2, K3, R7) don't change PCB-08's copper: PCB-08 passes the same nets through whatever PCB-12 decides. R1 is a fitted 0805, so its value can still change at assembly.

## After arrival (acceptance, not order gates)

- Harness side: genuine Micro-Fit contacts for **AWG22 and AWG26** in the J8-9 plug (a 20–24 AWG contact must not be assumed suitable for AWG26); the received pre-crimped GH leads (HN-004) on J2/J4. Both lots are in hand.
- Trim conductive THT tails to ≤1.5 mm below the board and recheck clearance. Check the purchased AWG20 in J6's 1.15 mm holes.
- Confirm the printed cradle, keeper and body strain relief; connector mating and head removal with the received housings, through the Ø18 liner.
- N2(b): terminal voltage under the 2.4 A head allowance and low pack; review M2's 6.3 V setpoint after removing the ribbon loss. Retain minimum terminal target 5.23 V.
- Measure W24 ground current at yaw stall, common-mode voltage with simultaneous display/servo load, and bus edges at J8-8.
- Camera C0–C4 and first-hour wear checks are in [the D-107 plan](../../head-umbilical-plan.md); they cannot be closed by CAD.

## Assembly amendments — 2026-11-18

Solder J2, J4 and R1 before the Micro-Fit headers. Use the printed harness names, pin-1 marks and J6 polarity labels. Solid head-rail pad connections require adequate soldering heat. Check J4 plug access, the purchased AWG20 conductor in J6, and the cable-tie dress on the received boards (acceptance after arrival since [D-138](../../decisions.md#d-138); they were order gates until 2026-12-13). PCB-12 R7 is PCB-12's gate, not PCB-08's.

## Review closeout — 2026-11-21

R1 now uses 100 Ω to limit W24 ground-loop current, following the review recommendation; this changes neither the power-return nets nor PCB-12 R1/R7/R10. It is not galvanic isolation. Verify offset, dissipation and bus margins using B05 in the [hardware acceptance record](../fable5p2-hardware-acceptance.md). TP1/TP2 are now Ø1.5 mm standard-library probe pads; TP2 is at (110,144.8), moved 0.2 mm inward. The optional bulk-cap footprint was considered and not selected without installed-volume and transient requirements. [All review dispositions](../fable5p2-closeout.md) distinguish implemented work, deliberate deviations and physical gates.
