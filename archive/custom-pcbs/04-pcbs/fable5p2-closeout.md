# Fable 5.2 review — action-by-action closeout

Updated 2026-11-21. This records engineering dispositions, **not a claim that every suggestion was implemented literally or that hardware has passed**. The builder confirmed that received hardware is not yet available and requested a test checklist. Physical actions are therefore explicitly deferred to [hardware acceptance](fable5p2-hardware-acceptance.md); their status remains NOT RUN.

The historical [review](fable5p2-review.md) is unchanged. Final source/export/geometry checks are in the [closeout audit](fable5p2-closeout-audit.json). [Execution evidence](fable5p2-execution.md) contains the checks and generated artifacts. Prototype procurement and the project's batch/order policy remain separate from this review closeout.

## PCB-08

| Review item | Disposition | Evidence / remaining condition |
|---|---|---|
| §4.1 yaw routing and metal clips | Implemented, with clearance-target deviation | Both Micro-Fit clip areas on both outer faces are enforced keepouts. Yaw uses a continuous 1.5 mm path; servo test routing clears clips. The suggested ≥0.5 mm reserve is **not achieved everywhere** in the dense fanout; actual fab-neutral copper/via rules remain enforced, with no waived errors. |
| §4.2 labels | Implemented | Functional harness labels, polarity, TP names, pin 1 and rev B on silk. Deliberate graphics/model library-copy warnings remain; land-pattern audit passes. |
| §4.3 copper requirement | Implemented | Nominal 1 oz inner preference, no special ≥35 µm finished-copper promise; 24.9/17.5/11.4 µm sensitivity cases. Terminal-voltage test remains B04. |
| §4.4 outer power | Implemented with explicit width deviation | All C2/display routes on outer faces, 1.5 mm trunks; four 1.0 mm pin-gap sections, 3.5/2.8/6.5/6.0 mm long. No routed traces on either inner plane. These exceptions are audited; the result is not the review's uniform 1.5 mm / approximately 17 mΩ example. Calculated loops including the stated via model are 25.7/35.8 mΩ at 60 °C and 24.9 µm. K3 load verification is B02. |
| §4.5 J6 ledge / strain relief | Implemented; physical acceptance deferred | Cradle solder relief, rounded tie slot, solder envelopes and removal checks. Actual AWG20 joint, tie and first print are A03/B11. |
| §4.6 R1 edge route | Implemented | Former x=111.55 edge-limit route removed; R1 uses the interior ground network. This does not claim a 0.5 mm reserve for every board-edge segment. |
| §4.7 J4 access | Physical acceptance deferred | A02 uses received housings; no assumed clearance is substituted for latch access. |
| §4.7 solder order | Implemented | GH headers and R1 before Micro-Fits; documented in board/fab instructions. |
| §4.7 remove eight RS-422 vias | Not selected in final routing | Eight signal vias are required by the selected outer-power crossing. Keeping the inner fills free of signal tracks takes precedence over the optional via reduction. |
| §4.7 larger test pads | Implemented | TP1/TP2 changed from Ø1.0 to Ø1.5 mm. TP2 moved 0.2 mm inward for edge clearance. Standard-library footprints, schematic and fab exports agree. |
| §4.7 solid head-rail pads | Retained | No thermal spokes added; assembler is told these joints need sufficient heat. |
| §4.7 MII panel | Implemented in fab note | 50 × 100 mm panel requirement; actual fab preview is A08. No panel/order submitted. |
| §5.1 inline versus fixed sockets | Option B selected | Fixed sockets preserve harness/cradle service interfaces. Option A was considered and not adopted under the delegated design choice. |
| §5.2 parallel head returns | Calculation complete; hardware decision deferred | R1/R10 included in return-sharing sensitivity model. PCB-12 R7 population remains on HOLD for B06; a ferrite is not treated as a DC limiter. |
| §5.3 R1 population | Implemented | PCB-08 R1 changed to 100 Ω, Panasonic ERJP06J101V, 0805, nominal 0.5 W. Same footprint and net connectivity. Bench common-mode/current checks B05 remain; this is not galvanic isolation. |
| §5.3 yaw bulk-cap footprint | Considered; not selected | Optional in the review, not a defect. A meaningful bulk part requires installed volume/clearance and measured regeneration/load-transient requirements; a DNP footprint alone closes neither. Retain the minimal junction and assess the actual rail during N2. A failed rail test triggers a power-path redesign, not an assumption that an arbitrary 100–470 µF part cures it. |

