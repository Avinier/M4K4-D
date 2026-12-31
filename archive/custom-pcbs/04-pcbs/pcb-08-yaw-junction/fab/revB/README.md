# PCB-08 rev B — draft fabrication package

**No pre-order gate left ([D-138](../../../../decisions.md#d-138)):** the received ST3215-HS plug passed the J5 check on 2026-12-13; order with the D-064 batch. Supplier DFM/stack-up review is part of the quote; bench and fit checks are acceptance after arrival. See the [board record](../../README.md#before-ordering-d-138).

- Board34×25mm, 1.6mm, **four layers**, **nominal 1 oz (35 µm) inner foil, IPC-6012 Class 2 preferred** (finished copper is not specified as ≥35 µm). F.Cu components; In1 isolated solid +6V3_HEAD_PR fill, In2 isolated solid GND_HEAD fill, solid pad connections; yaw supply/return1.5mm outer tracks; RS-422 crosses between the outer faces; C2/display use 1.5 mm outer trunks with four audited 1.0 mm pin-gap exceptions (3.5/2.8/6.5/6.0 mm long). No inner-layer routed traces. Power vias are 1.0/0.5 mm; signal vias 0.67/0.35 mm. No ground planes bond the three returns.
- ENIG preferred; top SMD J2/J4/R1; THT J1/J3/J5; W17 on J6 by hand. Genuine Micro-Fit contacts must match both AWG22 and AWG26.
- Gerbers include F/In1/In2/B copper, both mask/paste/silk and Edge.Cuts. Drill is Excellon mm. The zip includes the Gerber job and drills. All use world(−22,−46) as plot/drill/placement origin.
- `*-bom.csv` and `*-pos.csv` omit J6/TP1/TP2 (bare copper). `*-cpl-jlcpcb.csv` uses the same placement frame. Confirm the opposed Micro-Fit mouths in the fab preview.
- `../../cad/pcb-08-yaw-junction-revB.step` has both Micro-Fits, both GH headers, SPOX and R1. J6's absent library wire model is intentionally not a populated part.
- ERC0/0; pin audit12/12; W47/PCB-12 audit5/5; parity DRC0 errors/0 unconnected/0 parity. Six deliberate library-copy warnings are explained in the board record.

Reproduce with `design/export_revB.py` after the saved board passes checks. Rev A is historical and must not be mixed with this package. Source hashes and final integration evidence accompany the execution record.

The [power copper audit](../../design/power-copper-audit.json) is a resistance/loss screen, not a temperature qualification. N2(b) retains the terminal-voltage measurement under load. Display current K3 remains unknown; do not treat this draft as current-qualified.

Lion Circuits MII requires a 50 × 100 mm panel. Review panelisation and the new 3.5 × 1.5 mm tie slot in the fab preview. Solder GH headers and R1 before the Micro-Fits; anchor W17 with the tie before loading its solder joints.

**Closeout population / probing (2026-11-21):** R1 = 100 Ω ±5%, Panasonic ERJP06J101V, 0805, 0.5 W nominal (apply manufacturer temperature derating); do not fit the superseded 0 Ω rev-A population. TP1/TP2 are Ø1.5 mm, TP2 at (110,144.8). See [hardware acceptance](../../../fable5p2-hardware-acceptance.md), especially B05; an export is not measured ground-loop qualification.
