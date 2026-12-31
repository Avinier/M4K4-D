# Body v1 bill of materials — working inventory

> **Archived 2026-12-31.** Body parts, copied from the parts list in October: copies went out of date. Now: [the one parts list](../../../project/03-build/BOM.csv).

> **Snapshot before D-093.** [03-build/BOM.csv](../../../project/03-build/BOM.csv) is the D-097 register and the [D-096 harness](../../../project/03-build/05-harness/README.md) governs wiring. Its charge-inlet rows (BO-015–BO-017, PCB-13, `W16`), PCB-05/06 audio rows (BO-002–BO-005, BO-012–BO-014, BO-064) and `LTC2954`/`J2-9` power-button descriptions are **historical/retired**. The build charges at the battery's own plugs with the tray let down, with no rear ports ([D-158](../../../project/03-build/decisions.md#d-158)), uses BO-007 as the installed MAX98357A breakout with four INMP441 modules, and drives M1 from the mushroom. The old “bench articles” placement of BO-007 below is historical.

Started 2026-10-03 from the [project BOM](../../../project/03-build/BOM.csv) for **one body**; expanded 2026-10-04 against the body-v1 CAD. Quantities are installed quantities, with no spare or scrap allowance unless a row says otherwise. This is a procurement and design worklist, **not a released order or fabrication package**. The states are the same as in the [chassis v1 BOM](../chassis/BOM.md): `DESIGN`, `CANDIDATE`, `SELECTED`, `HOLD` and `OPEN`. `DESIGN` means geometry exists, not that a print is qualified. No row is marked received or measured.

The model basis is [body_v1_model.py](../../../project/03-build/02-body/v1/cad/body_v1_model.py). The project BOM carries the specification, source and release check for every ID below. The working-tree compute mount and cooling geometry is included as a **provisional CAD basis**; it has not been released by a recorded decision or physical test.