R1 rationale: [TI's grounding guidance](https://www.ti.com/lit/an/slla272d/slla272d.pdf), §11, supports resistance to reduce ground-loop current while warning that it is not isolation and does not eliminate noise susceptibility. [Panasonic's part page](https://industrial.panasonic.com/ww/products/pt/small-and-high-power-chip-resistors/models/ERJP06J101V) specifies 100 Ω ±5%, 0805, 0.5 W nominal. The 1 V steady ground-offset target in B05 is a **project screening assumption**, not a TI specification. Apply the manufacturer's temperature derating; bench limits are still required. This changes PCB-08 R1 only; PCB-12 R1/R7/R10 have not silently changed.

## PCB-09

| Review item | Disposition | Evidence / remaining condition |
|---|---|---|
| P4.1 three service series resistors | Implemented | R13=100 Ω on service 3V3; R14/R15=220 Ω on SDA/SCL; Pi-side pull-ups. R13 power/derating requirement documented. These are not a claim of sustained pack-voltage protection. |
| P4.2 labels | Implemented | Harness, service, rail, TP and revision legends; crowded TP net labels use the back. |
| P4.3 socket pads | Implemented | Ø1.5 mm pads, unchanged Ø1.0 mm drills; nominal 0.25 mm annulus. Tight strip lanes retained rather than widening indiscriminately. |
| P4.4 R7 population | Implemented; buffer qualification deferred | R7 and C5 DNP in sources and assembly outputs. Fit R7 only for a selected/tested open-collector buffer; B07. |
| P4.5 inner service tracks / return distribution | Retained by design | Review says these work; no gratuitous rail-feed or ground-pin redesign. |
| P4.5 bay track width | Improved, with recorded routing exceptions | Service-bay routes already widened except tight SCL escape; two unconstrained HEAD_TX sections now 0.2 mm. Widening the 0.32 mm-pitch base band produced copper/via clearance errors in a strict-rule trial. Base/audio bands and SCL escape retain 0.16 mm. |
| P4.5 underside TP4 | Retained | Isolated spare; no operational measurement depends on access after installation. |
| P4.5 J6 mating support | Documented; physical acceptance deferred | Mate/support the bay on the bench before tray installation, A06. |
| P4.5 stale branch/count/U1-side text | Corrected | Active rev B/main instructions, U1 on top, current routing counts; historical rev-A records remain identified as history. |
| P5.2 hardware-I²C swap | Considered; not selected | Preserve agreed GPIO16/26 service bus and GPIO12/13 button/OFF map. The review identifies modest benefit for a sensor polled a few times per second; swapping requires firmware/overlay and interface changes without received-Pi evidence. B07 must qualify the existing software bus; failure reopens this decision. |
| P5.3 supply/audio choices | Retained | No extra 3.3 V header feed or duplicate audio series termination added. |
| P7 physical/image/module checks | Deferred to hardware | A06/B07 and the existing Pi-image/#2813 gates remain. |

## PCB-12, PCB-11 and PCB-15

| Review item | Disposition | Evidence / remaining condition |
|---|---|---|
| H3.1 K2 LED ownership | Design resolved; received/firmware acceptance deferred | D1 J6/GPIO6 owns PCB-11 DIN and 3V3/GND, subject to A04/B03. C2 fallback is only designed if that check fails. |
| H3.2 K3 display power | Candidate mapped; physical acceptance deferred | Type_C1 VBUS/GND and exact contacts documented; J5 VBAT excluded. Actual pigtail, current and voltage acceptance A05/B02. |
| H3.3 R7 ground sharing | Analysis complete; population decision deferred | Sensitivity report includes R1/R10. B06 must establish R7 value/power and bus margins before release; saved 0 Ω is not a passed decision. |
| H3.4 assembly/LED/pads | Drawings and instructions implemented | Mirrored PCB-11/15 pad drawings, solder-before-seating and strain relief. Received V6/sensor identity, wetting/pull and socket fit A07/B10. |
| H3.5 old FFC/PCB-14 ordering text | Corrected | Active instructions use W47 and K2/K3 gates; history remains distinct. |

## PCB-10

| Review item | Disposition | Evidence / remaining condition |
|---|---|---|
| C2.1 duplicate W11 SS34 | Physical decision deferred | B08/N8 with on-board D1 alone. Do not delete the purchased harness diode or its records before loaded-voltage/back-feed evidence. |
| C2.2 retired J10-12 | Implemented | J12 DNP in schematic/PCB/BOM/CPL; internal READY and pull-down retained. |
| C2.3 labels | Implemented | Functional front/back legends, polarity and TP nets; clipped silk corrected. |
| C2.4 D-106 motor harness | CAD rechecked | 134/134 checks passed; actual bends/strain relief remain physical acceptance. Separately found installation obstruction repaired; fit 7/7. |
| C2.5 source note | Corrected | M5/W11 source replaces obsolete PCB-04 instructions. |

D-122's SN65HVD31DR substitution is also implemented in PCB-09/10/12 source/export paths and verified. It is additional to the original review, not a substitute for any of its actions.

## Completion boundary

Every review recommendation now has an explicit disposition. **Design closeout includes deliberate deviations and declined optional changes. Hardware acceptance is not complete.** The remaining work cannot be performed from files: obtain the parts, execute A01–A08/B01–B11, resolve K2/K3/R7/N8 from evidence, then review fabrication/assembly release. No measurement, purchase or order is implied by a checked design action.