**Counting boundary:** the BO rows below cover the enclosure, body frame and chassis joints, compute and enclosure cooling, audio, charge inlet, power button, and the body-side yaw mechanism. Subcomponents listed beside a board or assembly are an **exploded inventory**, not additional complete assemblies to buy. There are no custom boards ([D-157](../../../project/03-build/decisions.md#d-157)); the controller's dot board and the plugs are counted under CH-119, CH-120, HN-013 and BO-075. The complete W01–W40 harness and its connector/wire stock are counted under HN-001 to HN-010; BO-006 identifies its audio branch, and BO-042 identifies the newly proposed W41 fan lead. The head assembly, chassis, battery and deck sensors are outside this body BOM.

## Enclosure, panels and body frame

| ID | Part | Qty | State |
|---|---|---:|---|
| BO-019 | Open-bottom faceted body shell, one print with four frame bosses, four mic bosses, wheel-arch seats, the +Y fan grille/collar and both internal service-panel frames | 1 | DESIGN |
| BO-020 | Front service panel print with open Ø46 speaker aperture and cup | 1 | DESIGN |
| BO-021 | Rear service panel print with power-button well and vent slots; no charge ports ([D-158](../../../project/03-build/decisions.md#d-158)) | 1 | DESIGN |
| BO-022 | Front internal service-panel frame with four insert bosses, **printed as part of BO-019** ([D-045](../../../project/03-build/decisions.md#d-045)) | 1 | DESIGN |
| BO-023 | Rear internal service-panel frame with four insert bosses, **printed as part of BO-019** (D-045) | 1 | DESIGN |
| BO-024 | Amber rear-button bezel, separate trim print (D-055 removed the front badge land) | 1 | DESIGN |
| BO-025 | Main body-frame print: three feet, posts, side/cross rails, yaw adapter plate, compute-tray supports and fan web | 1 | DESIGN |
| BO-026 | Removable front-left foot cassette print with captive-nut pocket | 1 | DESIGN |
| BO-027 | M3 × 16 cassette-to-frame side screw | 2 | CANDIDATE |
| BO-028 | M3 × 6 heat-set insert in the cassette | 2 | CANDIDATE |
| BO-029 | M3 × 16 outside-driven shell-to-frame screw | 4 | CANDIDATE |
| BO-030 | M3 × 6 heat-set insert in the frame posts | 4 | CANDIDATE |
| BO-031 | M3 × 8 service-panel machine screw, four at each end, into BO-063 | 8 | CANDIDATE |
| BO-032 | Profiled M3 wedge washer for the sloped service-panel screw seat | 8 | DESIGN |
| BO-053 | Internal-panel-frame attachment: closed by D-045, the frames are part of the shell print (no bond or fastener) | 1 set | DESIGN |
| BO-063 | M3 × 6 heat-set insert in the panel bosses, pressed through the opening (same article as BO-030) | 8 | CANDIDATE |

The body-to-chassis joint uses existing **CH-035 M4 × 12 bolts (4), CH-036 plain M4 nuts (4), and CH-037 Ø4 × 8 locating pins (2)**. Three bolt heads are driven from above; the front-left head is driven from below into a nut trapped in BO-026. These are chassis-owned purchase rows and are not counted again as BO items.

The shell is lowered after the frame and the bench-fitted wheel arches and microphones. The front-left cassette slides in under the fixed fuse shelf before the shell is installed. [The CAD assembly sequence](../../../project/03-build/02-body/v1/cad/README.md#body-framechassis-assembly) and `check_body_frame_fit.py`, `check_shell_frame_fit.py`, and `check_body_panel_fit.py` define nominal fit checks. Confirm actual tool access, insert retention, panel stiffness, print process and joint load before fabrication release. The panel screws currently enter printed bosses without modeled threaded inserts; their thread-forming specification, pilot size and service-cycle life remain open.

The [current CAD mass check](../../../project/03-build/02-body/v1/cad/generated/body-layout-checks.json) estimates **248.3 g** for shell/panels and **176.9 g** for the frame with its modeled joint hardware; these are material/geometry estimates, not weighed parts. The 95 g mixed harness/fastener allowance remains separate. Reconcile individual weights after printing and assembly.

## Compute and enclosure cooling

| ID | Part | Qty | State |
|---|---|---:|---|
| BO-033 | Vented compute-tray print, four Pi bosses, perimeter rib, rear −Y ear and front −Y ear; +Y edge at Y 23.5 and bosses moved with the Pi (+10 X, −6 Y) ([D-048](../../../project/03-build/decisions.md#d-048)) | 1 | DESIGN |
| BO-034 | Raspberry Pi 5, 2 GB, application computer C0 | 1 | SELECTED |
| BO-035 | Official Raspberry Pi 5 Active Cooler, including its two supplied push pins | 1 | SELECTED |
| BO-036 | M2.5 × 6 low-head Pi-to-tray screw | 4 | CANDIDATE |
| BO-037 | M2.5 × 4 brass heat-set insert in the tray bosses | 4 | CANDIDATE |
| BO-038 | ISO 7380 M3 × 8 tray-to-frame screw | 3 | CANDIDATE |
| BO-039 | M3 × 6 heat-set insert in the three tray supports (rear −Y lug, front −Y column, rear +Y block) | 3 | CANDIDATE |
| BO-040 | **Bought 2026-10-04:** Robu.in DC5V 3010 Hydraulic Cooling Fan with USB, 30 × 30 × 10 mm (hydraulic bearing, 2-wire, no PWM or tach, 100 mA max, 90 cm lead with a USB-A plug) ([D-043](../../../project/03-build/decisions.md#d-043)). Hole pitch to measure: listing 26 mm, CAD 24 mm | 1 | SELECTED |
| BO-041 | Fan fixing screw, bought with the fan (not relied on as supplied); self-tapping, about 12 to 16 mm; two diagonal positions | 2 | CANDIDATE |
| BO-042 | W41 fan lead: the BO-040 fan's own 2-wire lead, USB-A plug cut off, joined to the amplifier's 5 V pair W12; the fan is always on ([D-157](../../../project/03-build/decisions.md#d-157)) | 1 assembly | DESIGN |

**Fan choice (2026-10-04):** the builder chose the 2-pin 5 V double-ball 4010 fan over the Noctua NF-A4x10 5V PWM (≈₹2,000). **D-043 (same day)** shrinks it to the 3010 of the same family: the 4010's grille edge was 14 mm from the FRONT_L mic port, and the 3010 fits midway between the +Y ports, about 24 mm from each. It has no PWM or tach, and it is always on, from the amplifier's 5 V pair (D-157; the GPIO24 switch went with PCB-09). Was: driven from the 40-pin header's 5 V ([D-042](../../../project/03-build/decisions.md#d-042)). The CAD fan model, the two 12 mm self-tapping screws, the W41 route and `J9-4`, the 10 g mass row (`E`) and the airflow figures (a typical 3010 listing class plus a half-flow case) now follow this fan. Its hole size, hole pitch (24 mm assumed), airflow, noise and mass are still unmeasured.

The Pi's four M2.5 holes are modeled over tray bosses; the Active Cooler's push-pin tips have underside keep-outs. The tray drops 2 mm onto three supports (a rear −Y lug, a front −Y column and a rear +Y block) and is retained by three M3 screws. The +Y enclosure fan sits on an integral frame web behind the shell grille; the rear panel has eight exhaust slots. The [current cooling-path check](../../../project/03-build/02-body/v1/cad/generated/cooling-path.json) is geometric and its airflow/temperature figures are estimates. [W41](../../../project/03-build/05-harness/README.md) plugs the fan into PCB-09 `J9-4`; no splice into the Active Cooler lead. Measure Pi throttling, internal air and each mic channel with the fan on and off, and set the `gpio-fan` threshold from that. The selected Pi/cooler and enclosure fan have no reported purchase or receipt. The CAD mass register estimates 29.5 g for tray and fixings and 10 g for the fan; neither is weighed.

## Body-side yaw stage and shared board interfaces

| ID | Part | Qty | State |
|---|---|---:|---|
| BO-043 | Waveshare ST3215-HS yaw servo on a 12 V yaw-only rail ([D-047](../../../project/03-build/decisions.md#d-047)); horn up on the pinion axis, case −X, 7.6 mm below the old seat, clamped by four M2 screws to a frame ring ([D-048](../../../project/03-build/decisions.md#d-048)) | 1 | CANDIDATE |
| BO-044 | 61810-2Z (6810ZZ) deep-groove bearing, 50 × 65 × 7, metal shields: e.g. [Koyo 6810ZZ, Moglix](https://www.moglix.com/koyo-deep-groove-bearing-6810/mp/msn8580ypj8492) (₹955, on request) | 1 | CANDIDATE |
| BO-045 | Yaw hub print (PETG): m1 z37 driven gear, shoulder, bearing spigot and three disc-insert bosses; R13.15 bore pilots the head disc ([D-052](../../../project/03-build/decisions.md#d-052)) | 1 | DESIGN |
| BO-046 | Scissor pinion, two m1 z37 halves: 2.0 mm PETG sprung half below, aluminium fixed half above ([D-125](../../../project/03-build/decisions.md#d-125)), 1.5 mm since [D-136](../../../project/03-build/decisions.md#d-136) (no 2 mm sheet to be had). [D-127](../../../project/03-build/decisions.md#d-127): the sprung half gets a counterbore and groove that catch the spring's upper arm, and its peg slot is mirrored for the right-hand spring | 1 assembly (2 halves) | DESIGN |
| BO-047 | Ø5 h6 steel D-shaft, 26.0–26.5 mm ([D-152](../../../project/03-build/decisions.md#d-152); was 17.4), full-length flat, no tapped hole ([D-125](../../../project/03-build/decisions.md#d-125)) | 1 | CANDIDATE |
| BO-048 | MISUMI economy torsion spring C-UA90R6-4-1 (SUS304, ID 6, wire 1.0, OD 8, 4 coils, 90° arms, right-hand), about 0.053 N·m preload; replaces the custom spring (no maker found, 2026-11-29; [D-127](../../../project/03-build/decisions.md#d-127)). Arms trimmed to 4.8 mm from the coil axis. The M2 × 4 countersunk screw is dropped by [D-125](../../../project/03-build/decisions.md#d-125) | 1 set | SELECTED (ordered 2026-12-09, MISUMI India) |
| BO-072 | Pre-wind peg: an M2 × 4 grub screw glued whole into the fixed half, 0.5 mm proud of its top face ([D-158](../../../project/03-build/decisions.md#d-158); was a cut dowel; [D-125](../../../project/03-build/decisions.md#d-125), [D-136](../../../project/03-build/decisions.md#d-136)) | 1 | CANDIDATE |
| BO-073 | Yaw spring seat print (PETG): D-bore on BO-047's flat, stands on the cut BO-056 collar; lug and post catch the spring's lower arm ([D-127](../../../project/03-build/decisions.md#d-127)) | 1 | DESIGN |
| BO-049 | Bearing clamp ring print (stationary), with 3 × M2 × 8 thread-forming screws | 1 | DESIGN |
| BO-050 | Three 22-pin 0.5 mm FFCs, about 200 mm (power, sideband, CSI); CSI needs a 22-to-22 mini-mini Pi camera/display FPC or qualified equivalent, with 0.3 mm end/stiffener compatibility verified against the shared PCB-08/14 ZIF | 1 set | SUPERSEDED by [D-107](../../../project/03-build/decisions.md#d-107) |
| BO-056 | **Redrawn by [D-152](../../../project/03-build/decisions.md#d-152): four M3 × 6 on the horn's 14 mm circle, 14 mm D-socket for the shaft.** Before: pinion drive hub print on the ST3215-HS horn (four screws on its 7.11 mm-radius holes), from the horn face to Z 136.2 (D-048); collar cut down to Z 138.2 for the spring seat ([D-127](../../../project/03-build/decisions.md#d-127)) | 1 | DESIGN |
| BO-057 | Yaw cartridge housing print: bearing seat, flange and the two hard-stop bumps; half-round flange notch beside the pinion for the spring seat ([D-127](../../../project/03-build/decisions.md#d-127)) | 1 | DESIGN |
| BO-058 | Yaw rotor print: inner-ring clamp, FFC drum (full-height FFC slit at 0°) and stop dog, two slotted posts for the PCB-14 joiner boards, with 3 × M2.5 × 8 thread-forming screws (D-052) | 1 | DESIGN |
| BO-059 | FFC cassette stator print, with 3 × M2 × 6 post screws | 1 | SUPERSEDED by [D-107](../../../project/03-build/decisions.md#d-107) |
| BO-060 | Cartridge fasteners: 3 × ISO 7380 M3 × 6 and 3 × M3 × 4 inserts in the frame plate; 3 × M3 × 4 inserts in the hub for the head-disc screws | 1 set | CANDIDATE |
| BO-061 | 4 × M2 × 8 servo mount screws into the horn-face corner holes, plus four M3 × 6 horn screws through BO-056 ([D-152](../../../project/03-build/decisions.md#d-152)) | 8 | CANDIDATE |
| BO-062 | Yaw rotor boards PCB-14: three vertical 22-pin FFC joiner boards in the rotor posts, each with a down-facing ZIF for its cassette FFC and an up-facing ZIF for the head FFC; FH34SRJ-22S-0.5SH(99) candidate shared with PCB-08, full cable/actuator fit open ([D-052](../../../project/03-build/decisions.md#d-052); replaces the D-044 Ø35 ring) | 3 | SUPERSEDED by [D-107](../../../project/03-build/decisions.md#d-107) |
| BO-054 | Neck shelf: printed cradle in the body frame, keeper and one M2×4, with a plastic card in the slot ([D-157](../../../project/03-build/decisions.md#d-157); drawn as PCB-08's cradle) | 1 set | PRINTED (2026-12-14); card to cut |

**Design: [D-044](../../../project/03-build/decisions.md#d-044), [D-047](../../../project/03-build/decisions.md#d-047), [CAD README](../../../project/03-build/02-body/v1/cad/README.md#head-yaw-stage-d-044), `check_yaw_stage.py`.** The stage is a bench-built **cartridge** (BO-057 housing, BO-044 bearing, BO-049 clamp ring, BO-045 hub, BO-058 rotor, BO-059 cassette with the BO-050 FFCs and PCB-14). It is lowered into the frame plate from above with the shell on, and its flange is screwed down. Then the pinion (BO-046/048) drops onto the shaft. Then the head disc is screwed to the hub from above, before the head's tilting assembly goes on. [D-052](../../../project/03-build/decisions.md#d-052) fixes the cable path: the three cassette FFCs enter the drum through a slit at 0°, fold once and plug into three vertical PCB-14 joiner boards in the rotor posts, so the rotor, boards and FFCs are plugged together on the bench before the rotor goes up into the hub; the head FFCs rise through the disc's Ø21 bore into the boards' upper ZIFs, and demate through the bore with the disc on. The current CAD mass row still counts the obsolete 23 g XC330; the selected HS is 68 g, so mass and tipping results must be re-solved after the fit and mount. PCB-08 (`CH-083`) gains two 22-pin ZIFs for the power and sideband FFCs. PCB-09 (`CH-084`) is the Pi-header link adapter; both stay HOLD. BO-054 is still a placeholder for **unresolved board mounting**, not a specified fastener pack. The body-side W13–W15 and W23–W26 wiring belongs to HN-001. The head disc and its three M3 screws belong to the head assembly; count each part once at integration release.

## Audio

| ID | Part | Qty | State |
|---|---|---:|---|
| BO-001 | [Visaton K 50 WP – 8 Ω speaker, art. 2915](https://in.element14.com/visaton/2915/speaker-k-50-wp-8-ohms/dp/1683894) (element14 India 1683894) ([D-034](../../../project/03-build/decisions.md#d-034)) | 1 | SELECTED |
| BO-002 | Audio front end PCB-05, 30 × 38 mm, hung from the frame on three M2 SMT spacers ([D-067](../../../project/03-build/decisions.md#d-067)); retired by D-093 | 1 assembly | RETIRED |
| BO-003 | MAX98357AETE+T I²S class-D amplifier, on PCB-05; retired by D-093 | 1 | RETIRED |
| BO-004 | [ADAU7002ACBZ-R7](https://in.element14.com/analog-devices/adau7002acbz-r7/tdm-conversion-ic-2-channel-wlcsp/dp/4028782) PDM-to-I²S converter, on PCB-05 (element14 India 4028782; LCSC C481886); distributor description "Audio Control, Sample Rate Converter, 1.62V to 3.6V, I2S, TDM, WLCSP, 8 Pins, -40 °C"; retired by D-093 | 2 | RETIRED |
| BO-005 | Mic board PCB-06, 12 × 14 mm, with one Infineon IM73D122V01; shell-mounted ([D-037](../../../project/03-build/decisions.md#d-037)); L and R assembly variants set the mic's LR strap ([D-066](../../../project/03-build/decisions.md#d-066)); retired by D-093 | 4 assemblies | RETIRED |
| BO-006 | 40 cm socket-to-socket jumper wires, 40-pack: mics and Pi ([D-158](../../../project/03-build/decisions.md#d-158)) | 1 pack | CANDIDATE |
| BO-012 | [Infineon IM73D122V01XTMA1 PDM mic](https://in.element14.com/infineon/im73d122v01xtma1/mems-microphone-pdm-122db-pg-llga/dp/4125831) (element14 India 4125831), one per BO-005 board; buy 6 for reflow spares ([D-036](../../../project/03-build/decisions.md#d-036)); bought by the builder and supplied to the PCB-06 fab ([D-066](../../../project/03-build/decisions.md#d-066)); retired by D-093 | 4 | RETIRED |
| BO-013 | M2 × 4 pan-head thread-forming screw for plastics, two per mic board into the shell boss ([D-037](../../../project/03-build/decisions.md#d-037)); retired by D-093 | 8 | RETIRED |
| BO-014 | Mic port gasket, closed-cell foam ring Ø6.5/Ø2.0 × 1.0 mm, compressed 30% in the boss pocket ([D-037](../../../project/03-build/decisions.md#d-037)); cut from Robu EVA foam tape, 50 mm × 5 m, 1 mm (builder-reported 2026-10-04); retired by D-093 | 4 | RETIRED |
| BO-064 | PCB-05 fixing screws: 1 × ISO 7380 M2 × 16 through the front upper cross rail and 2 × M2 × 20 through the yaw plate, into the board's SMT spacers ([D-067](../../../project/03-build/decisions.md#d-067)); retired by D-093 | 3 | RETIRED |
| BO-051 | 0.8 mm annular silicone speaker-flange bond/seal behind the front-panel lip | 1 application | HOLD |

**Bench articles** (not installed; not counted in `BODY_AUDIO`):

| ID | Part | Qty | State |
|---|---|---:|---|
| BO-007 | [SmartElex MAX98357A I²S breakout](https://robocraze.com/products/smartelex-max98357a-i2s-audio-breakout-amplifier-for-raspberry-pi-and-microcontrollers) (Robocraze, ₹195) ([D-035](../../../project/03-build/decisions.md#d-035)): drives BO-001 until PCB-05 exists; one is a spare. Its SD pin is likely pulled up (amp on at power-up) and it lacks PCB-05's series resistors | 2 | SELECTED |

**Signal chain.** The Pi 5's i2s0 drives every converter from one clock (48 kHz, BCLK 3.072 MHz on GPIO18, LRCLK on GPIO19).
- **Capture:** each ADAU7002 turns one stereo pair of PDM mics into one I²S lane. The front pair goes to SDI0 (GPIO20) and the rear pair to SDI1 (GPIO22). ALSA channels 0–3 are FRONT_L, FRONT_R, REAR_L, REAR_R.
- **Playback:** SDO0 (GPIO21) feeds the MAX98357A, which drives the speaker.
- **Amp enable:** GPIO23 drives `AMP_SD` through 2.2 kΩ. A 100 kΩ pull-down holds the amplifier off by default. No power-good signal is needed ([D-067](../../../project/03-build/decisions.md#d-067)).
- **Echo reference:** capture and playback share the clock, so playback is a sample-aligned echo reference.
- **Pins:** GPIO22 and GPIO23 are `CA-06` change request CR-01, accepted by [D-067](../../../project/03-build/decisions.md#d-067).

Design basis: [peripheral selection](../../../project/02-prototypes/RP-06-cad/peripheral-selection.md) §2.

**Power.**
- **Amplifier:** the 5 V `PB-AUDIO-OUT` branch on PCB-04 (TPS259474L e-fuse at 2.0 A), through W12. About 0.4 A average, 0.7 A peak, 2.4 mA idle.
- **Mics and ADAU7002s:** the Pi header 3.3 V, through W26 and a filter on PCB-05, under 10 mA. The front end is therefore off whenever the Pi is off and cannot back-power its GPIO. RP-02 still has to confirm this source.

**Cables** ([connector schedule](../../../project/02-prototypes/RP-06-cad/connector-schedule.md)):

| Cable | From → to | Connector | Wires |
|---|---|---|---|
| W26 audio host | Pi pins → audio hub | Jumper wires | BCLK, LRCLK, SDI0, SDI1, SDO0, AMP_SD, 3V3, 2 × GND ([04-hand-wired §4](../../../project/03-build/04-hand-wired/README.md#4-pi-pins-was-pcb-09)) |
| W27 mics (× 4) | PCB-06 pads (soldered) → PCB-05 `J5-2…5` | Pre-crimped JST GH 4 AWG28 lead, about 150 mm front / 200 mm rear | 3V3, GND, CLK, DATA |
| W28 speaker | K 50 WP tabs (soldered) → PCB-05 `J5-6` | JST GH 2 | 2 × AWG26, twisted, under 150 mm |
| W12 amp power | PCB-04 `J4-5` → PCB-05 `J5-7` | Micro-Fit 3.0 2×1 | 2 × AWG22 |

**Placement (model coordinates, mm).**

| Part | Location | How it is mounted |
|---|---|---|
| Speaker | Exposed face at X 100, axis (Y 0, Z 99) | Unobstructed Ø46 panel aperture; face recessed 2.6 mm behind the lip, Ø50 flange bonded to its rear across a 0.8 mm silicone seal. Ø54 speaker clearance reserve X 82–97.5; rear enclosure sealing still requires physical verification |
| PCB-05 | Flat at (60, 0, 118.5) | Above the Pi 5's front end, under the front upper cross |
| PCB-06 boards | Front pair X 54, Z 118; rear pair X −22, Z 108; outer face on \|Y\| 71.3 | On printed bosses on the shell's inner skin, coaxial with the ports: a foam gasket ring in a pocket seals each port, two M2 × 4 thread-forming screws clamp the board, and a soldered GH lead replaces the header ([D-037](../../../project/03-build/decisions.md#d-037), [CAD README](../../../project/03-build/02-body/v1/cad/README.md#microphone-mounts-d-037)) |

The `BODY_AUDIO` mass row carries 61 g at (78.4, 0, 102.1): speaker 48 g, PCB-05 about 6 g, mic boards about 2 g, cables about 4 g, and about 1 g of mic screws, gaskets and larger boards (D-037). The mic bosses and speaker cup are in the shell/panel row. The silicone bond quantity and cured mass remain unmeasured.

**Speaker choice.** [D-034](../../../project/03-build/decisions.md#d-034) locks the K 50 WP: it is the outline the CAD already carries, and among the 50 mm Visatons it has the widest range at the lowest price seen. The fallback is the Visaton K 50 – 8 Ω (art. 2901), which fits the same envelope but covers only 250 Hz–10 kHz. A replacement must fit within Ø50 × 18 mm, be 8 Ω and be rated at least 2 W.

**Microphone choice.** [D-036](../../../project/03-build/decisions.md#d-036) locks the IM73D122V01 for its 73 dB(A) SNR (quiet-room wake word) and bottom port. The array is four mics, two per ADAU7002 lane; six would need a third lane and converter. The cheaper fallback is the bottom-port MEMSensing MSM261D3526Z1CM (64 dB SNR).

## Wheel arches

Separate prints fastened to the shell on the bench before it is lowered; see the [CAD README](../../../project/03-build/02-body/v1/cad/README.md#wheel-arch-pods).

| ID | Part | Qty | State |
|---|---|---:|---|
| BO-008 | Wheel-arch pod, printed outer face down without supports | 2 | DESIGN |
| BO-009 | Wheel-arch trim ring, amber, glued to the pod | 2 | DESIGN |
| BO-010 | ISO 7380 M3 × 8 button head, from inside the shell (same article as CH-048) | 6 | CANDIDATE |
| BO-011 | M3 × 4 brass heat-set insert in the pod (same article as CH-049) | 6 | CANDIDATE |
| BO-052 | PETG-compatible adhesive for the two amber trim rings | 1 application | HOLD |

The pod and trim mass is in the `BODY_SHELL_AND_PANELS` row; the screws and inserts are in the mixed fastener allowance.

## Charge inlet

| ID | Part | Qty | State |
|---|---|---:|---|
| BO-015 | Charge inlet PCB-13 with vertical power-only USB-C, PD sink and protection ([D-040](../../../project/03-build/decisions.md#d-040)); retired by D-093 | 1 assembly | RETIRED |
| BO-016 | BIS-registered USB-C PD wall adapter ≥30 W with a 15 V ≥1.5 A PDO, plus 1 m 3 A C-to-C cable; retired charge accessory | 1 set | RETIRED |
| BO-017 | M2 × 5 thread-forming screw for PCB-13 into the rear-panel pad; retired by D-093 | 2 | RETIRED |

PCB-13 is mounted on the removable rear panel. Its W16 150 mm power lead is counted in HN-001/003/007. The adapter and cable are **external equipment**, not installed body mass. Board schematic, programmed PD NVM, plug fit and panel removal are release checks in [charge-path.md](../../custom-pcbs/04-pcbs/charge-path.md) and `check_charge_inlet.py`.

## Power button

The red mushroom on the rear panel is the power button; **there is no E-stop** ([D-041](../../../project/03-build/decisions.md#d-041)). It is the `PB` input of the LTC2954 latch on PCB-02, wired to a GH2 `J2-9`. A press also stops the motors in hardware ([power-boards.md §6](../../custom-pcbs/04-pcbs/power-boards.md#6-pcb-02-power-button-input-d-041)).

| ID | Part | Qty | State |
|---|---|---:|---|
| BO-018 | 16 mm momentary red mushroom pushbutton, 1NO, metal head, IP65, with nut and gasket: [SparkFun-type 16 mm metal mushroom](https://www.tanotis.com/products/metal-mushroom-head-pushbutton-panel-mount-16mm-red) (Tanotis, ₹850). It must fit the existing well (Ø16.2 cut-out, 2 mm floor, mushroom ≤ Ø30 and ≤ 20.6 mm above the floor, ≤ 23.9 mm behind it) | 1 | CANDIDATE |

It replaces the IDEC XA1E-BV3U02KT-R E-stop (CH-046). That part latches when pushed and has NC contacts, so it cannot drive the latch. The `W40` lead (GH2, single-ended, 150 mm) is in the harness buy list (HN-004).

**Use:**
- Hold about 0.5 s to turn on.
- Any press while running stops the drive and head at once, in hardware. They stay stopped until C2 re-arms.
- Hold 1 s for an orderly shutdown.
- Hold about 5 s to force off.
- In `CHARGE` the button does nothing.

**Mounting.** It sits on the floor of the existing octagonal well, inside the amber bezel. It comes off with the rear panel after `W40` is unplugged at `J2-9`. The `POWER_BUTTON_MUSHROOM_16MM_AND_W40` mass row carries 15 g (`E`).

**Fallback:** the Daier A16-11SM 16 mm momentary mushroom (Evelta, ₹118). It is plastic and rated for only 10,000 operations, so it is a bench part.

## Open before release

1. **Enclosure and joints:** select the print material/process and support plan for BO-019–026 and BO-033; print fit coupons. Print a panel-boss coupon (the D-045 frame corner with two bosses and BO-063 inserts) for pull-out and a 20-removal cycle; qualify inserts and the front-left cassette captive nut, and prove loaded joint retention, panel stiffness, shell removal and actual driver access.
2. **Compute and cooling:** verify the Pi/Active Cooler mounting and pin-tip clearance, tray insertion and screw engagement. The fan is always on (D-157). Measure air temperatures, Pi throttling, cooler RPM and microphone noise in the closed body with the fan on and off. Replace the 29.5 g tray/fixings and 15 g fan CAD estimates with measured masses and recheck stability.
3. **Yaw stage (D-044):** order BO-044 and weigh it; check its tilt play at the head crown. Wind and rate-check BO-048. Print the hub/bearing fit coupon and the gears. Bench-test:
   - B4 lash through the scissor mesh;
   - B1 drag and current, since the scissor friction may use up the 8% yaw margin;
   - the XC330 side load with the pinion fitted;
   - 2 N·m stop and 3 × robot-weight uplift proofs;
   - a 100k-cycle ±55° FFC cassette test with the CSI streaming.

   (PCB-14 and PCB-08 are gone.)
4. **Order and measure the speaker:** order BO-001. Caliper and weigh it against Ø50 × 18 mm and 48 g, then update `BODY_AUDIO`. The element14 India price and stock were not read on 2026-10-03.
5. **Bench audio:** order BO-007 with BO-001 and check its SD pull-up on receipt. Listen first, then Pi 5 two-lane capture plus playback on one i2s0: `arecord -c 4` and `aplay` together, a tap test per mic port, and an hour with no xruns.
6. **Boards and pins:** PCB-06 rev A is designed; PCB-05's inputs are frozen ([D-067](../../../project/03-build/decisions.md#d-067): 5 V on W12 only, CR-01 accepted, frame-hung mounting). Schematic and layout next.
7. **Acoustic and seal coupons:** prove the speaker flange bond, front-panel seal, mic boss seat/pilots/gasket seal and trim adhesive. Test speaker-to-mic coupling (RP-05 `AR-60`), cooler and drive noise (`AR-61` to `AR-63`), and low-end response in the 15.5 mm cavity.
8. **Board orders:** define BO-054 board retention; get PCB-05/06/08/09/13 schematics, layout, assembly plans and quotes. IM73D122 mics come as cut tape or are sourced by the assembler, since reels are 5000.
9. **Charge inlet and power button:** qualify PCB-13's programmed PD profiles and rear-panel fit. Order BO-018, measure its well fit and confirm momentary 1NO contact; weigh it and run bench PB-01 to PB-06.

## D-107 current yaw cable installation

This supersedes the cassette assembly description above. BO-050/059/062 and PCB14/16 are retired. BO-058 keeps only the yaw rotor/clamp/stop function: source-integral PCB14 posts are cut away in the final assembly. There is no PCB-08 (D-157): two neck plugs lie on a plastic card in its printed cradle. BO-054 retention is now an integral frame cradle, removable keeper and one M2×4; service requires shell and rear panel removal, unplugging, front tilt10°, +Y6mm slide and −X withdrawal. BO-069 is the W47 tie saddle, BO-070 the B0091 receiver cradle with a 2.5 mm retaining tie. The receiver CSI ribbon goes to the actual Pi CSI mouth (37.4,−24.72,99.55), avoiding the cooler. The steel ballast is retained subject to the D-107 mass screen. See [execution](../head/d107-execution.md); physical measurements and C0–C4 remain open.


2026-11-14 correction: BO-054’s neck shelf is a9.6×18mm web with deep beams and second rear-crossrail tie; BO-069 uses a6.4×9.4mm minimum gusset throat. Both are final-assembly edits, with solid PETG roots and first-print100N proof conditions in [corrections](../head/d107-corrections.md). The separately counted Pi-side150mm ribbon is HD-027; HD-023 counts the adapter pair once.
