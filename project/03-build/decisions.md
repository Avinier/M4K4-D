# 03 — Build decision ledger

The central record of every decision and change made during the build phase. Newest entries go at the bottom. Each entry states what was decided, why, what changed (docs, BOM, CAD), what is still unverified, and the next action. Supersede an entry with a new one instead of rewriting it.

`02-prototypes/` is read-only reference ([D-001](#d-001)); earlier RP decisions are linked, not copied or edited.

| ID | Date | Area | Decision | Holds today? |
|---|---|---|---|---|
| [D-001](#d-001) | 2026-09-28 | Governance | `03-build/` governs; `02-prototypes/` is read-only reference | ACTIVE |
| [D-002](#d-002) | 2026-09-28 | Chassis / drive | DFRobot FIT0521 as drive gearmotor | SUPERSEDED by [D-003](#d-003) |
| [D-003](#d-003) | 2026-09-28 | Chassis / drive | Drive gearmotor: ThinkRobotics MOT3001-6V230RPM, with a reduced drive envelope | ACTIVE; motors here and tested |
| [D-004](#d-004) | 2026-09-29 | Chassis / wheels | Wheel rim and tyre: six-spoke PETG rim with a clamped TPU tyre (A) or three O-rings (B) | SUPERSEDED by [D-005](#d-005) (wheels) |
| [D-005](#d-005-1) wheels | 2026-09-29 | Chassis / wheels | Wheel: TPU chevron tyre on a restyled clamped rim; O-rings as fallback only; spin index removed | ACTIVE for tyre and clamp; face by [D-008](#d-008). Printed |
| [D-005](#d-005) motor | 2026-09-29 | Chassis / motor interface | No motor on hand; proceed with documented assumptions and replaceable interface | Closed: the motors arrived 2026-11-01 |
| [D-006](#d-006) | 2026-09-29 | Chassis / wheels | Wheel face: five swept blade spokes after builder references; round 5-screw clamp ring | SUPERSEDED by [D-008](#d-008) |
| [D-007](#d-007) | 2026-09-29 | Chassis / axle | Axle stack architecture: turned steel stub, paired bearings, set-screw motor coupling, floating motor | ACTIVE; changed by [D-012](#d-012), [D-071](#d-071), [D-135](#d-135), [D-151](#d-151) and [D-159](#d-159). Right side built |
| [D-008](#d-008) | 2026-09-29 | Chassis / wheels | Wheel face: six framed spokes, 12-sided vented beadlock ring and a proud hex hub cap, after the builder's reference; hub on the D-007 interface | ACTIVE; wheels printed |
| [D-009](#d-009) | 2026-09-29 | Chassis / wheels | Handed left/right tyres; D-008 wheel merged into chassis-v1 as the single wheel source | ACTIVE; left and right are one part since [D-070](#d-070) |
| [D-010](#d-010) | 2026-09-29 | Chassis / axle/frame | Keyed single-print motor carriers join to split rails through J04 | ACTIVE; built |
| [D-011](#d-011) | 2026-09-30 | Chassis / nose (J07, J08) | Ball-transfer nose closed in CAD: caster screwed from below into seat inserts, sliding snap-retained touch cap on a constant nose, ESE22MV21 switch, screwed lid, J10-8 cable exit | ACTIVE for pod, lid and cap; switch by [D-013](#d-013). Printed |
| [D-012](#d-012) | 2026-09-30 | Chassis / axle | Select 688 ZZ, 8 × 16 × 5, from the OnlyScrews listing; revise paired-bearing seats | ACTIVE; bearings on |
| [D-013](#d-013) | 2026-09-30 | Chassis / nose (J08) | Nose contact sensing: DRV5055 linear Hall sensor and cap magnet, firmware trip at about 0.7 mm; replaces the D-011 ESE22MV21 switch; cap return springs | Ended by [D-164](#d-164): no touch sensor |
| [D-014](#d-014) | 2026-09-30 | Chassis / rear keel (J09, J10) | Rear TCRT keel closed in CAD: M3 × 30 into crossmember inserts, bezel-and-shim TCRT retention with ±2 mm height, dovetail shoe, J10-10 disconnect at the keel with a route behind the crossmember | ACTIVE for the keel and its shoe; sensor mount by [D-150](#d-150) |
| [D-015](#d-015) | 2026-09-30 | Chassis / rear TCRT (CH-020, J09B) | Custom passive TCRT board that floats on the seated sensor; J10-10 becomes +3V3, GND, TCRT_OUT (ADC), LED_EN | SUPERSEDED by [D-016](#d-016) |
| [D-016](#d-016) | 2026-09-30 | Chassis / rear TCRT (CH-020, J09B) | No board: TCRT soldered to a GH4 lead that plugs into C3 J10-10; LED switch and load on PCB-10 | ACTIVE: no board in the keel. Plug and circuit by [D-157](#d-157) |
| [D-017](#d-017) | 2026-09-30 | Chassis / rear keel wear parts (CH-009, CH-010) | Recommendation: PETG for the wear shoe and the TCRT bezel; UHMW-PE tape on the shoe as an optional upgrade | ACTIVE; both printed in PETG |
| [D-018](#d-018) | 2026-09-30 | Chassis / parts chosen | Pololu #2691 ball caster and Samsung 25R cells settled; recommendations for the other parts | ACTIVE for caster and cells; the rest by [D-019](#d-019) and later |
| [D-019](#d-019) | 2026-09-30 | Chassis / drivers, front sensor, magnet, battery protection | Two Adafruit #3297 boards, one per motor; Sharp GP2Y0A21; Ø3 × 1.5 mm magnet; TIFPS0629 protection board | ACTIVE; all here, drivers mounted |
| [D-020](#d-020) | 2026-09-30 | Chassis / nose springs (CH-066) | Industrybuying RS PRO 821245 selected for purchase; retain 9/6 mm installed gaps pending force and guidance tests | SUPERSEDED by [D-134](#d-134) |
| [D-021](#d-021) | 2026-09-30 | Chassis / rear floor sensor (CH-020) | Bare Vishay TCRT5000 selected; Robu comparator module excluded from the designed keel interface | ACTIVE; sensor wired, held by [D-150](#d-150) |
| [D-022](#d-022) | 2026-09-30 | Chassis / fastener sourcing | Use best available supplier candidates after OnlyScrews checks; define J12/J13 nominal screw stacks | Closed: every fastener is in hand |
| [D-023](#d-023) | 2026-09-30 | Chassis / fastener availability update | CH-035 and CH-038 reported available; CH-030/055/060 remain unsourced | Closed: every fastener is in hand |
| [D-024](#d-024) | 2026-09-30 | Chassis / remaining fastener source leads | ACME low-head screw family and Dalloyed grub-screw family added as Indian quote/sample leads | Closed: every fastener is in hand |
| [D-025](#d-025) | 2026-09-30 | Chassis / mixed CSK fastener assortment | Mixed M3/M4/M5 kit may cover CH-038; M4 CSK does not fit CH-035 | Closed: every fastener is in hand |
| [D-026](#d-026) | 2026-09-30 | Chassis / battery and ballast CAD (CH-022, CH-038, J12) | BOM and CAD reconciled: 1.1 mm cell gap, countersunk CH-038 seat, 350 mm TCRT mass note; chassis-v1.step rebuilt | ACTIVE for the cell spacing; bar dropped by [D-158](#d-158), pack by [D-155](#d-155) and [D-156](#d-156) |
| [D-027](#d-027) | 2026-09-30 | Chassis / purchased-part models (CH-017, CH-018; J08A/J08C) | Vendor STEP for the A21 and a board-file STEP for the #3297 replace boxes; A21 ears trimmed, lead soldered, nose lid/cap reworked for the real package | ACTIVE for the lid; ears stay on and the wires go on the back, [D-154](#d-154) |
| [D-028](#d-028) | 2026-10-01 | Chassis / battery tub interfaces (J11A, CN-05) | Shell opening sized to the hatch; front hatch bosses moved onto the tub front wall; bosses cut to Z 39.5 and the pack disconnect lifted 3 mm; IMU screw overlap recorded as accepted | ACTIVE; printed |
| [D-029](#d-029) | 2026-10-01 | Chassis / nose lid (J08) | GP2Y soldered-lead reserve 3.0 to 2.0 mm, so the lid hump (top Z 57.6) clears the front panel's lift-off path | ACTIVE; printed |
| [D-030](#d-030) | 2026-10-01 | Chassis / frame fasteners, pack restraint, driver mounts (J05, J06, J11A, J11B, J12, J13, J15B, J16; CH-030, CH-055, CH-060) | J05/J06 inserts moved into the rail tongues; all frame, hatch and driver hardware modeled and added (CH-073–CH-082); pack strapped to the hatch; DIN 7984 → ISO 7380; set screw = M3 × 3 faced to 2.5 | ACTIVE for the frame screws; J05, J06 and J16 by [D-033](#d-033), straps by [D-156](#d-156), set screw by [D-153](#d-153) |
| [D-031](#d-031) | 2026-10-02 | Chassis / driver boards (J15B), inline motor pairs, motor face screws | #3297 boards turned long side along Y at X 38.5–56.3, posts at X 41.05; inline pairs re-placed; face-screw heads modelled as ISO 7380 domes; `check_layout.py` 119/119 | ACTIVE; boards mounted, their leads by [D-148](#d-148) |
| [D-032](#d-032) | 2026-10-02 | Chassis / main fuse holder (CH-028) | Inline Littelfuse 0FHA0001ZXJ ATO holder on a printed front-deck bracket above the +Y channel; the old channel envelope could not hold any ATO fuse | ACTIVE for the place; shelf by [D-130](#d-130). Fuse and holder for the finished robot are open ([D-155](#d-155)) |
| [D-033](#d-033) | 2026-10-02 | Chassis / frame print units and hub cap (J03, J05, J06, J16; CH-001, CH-012, CH-058, CH-059, CH-073–CH-075, CH-077) | Each frame end printed as one module (deck + rails + crossmember), removing J05/J06/J16 and ten screws and inserts; hub cap held by one central M3 into the tapped stub end instead of six M2 | ACTIVE; printed and assembled |
| [D-034](#d-034) | 2026-10-03 | Body / audio speaker (BO-001; BO-002–BO-006 registered) | Speaker: Visaton K 50 WP 8 Ω (art. 2915), element14 India 1683894; body audio chain entered in the project BOM | ACTIVE; speaker here |
| [D-035](#d-035) | 2026-10-03 | Body / audio bench amplifier (BO-007) | SmartElex MAX98357A I²S breakout (Robocraze) as the bench amplifier until PCB-05 exists | SUPERSEDED by [D-094](#d-094): it is the robot's amplifier now |
| [D-036](#d-036) | 2026-10-03 | Body / audio microphones (BO-012, BO-005) | Mic IC: Infineon IM73D122V01XTMA1, element14 India 4125831; four-mic array (two per ADAU7002 lane), not six | SUPERSEDED by [D-094](#d-094) (four bought microphones) |
| [D-037](#d-037) | 2026-10-03 | Body / microphone mounting (BO-005, BO-006, BO-013, BO-014) | Mic boards mount on gasketed shell bosses with two M2 thread-forming screws and a soldered GH lead, not on the frame | ACTIVE for the microphone openings; mounting by [D-095](#d-095) and [D-158](#d-158) |
| [D-038](#d-038) | 2026-10-03 | Power boards (PCB-01, PCB-03, PCB-10; CH-017, CH-023, CH-041–CH-043; CH-083–CH-086 registered) | PCB-03 drive feed re-specified for the DRV8833: SMBJ8.5A bus TVS, VM entry, AND-gate sleep, latched FLT, INA181 feed monitors; TIFPS0629 bench acceptance window; 04-pcbs home and board register; PCB-12 assigned to the C2 head carrier | SUPERSEDED by [D-093](#d-093) and [D-157](#d-157); its motor-driver facts still hold |
| [D-039](#d-039) | 2026-10-04 | Harness (W01–W39, J-PK, J2-1, J3-1, J3-4, J8-1; CH-025–CH-027, CH-041, CH-042, CH-083; HN-001–HN-010 registered) | Fused pack feed split at butt splices beside the fuse (W04, J2-2 deleted); J-PK is the isolator; NTC break is a JST SM 2p in the +Y channel; Micro-Fit+ only on AWG16/18 UL1061, Micro-Fit 3.0 on AWG22, pre-crimped GH; J3-4/J8-1 to Micro-Fit 3.0; full wire list, pinouts and service breaks in 05-harness | SUPERSEDED by [D-093](#d-093), [D-144](#d-144), [D-157](#d-157) and [D-158](#d-158) |
| [D-040](#d-040) | 2026-10-04 | Charge path (PCB-02, PCB-13 registered; CH-041, HN-003; BO-015–BO-017 registered) | Charge inlet moves to a panel-mounted board PCB-13 (GCT USB4140, TVS2200, ESDA25W, STUSB4500, input P-FET) in a pocket that takes any compliant plug; charger straps closed: D+ tied to D−, BATP sense, TS 8.45 k / 324 k for 0–50 °C, 20 V-rated input | SUPERSEDED by [D-093](#d-093) and [D-158](#d-158) |
| [D-041](#d-041) | 2026-10-04 | Body / power button; E-stop removed (BO-018 registered; CH-041, CH-042, CH-046, HN-001, HN-004; W40, J2-9; W22, J3-7, W38 removed) | No E-stop: the rear red mushroom becomes the momentary power button (LTC2954 `PB`, GH2 `J2-9` on PCB-02's +Y edge, 10 k wetting pull-up); a press also resets `SYSTEM_ARM`, so it stops the motors in hardware; the latching NC IDEC XA1E is replaced by a 16 mm momentary 1NO mushroom in the same well | ACTIVE: no E-stop, one red button. Its wiring by [D-157](#d-157) |
| [D-042](#d-042) | 2026-10-04 | Body / compute retention and cooling (BO-033–BO-042; CH-084; W41, J9-4) | Pi 5 screwed to a vented three-point compute tray (rear −Y lug, front −Y column, rear +Y block); Active Cooler on its push pins with tip keep-outs; BO-040 2-wire 4010 side intake fan on a +Y frame web, switched on/off by Pi GPIO24 through a MOSFET on PCB-09 (`J9-4`, `gpio-fan`); +Y shell grille and collar, rear-panel vent slots, open floor as the outlet | ACTIVE for the tray; fan by [D-043](#d-043), always on since [D-157](#d-157) |
| [D-043](#d-043) | 2026-10-04 | Body / enclosure fan vs mic ports (BO-040, BO-041; W41) | The +Y enclosure fan shrinks from a 4010 to the purchased 3010 hydraulic model and moves to X 17.5, Z 107, midway between the +Y mic ports: grille edge 24.1 mm from FRONT_L (was 14) and 25.9 mm from REAR_L; mic array unchanged | ACTIVE |
| [D-044](#d-044) | 2026-10-04 | Body / head yaw stage (BO-043–BO-050, BO-056–BO-062; PCB-08/14; W37/W42/W43) | 61810-2Z bearing cartridge, 1:1 printed scissor spur pair, ±62° hard stops and FFC clock-spring cassette | ACTIVE for bearing, gears and stops; servo by [D-047](#d-047), spring by [D-127](#d-127), ribbon cassette dropped by [D-107](#d-107) |
| [D-045](#d-045) | 2026-10-05 | Body / service-panel internal frames (BO-022, BO-023, BO-053; BO-031; BO-063 registered) | Internal panel frames printed as part of the shell, not bonded; bosses lengthened to 7.1–7.7 mm with M3 × 6 heat-set inserts for the M3 × 8 machine screws | ACTIVE; part of the shell print |
| [D-046](#d-046) | 2026-10-07 | Head / pitch and roll actuators (HD-001 registered; RP-01 `ACT-01` overridden for pitch/roll) | Feetech STS3045M (metal gear, coreless, 34.8 g) for pitch and roll, replacing the XC330-M288; fastest pitch moves capped at 70% speed; head rail setpoint must rise above the servo's 4.8 V minimum; yaw servo and bus protocol open | ACTIVE; servos here and tested |
| [D-047](#d-047) | 2026-10-07 | Body / yaw servo (BO-043) | Waveshare ST3215-HS on a 12 V yaw-only rail on PCB-03 replaces the D-044 XC330-M181-T: speed margin first, one Feetech protocol with D-046; STS3250 fallback on lash, XC330-M181 if no Feetech case fits | ACTIVE; servo here and tested, regulator by [D-132](#d-132) |
| [D-048](#d-048) | 2026-10-07 | Body / ST3215-HS yaw integration and compute-stack shift (BO-043, BO-056, BO-061; CH-084 PCB-09, CH-086 PCB-10, PCB-04; W15) | HS on the true horn axis, horn up, case to -X, 7.6 mm lower, clamped by four M2 screws to a frame ring; Pi, cooler, tray bosses and PCB-09 move +10 X / -6 Y; tray +Y edge to Y 23.5; C3 Z 92 header row repacked | ACTIVE; drive hub by [D-152](#d-152) |
| [D-049](#d-049) | 2026-10-08 | Head / STS3045M pitch and roll installation (HD-002–HD-007; head v1 CAD, A0, body v1 hand-off) | Roll servo on an ear plate driving the spindle through a goBILDA 25T-to-Ø6 coupler, rear bearing forward; pitch servo on the pitch frame with its horn screwed to a widened +Y yoke leg; CF-filled yoke legs; rear trim off-axis; A0 re-solved | ACTIVE; roll drive by [D-120](#d-120) |
| [D-050](#d-050) | 2026-10-09 | Head / yoke legs and turntable restyle (M011-Y, M012; head v1 CAD, mass tree, body v1 hand-off) | Both yoke legs become one faceted design inscribed in the D-049 free corridor (plinth, waist, arm), replacing the +Y leg's stair-stepped raster outline, ledge and box foot; disc rim tapers R62.5 to R58.5; opaque presentation model | ACTIVE |
| [D-051](#d-051) | 2026-10-10 | Head / passive pitch pivot and yoke-leg joints (HD-008–HD-011; M011-Y, M012; head v1 CAD, mass tree, body v1 hand-off) | −Y pivot becomes an MR106ZZ in the −Y leg pad, a flush printed retainer and a Ø6 D-shaft pin into a D-bore boss on the pitch frame; each leg plinth keys over a block on the disc top and takes two M2 screws from its inner face | ACTIVE |
| [D-052](#d-052) | 2026-10-10 | Body + head / yaw cable path (BO-045, BO-050, BO-058, BO-062; M012; W37/W42/W43) | The cassette FFCs enter the drum through a full-height slit at 0° (wraps 150°/90°), fold once and plug into three vertical PCB-14 joiner boards held in rotor posts under the hub shoulder; the head FFCs rise from their upper ZIFs through a Ø21 disc bore into a 12.5 × 1.5 mm channel, demating with the disc on; hub bore R13.15, disc pilot R10.5–13 | SUPERSEDED by [D-107](#d-107) |
| [D-053](#d-053) | 2026-10-10 | Head / assembly paths (HD-012–HD-016; M002, M010, M011-Y, M019a) | Split skin, pitch-stop entry channel, pivot service ports, roll spindle joint and display retention | ACTIVE; pins and screws uncut since [D-158](#d-158) |
| [D-054](#d-054) | 2026-10-10 | Head / camera housing restyle (M019a; head v1 CAD) | The 46 mm crown and its hipped roof cap become a slim raked fin: the crown narrows to 40 mm with 3 mm top chamfers and keeps its flat top to X −24; the skin hood behind it rakes down at 35.5° to the roof, about 25 mm long instead of running back to X −78 | ACTIVE; front by [D-056](#d-056) |
| [D-055](#d-055) | 2026-10-10 | Body / shell review fixes (BO-019, BO-024; body v1 CAD) | Remove the Layout 02 front badge land that sat inside the speaker cup; raise the enclosure fan, web opening and +Y grille 3 mm (Z 110) so the grille clears the wheel-arch pod; teardrop fan collar for the roof-down print; drill the Ø2 mic ports after printing | ACTIVE |
| [D-056](#d-056) | 2026-10-11 | Head / camera fin front section (M019a; head v1 CAD) | The D-054 fin becomes trapezoidal from the front: sides slope in from 44 mm at Z 85 to a 34 mm flat top at Z 104, replacing 40 mm vertical sides with 3 mm top chamfers; the rake, depth and hood are unchanged | ACTIVE |
| [D-057](#d-057) | 2026-10-13 | PCBs / register numbering (CH-064; final v1 CAD) | The custom nose Hall carrier, listed in the board register only by its BOM ID CH-064, becomes **PCB-15**; the BOM line stays CH-064 | SUPERSEDED by [D-157](#d-157) |
| [D-058](#d-058) | 2026-10-14 | PCBs / design toolchain (all custom boards; 04-pcbs workflow) | Design every custom board in **KiCad 10**, with `kicad-cli` running the electrical and layout checks and the fab and STEP exports, **Freerouting** for autorouting, and **JLCPCB** as the default fab and assembler | SUPERSEDED by [D-157](#d-157) |
| [D-059](#d-059) | 2026-10-14 | PCBs / PCB-15 seat relief (CH-064; final v1 CAD) | Cut a 0.9 mm relief pocket into the nose seat behind the Hall board, so C1, R1 and C2 all go on the board's back face; the cut is made in `final/v1/cad`, not in the chassis source | ACTIVE for the pocket, which is printed; no board since [D-154](#d-154) |
| [D-060](#d-060) | 2026-10-14 | PCBs / layout method (all custom boards; 04-pcbs workflow) | LLM-driven layout uses **KiCad 10.99 nightly** through KiPy and computer-use tools, places parts one at a time or in small functional groups, and routes by hand-planned octolinear buses with current-sized tracks; **no autorouter**. Replaces D-058's KiCad version and Freerouting | SUPERSEDED by [D-157](#d-157) |
| [D-061](#d-061) | 2026-10-25 | PCBs / fab-neutral design rules (all custom boards; 04-pcbs workflow) | Design every board to the **strictest of JLCPCB, Lion Circuits and PCB Power** standard 2-layer limits, so either the Chinese default or an Indian fab can make it; choose the fab by quote at procure. Replaces D-058's "layout follows JLCPCB's limits"; JLCPCB stays the default | SUPERSEDED by [D-062](#d-062) |
| [D-062](#d-062) | 2026-10-25 | PCBs / fab shortlist and design rules (all custom boards; 04-pcbs workflow) | Only **JLCPCB, PCBWay and Lion Circuits** make Makad boards. Every layout meets the strictest standard 2-layer limits of the three, with Lion Circuits' **MII (Make in India)** service as the target, which sets the vias at 0.35/0.67 mm and 0.31 mm via spacing. PCB Power is dropped. Replaces D-061 | SUPERSEDED by [D-157](#d-157) |
| [D-063](#d-063) | 2026-10-25 | Chassis / nose: PCB-15 moved 0.4 mm back (CH-064, CH-065; final v1 CAD) | The nose Hall board and its 1.0 mm slot move **0.4 mm back** (board X 126.2–127.0). The relief pocket deepens to 1.3 mm. U1 then clears the cap magnet at the 3 mm stop by 0.195 mm in the worst case, where D-013 had assumed 0.1 mm and the real part could hit it by 0.205 mm | ACTIVE for the slot; it holds the bare chip since [D-154](#d-154) |
| [D-064](#d-064) | 2026-10-25 | PCBs / workflow order (all custom boards; 04-pcbs workflow) | **Design every board first**, one at a time, then procure them together in shared orders, then integrate. Replaces the one-board-at-a-time path through all three stages | SUPERSEDED by [D-157](#d-157) |
| [D-065](#d-065) | 2026-10-26 | Head / crown: PCB-11 status LED socket, part and circuit (CH-085; final v1 CAD) | A printed **socket fused inside the crown** holds the PCB-11 board and the light pipe, which nothing held. The LED is the **WS2812B-2020-V6** (LCSC C52917434), not the pre-V6 C965555 the BOM named. PCB-11 gains **C1 100 nF** and **R1 330 Ω** in DIN, and its wire pads move to the back's right half | SUPERSEDED by [D-157](#d-157) (a plain LED, optional) |
| [D-066](#d-066) | 2026-10-26 | Body / audio: PCB-06 L/R strap and mic source (BO-005, BO-012) | One PCB-06 design serves all four positions; the LR strap is an **assembly variant**: two 0402 1 kΩ footprints, R_L (LR to GND) and R_R (LR to 3V3), and the fab fits exactly one. The mic is **bought by the builder from element14 India** (4125831, UK stock) and supplied to the fab, not bought by the fab from its own stock. Amended: MK1's sound-hole seal ring pulled back to R 0.63 (0.23 mm from the hole), with a scoped 0.2 mm rule | SUPERSEDED by [D-093](#d-093) |
| [D-067](#d-067) | 2026-10-27 | Body / audio: PCB-05 inputs, mounting and CR-01 (BO-002, BO-006, BO-064; final v1 CAD) | PCB-05 takes **5 V on W12 only**; `CA-06` **CR-01 is accepted** (GPIO22 SDI1, GPIO23 `AMP_SD`); **no power-good path**: `AMP_SD` drives SD_MODE through 2.2 kΩ; mics map `J5-2` REAR_L, `J5-3` FRONT_L, `J5-4` REAR_R, `J5-5` FRONT_R; ferrite + 2.2 Ω + 10 µF mic rail; two layers. The board **hangs from the frame** on three 8 mm M2 SMT spacers and ISO 7380 M2 screws from above, and goes in after the compute tray. Amended at board set-up (J7 tails clipped, spacer holes plated) and at placement (one rear and two front spacers; `J5-1` 2 mm toward −Y) | SUPERSEDED by [D-093](#d-093); the mute pin (GPIO23) stands |
| [D-068](#d-068) | 2026-10-27 | Body / electronics: PCB-10 C3 carrier inputs, mounting, DevKitC and parts (CH-044, CH-045; final v1 CAD) | The C3 module is held by the **two lower M2.5 screws and two printed hooks** over the board's top edge (the upper screws sat under the DevKitC); the uprights get **pin-tail reliefs**. The DevKitC is **genuine Espressif ESP32-S3-DevKitC-1-N8 v1.1** only, modelled from Espressif's drawing (rows 22.86 mm, not the CAD clone's 25.4). Watchdog: **TPS3436CCCBGDDFRQ1** (the BD-10 fallback; the CFDBE has no stock anywhere reachable) from **Mouser India**; link transceiver on a SOIC-8 footprint (THVD1451DR or MAX3490EESA+); Schottky in the `J10-1` feed against USB back-feed; GPIO map v0.2; `J10-2` named by direction. Amended at board set-up: the board grows 6 mm down (70 × 49.5, notched over a DRV8833 terminal block) for a third connector row; at placement: **four layers** (In1 GND, In2 +3V3), `J10-2` reordered, GPIO map v0.3 | SUPERSEDED by [D-157](#d-157) |
| [D-069](#d-069) | 2026-10-29 | Body / electronics: PCB-13 charge inlet inputs (BO-015; final v1 CAD) | The rear-panel pin relief widens **9.60 → 10.60 mm** so GCT's USB4140 stake copper clears the seat (`DROID_CUTS`); J1 **hand-soldered** by the builder, the fab assembles the +X face only; **1 oz, two layers, 1.6 mm**; NVM test pads on a **2.54 mm grid** for P75 pogos; actives from **element14 India** (USB4140, STUSB4500, STL6P3LLH6, ESDA25W) and **Mouser India** (TVS2200DRVR); `W16`/`J2-8` interface and PCB-02 back-face keep-out fixed | SUPERSEDED by [D-093](#d-093) |
| [D-070](#d-070) | 2026-10-29 | Chassis / wheels: print fixes (CH-004, CH-005, CH-056, CH-058; J03, J14; final v1 CAD) | The hub-cap clocking **pegs move onto the hub** and the holes into the cap (each in a Ø3.7 boss), and the cap column is trimmed flush, so the cap prints underside down with no supports; the **tyre is printed in its free state** (Ø73.6 bore, 19.3 wide; `PRINT_STATES`), the assembly keeps the fitted state; the **rim prints lip side down**; **Loctite 222** on the wheel screws; left and right tyres are **one part** (amends D-009's "not interchangeable") | ACTIVE; printed |
| [D-071](#d-071) | 2026-10-30 | Chassis / axle stack: assembly fixes (CH-001, CH-012, CH-051, CH-089; J01, J02, J03; final v1 CAD) | The stub flange shrinks **Ø24 → Ø21** so a straight key reaches the housing screws with the stub in; the motor is aligned with a printed **alignment plug** (CH-089, a tool) in the bearing seat, because the face screws cannot be reached once the bearings and stub are in; the housing's screw holes close **Ø3.4 → Ø3.2** so it refits where the motor was aligned; a **notch** in the carrier hub clears the set-screw key; print orientations recorded (housing inboard face down, carrier outboard face down); the housings are the fit test, no bore coupons | ACTIVE; assembly order by [D-151](#d-151) |
| [D-072](#d-072) | 2026-10-30 | Chassis / axle stack: motor-to-axle follow-up (CH-053, CH-055, CH-089; J01, J02, J03; final v1 CAD) | The housing screws go **M3 × 18 → M3 × 16**: an 18 mm screw at its long limit bottomed out in its blind hole before it clamped the cap; the alignment gets an **error budget** of 0.05 mm: the plug becomes a close sliding fit (Ø15.8 → Ø15.96) and the housing screws are tightened only after the set screw is in and the stub has turned; **tightening torques** for every axle screw (0.2–0.6 N·m) and one **check of the face screws after the run-in**; the motor's rear needs no support (closed by calculation); the **encoder plug's direction** joins the motor assumptions, with every direction checked (up is out: PCB-04), and PCB-04 gets an underside keep-out over the motor cables | ACTIVE; the motor's rear end by [D-159](#d-159) |
| [D-073](#d-073) | 2026-10-31 | Body / electronics: PCB-09 header audit (CH-084; CA-06) | Preserve I²C1 on labelled SDA/SCL/GND service pads without added pull-ups; fit 4.7 kΩ pull-ups on both UART TX lines; retain GPIO24 and the 100 kΩ fan-gate pull-down | SUPERSEDED by [D-157](#d-157) |
| [D-074](#d-074) | 2026-10-31 | Body / electronics: PCB-09 socket strip (CH-084; final v1 CAD) | Extend only the strip's +Y edge from world Y 20.9 to 22.4 mm so both socket rows carry full copper and edge margin; core Z, bridge and wide area unchanged | SUPERSEDED by [D-157](#d-157) |
| [D-075](#d-075) | 2026-10-30 | Chassis / frame print: insert and screw holes | Holes for the melted-in inserts made 0.4 mm smaller than the insert and deeper; no test coupons | Printed. For new prints replaced by [D-161](#d-161) |
| [D-076](#d-076) | 2026-10-30 | Chassis / frame print: which way up | Front module tub down, rear module deck down, hatch outer face down; undersides filled flat | ACTIVE; printed |
| [D-077](#d-077) | 2026-10-31 | Chassis / body bolts | M4 × 8 inserts in the deck at three of the four body bolts; order of building the frame | ACTIVE; inserts in |
| [D-078](#d-078) | 2026-10-31 | Chassis / frame details | Notch in the hatch so the front-left body bolt comes out; tightening torques | ACTIVE; printed |
| [D-079](#d-079) | 2026-11-01 | Chassis / nose and keel: inserts, holes, shims | M3 × 6 inserts everywhere, 1.2 mm shims under the floor sensor, stronger wear-shoe tongue | ACTIVE; floor sensor mount by [D-150](#d-150) |
| [D-080](#d-080) | 2026-11-01 | Chassis / nose and keel print: which way up | A print direction and supports for each of the seven parts | ACTIVE; printed, touch cap in PETG |
| [D-081](#d-081) | 2026-11-01 | Chassis / nose and keel: putting together and taking apart | Lid slides 12 mm forward, then lifts; short 2 mm key for the pod; torques | ACTIVE; floor sensor by [D-150](#d-150) |
| [D-082](#d-082) | 2026-11-02 | PCB-02 / arm and permit signals | Two extra signals so the board can arm the motors safely | SUPERSEDED by [D-093](#d-093) |
| [D-083](#d-083) | 2026-11-02 | PCB-02 / mounting hole | One hole moved clear of the button plug | SUPERSEDED by [D-093](#d-093) |
| [D-084](#d-084) | 2026-11-03 | PCB-02 / part placement | All parts on one face of 50 × 36 mm | SUPERSEDED by [D-093](#d-093) |
| [D-085](#d-085) | 2026-11-03 | PCB-02 / smaller parts | Seven chips in smaller packages to make room for tracks | SUPERSEDED by [D-093](#d-093) |
| [D-086](#d-086) | 2026-11-03 | PCB-02 / both faces | Small logic parts moved to the back | SUPERSEDED by [D-093](#d-093) |
| [D-087](#d-087) | 2026-11-03 | PCB-02 / back face | Tiny resistors and capacitors allowed over PCB-13 | SUPERSEDED by [D-093](#d-093) |
| [D-088](#d-088) | 2026-11-03 | PCB-02 / charger pins | Charge-enable tied low, one pin left open | SUPERSEDED by [D-093](#d-093) |
| [D-089](#d-089) | 2026-11-04 | PCB-02 / design rules | Finer JLCPCB rules for this board only | SUPERSEDED by [D-093](#d-093) |
| [D-090](#d-090) | 2026-11-06 | PCB-02 / two links | Two 0 Ω links to finish the routing | SUPERSEDED by [D-093](#d-093) |
| [D-091](#d-091) | 2026-11-06 | PCB-02 / test pads | Bench header replaced by three test pads | SUPERSEDED by [D-093](#d-093) |
| [D-092](#d-092) | 2026-11-06 | PCB-09 / socket, standoffs, layers | Samtec Pi socket, standoffs on the Pi's holes, four layers | SUPERSEDED by [D-157](#d-157) |
| [D-093](#d-093) | 2026-11-06 | Architecture: minimal safety and bought modules | Replaces RP-02 `BD-01`: minimal safety, pack charged outside the robot; PCB-02/03/04/05/06/07 bought, PCB-13 deleted; custom boards are PCB-08, 09, 10, 11, 12, 14, 15 | ACTIVE: minimal safety, bought modules, charging with the robot off. Boards by [D-157](#d-157), charging plugs by [D-156](#d-156) and [D-158](#d-158) |
| [D-094](#d-094) | 2026-11-07 | Bought module selection for D-093 | Pololu HP switch, 2 × S18V20ALV (head 5.5 V, yaw 11.1 V), 2 × S13V30F5 (Pi, shared 5 V), INA226, LSM6DSOX, MAX98357A, 4 × INMP441, ISDT PD60; PCB-12 stays custom | ACTIVE; neck regulator by [D-132](#d-132), motion sensor by [D-126](#d-126), current monitor dropped by [D-157](#d-157) |
| [D-095](#d-095) | 2026-11-07 | Final v1 CAD for D-093/D-094 (plan level 4) | Bought modules group; tub/tray/rear bays; XT30 + XH rear-panel ports; JST PA balance break in the 13.5 mm channel; INMP441 bosses; amp bracket; IMU adapter; PCB-08 servo plug; a_tip 1.670 neutral / 1.646 worst pose | ACTIVE for the modules' places; rear ports dropped by [D-158](#d-158), balance plug by [D-156](#d-156) |
| [D-096](#d-096) | 2026-11-07 | D-093 harness power stars and body-lift breaks (plan level 5) | Rear insulated switched star after M6; one fused chassis→body feed and one switched body→chassis feeder; two S18 output breaks; seven chassis signal breaks, 11 body-lift plugs after pack removal | ACTIVE for the two power feeds between chassis and body; hold lifted by [D-108](#d-108), joints and charge branch dropped by [D-158](#d-158), plugs by [D-157](#d-157) |
| [D-097](#d-097) | 2026-11-07 | BOM and firmware for D-093 | BOM reconciled (14 superseded, 12 rescoped, 18 new rows); firmware requirements in 04-software; PCB-09 rev A GPIO access gap found | Done |
| [D-098](#d-098) | 2026-11-07; amended 2026-11-08 | PCB-09 rev B service access for D-096 | Keep button sense and M1 OFF under Pi control; expose GPIO12/13 and an INA226 `i2c-gpio`/3V3/GND termination; preserve I²C1 only on TP1/TP2 | SUPERSEDED by [D-157](#d-157) |
| [D-099](#d-099) | 2026-11-07 | Body-lift CAD and chassis front export | D-096's four body-lift plugs and star splices placed (check 26/26); front frame STL re-exported with the D-095 hole and pilots (13/13) | Done; joints dropped by [D-158](#d-158) |
| [D-100](#d-100) | 2026-11-09; amended 2026-11-09 | PCB-08 inputs: head rail 6.3 V, 7/7 power map, signal-only sideband, generic cassette FFC, stepped ZIF stack | M2 set to 6.3 V; J8-6 7/7 head power; J8-7 carries no power; three cassette FFCs are one generic 0.3 mm 22-way FFC; FH34SRJ pair stepped on the top face (probe 14/14) | ACTIVE: the head runs on 6.3 V. Board by [D-157](#d-157), ribbons by [D-107](#d-107) |
| [D-101](#d-101) | 2026-11-10 | PCB-14 rev A: straight-through joiner map and a 4.5 mm board pitch | J1 contact n joins J2 contact 23−n (one conductor keeps one X); boards at a 4.5 mm pitch so FH34SRJ actuators open in place; rotor posts rebuilt in final CAD; fit 22/22 | SUPERSEDED by [D-107](#d-107) |
| [D-102](#d-102) | 2026-11-10 | PCB-12 rev A: signals-only C2 carrier replacing the C2 tray | PCB-12 carries the ESP32-S3-Zero, RS-422 head link, servo-bus buffers and display RS-485 on three GH headers; head FFCs end at a separate head-harness break; the board replaces the tray's front wall (22 → 30 × 43.5 mm); fit 7/7 through the roll/pitch envelope | SUPERSEDED by [D-157](#d-157) |
| [D-103](#d-103) | 2026-11-10 | PCB-16 head junction: the head FFCs end on a passive board on the yaw disc | W42/W43 head FFCs plug into two FH34SRJ on a board lying on the disc top beside the +Y leg foot, under the sweep floor; wires from per-net pads to the servos, PCB-12 and D1; pitch/roll wire crossings and the CSI path stay open; fit 7/7 | SUPERSEDED by [D-107](#d-107) |
| [D-104](#d-104) | 2026-11-10 | Head wire bundle across the pitch joint through a hollow −Y trunnion, inside the −Y leg | Fixed Ø10 × 1 tube in the −Y leg pad, 6700-2Z in a grown pitch boss (D-051 pin, MR106ZZ, retainer out); closed 6.4 × 2.6 mm channel inside the leg from a plinth tunnel to a side window in the tube; flat two-row bundle; branch routes to the pitch servo and across the roll axis to PCB-12; check 7/7 over 30 poses | SUPERSEDED by [D-107](#d-107) |
| [D-105](#d-105) | 2026-11-11 | Camera ribbon across pitch and roll in a free loop behind the head | Yaw crossing stays in the cassette; 140 mm C-loop from a yaw-carried bracket (printed, two CF tubes, a fourth PCB-14) to a clamp on the rear cover on the roll axis (roll only twists it); static generic FFC to the bracket (W45), Pi standard-mini 300 mm loop cable (W46); check 10/10, R min 15.4 mm; amended 2026-11-12: copper ballast (+11.1 g), worst-yaw a_tip 1.6152 (2.1 %), fourth PCB-14 integrated, bench tests in 05-harness | SUPERSEDED by [D-107](#d-107); bar dropped by [D-158](#d-158) |
| [D-106](#d-106) | 2026-11-13 | Chassis harness routed in CAD; print features and body-lift plug moves it needs | Every chassis wire run of 05-harness §4 drawn as reserve chains; found and fixed: J10-8 nose run buried by the D-076 fill (tunnel), no deck passage for W03a (slot), J-BAT/J-CHASSIS/J-S18-Y leads with no exit room (plugs moved), right motor inline pair on PCB-10 (moved), TCRT riser in the shell (re-routed); fuse-holder tie tunnel, two deck and two tub-plate tie lugs; front module and CH-106 re-exported; check 134/134 | ACTIVE; driver leads by [D-148](#d-148) |
| [D-107](#d-107) | 2026-11-13 | Head umbilical: one bundle up the yaw axis replaces the head ribbon, joiner, trunnion and bracket path | All head wires and the camera link rise through the yaw disc's bore and enter the head's underside as loose wires (amended the same day: the rear hose first selected failed its study and is withdrawn); camera stays SC0874 on the Arducam B0091 passive HDMI pair with its cable stripped to loose pairs in the neck; PCB-14 and PCB-16 retired, PCB-08 to rev B without ribbon sockets, D-051 pivot and solid −Y leg restored; plan in head-umbilical-plan.md | ACTIVE for the route up the neck; seven wires by [D-157](#d-157), camera ribbon and wall by [D-158](#d-158) |
| [D-108](#d-108) | 2026-11-15 | Harness electrical HOLD lifted | Builder accepts the ~16 A all-loads-stalled, flat-pack case as unlikely and releases the chassis/body harness for build; kept: W02P not built until cell-end tap protection (CH-103), no R010 in the switched-bus path, one closed-body normal-duty heat check of M1 at first power-up | ACTIVE; one heat check left (test N1) |
| [D-109](#d-109) | 2026-11-15 | Body harness design choices ([body-harness-plan](../../archive/build-records/harness/body-harness-plan.md)) | Mic leads break at four 2.54 mm locking headers on an enlarged hub; M4/M5 roles chosen from CAD lengths; J6 rear break is a Micro-Fit 3.0 1×6; W17 travels with PCB-08; HN-006-style shared-5 V splices; second (−) charge splice; speaker inline break; fused body tie lugs; 5 mm signal/power segregation | ACTIVE for the regulators' roles; plugs and joints by [D-157](#d-157) and [D-158](#d-158) |
| [D-110](#d-110) | 2026-11-17 | Head BOM and receipt | Register display HD-029, camera HD-030 and C2 HD-031; record BO-001 speaker received | Done; camera by [D-118](#d-118), no head controller since [D-157](#d-157) |
| [D-111](#d-111) | 2026-11-17 | CH-103 balance taps | Pack-carried potted three-fuse carrier at the +Y service window, Littelfuse 0466001.NRHF per tap | SUPERSEDED by [D-115](#d-115), then dropped by [D-155](#d-155) |
| [D-112](#d-112) | 2026-11-17 | CH-099 current monitor | Select 4 mΩ, 3 W Littelfuse WPC2512QLR004FWR shunt on paper | Dropped by [D-157](#d-157) |
| [D-113](#d-113) | 2026-11-17 | HN-006 tub distribution | Two WAGO 221-415 five-conductor lever splices, one per polarity; explicit 1×AWG16 plus 4×AWG18 tails per housing | ACTIVE; parts here |
| [D-114](#d-114) | 2026-11-18 | Review of D-110–D-113 | CH-103 reopened (removal fails); wheel-arch pilot Ø4.10 and ST3215-HS case envelope recorded; records corrected | Closed |
| [D-115](#d-115) | 2026-11-18 | CH-103 balance taps | Option A: low-profile fuse card on the PCB-01 BMS, taps from its pads, 0.6 mm relief in CH-106 | SUPERSEDED by [D-116](#d-116), then dropped by [D-155](#d-155) |
| [D-116](#d-116) | 2026-11-18 | CH-103 card split | HW-391 pads are at both ends: BM fuse card at +Y, B−/B+ card at −Y; card build spec and N5 procedure | Dropped by [D-155](#d-155) |
| [D-117](#d-117) | 2026-11-18 | PCB-17 | The CH-103 cards become custom board PCB-17 rev A, 0.8 mm, panelised with PCB-11/15; CH-106 reliefs 0.8 mm | Dropped by [D-155](#d-155) |
| [D-118](#d-118) | 2026-11-19 | Head camera | Camera Module 3 Standard SC0872 replaces the sold-out SC0874 Wide; "come here" stops once the face is 50° above level (0.6–1.2 m); CAD unchanged | ACTIVE; camera ordered |
| [D-119](#d-119) | 2026-11-19 | Boards / corrections after the review | Changes to PCB-08, 09, 10, 11 and 15 | SUPERSEDED by [D-157](#d-157) |
| [D-120](#d-120) | 2026-11-19 | Head roll output (HD-004) | Probots 25T disc horn + turned 6061 hub collar replace the goBILDA 4001-0025-0006 coupler (not sold in India); 4 × M2 × 6 from the servo side, 2 × M3 × 3 set screws on a new +Y spindle flat; droid edit in final/v1 | ACTIVE; collar made, horn not confirmed here |
| [D-121](#d-121) | 2026-11-20 | Head M2 screw heads (HD-006/010/011/032) | M2 hex button heads not available: Phillips pan heads (≤ Ø4.0 × 1.6) replace ISO 7380 at all four rows; HD-010 becomes M2 × 3 in 0.4 mm counterbores in the retainer lugs; droid edit in final/v1 | ACTIVE; screws here, HD-010 uncut since [D-158](#d-158) |
| [D-122](#d-122) | 2026-11-20 | RS-422 link transceiver (PCB-09 U1/U2, PCB-10 U2, PCB-12 U2; CH-084/CH-044/CH-086) | THVD1451DR out of stock (TI 0, Mouser out): TI SN65HVD31DR fitted on the unchanged SOIC-8 footprint; same full-duplex pinout, always enabled, idle/open/short fail-safe, 3.0–3.6 V, 5 Mbps for the 921.6 kbaud links; ordered from Mouser India | SUPERSEDED by [D-157](#d-157) |
| [D-123](#d-123) | 2026-11-21 | Harness connectors (HN-002, HN-003, CH-027, CH-102) | Micro-Fit+ and Micro-Fit 3.0 part numbers fixed and ordered, receptacle on the live side (J-BAT/J-CHASSIS genders opposite so they cannot cross-mate); JST PA balance break (MOQ 100) replaced by a hobby JST-PH 3-pin set | SUPERSEDED by [D-144](#d-144), [D-156](#d-156) and [D-157](#d-157) |
| [D-124](#d-124) | 2026-11-21 | Rear and under-tray power splices (HN-006) | Six rear splices (charge ±, switched star ±, shared 5 V ±) are soldered inline splices under 3:1 adhesive-lined heat-shrink; WAGO 221-415 stays only at the tub (D-113, ordered). Amended 2026-12-08: plain 2:1 in two layers with collars and ties, no adhesive | SUPERSEDED by [D-158](#d-158) |
| [D-125](#d-125) | 2026-11-21 | CNC fab pack; yaw pinion fixed half (CH-013, BO-046, BO-047, BO-072, HD-009, HD-034) | STEPs + drawings for every machined part from the droid constants (check_cnc_fab 14/14). A PETG fixed half would see 49–73 MPa on its D-key under the preload alone, so (builder) the fixed half is 7075-T6 aluminium on BO-047's full-length flat with Loctite 641; the useless M2 screw and BO-047's tap go; Ø2 pre-wind peg (BO-072) in a sprung-half arc slot (final/v1 droid edit, check_d125 10/10); copper margin 4.35 → 4.27 %. HD-009 has no thread (hardened stock); HD-034 flats 9.8 and 8.6 mm | ACTIVE for the aluminium half; no glue since [D-152](#d-152), 1.5 mm by [D-136](#d-136), peg by [D-158](#d-158) |
| [D-126](#d-126) | 2026-11-23 | Base IMU MPU-6050 on PCB-10 J10-7 (CH-021, CH-044, W29, CH-107) | Builder's MPU-6050 breakout replaces the D-094 M7 LSM6DSOX. PCB-10 rev A copper kept: J10-7 pin 3 → R28 33 Ω → GPIO8 = SCL, pin 4 → R29 33 Ω → GPIO9 = SDA, 100 kHz; pin 7 → R32 → GPIO12 = INT; pins 5/6/8 unused. PCB-10 has no I2C pull-ups | ACTIVE; sensor tested and mounted, plug by [D-157](#d-157) |
| [D-127](#d-127) | 2026-11-29 | Body / yaw preload spring (BO-048, BO-046, BO-056, BO-057; BO-073 new) | No maker for the D-044 custom 0.22 N·m spring, so (builder) a MISUMI C-UA90R6-4-1 catalogue torsion spring (SUS304, ID 6, wire 1.0, right-hand) at about 0.053 N·m; its sideways arms are caught by a new printed spring seat keyed on BO-047's flat and by the sprung half; D-125 slot mirrored; BO-057 flange notch; yaw acceleration capped near 1,000°/s² for tracking (final/v1 droid edit, check_d127 13/13) | ACTIVE; spring ordered |
| [D-128](#d-128) | 2026-12-03 | Chassis / inner driver posts (CH-001 front module, J15B) | The +Y inner driver post snapped off the P-F print at the deck: both inner posts stood half over the battery opening (about 19 mm² of half disc on the deck, the rest on support). A rib to the outer post is blocked by D-106 harness reserves, so a 45° corbel 10 mm long runs under each post from the deck's edge face to the deck top at \|Y\| 31.4: the post stands on plastic except a 0.86 mm ledge, prints without support, stays 1.12 mm from the pack straps and never rises above the deck top; the insert-backing dowel is retired (final/v1 droid edit, check_d128 11/11) | ACTIVE; printed |
| [D-129](#d-129) | 2026-12-05 | Body print-release review: J13 key slot and PCB-08 keeper pilot (BO-025, BO-054; BO-074 new) | The release steps were run on the body after its 2026-12-04 export. The D-107 cradle blocked the rear-right J13 key: a Ø3.5 key slot goes through its corner. The keeper's M2 pilot had a 0.2 mm wall: the boss and keeper grow 1.4 mm in +Y. The uprights get BOM row BO-074 | ACTIVE; printed |
| [D-130](#d-130) | 2026-12-05 | Main-fuse shelf becomes its own flat print (CH-001 front module; CH-114 new) | The D-032 shelf was a 2 mm plate cantilevered 23 mm off the bracket column, 15 mm above the deck, so it printed on support, and on the 2026-12-01 print the bracket tore off with it. The body's foot cassette sits 1 mm under it, so it can't be braced. The module keeps the column with a 4 × 6 mm key; the shelf prints flat with a socket 0.2 mm clear and the D-106 column tie clamps it | ACTIVE; printed |
| [D-131](#d-131) | 2026-12-06 | Head servo bus: Feetech SCS-Y4 hub on the pitch-frame saddle floor (HD-001, HD-021, HN-011; HD-038 new) | The received STS3045M has one fixed lead and no second port, so D-107's "daisy-chained through their two ports" could not be built. The SCS-Y4 board shipped with each servo (three 5264 sockets in parallel) sits in a printed pocket on the saddle floor: W47's three servo wires via a short Feetech-cable tail in socket A, roll servo in B, pitch servo in C; lead excess folded beside it. check_d131 14/14; steel tipping margin 2.42 % | ACTIVE |
| [D-132](#d-132) | 2026-12-07 | Yaw servo rail: Pololu U3V70A step-up replaces the second S18V20ALV (CH-097; CH-116 new) | The S18V20ALV boards were never ordered. The yaw takes the U3V70A already in the builder's Robu order: the 6.0–8.4 V pack is always below 11.1 V, so a step-up works, and its 6–7 A input rating gives about 2.9 A at 11.1 V from a 6 V pack (`E`), above the 2.4 A ST3215-HS stall that the S18V20ALV's "about 2 A" did not cover. The head keeps one S18V20ALV (to order, ALV option). CH-106 mount and mass row open | ACTIVE; regulator here, mount by [D-158](#d-158) |
| [D-133](#d-133) | 2026-12-07 | 5 V module leads in 0.5 mm² flexible copper instead of AWG18 (W05b, W05s, W10; HN-007) | The builder bought 1 m of 0.5 mm² (about AWG20) PVC flexible red and black locally and will not buy again for these leads. On the two S13V30F5 boards the thinner wire adds about 8 mV at the Pi at 3 A and 14 mV on each input lead (inside the N12 4.80 V and 2.8 V input margins); 3 A equals the IEC 60227 cord rating, and these runs are 60–180 mm in open air. W05t, W06/07, W13 and W17 are unchanged | ACTIVE; both 5 V boards wired. W05t by [D-149](#d-149) |
| [D-134](#d-134) | 2026-12-08 | Nose return springs: MISUMI C-UY3-15 replaces RS PRO 821245 (CH-066) | The RS PRO pack was never bought (Industrybuying about ₹500 + ₹700 shipping, rejected). MISUMI C-UY3-15 fits the same Ø3.3 × 6 pockets and 9/6 mm gaps with no print change, at half the force: 1.18 N pair at rest, 1.76 N at the stop | Ended by [D-164](#d-164): the springs came and aren't used |
| [D-135](#d-135) | 2026-12-11 | Axle stub CH-012 in 6061-T6/6082-T6 aluminium; off-axis holes drilled on a CNC mill | Builder decision. Strength is ample (about 10 MPa in the Ø8 tube at the 459 N·mm design moment); the set-screw and flange M3 threads sit in about 2 mm of aluminium, so 6061-T6 or better and modest torque. The turning shop cannot drill the M2/M3 holes accurately, so a CNC mill drills them after turning | ACTIVE; made |
| [D-136](#d-136) | 2026-12-12 | Fixed pinion half BO-046 is 1.5 mm aluminium (was 2.0); the BO-072 peg is pressed 0.5 mm proud | Builder: no 2 mm sheet to be had; S.S. Wirecut cut the half from the 1.5 mm bought for the caps. The half stays on the sprung half's land (Z 148.6–150.1); the peg's top stays at Z 150.6, so it still runs 1.8 mm into the slot. Printed-gear tooth stress with the D-127 spring stays under D-044's accepted values; key stress 231 MPa worst case (old 0.22 N·m preload) against 240 for 6061-T6 | ACTIVE; made, peg by [D-158](#d-158) |
| [D-137](#d-137) | 2026-12-13 | PCB-17 fuse interrupt rating accepted at 8.4 V (CH-103) | Builder accepted the Littelfuse 0466001.NRHF (50 A at 63 V) without a fault-clearing qualification. Worst prospective currents reach about 230 A, beyond the rated test, but an 8.4 V pack cannot sustain an arc (about 12 V needed) and melting takes about 3 mJ. The likeliest fault, adjacent pins at the rear port, is about 43 A, inside the rating. Condition: W02P sleeved apart from W01 where they run together. Reopen at 3S or above | Dropped by [D-155](#d-155) |
| [D-138](#d-138) | 2026-12-13 | PCB-08 hold narrowed to one pre-order check (CH-083) | Builder: the only order gate left is the received ST3215-HS plug type and wire order against J5, the one item that could change copper. Supplier DFM/stack-up review is part of the quote. Bench (N2b, ground current, bus edges), cradle/mating fit, harness contacts and camera wear checks move to acceptance after arrival. PCB-12's K2/K3/R7 don't change PCB-08 | SUPERSEDED by [D-157](#d-157) |
| [D-139](#d-139) | 2026-12-13 | Body harness ends at the PCB-09 rev B plugs (CAD correction; W24, W25, W26, W41) | The D-109 cable model still ended W24/W25/W26/W41 at PCB-09's rev A placeholder plugs, 3.3–11.8 mm from the rev B plugs (J9-2 and J9-3 had swapped rows). The harness checks now swap rev B PCB-09 into the droid tree; four route boxes moved or added. Cuts change by 1–2 mm | SUPERSEDED by [D-157](#d-157) |
| [D-140](#d-140) | 2026-12-13 | PCB-09 rev B: no pre-order gate; real-Pi pin-map checks move to bring-up (CH-084) | Builder: order on the paper pin-map check (RP1 datasheet and official overlays). The I²S overlay, boot-silent links, GPIO13 OFF state and GPIO16/26 INA226 bus are confirmed on a real Pi after arrival; #2813, socket, fan and harness checks are acceptance. Consignment confirmed: 3 sockets, 12 SN65HVD31DR | SUPERSEDED by [D-157](#d-157) |
| [D-141](#d-141) | 2026-12-14 | PCB-10: motion-sensor check moves to acceptance; the received DevKitC is N8R8, which blocks GPIO36/37 (CH-044, CH-045, CH-021) | N10 can't change PCB-10 copper (missing pull-ups go at the module end, an unusable breakout is replaced), so it is acceptance after arrival. The builder's DevKitC module reads `MCN8R8`: octal PSRAM, and Espressif reserves GPIO35–37 on it, where rev A has IN1_L (GPIO37) and IN2_L (GPIO36). README circuit and netlist tables corrected from the layout (no copper change) | SUPERSEDED by [D-157](#d-157); pins 35 to 37 of our ESP32 stay unusable |
| [D-142](#d-142) | 2026-12-14 | PCB-10 rev B: left motor lines to GPIO40/39 so the builder's N8R8 DevKitC fits (CH-044, CH-045) | Builder: no second ESP32; use the N8R8 in hand. IN1_L moves GPIO37 → 40 and IN2_L GPIO36 → 39; R11/R13 move under their new pins; the lines take the next two J1-row gaps on B.Cu, two +3V3 vias move out of them, and MOTOR_PRESENT (retired) crosses on In2. GPIO39's reset pull-up is covered by the U4 sleep gate. ERC 0/0, DRC 0/0/0, audit PASS, fit 7/7 | SUPERSEDED by [D-157](#d-157); the left motor stays on pins 40 and 39 |
| [D-143](#d-143) | 2026-12-14 | PCB-10 rev B: the DevKitC in hand passes its layout check; no pre-order gate (CH-044, CH-045) | Builder: silkscreen v1.1, header rows 22.86 mm apart, J3 labels in the README order. The last check that could change PCB-10 copper passed, so rev B goes in the D-064 quote like PCB-08 (D-138) and PCB-09 (D-140). Underside, N10 and the rev B boot check stay acceptance; the U3 (TPS3436) quantity is still to report | SUPERSEDED by [D-157](#d-157); our ESP32 board is a genuine v1.1 |
| [D-144](#d-144) | 2026-12-15 | Harness power plugs J-PK, J-BAT and J-CHASSIS become AMASS XT30U pairs; the J6 rear break becomes a JST-XH 6-pin pair (CH-027, HN-002, HN-003, HN-008, HN-012) | element14 India deleted the Micro-Fit+ 223794-0201 plug housings and the Micro-Fit 3.0 43640-0601 1x6 plug for stock; the Micro-Fit+ male terminal was already out. The only small-lot terminal source (Microplacer, ~₹1,300 with RS plug housings) and 5-packs at RS India were rejected on cost. XT30U: 20 A with 16 AWG (15 A rated) against Micro-Fit+'s 13 A, solder cups for the PVC 16 AWG in hand, no crimping, no thin-wall wire; mostly already bought (CH-101 spares). Live side female. CAD envelopes swapped in final/v1; checks below | ACTIVE for the three XT30 plugs, all here; J6 plug dropped by [D-157](#d-157) |
| [D-145](#d-145) | 2026-12-19 | PCBs / fab: Lion Circuits only (all custom boards; amends D-062) | Builder: an Indian fab. The consigned chips come from Mouser India and reach Bengaluru by courier, with no export parcel and no customs on the boards. JLCPCB and PCBWay are dropped. D-062 already targeted Lion MII, so no layout changes. Quote questions: rails or a panel for every board (50 × 100 mm assembly minimum), PCB-11's V6 LED source, four-layer stack-ups, attrition on consigned parts | SUPERSEDED by [D-157](#d-157) |
| [D-147](#d-147) | 2026-12-20 | PCB-12: the yaw servo on the 3.3 V bus and the received Zero both pass; no pre-order gate, R7 chosen at bring-up (CH-086, HD-031) | Bench lesson 6. The ST3215-HS on the FE-URT-1's 3.3V setting: 11,000 reads with 0 failed, a clean 20 % move, signal 3.3 V with the servo powered and 3.2 V unpowered. The Zero's labels, outline, dry fit, flatness, power pads and GPIO1–9 all match the land pattern. R7 depends on the assembled board's return current, so it is fitted by hand at bring-up. D-146 is held by the budget plan on branch `pcb-budget-mii` | SUPERSEDED by [D-157](#d-157); all three servos work on a 3.3 V line |
| [D-148](#d-148) | 2026-12-22 | Driver board leads (bench Lesson 7): power into the Vmotor terminal, CH-104 block at VM/GND, no Micro-Fit inline motor pair; W06–W09 rerouted, W32/W33 starts moved (CH-017, CH-104, HN-003, HN-007) | The 1.0 mm VM hole does not take AWG16; the CAD's motor-pair reserve sat 2 mm over each board with no way in for the board's leads; board R's terminal faces outboard into the body frame's lower bar and PCB-10's J10-1. Routed and checked on the whole droid | ACTIVE; built, the right board's protection parts sit underneath |
| [D-149](#d-149) | 2026-12-23 | Thinner harness wire: AWG20 / 0.5 mm² for the fused battery-side branches, AWG22 for M2/M3 outputs, 5-wire mics, AWG18 dropped; the driver boards keep their fitted AWG16 (HN-007, W04, W05t, W13, W17, W27) | Builder found the harness too thick and stiff after mounting both driver boards | ACTIVE; wire still to buy |
| [D-150](#d-150) | 2026-12-25 | Rear keel: one socket for the whole puttied floor sensor piece; no bezel screw or pin (CH-008, CH-010, CH-020, CH-068, CH-069; J09B) | Builder joined sensor, shims and bezel with hard putty that cannot be trimmed and does not enter the 10.8 × 7.6 pocket; asked for a new keel | ACTIVE; new keel to print |
| [D-151](#d-151) | 2026-12-27 | Bearing cap CH-052 cut in two; the halves slide into the gap above the stub flange (axle assembly order corrected) | The cap's Ø12.4 hole cannot pass the Ø21 flange or the Ø16 bearings, so the documented order (bearings on, then the cap) could not be done; the bearings are already pressed on dry and won't come off | ACTIVE |
| [D-152](#d-152) | 2026-12-28 | Yaw drive hub redrawn: four M3 × 6 on the horn's real holes, 14 mm D-socket, pinion shaft 26.0–26.5 mm (BO-056, BO-047, BO-061); no Loctite 641 on the pinion | The old hub had the wrong screws on the wrong circle, held the shaft 3 mm deep in a round bore, and would break at servo stall (`E`) | ACTIVE; hub to print, shaft to cut |
| [D-153](#d-153) | 2026-12-28 | Stub set screw CH-055 used as bought, M3 × 3 (amends D-030), started in the bare stub and finished on the shaft: its top sits 0.5 mm proud on the flat | The builder has no time or tools to face it to 2.5; the D-030 reason (1.07 mm to the old face-screw heads) no longer holds in the current layout | ACTIVE on paper; on the robot the screw would not start, so the right stub is glued ([D-159](#d-159)) |
| [D-154](#d-154) | 2026-12-30 | Nose sensors wired without a board: touch chip straight on its wires, one 100 nF behind the distance sensor, distance sensor wired on its back; W34 cut 210 mm (CH-018, CH-019, CH-064, W34) | PCB-15 was never ordered and the budget plan drops it; the socket's pin tails come out at the sensor's back, so nothing is soldered inside the socket | ACTIVE for the distance sensor, on three wires; the touch chip is dropped ([D-164](#d-164)). Plug by [D-157](#d-157) |
| [D-155](#d-155) | 2026-12-30 | Battery: the two 25R cells in hand, unwelded, in a bought two-cell holder on the chassis top (CH-117); no welded pack, balance fuse cards or cell breaker (CH-022, CH-023, CH-024, CH-026, CH-102, CH-103) | Builder cannot get cells welded and does not want to pay for a ready-made pack; nobody had settled how the cells would be joined | ACTIVE; holder ordered. Fuse for the finished robot open |
| [D-156](#d-156) | 2026-12-31 | Battery build, test and fit plan (18-step guide); one block on the chassis, and a printed tray in the tub for the finished robot, using the holder's own contacts (new CH-118); no charging bag; long balance lead dropped (CH-102, W02B) | The cells need a place once the body is on, and phase 8 had no battery steps | ACTIVE; tray on HOLD until the holder's contacts are measured (you, battery guide step A3) |
| [D-157](#d-157) | 2026-12-31 | **No custom circuit boards.** PCB-08, 09, 10, 11, 12 and 15 are cancelled; hand-wired replacements in [04-hand-wired](04-hand-wired/README.md) (CH-044, 047, 064, 083 to 086, 099; HN-003, 004, 009, 012; HD-031; BO-065; new CH-119, CH-120, BO-075, HD-039, HN-013) | Builder: "cancelling all custom pcb plans". The four left cost ₹8,200 to 8,800 and about 500 hand-soldered joints; everything they do can be done with a dot board, jumper wires and ready-wired plugs | ACTIVE; parts to buy, nothing built yet |
| [D-158](#d-158) | 2026-12-31 | **The rest of the home-build audit.** No rear joints or charge ports, a flat camera ribbon and a relief wall in the neck, mic jumper wires, yaw booster on its posts, screws and pins uncut, stick-on balance weights (CH-013, 038, 040, 101, 102, 106, 116; BO-006, 021, 047, 048, 067, 072; HN-001, 006; HD-003, 010, 014, 021 to 025, 028; new HD-040) | Builder: "the rest of the list, you need to do it rn". Each of these needed a tool, a crimp or a joint that can't be done at home | ACTIVE; nothing built yet, camera ribbon on trial until desk test 5 |
| [D-159](#d-159) | 2026-12-31 | Chassis / drive motors: foam cushions in front of and behind each motor (new CH-121; CH-014; J01); stub glued on the shaft where the set screw would not go in (amends D-072, D-153) | On the first powered run with the axle on, the motor's rear end moved. Its two face screws are its only fixing, they sit on one horizontal line, and they can't be reached once the stub is glued | ACTIVE; fitted |
| [D-160](#d-160) | 2026-12-31 | Records | One place for each kind of fact: one to-do list, one test list, one key to the codes, one parts list; finished plans in the archive | ACTIVE |
| [D-161](#d-161) | 2027-01-01 | Printing / holes for melted-in inserts (changes D-075) | Holes for inserts get **wider and deeper**: 0.2 mm under the insert's diameter and 2 mm deeper than its length, and one insert is tried in a test block first. The battery hatch's four holes were too small: melted plastic filled the inserts and the screws don't go all the way in | ACTIVE as a rule; starting sizes, not tested yet. 14 holes in the white body parts must be redrawn before they print |
| [D-162](#d-162) | 2027-01-02 | Head / printed frames (changes D-049's material; HD-036, HD-037) | The head's frames (cradle, pitch frame, bearing block) print in the **black PLA-CF** in hand, like the yoke legs, not in dark grey PLA. One fit test bed for both | SUPERSEDED the same day by [D-163](#d-163): no hardened hot end at home |
| [D-163](#d-163) | 2027-01-02 | Head / printed frames and yoke legs; printing at home (replaces D-162, changes D-049) | The head's frames **and** the yoke legs print in **normal PLA on the builder's own Snapmaker U1**. The fit test is rebuilt for it | ACTIVE; the stiffness bar decides whether the legs may stay PLA. Nothing printed yet |
| [D-164](#d-164) | 2027-01-02 | Chassis / nose touch sensor dropped (ends D-013 and D-134; CH-019, CH-065, CH-066) | No touch chip, magnet or return springs. The nose has its distance sensor only; the printed touch cap stays as a cover | ACTIVE |

**The last column is today; the entries below are as they were written.** What an entry calls open or on HOLD was open that day. What is open now is in [TODO.md](TODO.md) and [bench/register.md](bench/register.md).

`ACTIVE` is in force. "By D-…" means that part was replaced there. `SUPERSEDED` names the replacement, `Dropped` means nothing took its place, `Closed` and `Done` need nothing more. D-005 was given out twice; D-146 was never used here (it belongs to the cancelled budget plan for the boards).

---

## D-001

**2026-09-28 · Governance · ACTIVE**

**Decision:** from this date, `docs/03-build/` is the governing context. Every new decision, part selection, BOM change and CAD edit is recorded in `03-build/`, in the subsystem and version folder it belongs to, and logged in this ledger. `docs/02-prototypes/` (all RPs, including RP-03 locomotion and RP-06 CAD) is read-only reference. Where an RP document disagrees with `03-build/`, `03-build/` wins.

**Changed:** [README.md § Governing context](README.md#rules).

**Note:** chassis v1 CAD still reads purchased STEPs and the Layout 04 head from `02-prototypes/RP-06-cad` by path ([cad/README.md](01-chassis/v1/cad/README.md)). Reading them is allowed; moving or copying them is a `03-build/` change and gets its own entry.

---

## D-002

**2026-09-28 · Chassis / drive (CH-014) · SUPERSEDED by [D-003](#d-003)**

DFRobot FIT0521 (6 V, 34:1, 3.2 A stall) was briefly the working choice on budget. It was dropped the same day: TME India had stock, but DigiKey quoted a lead time of about 9 weeks, and the builder chose the in-India ThinkRobotics part instead. Its CAD and BOM changes were replaced by D-003.

---

## D-003

**2026-09-28 · Chassis / drive (CH-014) · ACTIVE, HOLD on receipt measurements**

**Decision:** the chassis v1 drive gearmotor is the **ThinkRobotics MOT3001-6V230RPM**, "25mm DC Metal Encoder Gearmotor", 6 V / 230 rpm variant, ₹1,179.99, in stock ([product page](https://thinkrobotics.com/products/25mm-encoder-dc-metal-gearmotors)). It is a generic JGA25-370 with an 11 PPR Hall encoder on the motor shaft. It replaces the Pololu #4804 (about ₹5,956 in India) and the FIT0521 (D-002), and was chosen by the builder on cost and in-India availability.

**Performance accepted:** this motor **does not meet** the RP-03 drive gate ([gearmotor-sku-decision.md](../02-prototypes/RP-03-locomotion/gearmotor-sku-decision.md)): at least 159.2 rpm at 0.110 N·m (0.70 m/s heavy launch on the Ø84 wheel), and at least 0.220 N·m stall. ThinkRobotics does not tabulate the 230 rpm variant. The figures below are linear-motor estimates (`E`) from the family data: about a 6,000 rpm base, 1.8 A stall at 6 V, and stall torque about 0.08 kg·cm per unit of ratio. They imply about 26:1 and about 2.1 kg·cm stall.

| Case, 6 V motor | Speed at 0.110 N·m heavy launch | Speed at 0.063 N·m nominal load | Stall torque |
|---|---:|---:|---:|
| 6.0 V at motor | about 107 rpm (0.47 m/s) | about 160 rpm (0.70 m/s) | about 0.20 N·m (fails ≥0.22) |
| 5.3 V at motor (nearly empty pack) | about 80 rpm (0.35 m/s) | about 133 rpm (0.58 m/s) | about 0.18 N·m |

**Consequence:** plan chassis v1 around a **reduced drive envelope** until measured: about 0.5 m/s cruise at nominal load, gentler launch and acceleration limits, and a stall margin below the 2× rule. Heavy-mass launch, threshold climbing and slope hold at full ballast are the tests most likely to fail. The 0.70 m/s RP-03 target is not claimed for v1. Good side effects: 1.8 A stall suits the DRV8874 and the 5 A bench supply, and 11 × 26 × 4 ≈ 1,140 encoder counts per wheel revolution is enough for creep and hold.

**Motor availability:** no motor is currently on hand. A MOT3001-**6V170RPM** was considered as a possible lower-speed bench stand-in, but it has not been procured and is not available for fit, encoder or firmware tests. The selected MOT3001-6V230RPM units also remain to be ordered.

**CAD changed** ([body_chassis_model.py](01-chassis/v1/cad/body_chassis_model.py)):

- The motor is modelled parametrically from the ThinkRobotics/JGA25 drawing (no vendor STEP): Ø25 gearbox (21 mm assumed; the drawing gives 19–27 mm by ratio), Ø24.4 × 31 mm can, encoder board with a rearward 6-pin connector, Ø7 × 2.5 bushing boss, and a Ø4 D-shaft 12.0 mm from the faceplate (was 12.5 on the #4804) with an 8 mm flat. Faceplate to encoder end is about 61 mm (was 66.5).
- Axle flange, 2 mm diaphragm, 608 pair and stub shaft are unchanged. The shaft engages the stub for 8.0 mm (was 8.5).
- Face screws keep 2 × ISO 10642 M3 × 8 at ±8.5 mm. That pattern and the 5 mm tapped depth are **assumptions**; the drawing does not give them.
- The motor pigtail reserve is extended rearward to X −21 to meet the connector.
- Mass register: MOTOR_L/R 101 g at |Y| 39.2 → 110 g at |Y| 40.2. The 110 g is the NFP-JGA25-370-EN figure for this platform; ThinkRobotics lists a 130 g shipping weight. Weigh on receipt.
- Check results: _pending the full rerun_.

**BOM changed:** CH-014 in [BOM.csv](BOM.csv) and [01-chassis/v1/BOM.md](../../archive/build-records/chassis/BOM.md).

**Release holds and next actions:**

1. Order two MOT3001-6V230RPM plus one spare.
2. When a motor is received, measure face hole spacing, thread and depth; gearbox length; shaft protrusion and D-flat; connector position and cable exit; and mass. Verify those measurements against the CAD assumptions and update the model if anything differs.
3. Bench test on a current-limited supply: no-load speed and current at 6.0 V and 5.3 V to confirm the winding and ratio; speed under a known 0.063 N·m and 0.110 N·m load; encoder counts per output revolution; a brief current-limited stall. Record the measured drive envelope here and set the firmware speed and acceleration limits from it.
4. Run the chassis heavy-launch, threshold and slope-hold tests at representative ballast early. If they fail, open a new entry. Fallbacks, in order: Pololu #4803 (₹5,956, passes with margin) or FIT0521 (TME India).

---

## D-004

**2026-09-29 · Chassis / wheels (CH-004, CH-005, CH-006, J14) · SUPERSEDED by [D-005](#d-005)**

**Decision:** the drive wheel is a PETG six-spoke rim carrying one of two tyres. The builder asked for a rugged look, a simple build, and one printed and one non-printed rubber option. A later entry picks one variant from test results.

- **Variant A, printed:** a TPU 95A tyre with two staggered rows of lugs. It is keyed to 12 ribs on the rim seat and clamped between an integral inboard lip and a bolt-on outboard ring by 6 × ISO 7380 M3 × 8 screws into heat-set inserts. The tyre can be changed without removing the wheel.
- **Variant B, bought:** three 70 × 5 mm NBR 70A O-rings stretched 5.7% into grooves on a one-piece rim. No hardware.
- **Spin index:** a paint-filled notch in one spoke instead of a separate inlay.

**Why:**

- **A smooth ring on a smooth rim was never a joint.** Positive keying plus side clamping (A), or a stretched seal in a groove (B), are the simplest retention methods that don't rely on glue.
- **The clamp ring makes the tyre serviceable in place** (CON-P01).
- **O-rings need no flexible printing at all.** They cover the case where the lab can't print TPU.

**CAD added:** the standalone [wheel CAD](01-chassis/v1/cad/wheel/README.md) (`wheel_model.py`, three STEP entries, `check_wheel.py`, 26/26 measured checks passing). It keeps the chassis Ø84 × 24 envelope, the R18 boss pocket and the Ø8 stub bore. **The chassis model and `chassis-v1.step` are not changed**, and still show the placeholder tyre. Mass at solid density: A 90.0 g, B 80.8 g, against 89 g in the chassis register.

**BOM changed:** CH-004/005/006 set to DESIGN. Added CH-048 (screws), CH-049 (inserts) and CH-050 (O-rings); only the chosen variant's hardware is bought.

**Unverified:** TPU print allowances (bore Ø73.6, width 19.3), O-ring cord thinning (estimated OD 83.7), loaded radius, grip, creep at stall, left/right OD match and runout. The stub-to-hub torque joint (J03) is still open; the R4 bore is a placeholder.

**Next actions:**

1. Confirm whether the 3D lab can print TPU 95A. If not, variant B is the only option.
2. Print one rim of each variant plus the tyre coupon. Measure loaded radius at about 1 kg, μ on S-TILE/S-LAM/S-RUG, stall-torque creep and runout.
3. Choose the variant in a new entry. Then port it into `wheel_assembly()` in the chassis model, replace `loaded_radius_matches_axle_height` with the measured radius, and rerun the chassis checks.

---

## D-005

**2026-09-29 · Chassis / motor interface · ACTIVE**

**Correction:** the builder has **no motor on hand**. A 6V170RPM unit had been mentioned as a possible bench stand-in, but it was not purchased or available for measurement. The 6V230RPM motor selection and reduced drive-envelope estimate remain the working choice; all motor fit and performance checks await receipt of hardware.

**Design direction:** continue chassis engineering from the supplier drawing and clearly labeled CAD assumptions. Put the uncertain face-hole/pilot/shaft interface in replaceable or adjustable parts so a mismatch does not force a complete frame reprint. The [motor interface sheet](01-chassis/v1/research/motor-interface-sheet.md) is parked, and the [mechanical checklist](../../archive/build-records/chassis/engineering-checklist.md) no longer includes a motor-measurement task.

**Limit:** an assumed interface can support a provisional CAD and fit print, but it is not evidence of physical motor fit, safe shaft coupling, or drive performance. Those remain unverified until actual hardware is assembled and tested. No motor-dependent part is marked physically passed by this decision.

**Next:** engineer the frame split and replaceable carrier/plate (J04/J01), then revise the axle stack and wheel hub with explicit assumption ranges and service access.

---

## D-005

**2026-09-29 · Chassis / wheels (CH-004, CH-005, CH-006, CH-050, J14) · ACTIVE, HOLD on lab TPU capability and grip/retention tests**

**Decision:** the builder chose the printed TPU tyre from D-004. It is the only modelled wheel. Three further changes come with it:

- **Tread:** the plain lugs are replaced by a chevron tread: 18 V-lugs 1.5 mm tall, bars at 40° to the axle, apexes on the tyre centre line. Below about 37°, the Vs leave gaps on the contact line and the wheel bumps 18 times per revolution; the check caught 18 of 72 angles open at 30°.
- **Outboard face, restyled to the droid's shell language** ([vision](../00-foundation/vision.md#character-and-visual-direction), RP-01 D-07 stepped panels):
  - six windows in a 1.5 mm stepped surround, leaving stepped spokes 10 mm wide at the root with a 6 mm crest;
  - a two-step hex hub;
  - a 12-sided beadlock-style clamp ring with a flat facing each screw.
- **Spin index removed:** no notch, no paint and no part. CH-006 is deleted.

Retention is unchanged from D-004: 12 seat ribs, an inboard lip, and a clamp ring with 6 × M3 × 8 button heads into heat-set inserts.

**Fallback, recorded here only (not modelled, no BOM row):** if the 3D lab can't print TPU 95A, use a one-piece PETG rim with three grooves, 5.4 mm wide and 2 mm deep, with a Ø74 bottom and Ø78 lands, at y −7.1 / 0 / +7.1 mm. Fit three **70 × 5 mm NBR 70 Shore A O-rings**, stretched 5.7%; the cord is 36% seated and about 83.7 mm OD mounted. No hardware; the O-rings roll off to replace them. If they creep in the groove, put a drop of CA glue in each groove. D-004 checked this geometry (all 12 O-ring check rows passed).

**CAD changed:** in the [wheel CAD](01-chassis/v1/cad/wheel/README.md), the O-ring model, the variants entry and the index were removed. The single entry is now `wheel.step.py`, and `check_wheel.py` passes 18/18. The checks now also cover spoke section, clamp-ring corners, hub cap and chevron contact continuity. Mass at solid density is 93.7 g per wheel, against 89 g in the register. The chassis model is still not changed.

**BOM changed:** CH-004 and CH-005 re-specified. CH-006 and CH-050 deleted. CH-048 and CH-049 are no longer marked as variant-only.

**Next actions:**

1. Confirm the lab can print TPU 95A (direct-drive extruder).
2. Print a rim, a clamp ring and a tyre coupon. Measure fit, loaded radius at about 1 kg, μ on S-TILE/S-LAM/S-RUG, stall creep and runout.
3. Port the wheel into `wheel_assembly()` in the chassis model. At the same time: remove the placeholder index inlay, update the mass register (+4.7 g per wheel) and the loaded-radius check, and rerun the chassis checks.

---

## D-006

**2026-09-29 · Chassis / wheels (CH-004, CH-048, CH-049) · SUPERSEDED by [D-008](#d-008)**

**Decision:** the builder found D-005's six stepped spokes too plain and supplied three reference wheels: automotive five-spoke rotor designs with swept, faceted, two-tone blades. The rim face now follows them:

- **Blades:** five blades, each leaving a whole flat of a pentagon hub. The straight leading edge sweeps 30°; the trailing edge kinks at R20 and flares, so each blade covers 48° at the rim and leaves a 24° window.
- **Two-level face:** each blade face is split by a ridge. The leading band stays at full height, and the trailing flank slopes 15° down, to about 4.3 mm at the flare corner. This gives two tones under light, and takes a two-tone paint finish if wanted.
- **Details:** a through-slot in each flare, and a round cap on the hub.
- **Clamp ring:** round, not 12-sided, so the face reads as one clean lip as in the references. It now uses **5** M3 button heads, one mid-window, matching the five blades.

Tyre, tread, rib keying and the O-ring fallback are unchanged from D-005.

**Why the numbers:**

- **15° flank, not 20°:** the wider flare would otherwise fall below 2.5 mm at its trailing corner.
- **Five screws still clamp the full bead:** the ring covers the tyre side by 2 mm all round.

**CAD changed:** `wheel_model.py` and `check_wheel.py` in the [wheel CAD](01-chassis/v1/cad/wheel/README.md). The spoke checks now cover the blade solid on its ridge, flank thickness ≥ 2.5 mm (measured 4.3) and the leading band at full height. **20/20 pass.** Mass at solid density is **88.5 g per wheel**, against 89 g in the register, so the D-005 register update is no longer needed. The chassis model is not changed.

**Print impact:** the rim still prints outer face down, because the hub cannot float over the inboard dish. The 15° flanks are then shallow overhangs and need tree supports.

**BOM changed:** CH-004 and CH-005 re-specified; CH-048 and CH-049 quantities go from 12 to 10.

---

## D-007

**2026-09-29 · Chassis / axle (CH-012, CH-015, CH-030, CH-051–CH-057; J01, J02, J03) · ACTIVE, HOLD on shop quote, fit coupons, axle rig and motor receipt**

**Decision:** the builder accepted the [axle stack](01-chassis/v1/research/axle-stack.md) architecture and its three choices: the bearing change, the turned one-piece stub, and designing around an absent motor. Per side, the stack is:

- **Stub.** One turned EN8 part carries torque and locates the wheel. It has Ø8 k5 bearing seats, a Ø4.05 bore on the motor's D-shaft (8 mm engagement), a DIN 916 M3 × 2.5 set screw on the flat, a Ø24 flange with three tapped M3, and a Ø10 spigot that centres the wheel.
- **Bearings.** Two **MR148ZZ** (8 × 14 × 4) in a bolt-on printed housing, held between a housing shoulder and a 1.2 mm aluminium cap. Four M3 × 18 screws pass through cap and housing into heat-set inserts in a 5 mm motor plate.
- **Motor alignment.** The motor floats on 0.3 mm of clearance at its pilot and face screws. The face screws are tightened last, through key slots, once the motor has aligned itself to the stub.
- **Wheel.** Three M3 × 6 screws through the web into the stub flange. Removing the wheel needs only those three screws.

**Why:**

- **The modelled stack was not buildable** ([axle-stack.md §1](01-chassis/v1/research/axle-stack.md#1-why-the-previous-stack-could-not-be-built-as-modelled)): no torque path motor → stub → wheel, no bearing retention, an over-constrained motor, and screw heads buried behind the bearings.
- **608ZZ does not fit.** A 608 pair is 14 mm wide, so it cannot sit inside the fixed Ø84 × 24 wheel together with a coupling and a flange.
- **A 678ZZ is not a substitute.** It is 8 × 12 × 3.5, not 8 × 14 × 4.

**Review holds from the proposal, and how the model now answers them:**

1. **Bearing designation** → MR148ZZ, not 678ZZ. CH-015 still needs the exact supplier article and drawing.
2. **Set screw breaking out of the stub end** → the stub now starts at |Y| 73 (1.5 mm off the motor pilot, in a 2.5 mm plate recess). The hole at 75.7 leaves 1.2 mm of steel to the end and 1.3 mm to the bearing seat. The M3 × 2.5 cup point sits flush with the Ø8.
3. **Edge margins** → four cap screws on the diagonals at R 12. The insert is ≥ 4.5 mm from the plate edges. The housing is Ø32, leaving 2.3 mm of wall outside each hole. The face-screw key paths now open into the bearing bore as slots at 0°/180°, instead of leaving a 0.2 mm skin. The slots sit off the vertical load line.
4. **Outward thrust on the inner rings** → still a k5 press fit plus Loctite 641; there is no room for a circlip. Required: 100 N outward hold, about 4× the load of lifting the robot by one wheel. Over 2 × π × 8 × 4 mm² of seat, that is 0.5 N/mm², far below any retaining compound's rated shear. **Not proven**: the axle rig includes a 100 N outward pull test.
5. **Screw-tip clash** → the wheel screws are M3 × 6, flush at the flange's inner face. A new check sweeps each rotating screw as a full ring: all are ≥ 1.55 mm clear.
6. **Fits** → all remain provisional until coupons (housing bore, spigot bore, inserts) and a quote.
7. **Shop quote** → still needed before ordering.
8. **Alignment proof** → axle-rig items: runout, drag and no-load current before and after tightening the face screws.

**Motor assumptions carried** ([D-005 motor interface](#d-005)): M3 face holes at ±8.5 mm, 5 mm deep; Ø7 × 2.5 pilot; Ø4 shaft 12 mm long with an 8 mm flat. The motor plate is the only part that encodes the face pattern. If the received motor differs, reprint the plate (or the carrier, J04). The stub's bore and set-screw position are the only turned features that depend on the shaft.

**CAD changed** ([body_chassis_model.py](01-chassis/v1/cad/body_chassis_model.py)):

- The flange/boss/diaphragm is replaced by `AXLE_MOTOR_PLATE`, `AXLE_BEARING_HOUSING` and `AXLE_BEARING_CAP`, plus the cap screws and inserts.
- New stub, set screw and wheel screws. The 608 STEP is replaced by parametric MR148 rings.
- The wheel pocket floor moves to |Y| 93, and the hub bore is Ø10 with 3 × Ø3.4 holes at PCD 16.
- Checks: `motor_face_joint_is_engaged` now requires ≥ 6 mm of shaft engagement. New checks: `axle_stack_is_retained`, `rotating_screws_swept_clear`, `bearing_model_is_mr148zz`. The old boss and 608 checks are removed.
- Mass register: frame +20.9 g, wheels −1.7 g each, axle row 64.4 → 44.0 g; all at the axle line.
- Check results: _pending the full rerun_.

**Interface for the standalone wheel CAD** ([D-005](#d-005)/[D-006](#d-006), [wheel model](01-chassis/v1/cad/wheel/README.md)): the wheel must now take the stub, not an Ø8 bore.

- Pocket R 18 to |Y| 93 (the web runs 93–97).
- Ø10 H7 bore through the web.
- 3 × Ø3.4 holes at PCD 16, clocked 30°/150°/270°.
- A flat seat for three ISO 7380 heads (Ø5.7) on the outer hub face.

The wheel model has not been changed by this entry.

**BOM changed:** CH-012 re-specified and set to DESIGN. CH-015 changed 608ZZ → MR148ZZ. CH-030 changed ISO 10642 M3 × 8 → DIN 7984 M3 × 6. Added CH-051 (housing), CH-052 (cap), CH-053 (M3 × 18 ×8), CH-054 (inserts ×8), CH-055 (set screws), CH-056 (M3 × 6 wheel screws ×6), CH-057 (Loctite 222/641).

**Next actions:**

1. Dimensioned stub drawing, then a quote from a local turning shop.
2. Print coupons: MR148 bore Ø13.90–14.10 in 0.05 mm steps; spigot bore Ø9.9–10.1; M3 × 4 insert holes; a plate section with counterbores.
3. Port the stub interface into the wheel model.
4. J04: the motor carrier and frame split.
5. Axle rig on receipt of the motor, with limits set before testing: runout ≤ 0.3 mm TIR, end play ≤ 0.1 mm, 100 N outward hold, drag and current before and after face-screw tightening, 200 reversals with set-screw paint marks.

---

## D-008

**2026-09-29 · Chassis / wheels (CH-004, CH-005, CH-048, CH-049, CH-058, CH-059; J14) · ACTIVE, HOLD with D-005 and D-007**

**Decision:** the builder chose this face over D-006's five-blade design. Two sessions had been restyling the wheel in parallel. D-006 was logged, but the CAD on disk became this design, and the builder confirmed this one. The design follows the builder's reference image: a 12-sided bolted beadlock, framed spokes, and a screwed hex hub cap. The tyre, chevron tread, rib keying and O-ring fallback are unchanged from D-005.

- **Spokes:** six framed spokes, 10 mm at the root, chamfered 1.5 × 1.5 to a 7 mm face, each with a recessed slot 3 mm wide and 2 mm deep. They run from a 26 mm hex hub, flats facing the spokes, to an inner ring with a 45° inner bevel. A 1 mm shadow groove sits between the inner ring and the clamp ring.
- **Clamp ring:** 12 sides, with six M3 × 8 screw flats (CH-048/049 back to 12 per robot) alternating with six recessed vent slots. The corners are chamfered and the flats are not.
- **Hub on the D-007 interface:**
  - the R18 pocket floor is at |Y| 93, over the bearing housing;
  - the web is 4 mm, with a Ø10 H7 bore on the stub spigot;
  - three Ø3.4 holes at PCD 16 (30/150/270° from +X) take the D-007 M3 × 6 button heads (CH-056) into the stub flange.

  Inside the pocket the spokes shrink to the 4 mm web, and the slot floor there is 2 mm.
- **Hub cap (new CH-058, CH-059):** a dark PETG hex cap, 26 mm across flats, with a faceted 16 mm boss. It stands 3 mm proud of the face (4.3 mm including screw heads), and a 1.9 mm-deep underside recess covers the three wheel screws. It is held by 6 × M2 × 6 thread-forming screws with 3 mm engagement. To remove the wheel: cap off, three M3 screws out, pull the wheel off the spigot.
- **Two-tone print:** rim and ring in light PETG, cap in dark PETG.

**Trade-offs:**

- The cap puts the hub 4.3 mm outboard of the wheel face, so the robot is **202.6 mm wide**, against the 205 mm target. Nothing on the chassis sits outboard of the hub.
- The rim and hub are 94.6 g per wheel at solid density, against 88.5 g for D-006 and 89 g in the register. The register needs +5.6 g per wheel when the wheel is ported into the chassis.

**CAD changed:** [wheel_model.py](01-chassis/v1/cad/wheel/wheel_model.py) and `check_wheel.py`. The checks add the D-007 pocket and turning flange clearance, the spigot bore, the 1.3 mm wall from bore to screw hole (D-007 geometry), wheel screws seated and ending at the flange face, the cap covering bore and screws, cap-screw engagement and seating, and a ≥ 0.5 mm cap wall (0.6). **23/23 pass.** The chassis model is still not changed; its `wheel_assembly()` keeps the D-007 plain rim.

**BOM changed:** CH-004 and CH-005 re-specified; CH-048/049 back to 12; CH-058 (hub cap) and CH-059 (M2 × 6 screws, 12) added.

**Records note:** the ledger has two entries numbered D-005, "Chassis / wheels" and "Chassis / motor interface", so `#d-005` links resolve to the first. Renumbering one is left to the builder, because D-007 links to the motor-interface D-005.

**Next actions:** the D-005 coupon adds the cap fit, the M2 pilot and strip torque, and the cap recess over real M3 heads. Port the wheel into `wheel_assembly()` together with the D-005/D-007 follow-ups: mass register, loaded radius, and the rotating-screw sweep, which must now include the cap.

---

## D-009

**2026-09-29 · Chassis / wheels (CH-005, J14) · ACTIVE; full `check_layout.py` rerun pending**

**Decision:** the builder asked for a second tyre and for the D-008 wheel to be merged into the chassis-v1 CAD.

- **Handed tyres.** The right wheel is the left one turned round. With identical tyres, the right chevrons would point backward relative to travel. The right tyre is now the left one **mirrored**, so on the robot both chevrons lead forward, apex at the top toward +X (tractor convention). The chevron was flipped to lead forward on the left as well. Rim, clamp ring, hub cap and hardware are symmetric and identical on both sides. CH-005 becomes one left and one right tyre; they are not interchangeable. **Amended by [D-070](#d-070) (2026-10-29):** the tyre is symmetric about its mid-plane, so the "right" tyre is the left one turned over: one part, printed twice and fitted with the V at the top pointing forward. The CAD and the forward-leading check stand.
- **Merged into chassis-v1.** [`wheel/wheel_model.py`](01-chassis/v1/cad/wheel/wheel_model.py) is now the single source for the wheel. `wheel_assembly()` in [`body_chassis_model.py`](01-chassis/v1/cad/body_chassis_model.py) places its `mounted_leaves(side, …)` and keeps D-007's stub and set screw. A new `_check_wheel_interface()` stops the build if the wheel's hub constants drift from the D-007 ones: pocket, bore, spigot, flange, and screw PCD, length, head and angles. The placeholder tyre and rim and the spin-index inlay (and its constants) are gone.

**Checks:**

- **Wheel alone:** `check_wheel.py` 24/24. New: `both_tyres_lead_forward_when_mounted` measures +7.0 mm on each side, and an un-mirrored right tyre reads −7.0, so the check discriminates.
- **Wheel on the chassis:** the new targeted script [`check_wheel_on_chassis.py`](01-chassis/v1/cad/wheel/check_wheel_on_chassis.py). `check_layout.py` assumes an axisymmetric wheel and treats its solids as the swept volume, which is no longer true. So every rotating part except the rim and the (axisymmetric) stub is swept as a revolved envelope, and the rim is turned through its 60° period in 5° steps. **All clear of the 1.5 mm running gap:**
  - rim ≥ 3.05 mm through 60°, to the bearing cap;
  - tyre 3.6 mm to the wheel-arch trim;
  - hub cap, ring screws and cap screws are further away;
  - the tightest are D-007's own parts: stub 1.5 mm to the bearing cap, set screw 1.53 mm, wheel screws 1.65 mm.

  Wheel on stub: 3 screws, 2.0 mm of thread each in the flange, no internal overlaps.
- **`check_layout.py`:** its `rotating_screws_swept_clear` count goes 8 → 32. The full run was **stopped at 42 minutes by the builder's choice** (normally about 10 min; the lugged tyre slows its whole-robot boolean sweeps). **It has not been rerun**, so its other wheel-dependent rows (track from the rim centre, loaded radius, connector/power clash maps) are unverified. Rerun it with the frame-split work.

**Mass register:** WHEEL_L/R 87.3 → 92.5 g (the wheel without the D-007 screws, which are counted with the axle), CoM kept on the wheel centre (in fact about 1 mm outboard).

**Not updated:** `body-chassis.step` (whole robot, gitignored, about 0.5 GB) still shows the old wheel until it is regenerated. `chassis-v1.step` is rebuilt.

**Next:** rerun `check_layout.py` in full; the D-005/D-008 print coupons; print one tyre of each hand.

---

## D-010

**2026-09-29 · Chassis / axle and frame (CH-001, CH-015, CH-060, CH-061; J02, J04) · ACTIVE; HOLD on printer/material coupons, clearance rerun and axle rig**

**Decision:** select the manufacturer article NMB L-1480ZZ (8 × 14 × 4 mm, MR148ZZ size) and define J04 as a removable, keyed carrier-to-rail joint. Use one printed carrier per motor side, combining the 5 mm motor plate and its front/rear cheeks; keep the bearing housing and retaining cap separate. Each carrier keys into the front and rear rail ends and clamps with two DIN 7984 M3 × 8 screws at each end, into 6 mm M3 heat-set inserts in the rails.

**Why:** this creates a modeled structural load path from the bearing housing through the motor plate/cheeks into both longitudinal rails while retaining independent wheel axles. The crossmembers span left-to-right at the front and rear; there is no axle shaft across the centreline. Keys set the carrier position so the screws clamp rather than locate it.

**CAD changed:** `body_chassis_model.py` fuses each motor plate with its two cheeks into `AXLE_MOTOR_CARRIER_L/R`; rail ends now contain 2.0 × 3.0 × 2.5 mm keys/pockets, two axial insert bores and tip relief per end. The model includes the eight J04 screws/inserts. `check_layout.py` now measures the gearbox seat and bearing housing against the carrier label. The README, checklist, axle-stack plan and BOM were updated.

**Nominal joint:** key pocket has 0.2 mm per-side and 0.7 mm end clearance; screw axes are at Z 38/48 mm, Y ±54 mm front and ±58.5 mm rear. Rail insert pilot is Ø4.3 × 6 mm. These are coupon starting values, not final process compensation.

**Bearing source:** NMB's [official L-1480ZZ page](https://nmbtc.com/parts/l-1480zz/) confirms the 8 × 14 × 4 mm article, 819 N dynamic rating and 386 N static rating. Official CAD is offered through PARTcommunity; retrieving its drawing/CAD and confirming the supply lot remain release actions. Ratings are catalog values and do not certify the printed housing, axle arrangement or retaining-compound joint.

**Verification:** a focused source-geometry check found no positive-volume intersection across the carrier, rail, screw and insert solids. This does not prove strength, print fit or fatigue. The latest wheel-on-chassis sweep was attempted but interrupted after several minutes before it produced results; the pre-J04 D-009 sweep remains the last complete nominal result. Full `check_layout.py` remains pending.

**Physical pass targets:** axle datum deflection ≤0.25 mm under 31 N radial and 8 N lateral service loads; ≥1.5 mm running gap at those loads using measured print stack; proof at 62 N, 16 N and 0.8 N·m with no cracks/insert movement and ≤0.10 mm residual set. Each insert coupon must hold 100 N axially. Axle rig limits remain runout ≤0.30 mm TIR, end play ≤0.10 mm, 100 N inner-ring retention for 10 s with <0.10 mm movement, current change within max(0.05 A, 10%) after face-screw tightening, and 200 low-speed reversals.

**Next:** retrieve the NMB technical drawing/CAD and confirm a lot; print bearing, insert and J04 key coupons after printer/material selection; rerun the current wheel sweep and full layout checks; build the side-specific axle rig when the real motor and turned stub are available. No physical test has passed yet.

---

## D-011

**2026-09-30 · Chassis / nose (CH-002, CH-003, CH-007, CH-019, CH-031–033, CH-062–064; J07, J08) · ACTIVE; HOLD on received caster, coupons and physical tests**

**Decision:** close the ball-transfer section's blocking CAD items from the printability and service-access review in one change, in [`body_chassis_model.py`](01-chassis/v1/cad/body_chassis_model.py). The [joint register](01-chassis/v1/joint-register.md) J07/J08 entries carry the details.

**Changes, by the builder's to-do numbering:**

1. **Caster fastening (J07A).** The three M3 screws used to end 3 mm into Ø3.2 clearance holes and held nothing.
   - Pololu's drawing 2691 shows a 2.7 mm web with Ø6.3 counterbores from the ball side. The imported STEP lacked them, and the model now cuts them.
   - The screws are now 3 × ISO 7380 M3 × 8 (CH-031), driven from below into 3 × CNC Kitchen M3 × 5.7 inserts (CH-063). The inserts go in Ø4.0 bores in a pod seat thickened from 3 to 6 mm.
   - Result: 5.3 mm of thread engagement, and the heads sit 0.43 mm off the ball.
   - The GP2Y now rests on the seat top (Z 35), so its rails are gone. No reclocking was needed.
   - The old `ball_screws_engage_flange` check is replaced by `ball_screws_thread_into_seat_inserts`. It needs ≥ 4.5 mm of shank inside a coaxial insert that sits in the seat.
2. **Touch cap (J08B).** The cap could only travel about 0.7 mm before it jammed on the raked prow, so the 3 mm switch travel was not real.
   - The nose is now a constant octagonal section from X 122.5 to the face. The cap's 0.5 mm running gap is now true: it measured 0.41 mm before.
   - The 0.5 mm flexures are replaced by two 2.0 × 16.5 mm vertical snap fingers with 0.8 mm hooks in flank slots, at about 2.2 % strain for a 1 mm spread.
   - The cap slides 3.0 mm and stops on the pod face. It slides off forward.
3. **Pod sliver.** The 0.40 mm skin sat at the ear slot's front end, where the old taper began at the slot.
   - The belt now holds full width to X 121.0, and a chamfer wedge outside the ear window is removed.
   - The slot's outer edge cannot move in to Y 21.5: the GP2Y ear flange measures ±22.25 mm, and the slot must stay full height so the sensor can lift out.
   - The same pass found an older open slit: the 15.5 mm pocket broke through the upper chamfer at Z 47–49 behind the belt, X 95–109. The pocket now narrows at 45° above the pod screw heads, to |Y| 12.3.
4. **Lid retention (J08C).**
   - A rear tongue drops into a pod-wall groove that is open forward.
   - The shell band sits 0.5 mm over the lid.
   - One M2 × 8 countersunk thread-forming screw (CH-062) goes into a pod boss at (124.6, −11.8).
   - Official removal: cap off, screw out, slide the lid 11 mm forward, lift.
5. **Cable exit.** The J10-8 route is modelled as harness reserves:
   - a round-cornered 6 × 3 mm slot at Z 32–35 through the pod back wall, with a 1 mm flared mouth;
   - a floor trough, plus a groove for the switch pair;
   - a run under the crossmember;
   - a new Ø5 bore through the crossmember and deck at (86, −31);
   - a riser beside the speaker cavity into the sensor trunk, and a drop to C3 J10-8 below the compute tray.

   No grommet.
6. **Switch (CH-019).** Panasonic ESE22MV21 detector switch: 4.25 mm full travel, 290 mN max ([datasheet](https://industrial.panasonic.com/cdbs/www-data/pdf/ATB0000/ATB0000C12.pdf)). It sits on an 8 × 6 × 0.8 carrier board (CH-064) in a floor recess. The lever tip sits 0.2 mm off the cap at rest. Tact switches were rejected because their travel is well under 1 mm.
7. **Cap clearance.** Fixed by the constant nose (item 2): the running clearance measures 0.50 mm.
8. **Inserts (CH-033, CH-063).** CNC Kitchen M3 × 5.7 standard, Ø4.0 hole and Ø4.6 knurl ([source](https://www.cnckitchen.com/blog/tips-and-tricks-for-heat-set-inserts)). The Ø4.0 bores now give 0.3 mm/side of interference; before, the modelled insert equalled the bore. The crossmember pod screws (CH-032) become ISO 7380 M3 × 8 with 5 mm of engagement.

**Verification (2026-09-30):**

- **Full `check_layout.py`: not rerun, by the builder's choice.** Its saved report still dates from 27 Sep, and the D-009/D-010 reruns also remain pending.
- **Nose checks:** the new [`check_nose_joints.py`](01-chassis/v1/cad/check_nose_joints.py) runs the J07/J08 rows of `check_layout.py` on the nose parts in about 30 s. All 12 pass:
  - thread engagement;
  - insert interference;
  - flange seat;
  - no nose clashes;
  - travel reserve clear;
  - 3 mm cap sweep with the hard stop and forward retention;
  - 0.50 mm running clearance;
  - nose width 40.6 mm;
  - shell notch clear;
  - CoM margin.

  `check_layout.py` itself parses but has not been run end to end with the new rows.
- **Service sweeps, body on:** [`check_nose_service.py`](01-chassis/v1/cad/check_nose_service.py) → [`nose-service.md`](01-chassis/v1/cad/generated/nose-service.md). Clear:
  - caster housing, ball, screws and base from below, with nothing else removed;
  - the three hex-key paths;
  - cap forward;
  - lid forward, then up;
  - sensor and switch up;
  - lid-screw driver;
  - every J10-8 reserve.

  The first run found three problems, all fixed and re-swept: the sensor was trapped by the new neck, the lid hit the front panel when lifted after 8 mm, and the cable drop hit the compute tray.
- **Printability** (DfAM tool, 4000 samples):
  - Pod: minimum wall 1.3 mm, was 0.40; 3.2 % support area printed seat face down.
  - Cap: 0.94 mm, the same bottom edge as before; 2.8 % support nose face down.
  - Lid: 3.4 % support on its side, against 41 % flat. Its lowest samples, 0.3–0.6 mm, are 45° knife edges along the split line through the chamfer, as before; they are edges, not skins.
- **Mass register** (hand-kept):
  - `BALL_NOSE_POD_SENSOR_CAP`: 15.9 → 18.7 g at (111.4, 0, 37.9), measured from the solids.
  - `CHASSIS_PRIMARY_FRAME`: −0.3 g for the bore.
  - Whole robot: 2590.1 g, CoM X +19.30 / Z 106.28 mm. a_tip is 1.78 against the 1.58 minimum, so the margin line passes (equivalent to X ≥ 17.1 mm at this height).
- **Exports:** `chassis-v1.step` is rebuilt. `body-chassis.step` is not regenerated.

**Still unverified:**

- the received #2691 web, counterbore, hole diameter and housing;
- insert pull-out in the pod seat and crossmember;
- the switch's ON point and force against the cap;
- snap-finger fatigue;
- lid screw strip torque;
- static load at 2.55 kg, drop and threshold climbing (set the pass numbers before testing);
- the timed body-on service dry run for the caster swap and the sensor swap;
- the J07B L-key reach at the dry run (about 12 mm to the GP2Y).

**Next:** measure the caster on receipt; print the pod, lid and cap in the stated orientations; run insert coupons, then the load, cap and service tests; write the caster and sensor service procedures from the dry run.

---

## D-012

**2026-09-30 · Chassis / axle (CH-015, CH-051; J02) · ACTIVE; HOLD on supplier availability, lot verification, drawing/load data, fit coupons, clearance rerun and retention test**

**Decision:** select the **688 ZZ, 8 × 16 × 5 mm** double-metal-shielded chrome-steel bearing listed by [OnlyScrews](https://onlyscrews.in/products/688-zz-deep-groove-ball-bearing-8x16x5) as the chassis design article. This supersedes the NMB L-1480ZZ/MR148ZZ selection in D-007/D-010; the axle-stack architecture, Ø8 stub and wheel interface remain. Use two bearings per side, four total.

**Reason:** the user selected a locally listed, standard 8 mm-bore bearing family after the previously selected L-1480ZZ could not be procured. The 688 ZZ uses the same 8 mm bore but has a larger 16 mm OD and 5 mm width, so its seat and positions must be changed in the CAD.

**Supplier evidence and procurement hold:** the listing gives ID 8 mm, OD 16 mm, width 5 mm, ZZ shields and chrome steel. It does not identify a manufacturer or publish a drawing, internal-clearance class or load ratings. At review, the page shows “Sold out” in its purchase panel while also displaying “In stock” in its descriptive copy. Treat current stock as unavailable/unconfirmed; obtain a confirmed orderable lot and preserve its markings and manufacturer data before physical qualification. No load rating is inferred from the page's generic claims.

**CAD change:** `body_chassis_model.py` now models 688 ZZ rings, OD radius 8 mm and 5 mm width. The pair occupies |Y| 76.51–81.51 and 81.51–86.51; the 0.01 mm inboard datum offset avoids a degenerate mirrored housing boolean. The Ø16 outer seat is coupon-tuned; bearings stand 0.16 mm proud of the housing's 86.35 mm outboard face for cap retention. The stub shoulder and wheel positions stay fixed. The set-screw station remains |Y| 74.8, giving 0.46 mm nominal from the Ø2.5 tap drill to the first bearing face. Verify this narrow land on the stub drawing and part. CAD checks assert the selected bearing and seat dimensions. Supplier STEP/drawing is unavailable, so the rings remain parametric placeholders.

**Fit and proof gates:** coupon the printed seat Ø15.90–16.10 mm in 0.05 mm steps; verify the actual Ø8 k5 shaft fit, race drag, shield clearance, runout and endplay with delivered bearings. Retain the inner rings by k5 plus Loctite 641 and pass the 100 N outward-hold test for 10 s with <0.10 mm movement. Rerun wheel-to-chassis clearance and full `check_layout.py`; inspect the nominal 0.46 mm edge clearance from set-screw tap drill to first bearing face on the turned-stub drawing. No physical fit, load or retention test has passed.

**Next:** monitor/order from the selected listing when available or obtain the same specified article from a confirmed supplier; request manufacturer, internal-clearance class, drawing and load data; then print fit coupons and run the motor-independent retention fixture. Motor-dependent axle testing remains separately blocked on motor receipt.

---

## D-013

**2026-09-30 · Chassis / nose (CH-007, CH-019, CH-064, CH-065, CH-066; J08B) · ACTIVE; HOLD on bench trip-point check and the PCB-10 J10-8 pin change**

**Decision:** replace the D-011 nose switch with contactless sensing. A TI DRV5055A3 linear Hall sensor on a small board in the pod seat reads a Ø2 × 1 N35 magnet in the touch cap, and the C3 firmware sets the trip point. Two small compression springs return the cap. Details: [nose-hall-board.md](../../archive/build-records/chassis/nose-hall-board.md).

**Why:** D-011 misread the Panasonic ESE22MV21 drawing. The "4.25 mm (2.05 mm)" figure means a full travel of **2.05 mm**; 4.25 is a height. The switch turns on at 1.5 ± 0.3 mm. A rigid 3 mm cap therefore either misses the switch or crushes it, with 0.25 mm of worst-case margin. Other options were considered and rejected:

- **DRV5033AJ Hall switch:** its worst-case thresholds (operate 3–12 mT, release 1–5 mT) need a 12:1 field ratio across the stroke. A small magnet over 3 mm gives about 7:1.
- **DRV5032ZE:** 20 Hz sampling, up to 75 ms latency.
- **Omron D2F hinge lever:** operating position tolerance of ±1.5 mm.
- **Foam pad, or a 2 mm stroke:** these depend on material properties or print tolerances.

The linear sensor with a boot-calibrated threshold has none of these limits. It also has no mechanical wear.

**CAD** ([`body_chassis_model.py`](01-chassis/v1/cad/body_chassis_model.py)):

- **Hall board:** 6.0 × 4.6 × 0.8 mm, standing in an open-top slot at X 126.6–127.4. The SOT-23 sensor sits in a notch through the seat's front face, centred at (Y 10, Z 32.6).
- **Magnet:** in a pocket in the cap wall, below the window slit. It clears the sensor by 3.1 mm at rest and 0.1 mm at the 3 mm stop.
- **Springs:** two spring pockets, Ø3.3 × 6 mm at Y ±3, Z 32.
- **Removed:** the D-011 floor recess, switch and lever.
- **Lead groove:** extended to the board.
- **Checks:** `check_layout.py` and `check_nose_joints.py` now check the magnet against the sensor at the stop, and treat the springs as compressible.

**Trip point** (on-axis field of the magnet, Hall plate 0.65 mm under the package top, still to confirm):

- 7.3 mT at rest, 15.7 mT at 1 mm, saturated at the stop.
- Firmware trips at rest + 5 mT and releases at rest + 3 mT.
- Trip is 0.71 mm of cap travel nominal, 0.50–0.95 mm over ±0.4 mm of gap and ±5 % Br. Release is at 0.48 mm.

**Interface change:** J10-8 becomes +5V, GND, GP2Y_VO, +3V3, HALL_OUT. The PCB-10 carrier must bring +3V3 and an ADC-capable pin to J10-8 in place of the switch pair.

**BOM:**

- CH-019 → DRV5055A3QDBZR.
- CH-064 → Hall board.
- New: CH-065 magnet, CH-066 return springs (2).
- CH-007 gains the magnet pocket.

The mass row is unchanged at about 0.3 g for the sensing parts.

**Verification (2026-09-30):**

- `check_nose_joints.py`: 12/12 pass. Magnet gap is 3.1 mm at rest and 0.1 mm at the stop, with no hits.
- `check_nose_service.py`: the Hall board lifts out once the cap and lid are off, and the cap slides off forward. The tool paths and the whole J10-8 route are clear. See [nose-service.md](01-chassis/v1/cad/generated/nose-service.md).
- `chassis-v1.step` is rebuilt.
- Full `check_layout.py` has not been run, by the builder's choice.

**Open:**

- the bench trip point (pass: 0.4–1.2 mm against a dial indicator);
- the spring rate, and whether the cap returns to its hooks from any position;
- the Hall plate depth from TI's package drawing;
- the PCB-10 J10-8 pin change and the C3 firmware threshold;
- magnet polarity at assembly.

---

## D-014

**2026-09-30 · Chassis / rear keel (CH-008, CH-009, CH-010, CH-020, CH-034, CH-067 to CH-072; J09A/B, J10A/B) · ACTIVE; HOLD on the CH-020 breakout, CH-009/CH-010 materials, coupons and physical tests**

**Decision:** close the rear TCRT keel's attachment, cartridge, cable and wear-part joints in CAD (to-do sections A–D). Joint details are in the [joint register](01-chassis/v1/joint-register.md#j09a--rear-keel-to-rear-crossmember).

**Why:** the keel screws ran into solid crossmember plastic, and the TCRT had no retention. The cable's Ø6 holes would not pass the 6.5 mm GH plug, and the old riser clipped them. The height shim overlapped the leads, and the shoe and guards were only fused to the keel.

**CAD** ([`body_chassis_model.py`](01-chassis/v1/cad/body_chassis_model.py)):

- **J09A, keel to crossmember:**
  - Four ISO 4762 M3 × 30 screws go into CNC Kitchen M3 × 5.7 inserts, fitted from below. Engagement is 5.5 / 5.7 mm; the insert length caps it below the 6–8 mm first asked for.
  - The rear pair moves from X −45.5 to −44.0. At −45.5 the insert left 0.2 mm of wall to the crossmember's rear face; the wall is now 1.7 mm (2.2 mm at the front face).
  - The counterbores are Ø6.5, and the crossmember's Ø6 cable bore is closed.
- **J09B, TCRT to keel:**
  - The pocket is open below the keel. The TCRT sits face down on the 0.6 mm end ledges of a printed bezel.
  - The leads go into a pass-through socket on the breakout, which sits in an open-top cavity behind the crossmember.
  - The height is set by 1 mm shims between the bezel and the keel belly (Z 12): two shims give Z 10, and zero to four give 12 to 8.
  - One M2 × 10 and a moulded pin fix the bezel. The old steel shim that overlapped the leads is removed.
- **Keel section:** the sensor flat widens to a 9.5 mm half-width, and a station at X −46 keeps the belly flat over the shim stack. The pocket wall at the chamfered edge goes from about 1.6 to 3.9 mm (to-do 15). The keel still has 1.0 mm of clearance in the 10.5 mm shell slot.
- **J10A, wear shoe:** it has a 2.5 mm dovetail tongue in a groove open at the front, held by one M2 × 6 thread-forming screw across the tongue.
- **J10B, guards:** both guard lips are now part of the bezel.
- **J10-10 cable:**
  - The disconnect is a top-entry GH4 on the breakout, so the keel comes off with four screws and one plug.
  - The cable leaves upward behind the crossmember, in the 7.6 mm gap to the shell wall, so neither the crossmember nor the deck needs a hole.
  - `harness_routes()` gains a 30 mm slack loop, a riser beside PCB-02 and a run over PCB-04, under the compute tray, to C3 J10-10.
  - A zip tie through a new lug on the crossmember's rear face gives the strain relief.
- **Breakout (CH-020):** still unselected. It is modelled as a 12.3 × 13 mm custom-PCB reserve; the 32 × 14 mm LM393 module does not fit.

**Mass:** REAR_SKID_KEEL goes from 12.0 g at (−39.9, 0, 20.4) to 19.6 g at (−40.2, 0, 22.4), with volumes measured from the solids. The model now reports 2605.1 g with the CoM at (19.07, 0.16, 105.87). The margin line needs X ≥ 17.08.

**BOM:** CH-008, CH-009, CH-010 (now one bezel), CH-020 and CH-034 are updated. New rows: CH-067 inserts (4), CH-068 shims (2), CH-069 to CH-071 M2 screws, CH-072 zip tie.

**Verification (2026-09-30):**

- New `cad/check_rear_keel.py` (about 2 min): 21 of 21 checks pass. It writes [rear-keel-checks.json](01-chassis/v1/cad/generated/rear-keel-checks.json). It covers:
  - no clashes in the keel stack;
  - screws in clear holes, with at least 5 mm of engagement;
  - hex-key paths from below;
  - shims clear of the TCRT;
  - the ±2 mm range;
  - sensor swap from below with the keel on;
  - the shoe sliding out forward;
  - the keel dropping 30 mm;
  - the board lifting out;
  - the J10-10 route clear of the frame, shell, electronics, body frame, panels, audio and sensors.
- `check_layout.py` keel rows are updated: the count-only screw row is replaced, and the shoe/guard backing rows follow the new parts. The pitch order (shoe 6.05°, guards 6.49°, keel 8.97°, sensor 10.43°), backing and CoM rows were run on their own and pass.
- `chassis-v1.step` is rebuilt.
- The full `check_layout.py` has not been rerun.

**Open:**

- to-do 8: select the CH-020 breakout and socket;
- to-do 12: choose the wear-shoe and bezel materials;
- E (print orientation and exports) and the rest of F;
- G (optical height on real floors, service timing, tip order).

---

## D-015

**2026-09-30 · Chassis / rear TCRT (CH-020, CH-071; J09B) · SUPERSEDED by [D-016](#d-016)**

**Decision:** CH-020 is a custom passive board. Its spec was removed by D-016. The TCRT5000 plugs into two 1 × 2 female headers underneath the board, and a top-entry GH4 on top is the J10-10 disconnect. The board has no comparator: the C3 node pulses the LED through a MOSFET and reads the phototransistor on an ADC1 pin. It subtracts ambient light, and any fault reads as a cliff.

**Why:** the builder asked for an off-the-shelf board first, and none fits the keel cavity of about 13 × 14.8 mm:

- the LM393 modules are 35 × 10 mm;
- the Soldered breakout is 22 × 22 mm;
- the Pololu QTR-1A fits, but carries a QRE1113 rated to 6 mm, against our 10 mm optical height, and cannot be swapped from below.

**Changes to D-014:**

- **Floating board:** the TCRT5000's standard 3.5 mm leads cannot stay engaged over ±2 mm in a socket on a fixed board. The board now rides on the fully seated sensor and moves with the shims (Z 20–25.6). A ledge at Z 19.8 only catches it while the sensor is out. The M2 × 5 board screw (CH-071) is dropped.
- **Socket:** the datasheet lead pitch is 5.5 × 2.54 mm, so the D-014 4-way block becomes two 1 × 2 strips, with the package's mounting clips between them.
- **Board size:** the GH4 moves to +Y 4.6 to clear the strips' solder joints. The board grows to 14.2 mm in Y, and the cavity to ±7.4 (keel side wall 2.1 mm).

**Interface change:** J10-10 changes from 5 V / GND / analog / digital to +3V3 / GND / TCRT_OUT / LED_EN. PCB-10 must provide an ADC1 pin with a 100 kΩ pull-up (fail-safe when unplugged) and a spare GPIO.

**CAD:** in `body_chassis_model.py`:

- the board, the two header strips and the moved GH4 are modelled;
- the cavity is widened and has a new ledge;
- the J10-10 service loop is widened to Y +7;
- the REAR_SKID_KEEL row goes from 19.6 to 19.4 g, without the M2 × 5 screw.

**Verification (2026-09-30):**

- `check_rear_keel.py` passes 23 of 23. The new rows cover:
  - the sensor stack clearing the keel at both ends of the J09 range;
  - the board sitting 0.2 mm above the ledge at the lowest setting;
  - the board riding on the seated sensor.
- `chassis-v1.step` is rebuilt.
- The full `check_layout.py` has not been rerun.

**Open:**

- confirm the emitter end against the placed STEP;
- check JST's BM04B land pattern against the 14.2 mm board edge;
- confirm a 5.0 mm dual-leaf header part;
- make the PCB-10 J10-10 change;
- bench item 20, which sets R2 and checks the fail-safe.

---

## D-016

**2026-09-30 · Chassis / rear TCRT (CH-020; J09B) · ACTIVE; HOLD on the PCB-10 J10-10 change and bench item 20**

**Decision:** there is no board in the keel. The TCRT5000's legs are soldered to a JST GH 4-way pre-crimped lead (AWG28, 350 mm) under heat-shrink, and the lead plugs into C3 J10-10. The LED resistor, the LED switch MOSFET, the gate pull-down and the phototransistor load/pull-up go on PCB-10. Spec: [rear-tcrt-lead.md](../../archive/build-records/chassis/rear-tcrt-lead.md). Supersedes [D-015](#d-015).

**Why:** the builder asked why a board was needed. Electrically it isn't: the D-015 board only carried a connector and a socket. The builder chose the simpler build over the two things the board gave:

- **Keel removal** now needs the sensor pulled out first, and J10-10 unplugged at PCB-10.
- **A sensor swap** replaces the sensor and its lead together.

**Changes from D-015:**

- **Keel:** the board cavity and ledge are removed, and the sensor pocket runs straight out through the keel top. This restores the full side walls. Keel body 14.64 cm³; the REAR_SKID_KEEL row is now 20.0 g at (−40.5, 0, 22.7).
- **CAD:** a heat-shrink joint envelope and the lead are modelled, and the slack loop goes back to Y −26 to 3.
- **J10-10:** pins are LED_A, LED_K, TCRT_OUT and GND. It is still a GH 4-way header, now wired to the PCB-10 circuit in the spec.
- **Fail-safe:** an open lead or dead LED reads high through the PCB-10 pull-up, which is a cliff.

**BOM:** CH-020 becomes the sensor and lead (CANDIDATE). CH-071 stays DROPPED.

**Verification (2026-09-30):**

- `check_rear_keel.py` passes 20 of 20.
- The new rows cover:
  - the sensor and lead dropping out below with the keel on;
  - the lead leaving through the keel top without touching it;
  - the stack clearing the keel across the J09 range.
- `chassis-v1.step` is rebuilt.
- The full `check_layout.py` has not been rerun.

**Open:**

- the PCB-10 J10-10 circuit;
- bench item 20 (sets R2, includes a motors-running pickup check);
- the joint sleeve fitting the 7.6 mm pocket on the real part.

---

## D-017

**2026-09-30 · Chassis / rear keel wear parts (CH-009, CH-010; J10A/B) · RECOMMENDED; confirm after the physical tests**

**Recommendation:** print the wear shoe and the TCRT bezel (with its guard lips) in **PETG**. The builder asked for a recommendation and delegated the choice.

**Why PETG over PLA:**

- **Impact:** the 1.5 mm guard lips and the shoe take floor strikes on a tip. PETG bends where PLA snaps.
- **Screws:** both parts carry thread-forming M2 screws (CH-069, CH-070), and PLA tends to crack around them.
- **Heat:** PLA softens around 55–60 °C and creeps under the screw clamp; PETG holds to about 75 °C.
- **Same print:** the keel is already a PETG candidate, so all the keel parts print in one material.
- TPU is excluded: its friction would grab the floor.

**Optional upgrade, not modelled:** if the shoe wears fast or drags on carpet or tile, add UHMW-PE tape (about 0.25 mm) to its sole, and thin the shoe by the same amount so the floor clearance and tip order stay unchanged. Nylon (PA) is the better printed wear material, if a printer that can run it becomes available.

**Changed:** CH-009 goes from OPEN to DESIGN, and CH-010's release check names PETG. J10A and J10B record the material. No CAD change.

**Open:** retention, abrasion, floor-strike and snag tests (items 21–22); revisit after the tests.

---

## D-018

**2026-09-30 · Chassis procurement and release scope · ACTIVE; receiving, fabrication and physical validation remain open**

**Decision:** record the user's settled **Pololu #2691 plastic-roller caster** and **Samsung INR18650-25R cells** as SELECTED. Correct the current motor row to SELECTED under D-003/D-005; purchasing the motor enables its receiving and load checks. SELECTED does not mean ordered, received, fitted or passed. Supplier-page stock and physical release checks are separate fields.

The canonical [BOM](BOM.csv) and [chassis snapshot](../../archive/build-records/chassis/BOM.md) contain the current supplier candidates, exact-match qualifications, and release checks.

**Recommendations, not new installed substitutions:** retain two DRV8874 carriers and the Sharp A41 for the current design; reject the OD8/free15/wire1 return spring; sample MISUMI C-UR3-10 if its quote is acceptable; buy the bare TCRT specified by D-016; consider Robokits MPU6050 for budget bench use. Ø3 × 1.5 mm N35, the purchased balanced 2S module and 5 A ATOF are conditional alternatives. Magnet pocket/threshold, IMU interface/mount, protection thickness and fuse/holder/current requirements must be resolved before adopting those changes. BF-013A compatibility is not established. No corresponding CAD substitution was made.

**Sourcing correction:** OnlyScrews BB688ZZ now shows in stock, superseding D-012's dated sold-out observation. Its maker/grade/load evidence, received fit and retention remain open. Common matched-size hardware and dowel links are recorded; DIN 7984 low heads, M3 × 18 button heads, M3 × 2.5 cup-point set screws, plastic thread-forming screws, selected 5.7 mm inserts and Loctite 641 retain exact-source work. Nearby articles are not approved substitutions.

**Test scope:** regulated supply-powered chassis tests may use a documented development controller, driver carriers, temporary harness and relevant sensor circuits before final system PCB fabrication. Verify intentional voltage/current limits, encoder logic, default disable, physical stop and braking/transient behaviour. Keep cells disconnected and use secured inert ballast for that scope. Battery-powered tests retain protected-pack construction, fuse/disconnect, thermal/charging and 8.4 V motor-control gates.

**Genuine new findings:** Samsung recommends >1 mm cell spacing against the current 0.2 mm CAD gap. The nose Hall note now treats trip values as predictions and records startup-pressed, missing-magnet and wire-break checks; shared 3.3 V supply does not make the ESP32-S3 ADC ratiometric. Define and verify diagnostic bias, ADC calibration and contact thresholds before functional release. These documentation corrections do not claim implementation or a passed test.

**Release audit:** nose/rear joint architecture is defined under D-011/D-013/D-014/D-016, while physical proof is open. Remaining detail gaps include J05/J06/J16, J11A/B, J12/J13 and J15A/B; purchased interfaces/stub drawing and print/process release are also pending. The saved full-layout baseline predates current source/checker changes. Stage gates are summarized in the chassis BOM; #4804 is superseded, not a current variant blocker.

**Custom PCB work:** a separate [04-custom-pcb folder](../../archive/custom-pcbs/04-pcbs/README.md) (renamed `04-pcbs/` in D-038) now records the unreleased board work packages. No schematic, Gerbers or fabricated-board result is implied. Pre-existing edits to the chassis checker and engineering checklist were preserved. A malformed comma-delimited CH-012 release-check field was repaired while updating the BOM; installed quantities are unchanged.

**Verification:** thirteen review reports produced; supplier observations and documentation audited. No hardware purchase, receipt, CAD regeneration or physical PASS was performed in this review. Final CAD checks require the compatible pinned runtime and the release revision.

## D-019

**2026-09-30 · Chassis user selections: drivers, front range, nose magnet and pack protection · SELECTED; receiving and system validation open**

**Selected by the builder:** two Adafruit #3297 DRV8833 boards, one per motor, with both bridges paralleled within each individual board; Sharp GP2Y0A21YK0F from Robocraze; N35 Ø3 × 1.5 mm nose magnet; and Robocraze TIFPS0629 balanced 2S protection module, which the builder intends to buy. The builder reports the Sharp sensor is in stock and the only possible source/choice. These selections supersede prior alternatives and recommendations recorded in D-018 and the point reports.

**CH-064 conclusion:** retain the 6.0 × 4.6 × 0.8 mm custom nose Hall carrier. Its job is to hold the bare TI DRV5055A3, decoupling/filter parts and three-wire interface in the seat's specific slot. An adapter board can test the circuit on a bench but cannot satisfy the installed envelope. Layout/fabrication and contact/fault validation remain open.

**Engineering gates:** Adafruit/TI documentation supports the proposed bridge-parallel arrangement, but not an unconditional chassis current or thermal pass. Commission at a regulated 6 V supply with measured motor current, board temperature and braking/transient checks. The A21's 100 mm minimum range and 38.3 ± 9.6 ms measurement cycle do not satisfy the existing 50 ms stop-path budget once scan/control delay is included; revise and demonstrate the system timing/stopping distance while retaining the selected sensor. Measure actual A21 mounting datums before fit release. The 3 mm magnet changes the CAD pocket; check cap wall, pole, air gap and calibrated contact trip on the physical assembly. Robocraze's module listing gives a 48 × 20 mm footprint but does not establish its thickness or protection behavior; measure and qualify the received board before connecting cells. SELECTED or intended to buy does not mean ordered, received, fitted or passed.

**CAD and BOM:** update the source model, CAD checker names and project/chassis BOM to these choices. The model represents the A21 and Adafruit boards as nominal envelopes until received parts are measured. Generated STEP and reports are stale until the pinned compatible CAD runtime is restored and the affected checks are rerun. The 2.9 mm BMS height remains an unverified legacy placeholder, not a measured module dimension.

## D-020

**2026-09-30 · Chassis / nose return springs (CH-066) · SELECTED for purchase; installed behavior unverified**

**Decision:** the builder selected the Industrybuying listing for RS PRO 821245 stainless compression springs (pack of 10), with two required for the chassis. Published listing/datasheet values are OD 2.75 mm, 0.25 mm wire, 15.7 mm free length, 0.18 N/mm rate and 5 mm minimum working length. The builder said they are getting them; an order or receipt is not recorded.

**Geometry and force:** OD fits the current Ø3.3 mm pockets. Leave the seat floor and 9 mm rest / 6 mm full-travel gaps unchanged for the sample test. At those gaps, nominal pair force is approximately 2.41 N at rest, 2.67 N near the 0.71 mm Hall trip and 3.49 N at the 3 mm stop. At the stop, nominal length is 1 mm above the catalog minimum working length; tolerate as a limit to verify, not a proven coil-bind margin. The free spring is 15.7 mm and the seated gap is much shorter, so check seating, unsupported coil behavior/buckling, cap push force, return from intermediate positions and printed snap-hook retention. High force may make the nose less compliant than planned.

**CAD/BOM:** CH-066 is now SELECTED and the source spring envelope uses the actual 2.75 mm OD and 15.7 mm free-length data. The displayed model remains in its installed 9/6 mm envelope. No seat-floor redesign is made before sample measurements. Generated STEP and check reports remain stale pending the compatible pinned CAD runtime. Keep nose release gated on actual load and 3 mm stroke tests.

## D-021

**2026-09-30 · Chassis / rear floor sensor (CH-020) · SENSOR TYPE SELECTED; sourcing and physical validation open**

**Decision:** use a **bare Vishay TCRT5000 reflective sensor with its four individual leads** in the rear keel assembly. Solder the specified 350 mm AWG28 JST GH4 lead to the sensor under heat-shrink and connect it to J10-10. Do not use the Robu TCRT5000 IR Reflex Tracking Sensor Module (SKU 699619) as CH-020: it is a 5 V comparator/digital-output PCB with a different mechanical and electrical interface. D-016's no-board-in-the-keel design remains in force.

**Reason:** the bare sensor is the part envelope and pin-level interface specified by the existing keel CAD and D-016 lead assembly. The Robu module listing describes a 35 × 10 mm PCB and digital comparator output; it cannot fit the 7.6 mm sensor service pocket or connect directly to the four-wire analog/LED-drive interface.

**Procurement distinction:** the sensor type is settled, but no supplier order or receipt is recorded. The Robocraze pack-of-five listing remains a sourcing candidate; confirm that delivered parts are separate four-lead TCRT5000 packages and verify Vishay manufacturer provenance before representing them as genuine Vishay parts. A seller's generic TCRT5000 listing alone does not establish that provenance.

**Release checks remain open:** receive and measure the part, assemble and fit the sleeved lead in the real keel, then complete the documented 8/10/12 mm floor/edge, ambient-light, motor-running-noise and unplugged-fault checks. Selection does not mean the optical cliff function has passed; the nominal 10 mm floor gap remains a test risk because the datasheet's peak response is at 2.5 mm.

## D-022

**2026-09-30 · Chassis / fastener sourcing and J12/J13 stacks · CANDIDATES; supplier confirmation and fit qualification open**

**Decision:** when OnlyScrews did not show a suitable exact item, record the best next-source candidate or a supplier quote request in the canonical BOM. Do not represent a family listing or a near size as confirmed stock or a drop-in part.

**Joint stack candidates:** J12 / CH-038 uses an M3 × 12 hex-socket countersunk screw candidate, based on the modeled 4 mm deck and 8 mm tapped engagement. J13 / CH-035–037 uses M4 × 12 button-head bolts, accessible plain M4 hex nuts and the existing Ø4 × 8 dowel candidate. The modeled J13 stack is 11.2 mm, leaving 0.8 mm nominal bolt projection without washers. The BOM and [joint register](01-chassis/v1/joint-register.md) now record these choices and the needed seat, engagement, clearance, access and fit checks.

**Other source decisions:** seek DIN 7984 low-head screws from Royal Fasteners; use the Desertcart M3 × 5.7 × 4.6 insert variant only if the exact option is confirmed and coupons pass; use JCPlas B4B66/B4B67 plastic thread-formers as quote/sample candidates for M2 joints; use UAVstore's M3 × 18 button screw option as a sample candidate; and ask Royal Fasteners whether it can supply the still-unconfirmed M3 × 2.5 DIN 916 cup-point set screw. Industrybuying's Loctite 641 is the source candidate for bearing retention, separate from Loctite 222 threadlocker. Probots is the primary candidate for exact 2.5 × 100 mm cable ties, with RoboComp as a backup. CH-061 remains an OnlyScrews candidate with a marginal 0.05 mm nominal radial interference in its current pilot and requires a coupon.

**Status and limits:** source pages and stock were reviewed on 2026-09-30; availability may change. No suppliers were contacted and no fasteners ordered or received. CH-030/060 exact stock and head dimensions, CH-055's 2.5 mm availability, plastic-screw geometry/pilot, and all physical fit/proof checks remain open. No CAD geometry changed under this decision.


## D-023

**2026-09-30 · Chassis / fastener availability update · CH-035 and CH-038 reported available; CH-030/055/060 unsourced**

**Builder-reported availability:** CH-035, M4 × 12 mm hex-socket button-head SS304, is available from OnlyScrews. CH-038, M3 × 12 mm Phillips CSK mild-steel black-oxide, is available. The CH-038 product URL was not supplied, and the previously inspected OnlyScrews page showed a different SS304 item with conflicting stock text; confirm the received part's identity and countersink fit. Neither report records an order or receipt.

**Open sourcing:** the builder could not find a buyable match from the Royal Fasteners leads. CH-030 DIN 7984 M3 × 6 low head, CH-060 DIN 7984 M3 × 8 low head, and CH-055 DIN 916 M3 × 2.5 cup-point remain unsourced. No near-size substitute is approved.

**Image kit:** the pictured assortment contains M5 screws, M5 washers and M5 nuts. It does not match the chassis fastener sizes and is not needed for the listed M3/M4 joints; do not buy it for this BOM.

**Changed:** updated the BOM availability notes, chassis snapshot and fastener sourcing review. No CAD change. J12/J13 received-part fit checks remain open.


## D-024

**2026-09-30 · Chassis / remaining fastener source leads · OPEN; exact size and availability to confirm**

**New leads:** for CH-030 DIN 7984 M3 × 6 and CH-060 DIN 7984 M3 × 8, request exact standard/length and samples from ACME Fasteners through its [TradeIndia low-head socket screw listing](https://www.tradeindia.com/products/low-head-socket-cap-screw-din-7984-or-din-6912-5649111.html). The page is marked in stock and says samples are available, but it does not show the exact M3 lengths or clarify whether its inventory is DIN 7984 versus DIN 6912. Confirm dimensions and standard before treating it as a match.

For CH-055 DIN 916 / ISO 4029 M3 × 2.5 cup-point, [Dalloyed Fasteners](https://www.dalloyedfasteners.com/grub-screw.html) is an Indian manufacturer lead for the ISO 4029/DIN 916 family and M3 grub screws. Its published page does not list a buyable M3 × 2.5 item; ask whether it can supply this short length and provide a sample. The M3 × 3 OnlyScrews item remains an unapproved alternate because it is 0.5 mm longer.

**Changed:** BOM and sourcing review now record the new supplier leads. No supplier was contacted and no purchase or physical fit is recorded. The three exact fastener rows remain open pending source confirmation and received-part fit.

## D-025

**2026-09-30 · Chassis / mixed Phillips-CSK fastener assortment · CANDIDATE; source and fit unverified**

**Correction:** the later assortment image contains M3, M4 and M5 Phillips countersunk screws, plus matching M3/M4/M5 nuts and washers; it is not an M5-only kit. The M3 × 12 compartment is a possible source for CH-038, pending seller confirmation of material/grade and measured countersink dimensions. The M4 × 12 compartment is countersunk and does not replace the selected M4 × 12 button-head candidate for CH-035. The earlier separate image was an M5 button-head assortment and does not match the chassis fastener sizes.

**Changed:** clarified the chassis BOM and fastener sourcing review. No kit link, purchase, receipt or fit check is recorded.

## D-026

> **Changed 2026-12-31.** The ballast bar and its two screws are no longer used. If the robot tips: stick-on wheel weights ([D-158](#d-158)). The cell spacing stands.

**2026-09-30 · Chassis / battery and ballast CAD (CH-022, CH-038, J12) · ACTIVE; PCB-01 height and received-part fit open**

**Why:** an audit found the CAD out of step with the BOM. The two 25R cells were 0.2 mm apart, but the BOM notes Samsung asks for more than 1 mm. CH-038 is a countersunk screw, but the CAD modeled a cylinder head in a flat counterbore. The TCRT mass note said ~300 mm, but CH-020 specifies a 350 mm lead. `chassis-v1.step` also predated the latest source edits.

**Changed in `01-chassis/v1/cad/body_chassis_model.py`:**
- **Cells:** `BATTERY_CELL_PITCH` went from 18.6 to 19.5 mm, giving a 1.1 mm gap at the 18.4 mm maximum cell diameter. The pack envelope grows to 38.5 × 67.0 × 23.5 mm. The tub front wall stays at X 67, so the rear wall moves 0.9 mm back to X 24.0 and the pack centre to X 46.25. The hatch, deck opening and shell floor opening follow from the same constants.
- **CH-038 / J12:** the ISO 7046-1 M3 × 12 head is modeled as a 90° cone to the Ø5.5 rim with k 1.65. It sits in a 90° deck countersink, Ø6.5 at the deck top, 0.1 mm below flush. The bar's tapped holes deepen from 8 to 9 mm, giving 8.1 mm engagement with 0.9 mm tip clearance; before, the tip reached the hole floor. The screw mass now comes from the modeled head.
- **TCRT mass note** now says 350 mm (CH-020). The mass is unchanged.

**Mass register:** the ballast row went from 81.6 to 81.1 g (lighter CSK heads, deeper holes). The battery row centroid moves −0.45 mm in X. Total mass went from 2605.5 to 2605.0 g and CoM X from +19.05 to +19.03 mm (h 105.87 mm). a_tip is 1.763 m/s², against a 1.582 minimum. Measured printed-volume changes (hatch +126, tub walls +52, front deck −134, shell −162 mm³) come to less than 0.2 g, so those rows were not edited.

**Checks:** the new `cad/check_battery_ballast.py` (about 10 min) passes all ten rows and writes `generated/battery-ballast-checks.json`. Those rows cover pack clashes, cell gap, tub margins (1.8 mm front/rear, 1.5 mm side), ballast clashes, head seat, screw length, tip clearance and the CoM margin line. It reports four overlaps as OPEN. They are identical, or differ only by the lengthened hatch, in a copy of the model with this change reversed:
- **Hatch flange × shell floor:** 1689 mm³ (1665 mm³ before). The flange is wider than the shell opening. This is a real, unresolved interface issue that the Sep 27 saved report does not show.
- **Front deck × shell:** 39 mm³.
- **Front deck × power-board proposal envelopes:** 178 mm³.
- **Front deck × IMU screws:** 25 mm³, by design.

The full `check_layout.py` was not rerun. `chassis-v1.step` was rebuilt from the current source. Its product list also reflects earlier source changes: the DRV8833 and GP2Y0A21 envelopes and the Ø3 × 1.5 magnet.

**Changed docs:** the chassis BOM battery note, the CH-022 and CH-038 rows in `BOM.csv`, joint-register J12 and the CAD README.

**Open:** the PCB-01 height is still a 2.9 mm placeholder, pending measurement. The pack build must hold the 1.1 mm cell gap. The received CH-038 head angle and diameter must be checked against the seat. The hatch/shell interface is unresolved. A full `check_layout.py` rerun is needed before release.

## D-027

**2026-09-30 · Chassis / purchased-part models (CH-017, CH-018; J08A, J08C) · ACTIVE; received-unit fit open**

**Why:** the builder asked why the Adafruit driver was only a box, and for other boxed modules to be found and fixed. Two purchased modules in the chassis v1 export were boxes: the Adafruit #3297 driver and the GP2Y0A21YK0F.

**Sources** (details in [purchased/README.md](01-chassis/v1/cad/purchased/README.md)):
- **step.parts:** has neither part (searched 2026-09-30).
- **Sharp:** a community STEP of the A21 sits byte-identical in two unrelated GitHub repositories. It matches the Sharp datasheet outline (E4-A00201EN) to 0.05 mm.
- **Adafruit:** no STEP exists. `purchased/adafruit_3297_drv8833.py` builds one from Adafruit's own Eagle board file: outline, corner radii, holes and part placements. Package bodies are nominal, and the terminal-block height is estimated.

**What the real sensor showed:** the model had the package wrong, and Layout 02 had it wrong with the A41 STEP too. It read the connector as the lens face, so the A41 in Layout 02 was looking upward.
- The lenses and the Ø3.2 ear holes face the same way.
- The package is 13.5 mm deep along the optical axis, and 18.9 mm tall because the connector sits on one edge.
- The ears span 44.5 mm, but the pod is 35 mm wide.

**Builder decisions (2026-09-30):** (the ear trim is dropped by [D-154](#d-154): the ears fit) trim both ears to the 29.5 mm body and clamp the body between seat and lid. Solder the J10-8 wires to the S3B-PH pins, with no plug.

**Changed in CAD (`body_chassis_model.py`):**
- **Sensor:** the STEP (ears trimmed in the model) sits lenses +X, connector up, face at X 128, on the Z 35 seat. The optical axis moves from Z 40.3 to Z 41.5 (lens 6.5 above the body bottom), and the window follows.
- **Pod:** the nose top rises from Z 49 to Z 51. The lid underside is level at Z 49 all the way to the face, replacing the step down over a "lens hood". The front pocket is ±15.0, up from ±14.0. The lid screw moves to (111.8, −11.8), behind the sensor, from (124.6, −11.8), which was inside the real sensor.
- **Lid hump:** the lid has a hump over the header and a 3 mm soldered-lead reserve, 1.2 mm walls, top at Z 58.6. It runs 11.5 mm rearward so the D-011 11 mm forward slide still works, and it gives the lead a path back and down behind the sensor.
- **Cap:** the cap has a top notch so the hump clears its 3 mm travel. The ear slots stay, now vestigial.
- **Drivers:** the #3297 boards lie flat at Z 66 with their long side along X and the terminal block forward, 10.1 mm tall. They are centred 1.5 mm further back, at X 44.5. The real PCB corner otherwise reaches 0.7 mm into the front body-mount doglegs; the old box overlapped them by about 20 mm³.

**Mass:** the nose row goes from 18.7 to 18.9 g (measured pod/lid/cap volume +0.27 cm³). The driver row moves to X 44.5. The register total is 2605.2 g, with CoM (+19.03, 0.16, 105.86) and a_tip 1.763 m/s² against 1.582.

**Checks:**
- `check_nose_joints.py`: all 12 rows pass.
- Nose clash sweep: pod, lid, sensor, cap at rest and at 3 mm, against the body, frame, electronics and harness. Only the designed insert interference shows, and the optical axis is unobstructed. The sensor has 0.5 mm to the lid and 0.5 mm to the cap at full travel.
- Driver sweep: no clashes, 0.8 mm to the dogleg.
- `check_nose_service.py` subset C: cap, lid, sensor and lid-screw paths are clear.
  - `hall_board_up` now needs the sensor removed first (the sweep was updated); the old order hit the sensor at 3 mm.
  - The subset run overwrote the full report, so I restored the committed full report and merged the rerun rows (§) into it.
- `chassis-v1.step` rebuilt. The full `check_layout.py` was not rerun.

**Changed docs:** `purchased/` with its README, the CH-018 row in `BOM.csv`, the chassis BOM A21 note, joint-register J08A/J08C (J08A still named the A41), the CAD README and `check_layout.py` labels.

**Still boxes:** the PCB-01 protection module has no drawing or model and an unmeasured height. The custom boards (PCB-07, the Hall carrier, the power-board proposals) are the project's own designs.

**Open:** check the received A21 and #3297 against the STEPs; ear-trim quality; soldered-lead strain relief; hump and cap-notch print and dust ingress; bench-check the stop-path timing (unchanged).

## D-028

**2026-10-01 · Chassis / battery tub interfaces (J11A, CN-05) · ACTIVE; boss and insert fit unproven**

**Why:** `check_battery_ballast.py` (D-026) reported four overlaps as OPEN. The builder asked for the hatch, deck and power-envelope overlaps to be fixed, and the IMU one recorded as accepted.

**Root causes:**
- **Hatch × shell (1689 mm³):** the hatch lies inside the shell floor's thickness (Z 30.5–32.0 in a Z 30.0–32.4 floor). The floor opening was the tub plus 1 mm, but the hatch flange is wider, so its screw holes sat in shell material.
- **Front deck × shell (39 mm³):** four 0.4 mm slivers where the tub screw bosses (from Z 32) entered the shell floor outside the opening.
- **Front deck × power envelopes (178 mm³):** the CN-05 fuse-holder and disconnect-pair envelopes share the 11.3 mm channel between the tub's +Y wall and the rail with the +Y bosses. Neither envelope can move sideways. Raising the fuse would hit body-mount nut 4 (Z 48.8).
- **Front deck × IMU (25.133 mm³):** exactly the two M2 shanks, 4 mm into the deck (2·π·1²·4), by design.

**Changed in `01-chassis/v1/cad/body_chassis_model.py`:**
- **Shell opening:** now the hatch outline plus `BATTERY_HATCH_GAP` 0.5 mm, from new `BATTERY_HATCH_X` / `BATTERY_HATCH_HALF_Y` constants shared with the hatch.
- **Bosses:** one constant, `TUB_BOSS_XY`, now used by both the tub and the front deck print. The rear pair stays at (28, ±39.5). The front pair moves from (64, ±39.5) onto the front wall's face at (71.5, ±34.35), midway between the ballast bar (|Y| 30) and the fuse holder (Y 38.7). All four stop at `TUB_BOSS_TOP_Z` 39.5, 1 mm over the unchanged Ø4.3 × 7 insert pilots (was Z 41).
- **Hatch:** grows forward from X 71 to X 75 to carry the front screws, leaving 3.5 mm to the edge (M3 washer radius). Its Y extent is unchanged.
- **Pack interface (CN-05):** the disconnect pair, its tub-wall service window and slide path move from Z 37–47 to Z 40–50, clear of the rear +Y boss. The fuse holder is unchanged.

**Mass register (measured against the committed model):** shell −4.04 cm³, so `BODY_SHELL_AND_PANELS` goes from 290.4 to 285.6 g. Frame +0.29 cm³ at 0.571 g/cm³, so `CHASSIS_PRIMARY_FRAME` goes from 206.8 to 207.0 g. The register total is 2600.6 g, CoM (+19.03, 0.16, 105.88), a_tip 1.763 m/s² against 1.582.

**Checks:**
- `check_battery_ballast.py`: all ten rows pass with no OPEN overlaps. The IMU overlap is in a new ACCEPTED list and passes only at 25.133 mm³. Hatch/shell or deck/shell overlaps now fail instead of being reported.
- Pack-interface sweep (pair, fuse, slide path against the whole model): no clashes. The window still opens through the wall.
- `chassis-v1.step` and `body-chassis.step` rebuilt.
- Full `check_layout.py`: 116 of 119 rows pass, in 14 min. All the tub, hatch, ballast, pack-disconnect and IMU rows pass. The window reads Z 40–50. The three failures are listed under **Found, not changed**.
- **`check_layout.py` repaired so it completes** (first full run since Sep 27). Under the substitute runtime (OCC 7.9.3), whole-compound booleans against the C3/DevKitC compound ran away: the J33/J34 reserve reached 133 GB and macOS killed the run at about 37 min, twice.
  - `_boxes_meet` now also needs a leaf of each compound to meet. That only drops pairs whose overlap must be zero.
  - The C3 carrier's own plug reserves are skipped against the C3 compound before the boolean; their results were already discarded.
  - The IMU deck row picked the first `CHASSIS_DECK_WITH_BODY_INTERFACE`, which since the frame split is the rear print. It now picks the print the IMU screws are in, and reads 12.566 mm³ per shank.

**Found, not changed** (the three failing `check_layout.py` rows, all outside this change and likely from D-027):
- `connector_reserves_clear_of_real_hardware`: the PCB-03 J31/J32 and J33/J34 edge-connector reserves overlap the #3297 driver boards by 140 mm³ each.
- `connector_bodies_clear_of_hardware_and_each_other`: the J3_1 and J3_4 mated Micro-Fit plugs overlap the driver boards by 82 and 89 mm³.
- `front_panel_lifts_off_forward`: the front panel's removal path hits `BALL_POD` by 171 mm³, which points to the D-027 nose rework (nose top Z 49 to 51).

**Changed docs and scripts:** the CAD README, joint-register J11A, `check_battery_ballast.py`, `check_layout.py`, and the regenerated `generated/checks.md` and `checks.json`.

**Open:** boss print quality with a 1 mm roof over the inserts; front-boss access with the ballast bar fitted; the J11A screw and insert BOM rows (unchanged); the three D-027 `check_layout.py` failures above.

## D-030

**2026-10-01 · Chassis / frame fasteners, pack restraint and driver mounts (J05, J06, J11A, J11B, J12, J13, J15B, J16; CH-011, CH-030, CH-038, CH-055, CH-060) · ACTIVE; coupons, strap/foam source and physical tests open**

**Why:** the joint register still had open items: J05/J06 crossmembers and J16 deck-to-rail; J11A hatch screws and inserts with no BOM IDs and CH-011 OPEN; no J11B pack restraint; the J12 ballast screw, J13 clamp stack, and J15B board mounts and cable restraint; and CH-030, CH-055 and CH-060 with no exact source. The builder chose (2026-10-01):
- CAD, BOM and docs together;
- standard stocked screws in place of the three odd sizes;
- the pack strapped to the hatch;
- printed posts for the drivers.

D-029 is reserved by a parallel session (lid hump), so this is D-030.

**Found:** the J05/J06 receivers could not be assembled. Each rail's Ø4.3 insert pilot sat behind a Ø3.4 bore through the tongue, so the insert could not be pressed in. The J16 screws at (70, ±54) and (−25, ±58.5) sat under the body M4 feet. On the #3297 boards, the plated holes lie along one long edge. The left board's holes were over the battery opening, and the right board's were on a body foot.

**Changed in `01-chassis/v1/cad/body_chassis_model.py`:**
- **One frame insert:** M3 × 6, OD 4.4, in a Ø4.3 pilot with a Ø3.4 tip relief: CH-077, the same article as CH-061. Button heads seat straight on the printed faces, with no washers.
- **J05/J06:** the inserts are pressed into the rail tongues' end faces. The tongues widen from ±3.2 to ±4.0 (1.85 mm of wall round the insert), and the pockets to ±4.2. The rear rail ends widen to X −23.
  - J05: ISO 7380 M3 × 16 from X +92 (CH-073);
  - J06: ISO 7380 M3 × 20 from X −48 (CH-074);
  - both have 6 mm of thread.
- **J16:** ISO 7380 M3 × 10 (CH-075) into inserts flush with the rail tops, 6 mm of thread. The axes are (30, ±54), (77.5, ±54) and (−27.5, ±61), each with a deck ear. Off the body feet, the heads clear by 0.65 and 1.15 mm.
- **J11A:** ISO 7380 M3 × 6 (CH-076) through the hatch into boss inserts, 4.5 mm of thread. CH-011 becomes DESIGN.
- **J11B:** two 10 × 1.2 mm hook-and-loop straps (CH-078) at Y ±29 loop under the hatch, through four hatch slots and over the cell tops, clear of the BMS. Two 1.5 mm foam pads (CH-079) sit on the Y-end walls; the +Y pad stops short of the service window. Pack and hatch drop out together.
- **J15B:** the left board is turned 180° (terminal block now rearward) so both sets of holes are outboard. Both boards move 5 mm back to X 39.5. They sit on four Ø7 × 10 posts on the front deck with M2.5 × 4 inserts (CH-080) and M2.5 × 6 screws (CH-081). A tie bridge on each side at X 19–24 takes a motor-lead tie (CH-082). The `HARNESS_MOTOR_BRANCH` reserve moves to run between the posts.
- **J01/J04:** DIN 7984 low heads become ISO 7380 button heads of the same length and key (CH-030, CH-060). The J04 recess goes from R2.9 to R2.95 for the Ø5.7 head.
- **CH-055:** M3 × 2.5 is not a standard ISO 4029 length. The builder approved a stocked M3 × 3 faced down 0.5 mm at the hex end, so the model stays at 2.5.
  - An unmodified M3 × 3 swept only **1.07 mm** past the face-screw heads (rule ≥ 1.5).
  - Faced to 2.5 it sweeps **1.54 mm** (the old DIN heads gave 1.56).
  - A plate-recess and housing-cavity enlargement tried for the M3 × 3 was reverted.
- **J12:** the CH-038 source is the OnlyScrews M3 × 12 Phillips CSK, mild steel, black oxide, matching the builder's report. No geometry change.
- **J13:** the stack stays M4 × 12, plain nut, no washer, leaving 0.8 mm past the nut. Loctite 222 (CH-057) on the nut is the locking method. No geometry change.

**Mass register:**
- `CHASSIS_PRIMARY_FRAME` goes from 207.0 to 229.1 g at (18.14, 0, 46.64):
  - +21.4 g of new hardware, measured from the solids;
  - +0.7 g for the measured +1.24 cm³ of printed volume.
- New `BATTERY_RESTRAINT` row: 3.4 g.
- The driver row follows `DRIVER_CENTER_X` to X 39.5.
- The total goes from 2600.6 to **2626.1 g**, CoM (+19.15, 0.16, 105.30).

**Checks:**
- New `cad/check_frame_fasteners.py` (about 20 min): all nine rows pass. It writes `generated/frame-fastener-checks.json`.
  - No clashes between the changed or new solids and the whole model. The only overlaps are the designed ones already recorded: insert knurls, motor-face threads and IMU shanks.
  - Thread engagement: M3 ≥ 4.5 mm, M2.5 4 mm.
  - Every insert can be pressed in from a free face.
  - The set screw clears by ≥ 1.5 mm, turned about the axle in 3° steps.
  - Heads sit on their seats; the boards sit on their posts.
  - Straps and foam touch the pack without overlap; the pack cartridge drops 60 mm clear.
- `wheel/check_wheel_on_chassis.py`: 6 of 6 rows pass (16 min). Its swept-ring envelope put the set screw 1.378 mm from the button heads. That ring puts the screw's maximum radius along its whole length, so the set screw is now swept by rotation, as above.
- `check_battery_ballast.py`: all ten rows pass. The straps and foam add no overlaps. a_tip is 1.784 m/s², against a 1.582 minimum (was 1.763).
- `chassis-v1.step` rebuilt. The full `check_layout.py` was not rerun; its set-screw label and harness note were updated.

**Changed docs:** the joint register (J01, J03, J04, J05, J06, J11A, J11B, J12, J13, J15B, J16, release actions), `BOM.csv`, the chassis `BOM.md`, the CAD and frame-split READMEs, `research/axle-stack.md` and the engineering checklist.
- `BOM.csv` rows: CH-011, CH-030, CH-036, CH-038, CH-055, CH-057 and CH-060 updated; CH-073 to CH-082 added.
- The CH-030, CH-035 and CH-038 rows had unquoted commas that spilled into extra columns; they are repaired.

**Open:**
- coupons: tongue inserts (1.85 mm walls), tub-boss inserts (1.35 mm walls), driver posts;
- strap and foam source; strap ≤ 1.5 mm thick; pack shock/inversion test;
- facing the M3 × 3 set screws (cup intact, hex depth for the 1.5 mm key);
- M2.5 head diameter;
- tool access with the body on and lifted;
- the driver move against the PCB-03 connector reserves that D-028 found failing in `check_layout.py`.

## D-029

**2026-10-01 · Chassis / nose lid (J08) · ACTIVE; lead bend to confirm at assembly**

**Why:** `check_layout.py` row `front_panel_lifts_off_forward` failed after D-027. The lid's lead hump reached Z 58.6, but the front panel's bottom edge is Z 58.0, and the panel slides forward over the nose to come off (171 mm³ against `BALL_POD`).

**Changed:** `FRONT_RANGE_LEAD_RESERVE_H` goes from 3.0 to 2.0 mm, so the hump top drops from Z 58.6 to Z 57.6, 0.4 mm under the panel's path. The 3.0 mm was a D-027 modelling allowance, not a builder decision. 2.0 mm still leaves room for a 90° bend in the AWG30 J10-8 lead (about 0.5 mm OD) at the solder joint. The cap's top notch follows the hump. The lid loses 0.077 cm³ (about 0.04 g), so the nose mass row is unchanged.

**Checks:** `check_nose_joints.py` 12/12; `front_panel_lifts_off_forward` passes in the full `check_layout.py` (see D-031).

**Changed docs:** joint-register J08 lid note.

**Open:** confirm the soldered lead bends within 2 mm above the S3B-PH pins.

## D-031

**2026-10-02 · Chassis / driver boards (J15B), inline motor pairs, motor face screws · ACTIVE; supersedes the D-030 J15B layout**

**Why:** the full `check_layout.py` failed four rows after D-030:
- **Driver boards:** the #3297 boards overlapped the PCB-03 J31–J34 edge-connector reserves (up to 598 mm³) and the mated Micro-Fit+ plugs (up to 328 mm³). With the long side along X, a board needs 25.4 mm, but only 21 mm is free between the plugs (X 37) and the body-mount doglegs (X 58). D-030's 5 mm rearward move made it worse, and its posts and M2.5 screws also sat in the plug reserves.
- **`rotating_screws_swept_clear`:** the axle set screw passed 1.4 mm from the motor face-screw head, against a 1.5 mm minimum. The model drew the D-030 ISO 7380 head as a full-radius cylinder.
- **IMU row:** it read the deck top from the deck's bounding box, which the D-030 driver posts now raise to Z 66.

**Changed in `01-chassis/v1/cad/body_chassis_model.py`:**
- **Driver boards (J15B):** both turned 180° from the STEP, long side along Y, at X 38.5–56.3, |Y| 31.3–56.9 (`DRIVER_CENTER_X` 47.4, `DRIVER_Y` 44.2). The hole edge faces rearward on both. The terminal block is inboard on the left board and outboard on the right. The four D-030 posts, inserts and screws move to (41.05, ±34.04) and (41.05, ±54.36): through the plated holes (checked), 0.5 mm off the PCB-03 edge and behind the body M4 feet (X 54, which rule out front-edge posts).
- **Inline motor pairs:** the reserves are now set per side (`MOTOR_INLINE_RESERVE`). The left pair stays along X over its board, raised 0.6 mm to clear the M2.5 heads (Z 69.1). The right pair stands along Y at X 50.9–57.9, between the outboard terminal block (0.4 mm) and the dogleg.
- **Motor-lead harness branch:** narrows to 7 mm and runs across the deck at X 30–37, behind the posts and clear of the IMU.
- **Motor face screws:** the heads are modelled as an ISO 7380 spherical cap (dk 5.7, k 1.65) instead of a cylinder. The set-screw sweep clears again.
- **Mass register:** the driver row follows `DRIVER_CENTER_X`. Total 2626.1 g, CoM (+19.17, 0.16, 105.30), a_tip 1.786 m/s² against 1.582.

**Changed in `check_layout.py`:** the IMU row takes the deck top from `DECK_Z + 2`.

**Checks:**
- Full `check_layout.py`: **119/119 pass** (16 min).
- `check_frame_fasteners.py`: 9/9. `check_battery_ballast.py`: all pass. `check_nose_joints.py`: 12/12.
- Driver sweep (boards, posts, inserts, screws, harness branch and inline pairs against the whole model): no clashes. The closest gaps are 0.4 mm (right terminal block to its inline reserve) and 0.5 mm (inner posts to PCB-03).
- `chassis-v1.step` and `body-chassis.step` rebuilt.

**Changed docs:** joint-register J15B.

**Open:** post coupon (unchanged from D-030); the right board's outboard terminal block needs a lead path to its inline pair; confirm board hole positions on a received board; tug and vibration tests (D-030).

## D-032

**2026-10-02 · Chassis / main fuse holder (CH-028, CH-029) · ACTIVE; CH-028 stays HOLD for an India source**

**Why:** CH-028 was HOLD because the CAD (an envelope in the +Y channel beside the tub) and the BOM note (a PCB-mount holder on PCB-02) disagreed. `RP-02-electrical/board-specs.md` places the pack interface tile **beside the battery tub** (or on PCB-03's front edge) and requires the main fuse to be source-adjacent (PA-02). PCB-02 is on the rear panel, about 100 mm from the pack, so it is ruled out. The builder chose an inline holder beside the tub.

**Found:** the D-028 channel envelope (24 × 10 × 10 mm) could never hold an ATO fuse. The fuse alone is 19.1 × 5.1 × 18.8 mm with its blades. The channel is 11.3 × 19.6 mm, so no ATO holder fits there in any orientation. A free-space search for the holder (30 × 10 × 26 mm, all six orientations, 0.5 mm clearance) found room only above the deck. The builder chose the spot above the +Y channel, on a deck bracket.

**Changed in `body_chassis_model.py`:**
- **Holder:** `PACK_FUSE_HOLDER_BOX` is now the Littelfuse 0FHA0001ZXJ inline ATO holder (16 AWG leads, 20 A at 32 VDC, 30 × 10 × 26 mm with the fuse, per the Littelfuse catalog). It sits at X 52–82, Y 39–49, Z 73–99: wire axis along X, fuse loading from the top, about 25 mm above the disconnect pair.
- **Bracket:** on the front deck print, a 6 × 8 mm column at X 75–81 (in front of the body M4 foot, 1.0 mm clear) and a 2 mm shelf under the holder (`FUSE_BRACKET_COLUMN`, `FUSE_BRACKET_SHELF`).
- **Bosses:** the front tub bosses no longer take their Y from the fuse box. It is fixed at 34.35 (unchanged).
- **Mass register:** frame +0.8 g (bracket 1.32 cm³ at 0.571 g/cm³), now 229.9 g. The pack-interface row follows the holder box. Total 2626.9 g, CoM (+19.19, 0.17, 105.43), a_tip 1.786 m/s² against 1.582.

**Changed in `check_layout.py`:** in the power running-gap sweep, the holder's contact with its own bracket shelf counts as mounted, like the E-stop on its well.

**Checks:**
- Full `check_layout.py`: 119/119.
- `check_battery_ballast.py`: all pass. `check_frame_fasteners.py`: 9/9.
- Holder and bracket sweep against the whole model: no clashes; 0.5 mm to the left inline motor-pair reserve, 1.0 mm from the column to the M4 foot.
- STEPs rebuilt.

**Changed docs:** `BOM.csv` CH-028 row, the chassis `BOM.md` fuse paragraph, the CAD README.

**Open:** an India source for 0FHA0001ZXJ or an equivalent inline ATO holder; check the received body against the envelope; confirm 16 AWG leads for the 15 A fuse; how the holder is tied to the shelf; bracket print. Fuse access needs the body off.

## D-033

**2026-10-02 · Chassis / frame print units and hub cap (CH-001, CH-012, CH-058, CH-059, CH-073–CH-075, CH-077; J03, J05, J06, J16) · ACTIVE; HOLD on printer/orientation review, junction coupons and a cap retention test**

**Decision:** the builder asked to implement the fastener review. Two of its recommendations are adopted:

- **Frame modules.** Each end of the frame is one print: deck, both rails and crossmember. J05, J06 and J16 are deleted, with their ten M3 screws (CH-073, CH-074, CH-075) and ten of the fourteen CH-077 inserts. The two modules join only through the two J04 carriers, which stay removable.
- **Hub cap.** One central ISO 7380 M3 × 10 per cap, into a tapped hole in the steel stub's spigot end, replaces the six M2 × 6 thread-forming screws (CH-059 goes from 12 to 2).

The review's other proposals are not adopted here. They need physical evidence first: a screwless nose lid, stretch-fit tyres or fewer ring screws, integrated carriers, a two-screw keel, and a hinged hatch. Everything else keeps its hardware.

**Why:**

- The frame split had no printer or service reason. The frame-split study kept the rails and crossmembers separate only so their joints could be reviewed. No service step removes a rail from its deck or crossmember.
- The split was also defective. `frame_deck("REAR")` was three solids: its two J16 screw pads sat 1.00 mm off the deck plate, so the rear J16 screws clamped detached pads onto the rails, not the deck.
- The J05/J06 tongues carried inserts in 1.85 mm walls, an open coupon risk. Fusing removes them.
- The six cap screws only retain a cosmetic cover. One screw keeps the cap removable for wheel service.

**CAD changed:**

- [`body_chassis_model.py`](01-chassis/v1/cad/body_chassis_model.py):
  - New `frame_module(region)` gives `CHASSIS_FRAME_FRONT_MODULE` and `CHASSIS_FRAME_REAR_MODULE`. They replace the labels `CHASSIS_RAIL_*`, `FRONT_CROSSMEMBER`, `REAR_SKID_CROSSMEMBER` and `CHASSIS_DECK_WITH_BODY_INTERFACE`.
  - The tongues, pockets, J05/J06/J16 screw and insert bores, the J16 deck ears and the J05/J06/J16 hardware are removed, along with their constants.
  - Where the deck covers a crossmember, the crossmember rises to the deck underside (`FRAME_MODULE_FILLS`): front Z 51 → 52, rear Z 48 → 52 at X −41 to −32. The J10-8 cable bore is recut through the front fill.
  - The rear rails keep their widened end as a gusset into the crossmember.
  - J04 receivers, keys, body-nut socket paths, tub, bosses, posts, the D-032 fuse bracket, pod inserts, keel inserts and the cable-tie lug are unchanged.
  - Stub: `STUB_CAP_TAP` adds an M3 tapped hole in the spigot end, 8 mm of thread and a 9.5 mm drill, which leaves 4.5 mm of steel to the D-shaft bore. `_check_wheel_interface()` now also checks the tap.
- [`wheel/wheel_model.py`](01-chassis/v1/cad/wheel/wheel_model.py):
  - The cap has a central Ø3.4 hole and a Ø6.2 counterbore. The head sits 0.25 mm under the boss top, so the robot is 202.0 mm wide (was 202.6).
  - A Ø9 column under the head stops 0.65 mm inside the wheel-screw heads and 0.6 mm above the spigot tip.
  - Two Ø1.8 × 1.5 mm pegs at R12.2 (30°/210°) sit in Ø2.1 × 1.8 mm hub holes and clock the cap. The six M2 pilots are gone.
- `frame-split.step.py` now shows the two modules and the hatch.

**Counts:** screws 90 → **70** (−10 frame, −12 M2 cap screws, +2 central cap screws), inserts 55 → **45**. Frame prints 11 → 5: two modules, two carriers, the hatch.

**Mass register:**
- `CHASSIS_PRIMARY_FRAME` goes from 229.9 to **219.1 g**, CoM (17.71, 0.15, 46.73):
  - −10.7 g for the ten screws and −3.8 g for the ten inserts, measured from the solids at 7.9/8.5 g/cm³;
  - +3.7 g for the measured +6.52 cm³ of printed volume at 0.571 g/cm³ (fills, filled bores and pockets).
- `AXLE_BEARINGS_AND_STUB_SHAFTS` goes from 51.4 to 50.4 g, for the two tapped holes.
- `WHEEL_L/R` stays at 92.5 g: `check_wheel.py` gives 92.5 g with the M3 × 10 in place of six M2 × 6.
- Register total 2626.9 → **2615.1 g**, CoM (+19.15, 0.17, 105.69); a_tip 1.778 m/s² against the 1.582 minimum.

**Checks (2026-10-02):**
- `check_frame_fasteners.py`: **9/9**. The new row `frame_modules_are_single_prints` replaces `tongue_fit`: each module is one solid (front 75.84 cm³, 75 × 128 × 41 mm; rear 50.37 cm³, 34 × 132 × 22 mm), no J05/J06/J16 hardware or split part remains, and the rear deck plate fills both rear-rail probes. No new clashes; the accepted overlaps are the existing insert knurls, motor-face threads and IMU shanks, now against the module labels. The run used the patched model before the mass rows changed; the rows do not affect geometry.
- `check_nose_joints.py` 12/12, `check_rear_keel.py` 21/21, `check_battery_ballast.py` all pass (no new tub clashes with the fused front module).
- `wheel/check_wheel.py` **25/25**. New rows: cap-screw engagement in the stub (6.9 mm), head seated and recessed (0.25 mm), column clearances (0.65 mm to the wheel-screw heads, 0.6 mm to the spigot), and pegs in the hub holes (1.38 mm wall to the hex). The pocket keep-out row now excludes the cap screw, which runs into the stub on the axle line, like the wheel screws.
- `wheel/check_wheel_on_chassis.py` **6/6**. The central screw sweeps 3.67 mm clear of the bearing cap and meets the tapped stub with no overlap.
- `check_layout.py` full run: **119/119 pass** (~4.6 min). The first run failed only `rotating_screws_swept_clear`, whose expected screw count still assumed six cap screws per wheel. Every gap passed (minimum 1.64 mm against 1.5 mm; the cap screw is 3.67 mm clear). The count is now `2 × (1 + 3 + 6 + 1)`. The updated frame label lookups (crossmembers, nose inserts, fuse holder, IMU deck) are exercised and pass. Chassis front is now X 92.0 (was 93.65) because the J16 ears are gone.
- `chassis-v1.step`, `frame-split.step`, `wheel.step`, `wheel-pair.step` and the local `body-chassis.step` rebuilt; `write_outputs.py` reports regenerated. Those reports also pick up earlier stale values (688 ZZ positions, the A21 sensor and the battery X).

**Changed docs:** joint register (J03, J05, J06, J16, summary, release actions), chassis `BOM.md`, `BOM.csv`, the CAD, wheel and frame-split READMEs, the engineering checklist and the fastener review's status line.

**BOM changed:**
- CH-001 is re-specified as two frame modules, two carriers, the tub and the hatch.
- CH-012 gains the spigot-end tap.
- CH-058 and CH-059 are re-specified: CH-059 is ISO 7380 M3 × 10, 2 each.
- CH-077 goes from 14 to 4 (J11A only).
- CH-073, CH-074 and CH-075 are retired; do not reuse the IDs.

**Open:**
- Printer and orientation review for each module. The front module has features above and below the deck (driver posts and fuse bracket above; rails and tub below). The rear module prints deck-down.
- Junction coupons: rail-to-crossmember and crossmember-to-deck under caster and skid loads.
- Deck coplanarity across the motor bay through the J04 carriers.
- Cap retention and peg fit on a coupon. Tapped-hole depth on the stub drawing.
- Physical retention of the remaining joints, as before.

## D-034

**2026-10-03 · Body / audio speaker (BO-001; BO-002–BO-006 registered) · ACTIVE; speaker SELECTED, not ordered; HOLD on received-part measurement and bench listen**

**Decision:** the builder locked the body speaker as the **Visaton K 50 WP – 8 Ω (art. 2915)**, bought from [element14 India, order code 1683894](https://in.element14.com/visaton/2915/speaker-k-50-wp-8-ohms/dp/1683894). The body audio chain from the RP-06 [peripheral selection](../02-prototypes/RP-06-cad/peripheral-selection.md) §2 is entered in the project BOM as BO-001 to BO-006. Only the speaker is selected. The amplifier, front end, mic boards and cables stay `CANDIDATE` or `HOLD`.

**Why:**

- It is the driver the CAD already carries: Ø50 × 18 mm, Ø46 cutout, 48 g, behind the front-panel grille with a sealed Ø54 back cavity (X 77–92.5). No geometry or mass change.
- 8 Ω and 2 W rated / 3 W max match the MAX98357A on the 5 V `PB-AUDIO-OUT` branch (1.75 W, about 0.7 A peak, under the 2.0 A e-fuse).
- Of the 50 mm Visaton drivers it has the widest range (180 Hz–17 kHz, fs 300 Hz) and the lowest price seen (about €5.74 in the EU).
- Alternatives compared on 2026-10-03:
  - **K 50 (2901, metal basket):** 250 Hz–10 kHz, fs 400–500 Hz, and it cost more. Kept as the fallback if 2915 is unavailable.
  - **K 28 GI (2830):** 0.5 W, 450–7000 Hz, fs 730 Hz. Too quiet and thin as the only speaker, and the MAX98357A could overdrive it.
  - **Local generic 50 mm 8 Ω (for example Robomart, ₹174):** cheaper, but with no datasheet, so depth and resonance are unknown until measured. Most local "2-inch full-range" units are Ø52–55 mm and 25–45 mm deep, too big for the front cup and cavity.

**BOM changed:** [`BOM.csv`](BOM.csv) gains the `body` owner and rows BO-001 to BO-006: the speaker (`SELECTED`), PCB-05, the MAX98357A, 2 × ADAU7002, 4 × PCB-06 mic boards with IM73D122V01, and the W12/W26–W28 audio cable set. [`02-body/v1/BOM.md`](../../archive/build-records/body/BOM.md) is the body v1 snapshot.

**CAD:** no change. `body_v1_model.py` already models the K 50 WP outline (`SPEAKER_*`), and the `BODY_AUDIO` mass row (60 g) already counts it at 48 g.

**Unverified:**

- element14 India price and stock for 1683894 were not read; check them at order.
- Received outline, depth and mass against Ø50 × 18 mm and 48 g.
- Low-end response in the 15.5 mm sealed cavity, and speaker-to-mic coupling (RP-05 `AR-60`).
- Flange bond and grille seal method.

**Next:** order BO-001 with a MAX98357A bench breakout. Caliper and weigh the speaker, update `BODY_AUDIO`, and bench-listen to the character cues and a music clip at a capped gain.

## D-035

**2026-10-03 · Body / audio bench amplifier (BO-007) · ACTIVE; SELECTED, not ordered; bench only**

**Decision:** the builder selected the [SmartElex MAX98357A I²S breakout from Robocraze](https://robocraze.com/products/smartelex-max98357a-i2s-audio-breakout-amplifier-for-raspberry-pi-and-microcontrollers) (₹195, 78 in stock on 2026-10-03) as the bench amplifier. It is BO-007, qty 2 (one spare). It drives the BO-001 speaker until PCB-05 exists. The installed amplifier is still the MAX98357AETE+T on PCB-05 (BO-003, `CANDIDATE`).

**Why:**

- It has the same chip as BO-003, so the i2s0 overlay, wiring and software carry over to PCB-05 unchanged.
- It is the "Adafruit #3006-class breakout" that the [peripheral selection](../02-prototypes/RP-06-cad/peripheral-selection.md) §2.7 and D-034 name for Phase A, and it is in stock in India.

**Bench wiring:** BCLK → GPIO18, LRC → GPIO19, DIN → GPIO21 (SDO0), SD → GPIO23 (`AMP_SD`), VIN → 5 V, GND → GND. The speaker goes on the screw terminal. Leave GAIN open to start.

**Differences from PCB-05 (accepted for the bench):**

- **Not off by default.** The listing publishes no schematic. If the board follows Adafruit's layout, SD has a 1 MΩ pull-up to VIN, so the amp is on at power-up. A 100 kΩ pull-down against that gives about 0.45 V, which is (L+R)/2 mode, not shutdown (< 0.16 V). Fit about 10 kΩ from SD to GND if off-at-boot is wanted. GPIO23 high (3.3 V) selects the left channel.
- **No 100 Ω series resistors** on BCLK, LRC or DIN. Do not stream into it while it is unpowered.
- **Screw terminal, not JST GH**, and no mounting in the CAD. It is not an installed article.

**BOM changed:** [`BOM.csv`](BOM.csv) gains BO-007. BO-003's release check now points at it. [`02-body/v1/BOM.md`](../../archive/build-records/body/BOM.md) lists it under bench articles.

**CAD:** no change.

**Unverified:** the SD pull-up value and the default gain on the received board; its outline; the listing's stock and price at order.

**Next:** order BO-007 with BO-001. Check the SD network on receipt, then run the bench listen and the Pi 5 two-lane capture-plus-playback test.

## D-036

**2026-10-03 · Body / audio microphones (BO-012, BO-005) · SUPERSEDED by [D-093](#d-093)**

**Decision:** the builder locked the body microphone as the **Infineon IM73D122V01XTMA1** (PDM, PG-LLGA-5-4, bottom port), bought from [element14 India, order code 4125831](https://in.element14.com/infineon/im73d122v01xtma1/mems-microphone-pdm-122db-pg-llga/dp/4125831). It is the new row BO-012: four installed, one on each BO-005 (PCB-06) board. Buy six (two reflow spares). The array stays at **four mics**: FRONT_L/R and REAR_L/R.

**Why this mic:**

- **73 dB(A) SNR** (about 21 dBA self-noise). Cheap PDM mics are about 64 dB (about 30 dBA). The difference shows in a quiet room at 2–3 m, which is the quiet-sleep wake-word case (RP-05 `audio-path.md` rule 2), when the Pi cooler is likely off. With the fan or motors running, their noise dominates and the gap narrows.
- Bottom port, which the PCB-06 design needs (mic on the inboard face, listening through a Ø0.8 mm hole). Matched to ±1 dB, 122 dB SPL overload, IP57. Runs in its high-performance clock window at the 3.072 MHz the ADAU7002 gives at 48 kHz.
- It is the part the RP-06 [peripheral selection](../02-prototypes/RP-06-cad/peripheral-selection.md) §2.2 named, so the CAD (`MIC_PACKAGE_SIZE` 4 × 3 × 1.2) and the `BODY_AUDIO` mass row need no change.
- Cost: six cost about ₹1,500–2,000. A cheaper mic would save about ₹1,200–1,700 of the ₹6,500–11,000 audio estimate; the builder kept the SNR.
- Availability: the builder saw 9,000+ in stock at element14 India. The 45-week figure on the page is Infineon's factory lead time for orders beyond that stock. JLCPCB (C5563886) showed 0 stock, so the mics go to JLCPCB as consigned parts or are reflowed by hand.

**Alternatives:**

- **MEMSensing MSM261D3526Z1CM:** PDM, bottom port, 64 dB SNR, 3.5 × 2.65 mm. The cheaper fallback; PCB-06 is not laid out, so the footprint change would be free. Not the **MSM261D3526H1CPM**, which is top port.
- **Infineon IM69D128S:** 69 dB SNR at a similar price. No gain.
- **IM69D130:** not for new designs.

**Why four, not six:** RP-05 `AR-01` asks for four synchronised body mics at the existing ports. Each ADAU7002 carries one stereo pair on one Pi 5 capture lane, so four mics use SDI0/SDI1 (GPIO20/22). Six would need a third ADAU7002, a third lane (GPIO24, another `CA-06` change), two more PCB-06 boards and shell ports, and new placement checks. A ±70 mm four-mic rectangle already supports direction finding and beamforming.

**BOM changed:** [`BOM.csv`](BOM.csv) gains BO-012 (`SELECTED`); BO-005's supplier column points to it. [`02-body/v1/BOM.md`](../../archive/build-records/body/BOM.md) lists BO-012.

**CAD:** no change.

**Unverified:** element14 price and stock at order; the received package against 4 × 3 × 1.2 mm; PCB-06 layout; channel order and L/R convention by the array tap test.

**Next:** order six with BO-001 and BO-007. Store them sealed. Lay out PCB-06 around the PG-LLGA-5-4 land pattern.

**Array checks (added 2026-10-03, builder review of the side-only layout):** the four side ports stay. The array is centred on the yaw axis (X 16), 76 × 140 mm, and keeps the mics away from the forward speaker. Three checks are added to the BOM release checks:

- **Calibration (BO-012):** the body shadows the far-side mics above about 1.5–2 kHz (`E`), so free-field DOA is biased. Each robot gets a spin-in-place calibration: loudspeaker at 1 m, chirp every 10° as the base rotates, measured responses stored for DOA and beamforming.
- **Noise (BO-005):** FRONT_L and REAR_L are about 30 mm from the yaw-servo envelope; the −Y pair is far from it. Before ordering PCB-06, run the yaw servo and the cooler at full speed and compare left and right channels. If the +Y pair is worse, isolate the board mounts rather than move the ports. Confirm the cooler exhaust does not reach the front ports (`AR-61`).
- **Port seal (BO-005):** the boot must seal between the board and the shell skin.

## D-037

**2026-10-03 · Body / microphone mounting (BO-005, BO-006; BO-013, BO-014 new) · PARTLY SUPERSEDED by [D-093](#d-093): the mic part and boss design are replaced; the four port positions stay**

**Decision:** the four PCB-06 mic boards mount on the **shell**, not the body frame.
- Each board lands on a printed boss on the inner skin, coaxial with its side port.
- A closed-cell foam gasket ring in a pocket round the port seals it.
- Two M2 × 4 thread-forming screws clamp it.
- The side-entry GH header is dropped. Each board carries a soldered, pre-crimped GH 4-way lead that plugs into PCB-05 after the shell is lowered.

This replaces "screwed to the body frame" in BO-005 and RP-06 [peripheral selection](../02-prototypes/RP-06-cad/peripheral-selection.md) §2.7. It also replaces the GH header at the mic end of W27 in the RP-06 [connector schedule](../02-prototypes/RP-06-cad/connector-schedule.md).

**Why:**

- **Nothing held the boards.** The CAD had no fixing. There is also no frame material at the ports: between the lower rail (Z 69) and the upper rail (Z 126) the frame side is open, apart from the corner posts about 5 mm from each board.
- **A frame-mounted board cannot seal to the shell.** The shell lowers vertically, so a boot between board and skin would be wiped sideways as the shell drops. The old Ø6 × 5 boot also overlapped the leaning skin unevenly: 26 mm³ at the front ports, 2.4 mm³ at the rear. No check covered it, because the mics were outside `check_shell_frame_fit.py`.
- **On the shell, port and seat are one print.** They stay coaxial with no frame-to-shell tolerance between them. The screws compress the gasket squarely to a hard stop, so the seal does not depend on how the shell lands.
- **The array stays rigid.** All four mics are fixed to one part (RP-05 `AR-64`), and the D-036 spin calibration absorbs print tolerance. The boards also come off the frame that carries the yaw servo (the D-036 noise concern).
- **The header had to go.** The boards ride down with the shell past the frame's upper side rails (|Y| ≤ 68). The 4.25 mm GH header would hit them. With a soldered lead, the inboard-most part is a screw head at |Y| 69.0, 1.0 mm clear.

**Geometry** (`body_v1_model.py`: `MIC_*` constants, `_mic_boss`, `_mic_boss_cuts`, `_mic_board`):

| Item | Value |
|---|---|
| PCB-06 | 12 × 14 × 1.0 mm (was 12 × 9.5). IM73D122 on the inboard face, on the port axis, over a Ø0.8 hole. Ø2.2 screw holes 5 mm above and below the port. Four lead pads beside the mic |
| Boss | 16 × 17 mm flat seat at \|Y\| 71.3, filled out to the sloped skin. Its upper face rises at 45°, because the shell prints roof-down. Depth from seat to inner skin is 2.5 mm at the front port axis and 3.7 mm at the rear |
| Gasket | Ø6.5/Ø2.0 × 1.0 mm closed-cell foam in a Ø7.0 × 0.7 mm pocket. The board lands on the seat, so compression is 30% |
| Port | Ø2.0 through boss and skin (was Ø3.0 through the skin). Skin-to-mic chain is 5.9 mm front and 7.1 mm rear. Helmholtz estimate 13–23 kHz for a 1–3 mm³ mic front chamber (`E`) |
| Screws | M2 × 4 pan head, thread-forming, into Ø1.6 × 3.3 mm blind pilots: 3.0 mm engagement, at least 0.98 mm of skin left beyond each pilot (front top screws) |
| Lead | 4 × AWG28 lying flat on the inboard face, leaving toward the body centre. About 150 mm front and 200 mm rear (`E`). The +Y boards plug into `J5-2`/`J5-3`, the −Y boards into `J5-4`/`J5-5` |

**Assembly:** on the bench, stick a gasket to each board and screw the boards to the loose shell, in the same step as the wheel-arch pods. Leave the leads hanging free. Lower the shell. With the front panel and speaker still off, plug the leads in through the front service aperture. Unplug them before lifting the shell off.

**BOM changed:** [`BOM.csv`](BOM.csv):
- **BO-005:** respecified (shell-mounted, 12 × 14 mm, no header, DATA series resistor).
- **BO-006:** W27 becomes four pre-crimped GH leads soldered at PCB-06.
- **BO-013 (new):** M2 × 4 thread-forming screw, 8 off, `CANDIDATE`. Same family and pilot qualification as CH-039.
- **BO-014 (new):** mic port gasket, 4 off, `CANDIDATE`.

[`02-body/v1/BOM.md`](../../archive/build-records/body/BOM.md) is updated to match.

**CAD and checks:**
- The shell gains the four bosses, and the boot and port placeholders are removed.
- New [`check_mic_mounts.py`](02-body/v1/cad/check_mic_mounts.py): 15/15 checks pass (16/16 after the vendor-STEP addendum below), written to `generated/mic-mount-fit.json`. It covers seat, gasket, sound path, port, screw depth, rail clearance, and clashes against the shell, each other and every body and chassis part.
- `check_shell_frame_fit.py` lowers the 32 mic parts with the shell, against PCB-05 and its edge connectors added to the fixed parts. Result: no overlaps (29 min; 69 min after the vendor-STEP addendum, still clean).
- `check_body_layout.py`: 14/14 checks pass.

**Mass:**
- `BODY_SHELL_AND_PANELS`: 246.7 → 250.7 g at (19.8, 0, 93.5).
- `BODY_AUDIO`: 60 → 61 g at (74.5, 0, 102.1).
- Whole robot: 2,423.1 → 2,428.1 g, CoM (+18.47, +0.24, 106.01) mm.
- Neutral a_tip: 1.711 → 1.709 m/s². Head-pose bound: 1.708 → 1.706 m/s². Paper screen: 1.582.
- Propagated to `01-system/dimensional-baseline.md` v1.15 and `mass-envelope-ledger.md` v0.19.

**Not changed:** the chassis v1 model's legacy copy of the body (`01-chassis/v1/cad/body_chassis_model.py`) and its `check_layout.py` mic checks still describe the old frame-side boards. Chassis v1 does not fabricate the body.

**Unverified:**

- Print: a side-wall coupon with one boss. Check seat flatness, the Ø1.6 pilots drilled to 3.3 mm, no witness mark on the outer skin over the pilots, and the roof-down 45° boss face.
- Seal: a tap test with the port taped and open, and gasket compression set after a week clamped. The gasket material and source are open.
- The thread-forming screw itself (CH-039 qualification) and repeated-service strip resistance.
- Reaching and mating the four GH plugs at PCB-05 through the front aperture, and the lead lengths. The leads are not routed in CAD.
- PDM over a 200 mm AWG28 lead: CLK and DATA integrity at 3.072 MHz. Termination is set in the PCB-05/06 layouts.
- The mic front-chamber volume behind the resonance estimate.

**Next:** print the boss coupon with the next shell test print, lay out PCB-06 to the 12 × 14 outline (everything inboard within 1.3 mm of the board), and pick and punch a gasket sample.

**Vendor STEP (added 2026-10-03, builder review):** the mic package was a 4 × 3 × 1.2 mm placeholder box. It is now Infineon's own PG-LLGA-5-4 STEP, downloaded from the Infineon package page into [`02-body/v1/cad/purchased/`](02-body/v1/cad/purchased/README.md) with its SHA-256.
- The body measures 4 × 3 × 1.30 mm; the datasheet gives 1.2 ± 0.1 mm.
- **The sound port is 0.68 mm off the package centre** along the 4 mm side, away from pins 1–4 (datasheet Fig. 12/13). The placeholder had it at the centre.
- The package is now placed by its port, which sits on the port axis and the Ø0.8 PCB hole. The body extends 2.68 mm toward the frame post and 1.32 mm toward the lead pads.
- `check_mic_mounts.py` now checks the port position and the vendor outline: 16/16 pass.
- **PCB-06 layout:** use the Fig. 13 land pattern with the PCB hole at the port, not at the package centre. Everything inboard must stay within 1.3 mm of the board face.

## D-038

**2026-10-03 · Power boards (PCB-01, PCB-03, PCB-10; CH-017, CH-023, CH-041–CH-043; CH-083–CH-086 new) · PARTLY SUPERSEDED by [D-093](#d-093): only the DRV8833 facts, the `VM` TVS/bulk and the TIFPS0629 acceptance stand**

**Why:** the whole-system power review found that the RP-02 power-board spec still assumes the custom PCB-01, Pololu DRV8874 carriers and the Pololu #4804 motor. The build uses the bought TIFPS0629 (D-019), Adafruit #3297 DRV8833 boards (D-019) and the MOT3001-6V230RPM (D-003). RP-02 is read-only, so the build deltas now live in [04-pcbs/power-boards.md](../../archive/custom-pcbs/04-pcbs/power-boards.md).

**Decisions:**

- **Motor-bus TVS: SMBJ8.5A replaces SMBJ10A.** The DRV8833's `VM` absolute maximum is 11.8 V (TI SLVSAR1E). The SMBJ10A's 11.1–12.3 V breakdown and 17 V clamp do not protect it. The SMBJ8.5A breaks down at 9.44 V minimum and clamps at about 10.9–11.3 V at 5 A (`E`). The bus never exceeds the 8.4 V pack because the charger is cut off by `CHARGE_ABSENT`. Each #3297 keeps at least 100 µF + 0.1 µF at `VM`.
- **Power entry:** `PB-DRIVE-L/R` lands on the #3297 `VM` pin, not on the polarity-protected `Vmotor` terminal, which could block regeneration.
- **Sleep gate:**
  - A 74LVC1G08 on PCB-10 drives both `SLP` pins from C3 GPIO21 AND `BASE_READY`.
  - It replaces the series N-FET stages. A 3.3 V signal passed through an N-FET falls below the DRV8833's 2.5 V `nSLEEP` `VIH`.
- **Fault:** both `FLT` pins are wired-OR to GPIO9. Firmware latches any fault and requires a fresh arm, which defeats the chip's 1.35 ms auto-retry.
- **Inputs:** GPIO13/14 change from DIR to a second LEDC output (`IN2`), so both directions run in slow decay. Brake is `1, 1`. C3 caps the duty at `6.0 V / V_bus` (71% at 8.4 V).
- **Current observation:** two bidirectional INA181A2 monitors (5 mΩ, 0.25 V/A around 1.25 V) on the PCB-03 drive feeds. They replace the DRV8874 `CS` signal. No C3 pin is added.
- **Hardware limit:** the fitted 0.2 Ω sense resistors chop each board at 1.6–2.4 A.
- **Regeneration:** the 3 A / zero-below-0 °C rule holds with margin. Slow-decay deceleration returns at most `E_b² / (4 · V_bus · R)` ≈ 0.32–0.45 A per motor (`E`). Below 0 °C, C3 stops by brake and coast only.
- **PCB-01 acceptance:** the TIFPS0629 publishes no trip points, so it must pass a bench window before cells are connected:
  - overcharge 4.275–4.35 V per cell;
  - over-discharge 2.30–2.70 V per cell, so the pack cuts out after `ENERGY_OK`;
  - discharge overcurrent ≥ 15 A, ≥ 20 A preferred, so the motor gate opens first;
  - short-circuit trip ≤ 1 ms, ≤ 30 mΩ series resistance, ≤ 16 µA quiescent, ≤ 4.5 mm height.

  The AC72ABD and 103AT-2 stay separate from the module.
- **Folder:** `04-custom-pcb/` is replaced by [04-pcbs/](../../archive/custom-pcbs/04-pcbs/README.md), with a register of every board.
- **New BOM rows:** PCB-08 (CH-083), PCB-09 (CH-084), PCB-11 (CH-085) and **PCB-12**, a new ID for the C2 head carrier (RP-02 `CCD-HDL-02`, CH-086).

**Recomputed (`E`):**

- Peak pack current at a 6.0 V pack is about 10.2 A (11.0 A at the upper chopping corner), below the historical 11.7 A. The 15 A main fuse and 3 mΩ gate shunt stand.
- The OFF budget is 34–84 µA plus the module.
- `V_SRC_SAFE` no longer comes from the driver (DRV8833 runs to 2.7 V). The brownout thresholds are unchanged.

**BOM changed:**

- CH-017 and CH-023 release checks.
- CH-041–CH-043 now point to `04-pcbs/power-boards.md`; CH-042 lists the new parts.
- BO-002's folder reference.
- CH-083–CH-086 added.

**CAD:** not changed. `body_v1_model.py` has uncommitted edits from other work. The J10-5/J10-6 labels ("mapping TBD") take the power-boards §2.4 mapping at the next body CAD edit. The RP-06 connector schedule (W06/W07, W32/W33, §3.3) is superseded by power-boards §2.3–2.4 where they differ.

**Open:**

- TIFPS0629 bench acceptance on two received units.
- MOT3001 winding resistance and inductance on receipt, then recheck the TVS and regeneration numbers.
- NTC lead and disconnect (CH-025).

**Update 2026-10-03 (same day):** paper items closed.
- SMBJ8.5A leakage is at most 20 µA at 8.5 V (Littelfuse).
- The drive-feed monitors are one INA2181A2 (dual, separate `REF` pins) with a REF3312 1.25 V reference, fed from a local 3.3 V LDO so the output cannot exceed 3.3 V.
- The `J10-5`/`J10-6` labels in `body_v1_model.py` and `body_chassis_model.py` carry the mapping (strings only, no geometry).
- The temporary `power-review-todo.md` is deleted. Its remaining bench items are tracked in [power-boards.md §5](../../archive/custom-pcbs/04-pcbs/power-boards.md#5-open) and CH-023.

## D-039

**2026-10-04 · Harness: connectors, wires and service breaks (W01–W39; CH-025–CH-027, CH-041, CH-042, CH-083; HN-001–HN-010) · ACTIVE; DESIGN; HOLD on housing part numbers, crimp qualification and the first harness build**

**Decision:** the harness is specified in [05-harness/README.md](05-harness/README.md), which replaces RP-06 `connector-schedule.md` §3 and §5 for the build. It closes that schedule's open items 1 (NTC break), 6 (pinouts and mating order), 7 (tooling) and 8 (wire list).

**Builder choice (2026-10-04): the fused pack feed splits at the fuse.** The fuse output and the pack negative each fork at a crimped butt splice above the PCB-03 +Y edge (X 22–48, Y 36.5–49, Z 77–83). One branch feeds PCB-03 `J3-1`, the other PCB-02 `J2-1`. **`W04` and PCB-02 `J2-2` are deleted.** The negative splice is the power star.

**Why:** the RP-02 route ran pack → fuse → PCB-02 on the rear panel → back to PCB-03: about 0.5 m and four mated pairs. With typical contacts (2.5 mΩ) the pack-to-gate path falls from 44 to **25 mΩ**; at Molex's 10 mΩ maximum it falls from 104 to **55 mΩ**. That is still above the ledger's 10 mΩ wiring allowance, because the contacts dominate. The pack model becomes about 99 mΩ typical, at the top of the ledger's 80–100 mΩ range. Measure it in Phase C.

**Other rules set:**
- **`J-PK` is the isolator.** `J2-1` and `J3-1` mate only with `J-PK` open. Every other connector mates only in `OFF`, with the charger out, when every body rail is dead. That replaces a mating-order requirement Micro-Fit parts cannot meet: they have no first-mate pins.
- **One tool per crimp family.** Micro-Fit+ is used only on AWG16/18 (Molex 213309-4400). Micro-Fit 3.0 is used only on AWG20–24. Every GH cable is a pre-crimped lead.
- **Micro-Fit+ needs thin-wall wire.** The 206460-0041 terminal is specified for 2.00 mm insulation, so the pack lead and every Micro-Fit+ lead are UL1061 class, not silicone (CH-026, CH-027).
- **`J3-4` and `J8-1` move to Micro-Fit 3.0, with all head power pairs at AWG22.** The PCB-03 −Y edge margin rises from 0.4 to 1.44 mm.
- **Pack NTC break:** a JST SM 2-way wire-to-wire pair in the +Y channel ahead of `J-PK` (X 52–76, Z 41.6–47.4), in the space the fuse left in D-032. Its section passes the tub window.
- **Body removal:** 11 chassis leads (12 with the IMU) unplug at the body-side boards; there is no bulkhead connector.
- **Encoders:** run from the C3 carrier 3V3.

The document also holds the full wire list with estimated lengths, every pinout, the drop and current checks, the GH buy list and the service sequences.

**CAD changed:**
- `01-chassis/v1/cad/body_chassis_model.py`:
  - `PACK_NTC_BREAK_RESERVE`/`_PAIR` and `BATBUS_SPLICE_RESERVE` with two Ø6 × 26 splices in `connectors_and_exits()`;
  - `J2-2` removed from the PCB-02 edge;
  - `J2-1`/`J3-1` relabelled;
  - `J3-4` and `J8-1` changed to Micro-Fit 3.0.
- `02-body/v1/cad/body_v1_model.py`: the same connector edits, without the chassis reserves.
- New `01-chassis/v1/cad/check_harness.py` (about 30 s). It runs the check_layout connector rows plus the NTC and splice measurements.

**Checks:**
- `check_harness.py`: **ALL PASS**. There are no reserve or body clashes. Edge margins: PCB-03 +Y 0.4 mm, −Y 1.44, PCB-04 −Y 1.18, PCB-02 13.4. The slide path is clear, the splices sit 2.65 mm from the `J3-1` plug, and the NTC pair passes the window.
- A planted clash (NTC reserve moved onto the fuse holder) was caught.
- The free space for both reserves was found by a clash probe against the whole model.
- The full `check_layout.py` was not rerun.

**Found, not caused by this change (confirmed against the HEAD body model):**
- `body_v1_model.py` still carries pre-D-031 driver positions and the pre-D-032 fuse envelope, so its PCB-03 edge reserves clash with the stale drivers.
- In the body model, the PCB-04 edge reserves clash with `BODY_FRAME_MAIN_PRINT` (108 mm³ each), and so does the `J4-1` plug (45.7 mm³). This is real body-v1 frame geometry.
- `body_v1_model.wheel_assembly()` raises `NameError: WHEEL_MODEL`.

**BOM changed:**
- CH-025 (NTC break defined), CH-026 (UL1061 leads), CH-027 (terminal PN), CH-041/CH-042 (feed entry), CH-083 (`J8-1`).
- New HN-001 to HN-010: harness set, Micro-Fit+ and Micro-Fit 3.0 parts, pre-crimped GH leads, the NTC break pair, splices, wire, the two crimp tools and the Pi power plug.

**Open:**
- Exact Micro-Fit+ housing and male-terminal part numbers, and confirmation of the Micro-Fit 3.0 tool PN.
- The MOT3001 cable colours on receipt.
- Crimp pull tests.
- First-build lengths, the 4-wire pack-to-`J3-1` resistance and plug reach.
- The body-model drift and the frame/PCB-04 edge clash above.

## D-040

**2026-10-04 · Charge path: inlet board PCB-13 and the PCB-02 charger block (CH-041, HN-003; BO-015–BO-017 registered) · SUPERSEDED by [D-093](#d-093)**

**Decision:** the charge path is specified in [04-pcbs/charge-path.md](../../archive/custom-pcbs/04-pcbs/charge-path.md). It replaces RP-02 board-specs §4.1 "Charge inlet" and "Input switch" and corrects §4.5.1. Builder request (2026-10-04): design the inlet properly and close the recharging circuit.

**Why the inlet moved:**
- The vertical receptacle on PCB-02's back face had its mouth 3.3 mm behind the sloped panel's inner face, not the 1.05 mm its CAD comment said. A plug had to push its overmold 5.7 mm into a 13.2 × 7.2 mm cut-out, with 0.35–0.43 mm a side against an untoleranced panel-to-board stack.
- Every insertion and pull loaded PCB-02, which has no mounting.
- The part number was open.

**Inlet (PCB-13, BO-015):**
- A 28 × 15 mm board on a pad printed with the rear panel.
- **GCT USB4140-GF-0170-C**: vertical, 6-pin power-only, 6.50 mm high, four through-hole shell stakes, 20k cycles, 5–20 N mating (`D`).
- Its mouth is flush with the floor of a 13.4 × 7.6 mm, R 1.0 pocket in the 7° facet. A sharp-cornered 12.35 × 6.5 mm overmold, the USB Type-C maximum, clears it by at least 0.35 mm.
- Two M2 × 5 thread-forming screws (BO-017) 11 mm either side carry the plug loads into the panel.
- The board also carries the TVS2200, the ESDA25W on CC, the STUSB4500 and the STL6P3LLH6 input switch.
- `W16` (2 × AWG22) runs to a new PCB-02 `J2-8`, Micro-Fit 3.0 on the free +Y edge. Unplug it when the panel comes off; the inlet stays on the panel.

**Circuit corrections found against the datasheets** (BQ25798 SLUSDV2C June 2026, STUSB4500 DS12499, TVS2200 SLVSED5C):
- **`TS` divider 5.23 k / 30.1 k → 8.45 k / 324 k.** Across all tolerances, the old values let charging run from −3.5 °C up to 62 °C. The 25R allows 0–50 °C at the surface. The new window is 0.1–3.9 °C to 46.4–49.5 °C. Cost: the JEITA warm step (8.0 V) now starts at about 35 °C instead of 45 °C.
- **`D+` tied to `D−`.** This reads as a BC1.2 DCP, and the `ILIM_HIZ` pin clamps it at 1.18–1.38 A. Floating lines risk an SDP result: 500 mA, about 7 W.
- **`BATP`** (pack voltage sense) gets 100 Ω and a Kelvin trace to `J2-1`. RP-02 omitted the pin.
- **The `VBUS` side is rated for 20 V,** because a blank STUSB4500 asks for 20 V.
  - TVS2200: 22 V standoff, 28 V clamp, under the charger's 30 V absolute maximum. The ESDA25P35 does not fit both limits.
  - A 100 k / 33 k divider keeps the P-FET `VGS` at −15 V at 20 V.
  - 50 V capacitors on `VBUS`/`PMID`.
- **Both NTC leads land on PCB-02.** A return on a cell would sit behind the TIFPS0629 FETs and block recovery charging.
- **Defaults confirmed** (`D`): 8.4 V (8.379–8.455 V), 1 A, 12 h timer, `VSYSMIN` 7 V, `VAC_OVP` 26 V. The register reset value is 85h; the field's "POR: 11b" reads as 7 V and is treated as a datasheet slip, with bench check CP-04 to confirm. The inductor is Würth 74437346022 (Isat 10 A), which closes the RP-02 item.

**CAD changed** (`02-body/v1/cad/body_v1_model.py`):
- The `CHARGE_INLET_*`/`PCB13_*`/`USB4140_*` constants.
- `rear_panel_charge_inlet()`, the pad and cuts unioned into the rear panel.
- `charge_inlet_pcb13()` in `POWER_DISTRIBUTION_BOARDS`.
- The `PCB02_PY` edge strip with `J2-8`.
- The `W16` lead reserves, and the plug corridor redrawn at the maximum overmold.
- The old PCB-02 receptacle envelope and the 13.2 × 7.2 cut-out are removed.
- Mass: `PCB02_CHARGE_AND_SYSTEM_POWER` keeps 18.0 g (receptacle out, header in); new `CHARGE_INLET_PCB13` row, 4.5 g (`E`). The pad is in `BODY_SHELL_AND_PANELS`: 253.7 g, re-measured, +3.0 g.

The chassis model's Layout 02 body copy (`body_chassis_model.py`) still has the old inlet and its `charge_inlet_is_cut_through_rear_panel` row. Body v1 governs the body, so the copy is left as it is.

**Checks:**
- New `check_charge_inlet.py` (about 6 min): **ALL PASS**.
  - Pocket depth 0.62–1.60 mm.
  - Mouth to floor 0.00 mm.
  - Board seated (0.00 mm).
  - Receptacle to panel 0.28 mm.
  - Overmold to pocket wall 0.346 mm.
  - PCB-13 parts to PCB-02 1.9 mm.
  - Screw engagement 3.4 mm, with 3.97 mm of print beyond each pilot.
  - No clash for the inlet, corridor, lead or `J2-8` against the shell, the frames or any body or chassis part.
  - The 40 mm removal sweep of the pad and board is clear.
- Planted clashes were caught: 328.9 mm³ with PCB-13's parts moved 3 mm into PCB-02, and 49.5 mm³ with the pad dropped 2.5 mm onto the panel frame.
- `check_body_panel_fit.py`: clean.
- `check_body_layout.py`: all checks true. Whole robot 2435.6 g, CoM x +18.24 / z 105.87 mm, a_tip 1.690 m/s² against the 1.582 minimum.
- The full chassis `check_layout.py` was not run; nothing in the chassis model changed.

**BOM changed:** CH-041 (charger block, `J2-8`) and HN-003 (`J2-8` plug). New BO-015 (PCB-13), BO-016 (≥ 30 W PD adapter with 15 V and a 3 A cable) and BO-017 (M2 × 5 screws).

**Open:**
- Schematic and layout of PCB-13 and the PCB-02 charger block.
- ST PDFs for the ESDA25W and STL6P3LLH6; only distributor summaries were read.
- India sourcing for the USB4140, TVS2200 and BQ25798.
- The NVM programming jig.
- Bench CP-01 to CP-14.
- Whether summer charging to 8.0 V above 35 °C is acceptable. A host would be needed to move T3.
- PCB-02 mounting, which is still absent from the CAD; the rear lower cross rail is the candidate seat.

## D-041

**2026-10-04 · Body / power button: the rear mushroom is the power button and there is no E-stop (BO-018 registered; CH-041, CH-042, CH-046, HN-001, HN-004; W40, J2-9 added; W22, J3-7 removed; W38, J10-11 not fitted) · PARTLY SUPERSEDED by [D-093](#d-093): the mushroom stays and drives a bought power switch; the `LTC2954` latch, `J2-9` and the `SYSTEM_ARM` reset are gone**

**Decision:** Makad has **no E-stop**. The red mushroom in the rear-panel well is now the **power button**. Builder (2026-10-04): "remove the newly made power button, and rewire the red mushroom to be the power button, instead of the estop button".

The first draft of this entry, earlier the same day and not committed, added a separate 12 mm GQ12 ring-lit button beside the E-stop. That button, its pad, its LED feed and its mass row are removed.

**Why the part changes.** The fitted IDEC XA1E-BV3U02KT-R (CH-046) is a push-lock, turn-reset E-stop with two NC contacts. The power latch (`LTC2954`) needs a momentary NO contact. Held in, the XA1E would keep `PB` pressed; released, its NC contact would short `PB` all the time. It cannot be rewired to do the job. BO-018 is a **16 mm momentary red mushroom, 1NO**, in the same well and inside the XA1E's envelope:
- Ø16.2 cut-out in the 2 mm floor;
- mushroom Ø30 or less, rising no more than 20.6 mm above the floor;
- 23.9 mm or less behind the floor.

Candidate: a SparkFun-type metal 16 mm mushroom (Tanotis, ₹850). Bench fallback: the Daier A16-11SM (Evelta, ₹118), which is plastic and rated for 10k operations.

**Why removing the E-stop is acceptable.** The builder's call, with the hazard as context: a 2.4 kg robot at about 0.5 m/s, with about 2 A stall motors. Robots of this class (Roomba, TurtleBot 4) carry no mushroom E-stop. This supersedes, for the build, RP-02 `PA-13`'s dominant latching hardware E-stop and the `E_STOP_OK` term of `MOTOR_PERMIT` (`BR-05`). The separate bench E-stop on motion rigs (`workbench.md`, F4) is unchanged.

**What keeps a hardware stop.** The latch's `INT` output also resets the `SYSTEM_ARM` latch on PCB-02. RP-02 cleared that latch on an E-stop assertion. So any press while running opens `Q_ARM` in the permit chain, and the `LTC4368` cuts the drive and head bus through its fast `UV` path, with no firmware involved. The arm never resumes on release (F-13); C2 has to re-arm.

What this loses against the XA1E:
- a stop that stays latched where you can see it;
- the second, independent contact;
- the universally recognised E-stop meaning, although the button is still red.

**Circuit** ([power-boards.md §6](../../archive/custom-pcbs/04-pcbs/power-boards.md#6-pcb-02-power-button-input-d-041)):
- `J2-9` is a side-entry GH2 on PCB-02's +Y edge at Z 88.6, above `J2-8`. Pin 1 is `PB_SW`, pin 2 is GND.
- `R_WET`: 10 kΩ from the latch `VIN` to `PB_SW`. A press passes 0.84 mA instead of 19 µA, and a released button draws nothing (`D`, LTC2954; `PB` accepts up to 26.4 V).
- `INT` resets `SYSTEM_ARM`.
- On PCB-03, a 0 Ω link replaces the E-stop NC contact at the head of the permit chain. `J3-7` is deleted.
- **Firmware:** C2 starts an orderly shutdown only after `INT_PB` has been low for 1 s. A shorter press only stops motion.
- Turn-on still needs the 0.5 s `ONT` hold, and about 5.2 s forces off in hardware. In `CHARGE` a press does nothing (`Q_kill`).
- The button has no light; the head display shows the state.

**Harness** ([05-harness](05-harness/README.md)):
- `W40` is a 150 mm single-ended GH2, terminals to `J2-9`. It comes off with the panel.
- `W22` (to `J3-7`) is deleted.
- `W38` and C3 `J10-11` (E-stop status) are not fitted. The `J3-8` `E_STOP_STATUS` pin is spare.

**CAD changed** (`02-body/v1/cad/body_v1_model.py`):
- The XA1E header comment is rewritten.
- `estop_switch()` becomes `power_button_mushroom()`, with two terminals instead of three tabs.
- Labels change: `ESTOP_XA1E_*` → `POWER_BUTTON_MUSHROOM_*`, and `REAR_PANEL_ESTOP_*` → `REAR_PANEL_BUTTON_*`. The `ESTOP_*` geometry constants keep their names.
- New `POWER_BUTTON_LEAD_RESERVES` (W40) and `_power_button_lead()` with `J2_9_GHR02_MATED_PLUG`.
- `J3-7` is dropped from the PCB-03 connector list, and `J10-11` is marked not fitted.
- The mass row is now `POWER_BUTTON_MUSHROOM_16MM_AND_W40`: 15 g (`E`; was the XA1E, 14 g `D`).
- Check scripts follow the new labels: `check_body_panel_fit.py`, `check_charge_inlet.py`, `check_shell_frame_fit.py` (the button stays out of the lowering path) and `write_outputs.py`.
- The chassis v1 model still carries the XA1E in its reference copy. It is filtered out of the body checks and was not edited.

**Checks:**
- New `check_power_button.py` (about 5 min): **ALL PASS**.
  - Mushroom to the well wall 3.98 mm.
  - Button solids to PCB-02 2.5 mm; contact-block keep-out to PCB-02 0.5 mm, against the 0.4 mm running-gap rule.
  - No clash for the button, the `W40` reserves or the `J2-9` plug.
  - The 40 mm panel-removal sweep is clear.
- `check_body_panel_fit.py`: clean.
- `check_body_layout.py`: all checks true. Whole robot 2433.1 g, CoM (+18.20, +0.24, 105.88) mm, a_tip 1.686 m/s² against the 1.582 minimum, head-pose bound 1.682. The 95 g harness allowance must sit forward of X −7.7 mm.
- `body-v1.step` rebuilt with `--force`; snapshot `snapshots/body-v1-rear-power-button.png`.
- Not run: `check_shell_frame_fit.py` (70 min) and the chassis `check_layout.py`.

**BOM changed:**
- BO-018 (mushroom power button).
- CH-046 SUPERSEDED.
- CH-041: `J2-9`, `R_WET`, the `INT` → `SYSTEM_ARM` reset.
- CH-042: `J3-7` deleted, 0 Ω link in the permit chain.
- HN-001 and HN-004: `W40` GH2, `W22` deleted, `W38` not fitted.

**Docs changed:**
- [power-boards.md §6](../../archive/custom-pcbs/04-pcbs/power-boards.md#6-pcb-02-power-button-input-d-041) and the [04-pcbs board register](../../archive/custom-pcbs/04-pcbs/README.md) (PCB-02, PCB-03).
- [05-harness](05-harness/README.md): wire list, buy list, pinouts and the panel-removal step.
- The [02-body BOM](../../archive/build-records/body/BOM.md) and [CAD README](02-body/v1/cad/README.md#power-button-d-041).
- The [chassis BOM](../../archive/build-records/chassis/BOM.md) (CH-046) and the [chassis CAD README](01-chassis/v1/cad/README.md).
- The [charge-path](../../archive/custom-pcbs/04-pcbs/charge-path.md) service note.
- `01-system/power-energy-ledger.md` (`PB-MOTOR`) and `01-system/workbench.md`: the robot has no E-stop, but the bench motion rigs keep theirs.
- Not edited: `02-prototypes/` (read-only, D-001) and the `01-system` option and sourcing studies (dated analyses).

**Open:**
- Order BO-018 and check its fit in the well envelope: momentary 1NO, weight.
- Add `J2-9`, `R_WET` and the `INT` → `SYSTEM_ARM` reset to the PCB-02 schematic, and the 0 Ω link to the PCB-03 schematic.
- Add the 1 s `INT_PB` rule to the C2 firmware.
- Run bench PB-01 to PB-06.
- Update the chassis v1 reference copy of the E-stop at the next chassis CAD pass.

## D-042

**2026-10-04 · Body / compute retention and cooling path: the Pi 5 is screwed to a vented three-point tray, and a +Y side intake fan switched by the Pi ventilates the body (BO-033 to BO-042; CH-084 PCB-09 fan switch; W41, J9-4) · ACTIVE; DESIGN; HOLD on the bench thermal test, the AR-61 noise check, the GPIO24 change request (CR-02) and printed coupons**

**Decision.** The builder chose the side intake fan (2026-10-04) after the passive and rear-exhaust options were compared. The builder then chose BO-040, a generic 2-wire DC 5 V 4010 double-ball fan, over the Noctua NF-A4x10 5V PWM this entry first drew, and chose to switch it on/off from a Pi GPIO through PCB-09 rather than PWM it inline or run it always on.

**Why the change.** The Pi 5 and its cooler were not held down. The compute tray was a plain 3 mm box that floated in CAD, with no standoffs, no screws and no tie to the frame (RP-06 TODO). The shell had no cooling path: the Pi and its fan sat in a closed PETG body.

**Why a fan, not vents only.** The measured layout leaves almost no high outlet area.
- **Inlet:** the open floor is already a large inlet, with at least 11,600 mm² free in horizontal sections from Z 31 to 90.
- **Outlet:** the only high wall area away from the mic ports is the rear-panel aperture beside the button well, about 460 mm². The 1 mm gap under the yaw disc passes almost nothing.
- **Pi cooler:** its exhaust runs rearward into the button's contact block, with 5 mm between them, so it cannot be ducted out.
- **Estimate (`E`):** at 8.5 W (Pi 6 W plus converters 2.5 W) the internal air rise is 19.3 K sealed and 14.7 K with vents only. With the fan on it is 4.3 K at a typical 4010 listing-class flow (about 5.5 CFM, 4 mm H₂O) and 7.0 K at half that flow. BO-040's real curve is unmeasured.
- **Throttling:** the Pi 5 throttles from 80 °C and the Active Cooler holds the SoC roughly 30–40 K above its local air. That leaves vents only throttling under sustained load in a 30–35 °C room.

**Why the +Y side.** A 40 mm rear exhaust fan does not fit:
- The panel-frame aperture beside the button well is about 23 mm wide.
- The rear cavity is about 23 mm deep before the Pi, PCB-02 and the W40 lead.

The +Y side wall has one place that clears all of these:
- the wheel-arch pod band (R ≤ 54 about the axle);
- the 90° pod screw boss;
- both +Y mic bosses;
- the upper side rail.

**Compute retention (CAD).**
- **Tray:** a separate PETG print (`COMPUTE_TRAY`). It is a 108 × 76 × 3 mm plate at Z 84.5–87.5 with a 2 × 4 mm perimeter rib, vent slots and four Ø6 bosses up to the Pi's PCB underside at Z 94.05.
- **Pi 5:** four M2.5 × 6 low-head screws into M2.5 × 4 heat-set inserts (as CH-080/081), with 4.6 mm of thread.
- **Active Cooler:** kept on its own two spring push pins, the vendor design. A Ø5 × 3.5 mm keep-out under each pin tip (`E`) stays clear of the tray.
- **Tray to frame:** three supports printed on the frame, each taking an ISO 7380 M3 × 8 screw from above into an M3 × 6 insert (as CH-077):
  - a lug on the rear −Y post, under an ear at (−32, −50.5);
  - a column on the front −Y foot's dog-leg, at (64, −33);
  - a block under the rear +Y corner, on a column from the lower rear cross rail, at (−24, 33).
- **Why these points:** the C3 carrier's `J10-1` plug keeps an ear off the front −Y post. On +Y, nothing may stand proud of the tray edge: the tray goes in from the front past the chassis fuse holder (D-032, X 52–82, Y 39–49, Z 73–99). That fuse holder is where the first-draft front +Y lug was, and the check found it. The front +Y corner is free; the rib stiffens it.
- **Assembly order:** enclosure fan, then the tray with the Pi and cooler slid in from the front 2 mm high, dropped onto the supports and screwed, then the C3 carrier, PCB-09, the yaw servo and the plugged harness.

**Cooling path (CAD).**
- **Fan:** BO-040, DC 5 V 4010 double-ball, 40 × 40 × 10 mm, 2-wire (no PWM or tach), XH2.54-2P lead. Hole pattern 32 mm assumed (`E`); airflow, noise, current and mass unmeasured. It is centred at X 24, Z 105.5, with its intake face at Y 68.9.
- **Fan web:** a new web of the main frame print, X 4–44, Y 56.1–58.9, Z 84–133.2. Roots join it to the upper and lower +Y side rails, and it sits 1.1 mm outboard of the yaw servo.
- **Fan fixing:** two 12 mm self-tapping screws (BO-041), driven from inboard through the web into the fan frame at (8, 89.5) and (40, 121.5); the tips stop 0.8 mm short of the fan face. The other two holes are behind the yaw servo.
- **Shell grille:** vertical 2.5 mm slots inside R18.5, 605 mm² free. A collar, R19.5–21 with its edge at Y 70.5, limits recirculation; 1.6 mm gap and 98 mm² of leak in the estimate.
- **Exhaust:** the open floor, plus eight 2.5 × 23 mm slots in the rear panel beside the button well (460 mm²).
- **Switching (PCB-09, CH-084):** Pi GPIO24 (`FAN_EN`, header pin 18) drives a logic-level N-MOSFET (AO3400A class) on the fan's low side, through 100 Ω with a 100 kΩ gate pull-down so the fan is off at boot and reset. A Schottky sits across the fan and 10 µF on its 5 V. The fan runs from the 40-pin header's 5 V, not the fan header, so the Active Cooler's lead is untouched.
  - Linux: the standard `gpio-fan` overlay on GPIO24 with a temperature threshold and hysteresis, set from the bench test (start at about 60 °C on, 55 °C off).
  - GPIO24 is outside every `CA-06` reservation (UARTs on 4/5 and 14/15, I²C on 2/3, SPI on 8–11, audio on 18–23) and leaves the PWM-capable 12/13 free. It still needs a `CA-06` change request, recorded here as CR-02, as GPIO22/23 did (CR-01).
- **Wiring (`W41`):** the fan's own lead, cut to about 80 mm and re-crimped into its XH2.54-2P housing, runs from the fan's top-front corner above PCB-09's top-entry plugs to `J9-4`, a JST B2B-XH-A top-entry header on PCB-09 (pin 1 FAN+, pin 2 FAN−). CAD: `HARNESS_W41_FAN_LEAD_1/2` and `C0_LINK_ADAPTER_J94_FAN_XH2_PLUG_RESERVE`.
- **Mic distances:** the grille's edge is 14 mm from the FRONT_L port (33 mm centre to port) and 28 mm from REAR_L. The rear slots are 42.7 mm from REAR_L/R.
- **FRONT_L pigtail:** its first 10 mm crosses the top of the gap between the fan face and the collar, 0.4 mm off the fan face. Dress it outboard when the shell goes on.

**Checks.**
- New `check_cooling_path.py`: **ALL PASS**.
  - No clash for the fan, its screws, `W41` or the `J9-4` plug reserve.
  - The shell, with the +Y mic boards, lowers past the fan and web clear.
  - The intake path is open, apart from the FRONT_L pigtail noted above.
  - The grille clears the pod; the collar is 2.54 mm from the pod boss and 1.36 mm from the FRONT_L mic boss.
  - The rear slots pass the panel frame.
- New `check_compute_mount.py` (about 1 min): **ALL PASS**.
  - The PCB lands on the bosses (0.0 mm). The bosses and screw heads clear the Pi and cooler by 0.3 mm or more.
  - Nothing enters the push-pin keep-outs; the tray is 0.5 mm from them.
  - Thread: 4.6 mm (Pi) and 5.0 mm (tray). At least 1.35 mm of wall round each insert.
  - No clash with any fixed part. The tray screw drivers are clear.
  - The front insertion sweep is clear, with the vendor Pi and cooler leaves swept as their boxes.
  - The tray crosses the existing signal and sensor trunk route reserves (reported, unchanged from before).
- `check_body_frame_fit.py`: clean.
- `check_body_layout.py`: all checks true.
  - Shell and panels 248.3 g (−1.9 g); frame and joints 178.4 g (+7.5 g, web and tray supports).
  - New rows: `COMPUTE_TRAY_AND_PI_FIXINGS` 29.5 g (the tray was in no row before) and `ENCLOSURE_FAN_4010_AND_W41` 15 g (`E`).
  - Whole robot 2,483.2 g, CoM (+18.27, +0.63, 105.62) mm, a_tip 1.697 m/s² against the 1.582 minimum, head-pose bound 1.694.
  - The 95 g harness allowance must stay forward of X −11.3 mm (was −7.7).
  - `shell_symmetric_about_y` now allows 0.5 mm, because the grille is one-sided.
- `write_outputs.py` re-run.
- Not run: `check_shell_frame_fit.py` (about 70 min; `check_cooling_path.py` covers the shell lowering past the fan), `check_body_panel_fit.py`, the chassis `check_layout.py`, and a `body-v1.step` rebuild.

**BOM.** The body BOM pass running in parallel registered the parts:
- BO-033 tray;
- BO-034 Pi 5, BO-035 Active Cooler;
- BO-036 to BO-039 Pi and tray hardware;
- BO-040 fan, BO-041 fan screws;
- BO-042 `W41`.

This entry changed:
- BO-042: now the fan's own lead to `J9-4`, no splice; DESIGN.
- The tray-support wording in BO-025, BO-033, BO-038 and BO-039.
- CH-084 (PCB-09): the fan switch and `J9-4`.

**Docs changed:**
- [CAD README](02-body/v1/cad/README.md#compute-tray-and-pi-5-retention-d-042): the compute-tray and cooling-path sections, the assembly order and the mass refresh.
- [05-harness](05-harness/README.md): `W41` and the `J9-4` pinout.
- [04-pcbs](../../archive/custom-pcbs/04-pcbs/README.md): the PCB-09 register row.
- [02-body BOM](../../archive/build-records/body/BOM.md): the fan-choice note, BO-042 and the cooling open item.

**Open:**
- **CR-02:** accept GPIO24 `FAN_EN` against the final PCB-09 pin audit, and add the switch and `J9-4` to the PCB-09 schematic. **2026-10-31 update ([D-073](#d-073)):** the builder retained GPIO24 and the 100 kΩ gate pull-down as design inputs; CR-02 remains OPEN until boot/overlay and fan-current checks pass. Allocation agreement is not complete audit acceptance.
- **BO-040 on receipt:** measure hole size and pitch, current, airflow against a known restriction, and mass, then update the CAD and `check_cooling_path.py`.
- **AR-61 noise:** this fan is on/off at full speed, with the grille edge 14 mm from FRONT_L. Run it with the yaw servo and compare FRONT_L/REAR_L against the −Y pair. If it is too loud, options are a series resistor or a second GPIO speed step on PCB-09, holding the fan off while listening (firmware), or narrowing the grille's front half.
- **Bench thermal test:** sustained `stress-ng` with the shell on, at a measured room temperature. Log the SoC temperature, `vcgencmd get_throttled`, the internal air near the cooler intake and the cooler RPM, with the enclosure fan on and off. Set the `gpio-fan` threshold from it. Pass: no throttle flag at 35 °C room equivalent under the typical load.
- **Push-pin tips:** measure the Active Cooler pin-tip protrusion against the 3.5 mm keep-out.
- **Prints:** the tray (flatness and boss height), the lug and insert coupons, and the shell collar's support in the roof-down print (DfAM to re-measure).
- **Fan current:** measure BO-040's running and start current against the MOSFET and the Pi 5 V rail (it draws from the 40-pin header, not the fan header).

## D-043

**2026-10-04 · Body / enclosure fan against the mic ports (BO-040, BO-041; W41) · ACTIVE; DESIGN in CAD, checks green; HOLD on measured mounting holes, the bench thermal test and the AR-61 noise check**

**Decision:** the builder rejected the D-042 fan position, which put FRONT_L right beside the fan. The +Y enclosure fan becomes the purchased **3010 hydraulic fan** (30 × 30 × 10 mm, 2-wire, DC 5 V, USB-A lead that is cut and reterminated for W41). It sits **midway between the +Y mic ports**, centred at X 17.5, Z 107. The mic array (D-036/D-037) does not move. Everything else in D-042 stands: the GPIO24 on/off switch on PCB-09, `J9-4`, `W41`, the rear slots and the open floor.

**Why:**

- **Too close.** The 4010 grille's edge was 14 mm from the FRONT_L port and 28 mm from REAR_L. FRONT_L would hear the blade noise and the intake turbulence across its port, and the array's +Y pair would be unbalanced.
- **A 4010 cannot move.** The +Y wall is boxed in: the wheel-arch pod band below (R ≤ 54 about the axle), the upper side rail above (Z 126), and the mic ports at X 54 and X −22. A 4010 at the midpoint (X 16) overlaps the 90° pod screw boss by 1.6 mm. There is no room under the compute tray for a floor-intake fan: the harness trunks and plug layers fill Z 75–86.
- **Moving the mics was the alternative.** Moving the front pair forward to X 78 would give 37 mm, but takes the array's centre off the yaw axis (X 28 vs 16) and brings the mics toward the speaker. The builder chose the smaller fan.
- **Position.** At X 17.5 the diagonal screw pair clears the yaw servo (X 6–26, Z 99–133). The bottom-left head is 1.4 mm under the servo and the top-right head 0.9 mm forward of it. X 16 would put a head on the servo either way round.

**Geometry** (`body_v1_model.py`):

| Item | D-042 (4010) | D-043 (3010) |
|---|---|---|
| Fan centre (X, Z) | 24, 105.5 | 17.5, 107 |
| Hole pattern | 32 mm (`E`) | 24 mm, Ø3.3 (`E`) |
| Screws (BO-041) | (8, 89.5), (40, 121.5) | (5.5, 95), (29.5, 119) |
| Frame web X / opening | 4–44 / R18.5 | 1–33 / R14 |
| Grille / free area | R18.5 / 605 mm² | R14 / 373 mm² |
| Collar | R19.5–21 | R15–16.5, 2.55 mm from the pod boss |
| `W41` | from X 44 | from the fan's top-front corner (X 32.5), forward of the web end (X 33), down to `J9-4` |
| Grille edge to FRONT_L / REAR_L | 14.0 / 28.4 mm | 24.1 / 25.9 mm |

The FRONT_L pigtail no longer crosses the intake path, so `check_cooling_path.py` drops that allowance.

**Cost: airflow.** A 3010 of this class moves about 3 CFM against about 5.5 CFM (`E`, both unmeasured). The first-order estimate at 8.5 W (Pi 6 W plus converters) is:

| Case | 4010 (D-042) | 3010 |
|---|---|---|
| Fan on, listing-class flow | 4.3 K | 6.9 K |
| Fan on, half that flow | 7.0 K | 10.1 K |
| Vents only, fan off | 14.7 K | 15.2 K |

That is still well under the vents-only case. With the Active Cooler holding the SoC 30–40 K over its local air, a 30–35 °C room stays under the 80 °C throttle at typical load, but the margin is about 2.5 K smaller. The bench thermal test decides.

**CAD and checks:**
- `check_cooling_path.py`: **ALL PASS**, with no fan, screw, `W41` or shell clash, a clean shell-lowering sweep and an open intake path. Its mic-distance gate rises from 12 mm to 22 mm.
- `check_body_layout.py`: all checks true after the mass rows were re-measured:
  - shell and panels 248.3 → 248.7 g;
  - frame 178.4 → 178.5 g;
  - `ENCLOSURE_FAN_3010_AND_W41` 15 → 10 g (`E`).
  - Whole robot 2,483.2 → 2,478.7 g, CoM (+18.22, +0.52, 105.62) mm. a_tip 1.693 m/s² (was 1.697) against the 1.582 minimum; head-pose bound 1.689. The harness allowance must stay forward of X −10.0 mm (was −11.3).
- `check_body_frame_fit.py`: clean. It also now treats an empty boolean (`None`) as no overlap; it crashed on that before.
- The dedicated photo-derived fan STEP and body-v1 STEP were rebuilt; their fan groups validate as closed positive solids. Not run: `check_shell_frame_fit.py` (about 70 min; the cooling check covers the shell lowering past the fan), `check_body_panel_fit.py`, and the chassis `check_layout.py`.

**BOM changed:** BO-040 is now the purchased hydraulic 3010. BO-041 is sized to the estimated Ø3.3 hole (`E`). [`BOM.csv`](BOM.csv), [`02-body/v1/BOM.md`](../../archive/build-records/body/BOM.md) and the [CAD README](02-body/v1/cad/README.md#cooling-path-d-042-d-043) are updated.

**Unverified:** the purchased fan's hole pitch and size, airflow, noise, current and mass. The noise check (`AR-61`) still applies: compare FRONT_L/REAR_L against the −Y pair with the fan on. A small 3010 runs at a higher blade-pass frequency than a 4010, so check the spectrum, not just the level.

**Next:** on receipt, measure the holes and update `ENCLOSURE_FAN_HOLE_HALF_PITCH` (`FAN_SCREW_POINTS` follow it), then run the bench thermal and noise tests from D-042.

**Fan bought (added 2026-10-04, builder):** BO-040 is the [Robu.in DC5V 3010 Hydraulic Cooling Fan with USB](https://oldwp.robu.in/product/dc-5v-3010-hydraulic-cooling-fan-with-usb-size303010mm/): 30 × 30 × 10 mm, hydraulic bearing, 100 mA max, 90 cm lead with a USB-A plug.
- **Connector:** the listing describes no detachable connector at the fan, and the photos show the wires going straight into the housing, so the lead stays on the fan. The USB-A plug is cut off. The lead is cut to about 80 mm and crimped into a new XH2.54-2P housing for `J9-4` (BO-042). Fan+ (red) goes to pin 1. Before cutting, check the delivered fan: the listing warns that it may differ from the photos. If it does have a connector at the fan, rework the BO-042 plan before cutting anything. Check polarity before crimping.
- **Hole pitch:** the listing says 26 mm. Other sellers of the same fan say 25 mm, and the usual 3010 standard is 24 mm. The CAD keeps 24 mm until the received fan is measured. 26 mm would move the screws to (4.5, 94) and (30.5, 120). They still clear the yaw servo (1.9 mm), but the top-right head would reach X 33.1, so the web end and `W41` would move about 1 mm forward.
- **STEP:** there is no vendor model. The body imports a [photo-derived 3010 STEP](02-body/v1/cad/purchased/dc5v_3010_hydraulic_usb_fan.step) from `purchased/`. Its mounting holes are estimated. A separate generic step.parts 30 × 30 × 10 fan (24 mm pitch) may be used for comparison but is not imported.
- **Listing data (builder, 2026-10-04):** a seller's spec sheet confirms 5 V, hydraulic, USB-A and a 900 mm lead. It gives the current as "100 (A)", which must mean 100 mA, and a 0.04 kg shipping weight that includes packaging and the full lead; the 10 g row (`E`) stands. No listing gives hole size, airflow, RPM or noise, and the hole-pitch claims disagree, so these come from the received fan, not a listing.
- **How to measure the holes (open, builder):**
  - *Hole size:* inside jaws of the calipers in two holes; expect about 2.7–3.4 mm. Without calipers, the largest drill-bit shank that slides through freely.
  - *Hole pitch:* across two holes on one edge, take **A** (outside jaws over the holes' outer edges) and **B** (inside jaws between their inner edges). Pitch = (A + B) / 2, independent of hole size. Repeat on a second edge; the sides should agree within 0.2 mm, or the pattern is not square and every side is recorded.
  - *Through or blind:* note whether the holes pass right through the frame.
  - *No calipers:* print a pin plate with rows at 24, 25 and 26 mm pitch and see which row drops into the fan. A ruler (±0.5 mm) cannot tell 25 from 26.
  - *Then:* update the STEP's `HOLE_PITCH`/`HOLE_DIAMETER` and `ENCLOSURE_FAN_HOLE_HALF_PITCH` (the screw points and web holes follow it), recheck the screw heads against the yaw servo and `W41` (26 mm puts the top-right head at X 33.1), size BO-041, and re-run `check_cooling_path.py`.

## D-044

**2026-10-04 · Body / head yaw stage designed: 61810-2Z bearing cartridge, printed scissor-pinion mesh, ±62° hard stops and an FFC clock-spring cassette (BO-043 to BO-050, BO-056 to BO-062; CH-083 PCB-08; new PCB-14; W37, W42, W43) · ACTIVE; DESIGN in CAD, checks green; HOLD on parts, printed coupons and the B1/B4 and cassette bench tests**

**Decision.** The builder chose two things for the yaw stage on 2026-10-04:
- **FDM-printed gears for the first build.** They accept creep and wear as a bench finding, and will move to metal or PA12 later if they fail.
- **An FFC clock-spring cassette** for the head cables, rather than a loose-wire loop or leaving the volume reserved.

Everything else here fills the open items in the old envelope stage: the 50 g bearing placeholder, the preload spring and clip, the clock-spring, the tooth and material spec, bearing and servo retention, and load and life.

**What fixed the layout.** The 1:1 spur pair (m1 z37, pitch Ø37) sits under the head disc (plate underside Z 151). Its pinion, at (16, 37), reaches in to R17.5 from the yaw axis. That has three consequences:
1. **The inner ring rotates.** A rotating cup on the outer ring would have to pass through the pinion.
2. **The order is fixed.** Nothing stationary can be lowered past an installed pinion, and the disc hides everything under it. So the order is: cartridge, then pinion, then head disc, all from above with the shell on.
3. **The disc screws go in from above,** with the head's tilting assembly off (head README service step 5).

**Bearing (BO-044).** A **61810-2Z / 6810ZZ**, 50 × 65 × 7: C 6.76 kN, C₀ 6.8 kN ([SKF via RS](https://uk.rs-online.com/web/p/ball-bearings/2076972)), about 55 g (`E`). It is in India as the [Koyo 6810ZZ on Moglix](https://www.moglix.com/koyo-deep-groove-bearing-6810/mp/msn8580ypj8492) (₹955, on request).
- It fits the old Ø50/Ø66 × 7 reserve.
- It is **shielded, not sealed**: 2RS contact seals add about 0.015 N·m (`E`), which is more than the yaw servo's 8% margin.
- Head CoM is 82 mm above the bearing. Static safety s₀ is 17 or more in every case, including a 100 N fall on the head at 100 mm and lifting the robot by the head at 3 × its weight. L10 is effectively unlimited.
- The weakness of a single deep-groove bearing is **tilt play**, about 0.1° (about 0.2 mm at the crown). It shows once the moment exceeds about 0.17 N·m, which is head weight × dm/2. Measure it.

**Cartridge (bench-built, lowered into the frame plate).**
- **Frame plate:** the ring grows R33.5 → R44, 1 mm inside the R45 shell opening. It is bored R28 and pocketed R36.6 down to Z 135.5. It has three post notches, three M3 inserts at R40 and the drive-hub hole.
- **Housing (BO-057):** seat lip, wall and an R36.5–44 flange. Three ISO 7380 M3 × 6 screws hold it from above.
- **Bearing seat:** the bearing sits at Z 137–144, 1 mm into the plate. That gives the clamp ring 1.6 mm and the hub shoulder 1.8 mm under the pinion.
- **Clamp ring (BO-049):** now stationary. It holds the outer ring with three M2 × 8 screws, at 0°, 135° and 225°, outside the pinion's shadow.
- **Hub (BO-045):** one print with:
  - the driven gear;
  - a shoulder on the inner ring;
  - an R18–25 spigot in its bore;
  - an R12.15 bore that pilots the disc's R12 hub;
  - three M3-insert bosses at 210°, 270° and 330°. Hub features above Z 145.8 stay outside the band the pinion sweeps within ±62°.
- **Rotor (BO-058):** clamps the inner ring up against the shoulder with three M2.5 × 8 screws into the spigot. It also carries the FFC drum and the stop dog. Uplift path: rotor → inner ring → balls → outer ring → clamp ring → housing → flange screws (24 N per screw at 3 × robot weight).
- **Hard stops (RP-01 P08):** the dog at 270° meets bumps at 200.1° and 339.9° at ±62°, with 2.7 mm of engagement at R29. At a 2 N·m hand twist the bump sees 12 MPa of shear. Usable travel is ±55°; set the XC330 position limits to ±58°.

**Gears and preload (BO-045, BO-046, BO-048, BO-056, BO-047).**
- **Tooth form:** m1, z37, 20° full-depth involute, profile shift x = 0. Contact ratio is 1.70; tip thickness about 0.7 mm. Both gears are thinned for 0.15 mm nominal backlash (0.46° if the scissor were absent), so FDM error does not bind the fixed half. The CAD carries real involute teeth. The mesh check finds no interference over a full pitch, with a 0.072 mm running gap.
- **Pinion halves:** two 2.0 mm halves (were 2.4). They leave 0.6 mm over the hub shoulder, 0.8 mm over the clamp ring and 0.4 mm under the disc.
  - The sprung half sits below, free on the shaft, on a printed 0.2 mm thrust land.
  - The fixed half sits above. It is keyed by a D-flat and held by an M2 countersunk screw into the shaft end.
- **Preload spring (BO-048, custom):** music wire Ø1.2, OD 8, 4 coils, about 0.25 N·m/rad. It takes about 51° (5.25 teeth) of wind-up for 0.22 N·m, at 1.49 GPa bending (`E`, against about 1.6 GPa allowed). It sits on the drive hub's collar, 0.5 mm off the bearing OD.
- **Wind-up and assembly:** a peg on the fixed half, in an arc slot of the sprung half, holds the wind-up off the mesh. With 0.5 mm lead-in chamfers, the pinion drops into mesh without a pin under the disc.
- **Shaft and drive hub:** the shaft (BO-047) is Ø5 h6 steel. The printed drive hub (BO-056) goes on the horn's four Ø1.6 holes on a 12 mm PCD.
- **PETG tooth stress (Lewis, `E`):** 15.5 MPa at preload alone, 25 MPa at peak demand, 37 MPa at the servo current limit.
  - The sustained preload will creep the teeth. The spring follows that creep and loses only about 0.0013 N·m per 0.1 mm.
  - Move to metal pinion halves if B4 lash or wear fails; the CAD allows a drop-in swap.
- **Servo side load:** 8.7 N at rest from the preload separating force, and 13.3 N at peak. That is about 0.2 N·m at the XC330 output, which ROBOTIS does not rate.
- **Drag:** scissor mesh friction is estimated at about 0.02 N·m. On the RP-01 paper screen it alone could use up yaw's 8% margin. B1 decides.

**Servo mount (BO-043, BO-061).** The XC330 hangs from a pad under the plate, fused into the main frame print. Its four case screws are lengthened to M2 × 26 (`E`, stock + 4 mm) into pilots in the pad. It goes in from below before PCB-09, with the drive hub and shaft already on the horn.

**FFC clock-spring cassette (BO-050, BO-059, BO-062).**
- **Location:** under the plate, R ≤ 23.5, Z 120–133.2. That is 13 mm over the real cooler top (Z 107), so the 10.5 mm headroom rule holds.
- **Cables:** three 22-pin 0.5 mm FFCs (11.5 mm wide, 0.5 A per conductor `E`) run on edge in a 12.2 mm band. They form a rolling loop between the drum (R13.7) and the stator wall (R22.1), with an R4.2 U-turn (about 0.7% copper strain, `E`).
  - **W42 power:** the three `J8-1` pairs on 7 + 7, 2 + 2 and 2 + 2 conductors.
  - **W43 sideband:** the `J8-3`, `J8-5` and `J8-4` signals, spares dropped.
  - **W37 CSI:** a Raspberry Pi 5 camera cable.
- **Travel:** the loop is sized for ±90°, beyond the stops. Neutral wraps are 120°/120°; at ±90° they run 64–176° inner and 86–154° outer.
- **Exit:** the FFCs leave at 300°. The CSI drops to the Pi; W42 and W43 go to two new ZIFs, `J8-6`/`J8-7`, on PCB-08's +X extension.
- **Rotor end:** the inner ends rise through the drum core to **PCB-14**. This is a new Ø35 ring board in the hub, on HOLD, where the head harness demates with the disc off.
- **Mounting:** the stator hangs from the housing on three posts at 45°, 150° and 270°. The 30° post moved because the front upper cross rail sits at X 45.5. The posts pass notches in the plate bore.

**Assembly (shell on).**
1. **Bench:** bearing into the housing, then the clamp ring, the hub and the rotor. Then PCB-14 and the FFCs, then the cassette stator.
2. Servo from below, before PCB-09.
3. Plug `J8-6`/`J8-7` and the CSI through the R28 bore, lower the cartridge, and screw the flange down.
4. Drop the pinion onto the shaft and fit the fixed-half screw.
5. Plug the head harness into PCB-14 and screw the disc and yoke to the hub (3 × M3 from above). Then fit the tilting assembly.

**Mass.**
- **`BODY_YAW_STAGE`:** **150.3 g** at (14.81, 7.81, 136.22), from the solids (was an 89 g estimate at (16, 13.5, 134.3)). The bearing 55 g and servo 23 g are `E`/`D`; the FFCs (4.5 g) and PCB-14 (3 g) are `E`.
- **`BODY_PRIMARY_FRAME`:** 169.18 g, −9.3 g. The plate bore and pocket remove more than the ring and pad add.
- **Whole robot:** 2,530.7 g at CoM (+18.10, +0.51, 106.32). a_tip is **1.670** m/s² against 1.582 (head-pose bound 1.667). The 95 g harness allowance must now stay forward of **X −4.3 mm** (was about −11). That margin is shrinking.

**Checks.**
- New `check_yaw_stage.py` (about 5 min). It covers fit, a ±61° sweep with the counter-rotating pinion, the stops at ±61.5/±62.5°, the mesh over one pitch, the cartridge lowering, the pinion drop, the axial gaps, the load, spring and FFC-loop estimates, and the mass-row match.
- `check_body_layout.py`: all true.
- `check_body_frame_fit.py`: clean. `check_compute_mount.py`, `check_cooling_path.py`: ALL PASS. `check_mic_mounts.py`: ok. All include the new yaw parts as fixed parts.
- `check_body_panel_fit.py`: clean, after a one-line fix to its overlap helper. It crashed on build123d's `None` for an empty intersection, which the new yaw parts' boxes triggered.
- `write_outputs.py`: re-run.
- Not run: `check_shell_frame_fit.py` (about 70 min; the shell opening and roof are unchanged, and the plate ring stays inside them), the chassis `check_layout.py`, and the `body-v1.step` rebuild.

**Interfaces to the head (03-head / RP-01 Layout 04, not edited here).** The disc needs:
- three Ø3.4 holes at R22, at 210°, 270° and 330° about the yaw axis, for M3 screws into the hub inserts;
- its R12 hub to pilot in the R12.15 gear bore;
- the head harness to end in connectors that plug into PCB-14 through the disc bore.

The yaw-carried mass tree does not include the hub, rotor, inner ring or PCB-14. Their yaw inertia is under 1 × 10⁻⁶ kg·m², against 0.00128 for the head.

**BOM.**
- BO-043 to BO-050 are rewritten.
- New rows:
  - BO-056 drive hub;
  - BO-057 housing;
  - BO-058 rotor;
  - BO-059 cassette stator;
  - BO-060 cartridge fasteners;
  - BO-061 servo screws;
  - BO-062 PCB-14.
- CH-083 (PCB-08) gets the two ZIFs.
- 05-harness: W37 changed; W42 and W43 added. 04-pcbs: PCB-08 updated and PCB-14 added.

**Open:**
- **Buy and measure:** BO-044 (weigh it; measure tilt play at the crown) and the BO-048 spring (rate and wind-up). Confirm the stock XC330 case-screw length (BO-061) and that the horn screws hold in its Ø1.6 holes.
- **Print coupons:** the hub spigot and housing fits on a real bearing, the gear teeth, and the chamfered drop-in mesh.
- **Bench, RP-01:**
  - B1: drag and current through the mesh, and the yaw margin.
  - B4: lash through the scissor (≤0.25° best case).
  - XC330 side-load endurance with the pinion fitted.
  - 2 N·m stop proof and 3 × robot-weight uplift proof.
- **Cassette:** 100k ±55° sweeps with the CSI streaming (no frame errors), plus W42 voltage drop at 1 A and at the stall transient.
- **PCB-14 and PCB-08:** choose the head-side connectors with the head harness, and lay out both boards (ZIF pin order).
- **Head:** add the disc holes and record the interface in 03-head.
- **Stability:** weigh the harness and keep its centroid forward of X −4.3 mm.

## D-045

**2026-10-05 · Body / service-panel internal frames (BO-022, BO-023, BO-053; BO-031; BO-063 registered) · ACTIVE; DESIGN in CAD; HOLD on the panel-boss coupon and the shell print**

**Decision:** the front and rear internal panel frames are **printed as part of the shell** (BO-019). They are not separate prints and are not bonded. Each boss takes an **M3 × 6 heat-set insert** (BO-063, the BO-030 article), and the BO-031 M3 × 8 machine screws thread into it. This closes BO-053.

**What the frames are.** Each service opening has a 2.4 mm plate behind the end wall. It reaches 1 mm past the panel outline and 12 mm inside it, and carries the four panel bosses. The panel laps a 2 mm land round the opening; its screws pull it onto that land.

**Why part of the shell:**
- **Assembly.** A frame is larger than its opening, so it can never be fitted through it. It has to enter the body with the shell, and with the panel off it has to stay where it is. A loose frame cannot do either.
- **Bond (rejected).** The only bond area is the 3 mm overlap band on the inner skin. That means PETG-to-PETG adhesive on layer lines, a fixture to hold the alignment, and still a separate supported print for each frame (3.8% / 3.1% support upright).
- **Screws into the skin (rejected).** That needs more bosses in a 2.4 mm skin and more parts, for a frame that only carries its own weight and the screw clamp.
- **Cost of the choice: printability.** Fused into the roof-down shell, the frames add about 1,330 mm² of unsupported overhang (2.19% → 2.94% of the surface by my 45° triangle-normal measure; the earlier DfAM tool gave 3.0% for the shell alone). Most of it is the frames' 2.4 mm edges facing the openings and the boss undersides, so the supports come out through the openings. A damaged boss now means a shell repair, which the inserts make unlikely.

**Why inserts.** BO-031 is a machine screw, which cannot thread into a printed Ø2.8 hole. The panels also come off for service: the speaker, the power button, the charge inlet and PCB-02 access.

**CAD changed** (`02-body/v1/cad/body_v1_model.py`):
- New `panel_internal_frame(face)`, fused into `body_shell()`. `panel_mount_hardware()` no longer returns the frames; it now holds the eight inserts, the wedge washers and the screws.
- **Bosses:** the tail behind the frame grows from 2.6 to 3.5 mm (`PANEL_BOSS_TAIL`). The sloped panels had shortened the upper bosses to about 6.2 mm, less than the insert pilot; they are now 7.07–7.65 mm.
- **Holes:** each boss has an Ø4.3 × 6.5 insert pilot (`FRAME_INSERT_RADIUS`, `PANEL_INSERT_PILOT_DEPTH`) and an Ø3.2 relief beyond it. This replaces the Ø2.8 through hole. The wall round the pilot is 2.35 mm.
- **Screw model:** the shank now starts at the head seat on the wedge washer, not at the panel's outer face. Thread in the insert is 3.6–4.4 mm, and the tip stops 3.2–3.5 mm short of the boss end.
- **Assembly:** the frames lower with the shell. A sweep of both frames down the lowering path is clean except for PCB-13, which is installed later with the rear panel.

**Checks:**
- `check_body_panel_fit.py` gains the insert and screw stack per boss, insert-press access (a Ø6 iron tip straight through the opening) and screw/insert-against-shell overlap: **ALL PASS**.
- `check_charge_inlet.py`, `check_power_button.py` and `check_cooling_path.py` now test against `panel_internal_frame("REAR")` as well as the shell.
- `check_shell_frame_fit.py` now leaves PCB-13 out of the fixed parts during lowering, like the power button, because both arrive with the rear panel.
- `check_charge_inlet.py`, `check_power_button.py` and `check_cooling_path.py`: **ALL PASS**.
- Mass: shell and panels measure 248.62 g against the 248.7 g `BODY_SHELL_AND_PANELS` row, so the row is unchanged; the eight inserts are in the fastener allowance, as before. `check_body_layout.py` itself could not run: it fails with `KeyError: 'RP01_HEAD_LAYOUT04'` on the in-progress head-v1 rename in the working tree, which is not part of this change.
- `check_shell_frame_fit.py` (about 70 min, the first run since D-040): **ALL PASS**. The shell, with both frames fused, is one solid. The lowering, frame, chassis, joint-hardware, driver-access and wheel-arch results are all empty.

**BOM changed:** BO-022 and BO-023 become features of BO-019. BO-053 is closed (DESIGN). BO-031's release check names the inserts. New row BO-063: eight M3 × 6 inserts. [`BOM.csv`](BOM.csv), [`02-body/v1/BOM.md`](../../archive/build-records/body/BOM.md) and the [CAD README](02-body/v1/cad/README.md#panel-internal-frames-and-inserts-d-045) are updated.

**Open:**
- **Panel-boss coupon:** print a frame corner with two bosses in the shell's roof-down orientation. Press BO-063 inserts and check the 2.35 mm wall does not split. Then do a pull-out test and 20 panel removals with BO-031.
- **Shell print:** confirm the supports at the frame edges and boss undersides, and re-measure the shell's support area with the DfAM tool.
- **Torque:** set a hand-tight limit for the M3 × 8 into the inserts once the coupon has been tested.

## D-046

**2026-10-07 · Head / pitch and roll actuators (HD-001 registered; overrides RP-01 `ACT-01` for pitch and roll) · SELECTED; HOLD on the head CAD re-fit, the head-rail setpoint and bench B1/B4**

**Decision.** The builder chose the **Feetech STS3045M** for both pitch and roll, on cost (₹3,661 incl. GST, [Evelta](https://evelta.com/sts3045m-6v-6kg-cm-360deg-metal-gear-digital-servo-motor/), 5 in stock on 2026-10-07) and accepted the head remodel it needs. The fastest pitch moves are capped at **70% speed**; roll keeps full speed. Yaw stays BO-043 (XC330-M181) for now; see Open.

**Part (`D`, Evelta listing and [Feetech specification](https://pages.switch-science.com/comparison/files/feetech/serial-sts/STS3045M_datasheet.pdf)):** 4.8–7.4 V; 6 kg·cm (0.59 N·m) stall and 2 kg·cm (0.20 N·m) rated at 6 V; 0.133 s/60° (75 rpm) no-load at 6 V; 1.4 A stall; 120 mA no-load; **34.8 ± 1 g**; 36 × 15 × 29.2 mm case and 48.8 mm mounting-ear span; aluminium case, metal gears, coreless motor, ball bearings; 12-bit magnetic encoder, 360°; half-duplex TTL serial, 38.4 kbps–1 Mbps; 25T/Ø5.9 mm spline and M3 × 6 horn screw. The specification **does publish 1:281 reduction and ≤0.5° gearbox backlash**; rotor/gear inertia remains unpublished (`U`). Its table says 4.0 V minimum while Feetech's product page says 4.8 V; use 4.8 V until the received revision is checked.

**Why (paper screen, `E`).** Demands are the RP-01 `actuator-screen-01.md` values with the high internal-inertia bound; a k× slower move cuts the inertial terms by k², gravity unchanged. Capability is the straight-line endpoint proxy × 0.86 (the XC330 graph-to-proxy ratio), at the 5.23 V worst servo terminal of the proposed 5.5 V rail (below).

| Axis | Demand | STS3045M capability | Ratio |
|---|---|---|---|
| Pitch, 100% | 0.249 N·m at 39.3 rpm | about 0.20 N·m | **fails** |
| Pitch, 70% cap | about 0.145 N·m at 27.5 rpm | about 0.25 N·m | about 1.7× |
| Pitch, RMS | 0.075 N·m | 0.20 N·m rated | 2.6× (XL330-M288 about 1.4×) |
| Roll, 100% | 0.129 N·m at 30 rpm | about 0.24 N·m | about 1.8× |

- **Against the XL330-M288** (the cheaper Dynamixel option): similar torque, but metal gears and a stated continuous rating suit pitch's constant gravity load, and the India price and stock are known.
- **Against the XC330-M288 (`ACT-01`):** about one third of the price; lower torque, which the 70% pitch cap pays for.

**Mass (`E`, not yet in the mass tree).** +11.8 g per servo against the 23 g XC330 rows. Pitch-carried 470.3 → about 482 g; yaw-carried 594.0 → about 618 g (C2 20 g case). Raising the robot CoM by about 0.8 mm puts a_tip near 1.66 m/s² against the 1.582 minimum (D-044: 1.670), by a rough height-only scaling. Re-run the mass tree after the CAD re-fit; do not edit the rows by hand.

**Consequences.**
- **Head-rail voltage.** The servo's 4.8 V minimum is above the rail's worst-case 4.74 V at the terminal (`LTC3119` 4.891–5.109 V less the 150 mV drop, RP-02 §5.4). Proposed: raise `PB-HEAD` to **5.5 V** (about 5.23–5.62 V at the terminals). That fits both the STS3045M (4.8–7.4 V) and the XC330-M181 yaw (3.7–6.0 V) if yaw shares the rail. The 5.74 V regeneration clamp then sits too close, so move it to about 5.9 V. If yaw leaves the rail (ST3215-HS on its own 12 V rail), 6.0 V is the better setpoint.
- **Bus protocol.** Pitch and roll now speak Feetech, not Dynamixel 2.0. The physical layer stays half-duplex TTL, but C2's servo driver, the PCB-12 servo interface and the RP-02 `BD-13` per-axis protection (Dynamixel Current Limit, Operating Mode 5, Shutdown 0x35, Bus Watchdog) must be redone with Feetech's protection-current, overload and torque-limit registers.
- **Head CAD.** The case is longer, thinner and taller than the XC330, with a different mounting pattern. Re-fit the pitch-servo saddle and yoke adapter and the roll-servo mount on the torsion box, then re-run the P07 FEA (41 Hz pitch frame, 84 Hz roll mount), `check_revision.py`, `check_fasteners.py` and the mass tree, and hand the new axes and masses to body v1.
- **Storyboard.** The 70% pitch cap re-authors the fastest pitch moves (laugh reversal, startle); gate P07 needs the slower trajectory re-screened.

**BOM.** New row **HD-001** (qty 2), the first head row.

**Open:**
- **Yaw servo.** Keeping the XC330-M181 means two protocols on two buses. The ST3215-HS on a 12 V yaw-only rail on PCB-03 would make the system all-Feetech and widen yaw's margin, but needs the rail, a yaw-bay CAD re-fit and a lash check. Decide after bench B1/B4.
- **Bench B1** (one STS3045M against a pitch inertia and CoM mock-up, 0.00079 kg·m², at 5.23 V): measured current and margin on the 70% trajectory.
- **Bench B4:** loaded and unloaded lash with an external angle reference; dead-zone registers at minimum first.
- **Datasheet:** confirm the mounting drawing, gear ratio and protection registers from the Feetech datasheet before the CAD re-fit.
- **Rail:** record the 5.5 V setpoint and clamp change in `04-pcbs/power-boards.md` before the PCB-03 schematic.

## D-047

**2026-10-07 · Body / yaw servo (BO-043; affects BO-056, BO-061, PCB-03) · SELECTED; provisional case fit found; HOLD on mount/hub integration, the yaw rail and bench B1/B4**

**Decision.** The builder chose the **Waveshare ST3215-HS** (20 kg·cm, 106 rpm) as the yaw servo, replacing the D-044 XC330-M181-T. It runs from a **12 V yaw-only rail** on PCB-03. This closes the D-046 open item on the yaw servo and the bus protocol: the robot uses the Feetech protocol on all three axes.

**Priorities used, in order:** (1) speed at 63 rpm while accelerating the head's 0.0013 kg·m², since yaw is the tightest axis on paper; (2) lash, which shows most on yaw (no gravity preload, and the spur pair is outside the servo's loop); (3) fit in the yaw bay; (4) one protocol; (5) cost. Mass does not matter, because the servo is body-fixed.

**Part (`D`, Waveshare listing):** 6–12.6 V; 20 kg·cm stall and 0.094 s/60° (106 rpm) no-load at 12 V; 2.4 A stall, 240 mA no-load; kt 8.3 kg·cm/A; 68 g; metal gears; 360° magnetic encoder (4096 counts); Feetech serial bus, 38.4 kbps–1 Mbps. Case about 45 × 25 × 35 mm (`E`, STS3215 class; confirm). Gear ratio and lash are not published (`U`). ₹2,049.99 at [ThinkRobotics](https://thinkrobotics.com/products/st3215-hs) as a pre-order on 2026-10-07; $21.99 at Waveshare.

**Comparison (`E`, straight-line endpoint proxy × graph factor, demand 0.22 N·m at 63 rpm including the D-044 mesh drag):**

| | XC330-M181 at 5.5 V rail | ST3215-HS at 12 V | STS3250 at 12 V |
|---|---|---|---|
| Speed margin | about 16–27% | about 40% or more | about 6–14% |
| Lash | unpublished | unmeasured; STS3215 family 0.6–1.3° | 0.13° / 0.33° loaded (Robonine) |
| Protocol | Dynamixel | Feetech | Feetech |
| Price | ₹11,459 | ₹2,050 | ₹6,100 |

**Fallbacks.** If bench B4 shows the HS over about 0.5° loaded, yaw moves to the **STS3250** (same rail and protocol, similar size class to confirm). If no Feetech case fits the yaw bay, yaw returns to the **XC330-M181-T** on the 5.5 V head rail, with Dynamixel as a second protocol.

**Consequences.**
- **Rail:** a second `LTC3119` on PCB-03 boosting to 12 V for yaw only (about 2 A from a low pack, `E`); set the servo's protection current below it. Nothing new crosses the FFC cassette.
- **CAD:** the case is about twice the XC330's volume. The frame pad, the BO-056 drive hub (made for the XC330 horn's 12 mm PCD) and the BO-061 case screws are re-designed after the fit check. Neighbours: the D-043 fan web (1.1 mm), the PCB-09 strip, the +Y mic ports (BO-005 noise check) and the Pi cooler.
- **Yaw-bay correction and trial route (2026-10-07):** the first fit screen omitted PCB-09's over-header strip. At the existing pinion centre the 0° case overlaps that strip by 156.892 mm³, its GPIO socket by 342.194 mm³ and the Pi STEP by 310.502 mm³ with the original compute layout. The [corrected check](../../archive/build-records/body/feetech-yaw-fit.md) found no usable case clocking with that layout. An exact-solid follow-up found a provisional packaging route at the **same R37 pinion centre and height**: delete the XC330 pad, move Pi/cooler/PCB-09 −Y 6 mm, reshape PCB-09's outer bay +X 6 mm, and join a new U-cradle to the frame. The HS STEP has zero solid overlap with the trial frame, tray, Pi, cooler, PCB-09, housing, cassette and shell. The candidate cradle/frame is one valid solid. This is not a released mounting or drive design; prove the retainer, shaft datum/BO-056 coupling, altered Pi/PCB-09 hardware, harness, assembly and yaw sweep before switching the live body source. The HS STEP's main-case topology is invalid, so confirm on received hardware.
- **Yaw-rail alternative:** 11.1 V nominal gives more braking-clamp headroom than 12 V but reduces the current provisional torque margin to about 2.53× nominal, about 2.28× at the assumed low terminal corner. [PCB-03 power delta](../../archive/custom-pcbs/04-pcbs/power-boards.md) records the calculation; retain 12 V as the selected paper target until the B1/B2 curve and braking measurements choose the setpoint.
- **Mass:** +45 g in the body near the yaw plate. Re-run `BODY_YAW_STAGE` and a_tip after the CAD re-fit.
- **Firmware:** the yaw servo moves to the Feetech driver with HD-001.

**BOM.** BO-043 rewritten in [`BOM.csv`](BOM.csv) and [`02-body/v1/BOM.md`](../../archive/build-records/body/BOM.md); listed in [`03-head/v1/BOM.md`](../../archive/build-records/head/BOM.md) with the actuator set. BO-056 and BO-061 are unchanged until the re-fit.

**Open:**
- **Yaw-bay integration:** turn the non-clashing trial into a fastened, serviceable frame/compute/PCB-09 assembly and re-run the D-044 checks before any build order.
- **Bench B1:** one HS on a yaw inertia mock-up with the scissor mesh, bearing and cassette fitted; log current and position.
- **Bench B4:** loaded and unloaded lash with an external angle reference, dead zone at minimum.
- **Rail:** record the 12 V yaw rail in `04-pcbs/power-boards.md` with the D-046 5.5 V head rail.

## D-048

**2026-10-07 · Body / ST3215-HS yaw integration and compute-stack shift (BO-043, BO-056, BO-061; CH-084 PCB-09, CH-086 PCB-10 headers, PCB-04 plug reserve; W15) · ACTIVE; CAD packaging screens clean; HOLD on the specified plug, torque/gear proof, the received HS, head re-balance and bench B1/B2/B4**

**Decision.** The builder asked to make the Feetech yaw servo (D-047) work by rearranging the body rather than falling back to the XC330. The ST3215-HS stays on the D-044 pinion axis and gear height. The compute stack moves to make room and to pay back the tip margin.

**Correction to the earlier fit screens.** `check_feetech_yaw_fit.py`, `check_feetech_yaw_relocation.py`, `check_feetech_yaw_compute_shift.py` and `feetech_yaw_cradle.py` put the STEP origin on the pinion. The horn axis is **25.5 mm from it**: Waveshare's 2D drawing (`ST3215-2D.zip`, sheet "SCS215") puts the Ø19.2 horn 10.11 mm from the case end, which is STEP X −25.5 after the −90° turn about X. The Ø2.5 holes the trials treated as case screws are the horn's four holes on a 7.11 mm radius. Turned 180° about the true axis, the case envelope is almost the same box (X −19.1…26.1 against −19.6…25.6), so the packaging conclusion held, but those trial results are superseded by the live-model checks below.

**Servo installation (`body_v1_model.py`, `yaw_servo_st3215_hs()`).**
- **Orientation:** horn up on the pinion axis (16, 37), case running −X (`YAW_SERVO_CLOCK_DEG` 180).
- **Height:** overall purchased-STEP maximum Z 122.4, **7.6 mm below** the old top datum; this is not the case seating face. The drawing puts both bus plugs in a recess on the horn face, so they plug in from above and need about 10 mm under the plate. The offset also keeps the bottom (idler) disc above the PCB-03/04 plug layers (Z 84.3).
- **Mount:** four M2 × 8 screws, from above, into the horn-face corner holes (STEP: Ø1.6 × 2.8 deep, in a step 2.58 mm below the case top). They clamp four Ø4.8 pillars of a frame-integral ring. Two side walls carry the ring up to the pad under the plate, which grows to X −21…25.5, Y 23.8…50.2. A window (X −15.6…4.9, Y 28.8…45.2) over the plug recess opens to −X for the W15 exit. Driver holes run up through the pad and plate. The two screws inside R44 sit under the cartridge flange, so **servo replacement needs the cartridge out**.
- **Drive:** BO-056 hub r 8.8 from the horn face (Z 121.85) to Z 136.2, with a Ø12.4 pocket over the horn's centre boss. Four horn screws at 10.1° + 90°k (Ø2.5 horn holes: M2.5 or M3 to confirm on the received horn).
- **Proposed torque ceiling:** `YAW_SERVO_TORQUE_LIMIT_NM` 0.30 is a CAD stress assumption, not an implemented or measured limit. The Feetech percentage register must be calibrated under load at the required 63 rpm; an effective 0.30 N·m ceiling leaves only about 1.36× the 0.22 N·m paper peak demand. The PETG pinion-half Lewis estimate is already 15.5 MPa at preload alone against its 15 MPa screen flag, and rises to 36.7 MPa at this ceiling. Full 1.96 N·m stall would be much worse. Prove the gear/stop load path or redesign the teeth and protection before release.

**Compute stack (`COMPUTE_SHIFT_X/Y` = +10, −6 mm).**
- **What moves:** the Pi 5, the Active Cooler, the four tray bosses and inserts, the push-pin keep-outs, PCB-09 (all parts) and its plug reserves, J9-4, and the Pi USB-C plug reserve. The pigtail drop moves +10 mm in X only.
- **Why −6 Y:** the Pi's GPIO-header edge was under the servo case.
- **Why +10 X:** about 112 g moves forward to recover the tip margin the Feetech servos cost.
- **Tray (BO-033):**
  - its +Y edge stops at **Y 23.5**, 1.1 mm inboard of the servo, so it still slides in from the front;
  - the front grows to X 80.5;
  - the front screw moves to (64, −41.5) on a new −Y ear, with the column to Y −45;
  - the rear +Y screw, block and column move to (−24, 17.5), because the old corner swept under the lowered servo;
  - the vent row at Y 21 is dropped.

  Tray print 20.58 g (was 23.1 g).
- **PCB-04 (paper):** its top-entry plug reserve now starts at X −14 (was −26), so **J4-6 must sit forward of X −14**. The tray block uses the freed corner.
- **C3 carrier PCB-10 (paper):** the Z 92 GH row is repacked to start at X 6.5, right of the moved USB-C plug: J10-7, J10-3, J10-4, J10-10, J10-12. **J10-11 (spare, not fitted since D-041) loses its header.**
- **Harness:** the `HARNESS_SIGNAL_TRUNK` reserve moves 4 mm toward −Y, clear of the servo's bottom disc.

**Checks (D-048 model; reviewed 2026-10-08).**
- `check_yaw_stage.py` **ALL PASS after mount-axis correction**: no stage, sweep, cartridge-lowering, pinion-drop or moving-part clashes, and the frame is one solid. All four case-screw axes match the vendor STEP holes; only horn-screw/horn engagement is informational.
- `check_compute_mount.py` **ALL PASS** (2026-10-08) after the plug fix below. It first failed on the Pi power-plug reserve against the C3 DevKitC (0.120 mm³) once the missing fixed-part test was added. Tray retention, front-slide sweep and driver paths remain clear. The under-tray harness reserves overlap the tray as recorded below.
- `check_cooling_path.py` current-source rerun **ALL PASS**; `check_charge_inlet.py` and `check_power_button.py` originally passed.
- `check_body_frame_fit.py` current-source rerun **clean**; `check_body_panel_fit.py` and `check_mic_mounts.py` originally clean.
- `check_body_layout.py` ok, after the one-line fix D-045 recorded (the `HEAD_V1` row key).
- `check_shell_frame_fit.py` saved 2026-10-08 result is clean for the current D-048 source: no frame, chassis, hardware, lowering or driver overlaps at its sampled positions. Chassis `check_layout.py` was not run.

**Mass and stability.**
- `BODY_YAW_STAGE` is 199.4 g at (11.62, 15.0, 126.86), was 150.3 g. `BODY_PRIMARY_FRAME` is 172.59 g, was 169.18. `COMPUTE_TRAY_AND_PI_FIXINGS` is 27.07 g at (21.16, −10.44, 86.98).
- **Whole robot with the current head tree (XC330 rows):** a_tip **1.667**, worst head pose 1.663, against 1.582. The harness allowance must stay forward of **X −4.0**.
- **With the STS3045M head what-if** (`feetech-mass-whatif.json`, D-046): a_tip **1.621**, a 2.5% margin. The head-pose bound needs the head A0 re-balance first: the unbalanced what-if moves the pitch-carried CoM 1.5 mm off the axis.

**Side load (risk).** The 7.6 mm drop lengthens the pinion-to-horn lever to 26.6 mm. The moment on the HS output is **0.355 N·m** at the 13.3 N peak (XC330: about 0.2). Feetech does not rate radial load. If bench B1/B4 or endurance shows wear, add a support bearing for the hub in the pad, and drive the pinion through a compliant coupling so the servo's bearings are not doubly constrained.

**BOM.** BO-043, BO-056 and BO-061 rewritten.

**Open:**
- **Received part:** measure the HS. Check the horn-axis offset, the corner-hole positions (the drawing and the STEP differ by 0.8 mm), the step height, the horn hole thread and the plug height with cables. The official STEP has one invalid-topology case solid.
- **Mount-hole audit:** the first D-048 CAD screw axes were 0.8 mm from every STEP hole axis, and `check_yaw_stage.py` incorrectly waived the resulting screw/case overlap as thread engagement. The CAD now uses the STEP axes (X 7.7 and −16.75), and the checker rejects case-screw overlap and axis offset. The drawing discrepancy remains a received-part gate.
- **Pi power connector (fixed in CAD 2026-10-08, part to select):** the 15.4 mm sideways plug reserve clipped the C3 DevKitC by 0.120 mm³ (X −6.20…−3.73, Y −50.00…−49.69, Z 99.90…100.20); only 14 mm remains from the shifted Pi edge to the DevKitC face. HN-010 is now specified as a right-angle USB-C whose **cable exits down (−Z)** into the existing pigtail drop, body **≤ 13 mm** beyond the receptacle face. The reserve now ends at Y −47.8: 1.74 mm to the DevKitC and 2.19 mm to the nearest C3 plug (J10-7). No catalogue drawing was found for a solder-type down-exit plug, so the chosen part must be measured against this envelope.
- **Under-tray wiring:** the current `check_compute_mount.py` rerun reports 622.875 mm³ overlap with the signal-trunk reserve and 487.255 mm³ with the sensor-trunk reserve as information, not pass criteria. Re-route and check the actual cables/clips before claiming a complete installation path.
- **Assembly:** confirm the M2 driver path through the pad and plate before the cartridge, and the W15 route from the plug window to PCB-03 `J3-5`.
- **Service:** two mount screws are under the cartridge flange.
- **Head:** refit the STS3045M mounts and re-solve A0, then re-run this tip screen with the real head tree.
- **Shell:** the current-source lowering screen is clean; confirm on the first physical assembly.
- **Boards:** place J4-6 forward of X −14 on PCB-04. PCB-10 header row as above. PCB-09 outline unchanged relative to the Pi.
- **Bench B1/B4** with the pinion fitted, including side-load endurance.
- **B2 torque-speed and protection:** validate the proposed yaw torque ceiling at 63 rpm, and include a stall/fault test of the teeth and hard stops; a CAD constant does not enforce a physical cap.

## D-049

**2026-10-08 · Head / STS3045M pitch and roll installation (HD-001–HD-007; head v1 CAD, mass tree, axes; body v1 hand-off) · ACTIVE; CAD and checks complete; HOLD on received servo, horn and coupler fits, the CF leg coupon and bench B1/B4/B6**

**Decision.** Install the two D-046 STS3045M servos in the head v1 CAD. The roll servo stays on the pitch frame and drives the Ø6 spindle through a goBILDA clamping coupler. The pitch servo moves onto the pitch frame and its horn is screwed to the +Y yoke leg, so the case turns round a fixed output. This is the only arrangement that fits; the reasons are below.

**Step 0: servo model against the drawing.** The Feetech drawing (STS3045M spec p. 6) confirms the reference STEP's horn axis (6 mm off the case centre), ear slot centres (±21.3 mm from the case centre, rows 7.5 mm apart), 48.8 mm span, ears at Z 19.7–21.7 and spline tip at 33.1. Three details were wrong and are corrected: the lead exits the shaft-end face, centred (the model had it beside the case); the slot necks are 2.4 mm wide (were 4.2); the boss is Ø10.4 (was Ø9.5). No axis error like D-048's. The trial clash screen changed only in its pitch-rearward cradle value (7.7 → 10.8 mm³).

**Why pitch moved onto the pitch frame.** With the servo on the yoke, the cradle cross bar sweeps everything within 16.5 mm of the pitch axis forward and below it under combined roll and pitch, so no clocking clears the servo's 18.4 mm short-side ear (sweep map, all 360°). Carried by the pitch frame, the servo only sees roll relative to the cradle. At a 244° clocking (long side down-rear) every point clears by ≥ 2 mm on the sweep map. Axially, a servo, horn and a separate trunnion arm do not fit between the cradle flange (Y ≤ 15.9) and the leg (Y 52), so the horn bolts to the leg itself.

**Roll (`feetech.py`).**
- Servo case X −112.4…−83.2, 1.0 mm in front of the rear cover; spline on the roll axis, long side down.
- goBILDA 4001-0025-0006 (HD-004, official STEP): spline face at X −82.6, clamp boss up at neutral, M4 × 10 clamp; ISO 4762 M3 × 5 through its floor into the output (3.8 mm thread). Spline engagement 2.9 mm.
- Ø6 spindle lengthened to X −74.6…−40 (9.0 mm in the coupler bore, all of the clamp zone).
- Rear bearing moved forward: 696-2Z at X −43 and −60.6 (spacing 17.6, was 22); cartridge X −64.6…−39; rear cartridge screws to X −57.5. Coupler runs 1.0 mm from the cartridge and 0.9 mm from the retainer.
- Mount: 5 mm plate on the ears' front faces with a window round the case, ±18.7 mm wide and joined to the torsion box rear wall; its −Y upper corner is cut back for the C2 tray's service path. Ear screws drive from behind with the rear cover off.

**Pitch (`feetech.py`).**
- Servo on the pitch axis, spline +Y, case Y 18.3…47.5 (2.4 mm clear of the cradle flange), long side at 244°.
- 25T aluminium disc horn (HD-002, `E` dimensions: Ø20 disc, Ø10 hub, 4.5 total, 4 × M3 on Ø14 PCD) in a Ø20.4 × 0.6 pocket on the +Y leg, four ISO 7380 M3 × 6 from the leg's outer face, ISO 4762 M3 × 5 centre screw reached through the leg. Spline engagement 3.3 mm.
- Collar: a 6 mm XZ plate under the ears, round the case's rear-up side, joined by a web to the torsion box front wall and by a floor to the keel.
- The +Y trunnion pin, adapter and the frame's +Y arm and web are removed. The +Y side of the head now rides on the servo's output bearings (side load: bench).
- Assembly: horn and centre screw on the servo; servo into the collar; frame lowered between the legs and pushed 0.6 mm +Y into the pocket (1.0 mm float on the −Y side); −Y trunnion pin from outside; horn screws from outside.

**Ear joints (HD-006/007).** ISO 7380 M2 × 6 on an ISO 7089 M2.5 washer (Ø6 × 0.5) into the head's M2 × 3 inserts. The slot is 3.3 mm from the case end: an M3 insert would leave 0.8–1.0 mm of wall, the M2 pocket leaves 1.4 mm. The M2 head is smaller than the slot, and a 0.3 mm M2 washer would dish over it.

**Yoke legs.** The +Y leg now carries the pitch reaction from the horn to the disc. The old 8 × 6 mm spine screened at 8.6 N·m/rad; the XC330 adapter also hung the reaction on this leg, so the earlier 41 Hz frame-only result never covered it. The +Y leg is widened inside the free corridor of the R/P swept volume (1.5 mm margin), with a foot inside the disc radius (Y 48–58) and an inboard rib; its horn pad is Ø22.4. About half its twist is in a 6 mm band just above the foot, where the swept volume limits the spine to about 8 mm, so geometry cannot stiffen it further. **Both yoke legs are to be printed in a carbon-fibre-filled filament with E ≥ 4.5 GPa along the layers** (coupon to measure).

The A0 shift moved both legs about 2.4 mm against the ears. A leg-versus-everything sweep (both legs, 56 poses) against the committed head found its +Y ear trim stack only **0.028 mm** from the leg and the −Y one 0.17 mm. Both legs now have a 1.2 mm relief band on the outer face along the trim-stack path, and their styling rails stop at Z disc+32.5 (the upper halves sit under the head and grazed the ears' amber rings). The +Y leg also has a 0.5 mm outer-face step where the skin passes. The skin, ear and cradle reliefs are still cut by the pre-D-049 legs, so no shell, ear or cradle volume changes. After these changes every leg pair is at least as clear as in the committed head (same 56-pose grid): +Y / −Y trim stacks 1.14 / 1.28 mm (were 0.028 / 0.17), amber rings 0.81 / 0.95 mm (0.22 / 0.35), skin 0.83 / 1.24 mm (0.72 / 0.72), and every new pair ≥ 1.1 mm.

**Rear trim.** Two Ø14 brass stacks at Y = roll axis ±30, 22 mm above it, on the rear cover (built equal: no roll moment; above the C2 BOOT/RESET corridor). Capacity 7.85 g (was 8.0 g on the axis).

**Mass and axes (`mass_layout.py --solve`).** The committed `mass-placement.json` was stale: the committed source gives 604.3 g yaw-carried, not 594.0 g (fabrication-audit skin and screws). D-049 against the committed source:

| | Committed source | D-049 |
|---|---|---|
| Roll-carried | 382.8 g | 388.8 g |
| Pitch-carried | 478.6 g | 535.7 g |
| Yaw-carried | 604.3 g | 648.5 g |
| Pitch inertia | 0.000807 | 0.000878 kg·m² |
| Yaw inertia | 0.001322 | 0.001438 kg·m² |

A0 axes: roll Y −1.027, Z 48.157; pitch X −42.419 (2.41 mm rearward), Z 45.551. Fresh-process residuals ≤ 0.003 mm. A solver bug (`feetech.py` was not reloaded between iterations) was found and fixed.

**Checks (head v1).** `check_revision.py` pass: 56 poses, no mechanism or harness hits, service extraction, retention, insert mouths and hard stops clean. `check_fasteners.py` pass (all M2, including the eight ear screws: 3.0 mm in each insert). `check_integration.py` pass. `motion_envelope.py`: full ±21° roll at every pitch row; lowest point Z −28.39, 4.94 mm above the disc at 1° overtravel. `check_feetech_mounts.py`: every interface fact passes: spline engagement 2.9 (roll) / 3.3 mm (pitch), centre-screw thread 3.8 mm, coupler 1.0 / 0.9 mm from the cartridge / retainer, case 1.0 mm from the rear cover, horn seated, 0.4 mm frame float beyond the pocket, horn screws 2.0 mm in the horn thread, ear-screw shanks clear of the slots, insert walls 1.4 / 1.5 mm, and all eight ear-screw driver paths clear (ISO 7380 M2: 1.3 mm key). Posed clearance: every D-049 part is ≥ 0.99 mm from every part that moves relative to it (the coupler-to-cartridge running gap measures 0.997 mm, designed 1.0, because the goBILDA STEP is 17.003 mm long); pairs that already existed are no closer than in the committed head ([baseline](03-head/v1/cad/generated/feetech-mounts-baseline.json)). Evidence: the full 7 × 8 grid (2026-10-08 22:52) for the servo, coupler, horn, frame, plate and trim parts, `check_leg_clearance.py` for both legs after their final edits, and a 3 × 3 re-run on the final geometry.

**P07 FEA (`fea/`, RP-06 method).** Frame and +Y leg in series ([results](03-head/v1/cad/fea/results.json)):

| Case | Stiffness | Frequency |
|---|---|---|
| Pitch frame, E 3.5 / 2.3 GPa | 112.5 / 74.0 N·m/rad (was 51.4) | 57 Hz frame only |
| +Y yoke leg, E 3.5 / 2.3 GPa | 49.9 / 32.8 N·m/rad (old spine 8.6) | — |
| Pitch chain, PLA 3.5 GPa | 34.6 N·m/rad | **31.6 Hz** |
| Pitch chain, PLA 2.3 GPa | 22.7 N·m/rad | **25.6 Hz**, below 30 |
| Pitch chain, CF legs at 4.5 GPa (frame 3.5 / 2.3) | — | **34.3 / 31.5 Hz** |
| Roll mount, 3.5 / 2.3 GPa | 455.9 / 299.6 N·m/rad (was 187.5) | 126 / 102 Hz |

Pitch is clamped at the pitch-servo ear seats with the couple on the cartridge seat; roll at the −Y trunnion and pitch ear seats with the couple on the roll ear seats; the leg on its foot with the couple on the horn pocket. Leg mesh convergence 1.4 → 1.0 mm: −0.6% (previous outline); the frame's 1.0 mm runs exceeded memory. The CF leg requirement comes from the 2.3 GPa row. Servo, horn and joint compliance are excluded (B6).

**Motion workbook (§11.3, `busy_minute.py`).** Rebuilt from the RP-01 workbook traces (validated: reproduces its RMS/peaks exactly), with the D-046 70% pitch cap (laugh reversals 145/175/160 ms, startle recoils 260/360 ms, rounded up) and the D-049 inertias. Nominal A0, output side:

| Case | Pitch RMS / peak | Roll RMS / peak | Yaw RMS / peak |
|---|---|---|---|
| BC-60 | 0.0086 / 0.0475 N·m (Yes, 80°/s) | 0.0034 / 0.0247 | 0.0197 / 0.1183 |
| MV-60 | 0.0053 / 0.0294 | 0.0019 / 0.0137 | 0.0122 / 0.0722 |

STS3045M moving-curve margins (proxy at the 5.23 V terminal, reflected motor inertia 0.000869–0.001974 kg·m², with and without the 0.020 N·m bias): pitch **1.71×** worst (BC-60 Yes at 24.7 rpm), roll **3.04×**. Yaw output torque rose 34% with the heavier head (HS ratio unknown).

**Body v1 hand-off.** Dry run, then accepted: `check_body_layout.py` all checks true; a_tip **1.628** neutral and **1.589** worst head pose against 1.582 (was 1.667); the unweighed 95 g harness/fastener allowance must stay forward of X **18.06** (assumed 20). Head yaw-carried CoM is about 2.4 mm off the yaw axis, toward +Y. `check_yaw_stage.py` ALL PASS. The head origin moved 2.41 mm +X relative to the body with the pitch axis.

**BOM.** HD-002/003 rewritten, HD-004–HD-007 added.

**Open:**
- **Received parts:** measure the pitch horn before printing the +Y leg (pocket, PCD, hub, web); fit the goBILDA coupler on the STS3045M spline (H25T vs Feetech 25T); output thread depth ≥ 4.2 mm; ear tab-root fillet against the Ø6 washer.
- **CF leg coupon:** modulus ≥ 4.5 GPa along the layers, or revisit the leg.
- **Tip margin:** 0.4% at the worst head pose. Weigh the harness and fasteners, keep them forward of X 18.1, or add body ballast.
- **Side load:** the +Y side of the head rides on the pitch servo's output bearings; include in B1/B4 endurance.
- **Bench B1/B4/B6:** loaded motion, lash (spline, horn and coupler included), loaded modes.
- **Firmware sign:** pitch CAD angle = −(servo output angle about +Y), because the case turns; roll CAD angle = +(output angle about +X). Confirm the Feetech count direction before writing limits.
- **Harness:** both 5264 leads leave short-side end faces near the case bottom; only 8–10 mm straight exits are reserved.

## D-050

**2026-10-09 · Head / yoke legs and turntable restyle after the Feetech migration (M011-Y, M012; head v1 CAD, mass tree, body v1 hand-off) · ACTIVE; CAD and checks complete; HOLD on the D-049 CF leg coupon and print orientation**

**Why.** After D-046 to D-049 the builder found the robot uglier. A before/after render of the integrated model (`6ce00df` against `54a3533`) showed what changed and what did not:
- **The +Y yoke leg (D-049)** was the real regression. Its spine and inboard rib were the free corridor traced in 1 mm steps, so their edges were stair-stepped. It also had a flat ledge out to dx +10 at disc+15 and a 24.5 × 15 mm box foot. All three sit between the disc and the head, where they show. The −Y leg stayed slim, so the pair no longer matched.
- **The disc** was not changed by the migration. It has been Ø125 since head v1, and the yaw axis is 4 mm behind the roof's centre, so it overhung the roof's rear edge by 2.4 mm.
- **The body shell's exterior** is unchanged since D-034 to D-037.
- **The two discs at the back of the head** are D-049's rear trim stacks. They are visible only because the inspection models draw the skin at alpha 0.28.

**Legs (`feetech.py`, `layout_model.py`).** Both legs now share one outline:
- **Outline.** The D-049 corridor is eroded 0.5 mm and simplified at 0.45 mm (shapely), so every facet lies inside it. The fit is unioned with the pre-D-049 leg, which is free by construction because the skin, ear and cradle reliefs are cut around it.
- **Shape.** A plinth flares onto the disc as a ruled loft from the D-049 foot's plan to 12.4 mm wide at disc+15. The waist at disc+23 runs from dx −21.6 to −13.5. The arm rises into the head to the Ø22.4 pad. An inboard gusset (Y 48.5–52), fitted to the D-049 rib corridor the same way, fans out under the head.
- **Side-specific features.** +Y keeps the horn pocket, screws and counterbores. −Y keeps the trunnion bore and the pitch-stop sector.
- **Shared features.** Both legs have the rail, the trim-stack band and the 0.5 mm skin step; the step was +Y only in D-049. The spine recess and inlay end at disc+30.5, leaving a lip of at least 1.2 mm.
- **Reliefs unchanged.** The skin, ear and cradle reliefs are still cut by the pre-D-049 leg, so no head shell volume changes.

**Stiffness had to be kept.** Two narrower drawn outlines screened at 24.4 and 31.9 N·m/rad against D-049's 49.9. The leg's in-plane stiffness goes with its X width cubed, and the waist band at disc+20–25 took a third of the twist. The final outline screens at **46.2 N·m/rad** (E 3.5 GPa, h 1.4).

| Pitch chain (frame + leg) | D-049 | D-050 |
|---|---|---|
| PLA 3.5 GPa | 31.6 Hz | 30.7 Hz |
| PLA 2.3 GPa | 25.6 Hz | 24.9 Hz |
| CF legs 4.5 GPa, frame 3.5 GPa | 34.3 Hz | 33.5 Hz |
| CF legs 4.5 GPa, frame 2.3 GPa (the 30 Hz case) | 31.5 Hz | **30.8 Hz** |

The CF leg requirement stands, with 0.7 Hz less margin. The leg floor for 30 Hz in that case is 41.9 N·m/rad.

**Disc.** The rim tapers from R62.5 under the plate to R58.5 at its foot (2 mm wall), with a 0.6 mm top chamfer. Its lower edge sits 1.6 mm inside the roof's rear edge, and the rim keeps 2.0 mm from the yaw pinion's sprung half at every yaw angle. The skin reliefs keep the cylindrical disc (`relief_tool`).

**Presentation model.** New `head-v1-presentation.step.py` is the integrated robot with every part opaque and the reservations and overlays left out. Judge appearance from it; the inspection models stay translucent.

**Mass and stability.** A0 is unchanged: the roll-carried and pitch-carried totals and CoMs match D-049 to 0.001 mm.
- **Yaw-carried mass:** 648.5 → **654.2 g**. The −Y leg gains 8.7 g, the +Y leg loses 2.5 g and the disc loses 0.4 g.
- **Yaw-carried CoM offset from the axis:** 2.30 → **1.45 mm**.
- **Body tip (`check_body_layout.py`, all true):** a_tip is 1.622 neutral (was 1.628) and **1.603** at the worst head pose (was 1.589), against 1.582. The 95 g harness allowance must now stay forward of X 13.5 (was 18.1).

**Checks.** `run_checks.py` on the full 7 × 8 grid (2026-10-09) passes mass, envelope, revision (56 poses, no mechanism or harness hits), the D-049 mounts audit (`passed`, minimum 0.99 mm, every interface fact), integration, layout clearance, fasteners, body layout and yaw stage. `busy_minute.py` fails in the runner only because the CAD runtime lacks `openpyxl`; run with it, validation passes. Yaw RMS/peak rises about 1% (BC-60 0.0198 / 0.119 N·m). `fea/run_fea.py`, which the runner expects, is not in the repo, so the leg FEA was run by hand. `check_leg_clearance_d050.py` covers both legs on 56 poses: every pair is at or above the committed baseline and every new pair is at least 1.0 mm. Only the −Y leg to the skin is closer than in D-049 (0.981 mm against 1.24; baseline 0.717). The yaw stage loads move by 1% or less with the heavier head. The pinion half reaches 26.0 MPa at peak (was 25.8), so the D-048 flag stands. `head-v1-integrated.step` and the new `head-v1-presentation.step` are regenerated. `head-v1.step`, `yaw-yoke.step` and body v1's `body-v1.step` are not.

**Open:**
- **Print orientation.** Each leg now has the plinth and gusset on its inner face and the rail on its outer face, so neither face prints flat without supports. D-049's foot and rib had already ended the flat inside-face print. Choose the orientation with the CF coupon, which needs its modulus along the layers.
- **CF leg coupon** (D-049), now against the 30.8 Hz case.
- **The skin's side windows** round the arms are D-049's bounding-box reliefs. They are not restyled here.

## D-051

**2026-10-10 · Head / passive pitch pivot and yoke-leg joints (HD-008–HD-011; M011-Y, M012; head v1 CAD, mass tree, body v1 hand-off) · ACTIVE; CAD and checks complete; HOLD on received bearing and D-shaft fits, a seat and key coupon, and bench B6**

**Why.** Reading the D-049/D-050 CAD for the builder found two joints that were never designed. No check or BOM row covered either.
- **The −Y pitch pivot.** `pitch_trunnion_-49` was a Ø8 × 9 steel pin in Ø8.4 holes in both the frame arm and the −Y leg. It reached 1.5 mm into the leg and 4 mm into the arm, and nothing retained it. That side carries half the 536 g pitch-carried head.
- **The legs to the disc.** The legs (CF filament) and the disc (PLA) are separate prints, and nothing joined them. The leg FEA assumed a rigid foot. They cannot be one print: the legs must be printed with their layers in the leg plane for the modulus D-049 needs.

**Constraints the joints had to meet.**
- **Nothing outboard of the −Y leg.** A trial cylinder standing 5 mm proud of the outer face at the pivot touched the skin at roll 21°; the skin passes the face at 0.98 mm. So the pivot must be retained inside the 6 mm pad.
- **Little inboard.** A Ø14 boss reaching to Y −40 came within 0.42 mm of the C2 tray at roll −21°, pitch 43°.
- **The disc underside stays untouched.** The stationary yaw pinion runs 0.4 mm under the plate, and the +Y foot passes over it at yaw 0. So no screw heads or pockets from below.
- **Assembly order.** The head is lowered into the yoke with its skin on and then pushed 0.6 mm +Y into the horn pocket. The pin therefore has to go in from outside afterwards.

**Pivot (`feetech.TRUNNION`).**
- **Bearing (HD-008):** MR106ZZ, 6 × 10 × 3, seated in the −Y leg pad from the outer face (Ø10.1 seat) on a 0.7 mm lip. The lip's Ø8.0 hole clears the turning inner ring.
- **Retainer:** a printed 1.0 mm plate on the outer ring, relieved Ø8 × 0.3 over the inner ring and the pin end. It sits in a 2.3 mm recess. Two ISO 7380 M2 × 4 (HD-010) go into M2 × 3 inserts at R8.5, 240° and 300°, and their heads finish 0.12 mm below the leg face. Each insert keeps 1.85 mm to the seat and 2.5 mm to the pitch-stop slot.
- **Pin (HD-009):** Ø6 h6 steel D-shaft, cut to 11.5 mm. It slides through the inner ring into a D-bore (Ø6.1, flat +Z at neutral) in an R6.2 boss on the frame's −Y arm, 6.7 mm engaged, so it turns with the frame. Its outer end stops 0.2 mm under the retainer, which also keeps it from walking out.
- **Boss size:** set by the C2 tray. At R6.5 to Y −42.6 the tray came to 0.92 mm (roll −21°, pitch −25°); at R6.2 to Y −43 it keeps 1.22 mm.
- **Axial location stays at the +Y horn pocket.** The bearing's outer ring is a plain seat, so the −Y side floats. The frame still has 0.4 mm of float beyond the 0.6 mm pocket.

**Leg feet (`feetech.LEG_KEY`).**
- **Key:** each leg's plinth sits over a 11 × 4.5 × 6 mm key on the disc top (dx −20.5…−9.5, |Y| 51–55.5), with 0.15 mm side and 0.3 mm top clearance. The key takes the shear and the pitch couple.
- **Screws (HD-011):** two ISO 7380 M2 × 6 per leg, from the plinth's inner face (spot-faced) through its wall into M2 × 3 inserts in the key, hold the leg down. They engage 3.0 mm, with key walls of 1.4 mm.
- **Walls:** the socket leaves ≥ 1.2 mm of plinth wall everywhere except the screw holes. The first layout (dx −21…−10) left about 1.0 mm at the rear-top corner, so the key moved 0.5 mm forward.
- **Screw heads:** the plinth inner face keeps ≥ 3.2 mm to every moving part, so the heads may stand on it.
- **Assembly:** fit the legs on the bench, then screw the disc to the body hub (the three R22 M3 screws are reachable between the legs).
- **Printing:** print the disc top face down with a support under each key.

**Checks (head v1).**
- **New `check_d051_joints.py`: PASS** on the full 7 × 8 grid. It covers the pivot stack, seat, lip, retainer flush, insert and socket walls, key screws, frame float and posed clearance. Every new or changed part is ≥ 1.0 mm from every part that moves relative to it: pin to −Y leg 1.0, frame to +Y leg 1.0, frame to C2 tray 1.22, retainer to skin 4.56. Pairs that existed before are unchanged, including the −Y leg to skin at 0.981 mm.
- **`check_fasteners.py`:** 46 M2 screws pass, including the six new ones (3.0 mm in each insert, no plastic cut).
- **`check_revision.py`:** 56 poses with no mechanism or harness hits, and service, retention, insert-mouth and hard-stop checks clean. Every part is one valid solid, and the source hashes are current.
- **Also passing:** `check_layout.py` (no hits) and `check_integration.py`.
- **Not re-run:** the 1.8 h `check_feetech_mounts.py`. Its interface facts are untouched; its posed pairs for the frame and legs are covered by the new sweep.

**FEA (`fea/`, D-051 block in `results.json`, E 3.5 GPa, h 1.4).**
- **Frame:** pitch stiffness 112.6 N·m/rad (was 112.5).
- **Roll mount:** 450.9 N·m/rad (was 455.9). The roll case now clamps the D-bore instead of the Ø8.4 bore.
- **+Y leg:** 46.6 N·m/rad with the keyed foot (ring plus socket walls), 45.9 with the foot ring alone (D-050: 46.2 on a solid foot; floor 41.9).

| Pitch chain | D-050 | D-051 |
|---|---|---|
| PLA 3.5 GPa | 30.7 Hz | 30.8 Hz |
| PLA 2.3 GPa | 24.9 Hz | 25.0 Hz |
| CF legs 4.5 GPa, frame 2.3 GPa (the 30 Hz case) | 30.8 Hz | **30.9 Hz** (30.8 with the ring-only foot) |
| Roll, 3.5 GPa | 126 Hz | 125 Hz |

`frame_fea.py` gains a `legkey` case. Joint, screw and insert compliance are still excluded (B6).

**Mass and stability (`mass_layout.py`, plain run; A0 not re-solved).**
- **Residuals:** the A0 residuals are ≤ 0.003 mm, so `axes.json` is unchanged.
- **Pitch-carried:** 535.7 → 536.3 g. The boss sits on the axis.
- **Yaw-carried:** 654.2 → 655.2 g. The keys add 0.6 g, the frame boss 0.6 g, and the retainer and the six D-051 screws (now modelled steel, `D051_HARDWARE`) 1.3 g. The leg sockets and the −Y pad's seat and recess remove 1.4 g.
- **Body:** `check_body_layout.py` all true. a_tip is 1.621 neutral (was 1.622) and 1.603 at the worst head pose (unchanged), against 1.582. The harness allowance must stay forward of X 13.46 (was 13.5).

**Exports.** `yaw-yoke.step`, `head-v1-integrated.step` and `head-v1-presentation.step` are regenerated with the pivot, keys and screws. `head-v1.step` is not.

**BOM.** HD-008 to HD-011 are added. The retainer and keys are prints (M011-Y, M012). The six M2 × 3 inserts are the head's OD 3.6 article.

**Open:**
- **Received parts:** check that the MR106ZZ slides into a printed CF seat coupon (Ø10.1) and that its inner-ring land is under Ø7.6. Check the D-shaft slip fit in a printed D-bore and in the bearing.
- **Coupons:** the 0.7 mm lip in CF, key and socket fit, and insert pull-out in the PLA key.
- **Bench B6:** loaded pitch stiffness with the real joints.
- **The spindle-to-cradle fastening** (fabrication audit) is still not released; it is not part of this decision.

## D-052

**2026-10-10 · Body + head / yaw cable path: drum slit, PCB-14 joiner boards, disc bore and channel (BO-045, BO-050, BO-058, BO-062; M012; W37, W42, W43; head v1 and body v1 CAD) · ACTIVE; CAD and checks complete; HOLD on the ZIF selection, an FFC fold mock-up and the D-044 cassette bench test**

**Why.** Reading the D-044 stage and the head disc for the builder found that the head cables had no buildable route from the cassette to the head. No check covered it: the checks only test solid overlap, and the cables were placeholders.
- **The drum slot was shorter than the FFC.** It was 11.4 mm tall (Z 121.8–133.2) for an 11.5 mm FFC.
- **PCB-14 could not exist as drawn.** It was a Ø35 ring (R6–17.6) on the rotor ring.
  - Its three 22-pin ZIFs underneath had to fit inside the R11 drum core, around an R6 hole. A 16 mm ZIF does not fit there.
  - Its head-side connectors were a 3 mm tall ring (R12.4–17.6) boxed in by the solid hub shoulder above and the disc's own hub wall (R7–12) inside. That wall's lower end was 0.2 mm above the board. A cable plugged in there had no way into the disc bore.
- **The disc was sized for a Ø3 placeholder.** The bore was Ø14 and the groove 3.6 × 3.4 mm, for `yaw_branch_bore_and_disc_groove_OD3_Y`. The real branch is three 22-pin FFCs: 6 power conductors, up to 22 signals and the CSI.
- **The cassette angles did not close.** In a clock spring the inner wrap runs one way from the anchor and the outer wrap the other way to the exit, so exit = anchor − W_in + W_out. Equal 120°/120° wraps need the anchor at the exit angle (300°). With the slot at 90° and the 240° loop budget, the wraps are 15°/225°, and the inner wrap runs out at −55.6° of yaw.

**Decision.** Keep the D-044 architecture (the head demates at PCB-14 inside the hub) and make every step of the path physical.

**1. Drum slit (BO-058).**
- The FFC enters the drum core through a slit at **0°**, 1.6 mm wide (three FFCs at 0.35 mm), open at the bottom and running up to the rotor ring.
- The FFC band is centred in the cassette (Z 121.35–132.85), 0.75 mm under the slit top.
- **Wraps:** with the exit at 300°, the D-044 240° budget gives **150° inner** (clockwise from the slit) and **90° outer**, with the U-turn at 210°. At the ±90° loop capacity the inner wrap runs 94–206° and the outer 56–124° (D-044's paper values were 64–176° / 86–154°). `check_yaw_stage.py` now derives the wraps from the two angles instead of assuming 120°/120°.

**2. Fold in the drum core.**
- In the core each FFC fans out to its own plane (Y −2.9, 0.4, 3.7; an S-bend of about R2.9 through the thickness) and takes **one 45° fold**. That turns it upward with its width along X.
- The fold square sits inside R6.7, 4.3 mm inside the R11 drum bore and 0.35 mm above the stationary cassette floor (which has an R9 hole under it).
- A 1.05 mm straight tail runs into the lower ZIF.

**3. PCB-14 becomes three joiner boards (BO-062 ×3).**
- **Boards:** three identical vertical boards (0.8 mm FR4, 17 mm wide, Z 133.9–150.7), stacked in Y at a 3.3 mm pitch and centred on the axis.
- **ZIFs:** each board is a straight 1:1 22-pin FFC joiner with two side-entry ZIFs on its +Y face. The lower one faces down (Z 133.9–139.1) and takes the cassette FFC; the upper one faces up (Z 145.5–150.7) and takes the head FFC. The ZIF envelope is FH12 class, 16 × 5.2 × 2.0 mm (`E`).
- **Tabs and posts:** each board has tabs (|X| up to 13.6, Z 137.4–143.0). They seat on 0.4 mm floors in two slotted posts on the rotor ring (|X| 11–15.2, up to Z 143.4), 2.4 mm inside the hub spigot.
- **Capture:** the hub shoulder (R13.15, Z 144) overhangs every tab by at least 0.45 mm radially with a 1.0 mm lift gap, so the boards cannot come out once the rotor is screwed up.
- **The upper ZIFs sit inside R9.3,** under the disc's R10.5 bore. The head FFCs therefore demate through the bore with the disc on. Removing the head no longer needs the disc off.

**4. Hub and disc (BO-045, M012).**
- **Hub:** the bore grows from R12.15 to **R13.15**, leaving a 4.1 mm web under the tooth roots. The shoulder still bears on the inner ring.
- **Disc pilot and bore:** the disc's pilot becomes an **R10.5–13 ring** reaching 10.6 mm below the top (to Z 144.4): 6.6 mm of engagement, 0.15 mm radial clearance, 1.4 mm above the board tabs. It replaces the R7–12 ring that ran 14 mm down. The **bore is Ø21**; it keeps 0.8 mm to the joiner boards.
- **Channel:** a **12.5 × 1.5 mm channel** runs from the bore to Y 46 and replaces the 3.6 × 3.4 mm groove. It leaves a 2.5 mm floor (the groove left 0.6 mm).
  - The three head FFCs rise from the upper ZIFs in XZ planes, bend over toward +Y, and lie flat in the channel as a stack of about 1.05 mm. The top of the stack is 0.4 mm under the disc top.
  - No fold is needed, because the 0° slit puts every FFC's width along X.
- **Riser keep-out:** widened to the channel width (Y 44–47.6). It is 0.4 mm from the +Y leg and is still `UNROUTED`.
- **Relief tool:** the skin relief tool keeps the RP-06 bore and groove; the reliefs only use the rim.

**5. Harness.**
- **W37, W42, W43** now end at their joiner boards' lower ZIFs.
- **Head side:** each continues as a 22-pin 0.5 mm FFC from the upper ZIF through the disc channel. The CSI must stay at 22-pin width (11.5 mm) through the disc, so any 15-pin transition to the Camera Module 3 is inside the head.
- **Not changed here:** the riser up the +Y leg and the pitch and roll crossings are unrouted, as before.

**Assembly (replaces D-044 steps 1 and 5).**
1. **Bench:**
   - Press the bearing into the housing and screw down the clamp ring, then drop in the hub.
   - On the rotor, drop the three boards into the post slots.
   - Thread each FFC through the slit from below, fold it and plug it into its board's lower ZIF.
   - Raise the rotor into the hub from below and screw it on. The hub shoulder now captures the boards.
   - Wind the FFCs into the stator.
5. Screw the disc and yoke to the hub. Plug the three head FFCs into the upper ZIFs through the Ø21 bore, lay them in the channel, then fit the tilting assembly.

**Checks.**
- **`check_yaw_stage.py`: ALL PASS** (body v1, serial relief build).
  - The stage, sweep, cartridge-lowering, pinion-drop and moving-part results are all empty. The rotor and hub are one solid each, and the mesh gap is 0.072 mm.
  - **New `cable_path_d052` block:**
    - slit 0.75 mm over the FFC band and 0.55 mm wider than the stack;
    - fold square R7.16, 3.84 mm inside the drum bore and 0.35 mm over the stator floor;
    - a 1.05 mm tail before the lower ZIFs and a fan-out S-bend of R2.68 (`E`);
    - no joiner overlaps with the rotor, hub or disc; boards 0.79 mm from the disc and 1.0 mm from the hub;
    - upper ZIFs 1.22 mm inside the disc bore;
    - disc pilot 0.15 mm radial clearance and 6.6 mm engagement;
    - tabs captured by 0.46 mm with a 1.0 mm lift gap, 1.4 mm under the pilot;
    - posts 1.8 mm inside the spigot;
    - the placed head FFC stack touches nothing but the channel floor, and its top is 0.4 mm under the disc top.
- **Head v1:** `check_revision.py` passes on all 56 poses with the new FFC jackets: no mechanism hits, no harness pinches, and service, retention and insert checks clean. `check_integration.py` and `check_layout.py` also pass.
- **Exports:** `motion_envelope.py --write` changes only the disc record (bore, pilot); the sweep rows are unchanged. `yaw-yoke.step`, `head-v1-integrated.step` and `head-v1-presentation.step` are regenerated.
- **Not re-run:** `check_fasteners.py` (no M2 screw changed), `check_d051_joints.py` (keys, pivot and legs untouched) and the 1.8 h mounts audit.
- **Tooling note:** body scripts that build the head after a head edit hang in the spawn relief pool. Run them with `MAKAD_RELIEF_SERIAL=1`.

**Mass and stability.**
- **Head (`mass_layout.py`, plain run; A0 not re-solved):** the disc goes from 72.73 to 69.34 g. Yaw-carried mass goes from 655.2 to **651.8 g**, and yaw inertia from 0.001456 to 0.001455 kg·m². The roll- and pitch-carried totals and CoMs are unchanged, so `axes.json` stands.
- **`BODY_YAW_STAGE`:** 199.4 → **200.3 g** at (11.63, 14.94, 126.95).
  - The boards weigh 3 × 0.51 g and the ZIFs 6 × 0.4 g (`E`), replacing the 3 g ring estimate.
  - The rotor, with its posts, is 11.01 g; the hub, with the larger bore, is 15.11 g.
- **Body (`check_body_layout.py`, all true):** a_tip is 1.621 neutral (unchanged) and **1.604** at the worst head pose (was 1.603), against 1.582. The harness allowance must stay forward of X 13.20 (was 13.46).

**BOM.**
- **BO-062** becomes three joiner boards. The ring board is withdrawn.
- **BO-058** adds the slit and the board posts.
- **BO-045:** R13.15 bore.
- **W37/W42/W43** and the 04-pcbs register are updated.

**Open:**
- **ZIF:** select a 22-pin 0.5 mm side-entry ZIF no taller than 2.0 mm and no deeper than 5.2 mm with its actuator open. Lay out the joiner with power traces sized for the paralleled W42 conductors.
- **Fold mock-up:** print the rotor and fold three real FFCs through the slit into ZIFs on dummy boards. Check the fan-out S-bend, the 45° fold and the 1.05 mm tail, and that the rotor rises into the hub without loading them. Then run D-044's 100k-sweep cassette test with the 150°/90° wraps.
- **Coupons:** board-slot fit in PETG (0.1 mm per side) and the disc pilot in the R13.15 hub bore.
- **CSI:** signal check through two ZIF pairs (unchanged from D-044).
- **Head riser:** the route up the +Y leg into the pitch-carried frame is still unrouted.

## D-053

> **Changed 2026-12-31.** The two stop pins and the display screws are now used whole, uncut ([D-158](#d-158)). The assembly paths stand.

**2026-10-10 · Head / assembly paths: split skin, pitch-stop entry channel, pivot service ports, roll spindle joint and display retention (HD-012–HD-016; M002, M010, M011-Y, M019a; head v1 CAD, body v1 README) · ACTIVE; CAD and checks complete; HOLD on one real assembly and the coupons listed under Open**

**Why.** A head-to-chassis assembly pass found that the head could not be put together as drawn. Every check passed, because each one tests overlap at the final position. None tested the path a part takes to get there or whether a tool can reach a screw. Rigid straight-line probes on the cached parts found:
- **The skin could not go over the cradle.** The one-piece cradle's ear stalks reach |Y| 69.2 through ports in a skin only ±65 wide. Every ±X/±Z move of the bare skin hit the cradle or pitch frame within 2–40 mm. Its own bezel and rear-cover receivers would also have trapped it on X.
- **The head could not be lowered into the yoke.** The Ø2 pitch-stop dowel, pressed into the frame lug, rides in a closed arc slot in the −Y leg's ring. It hit the ring from 8 mm above its seat, at both 0.6 and 1.0 mm Y offset. It could not be fitted afterwards either: the ring is solid outboard and the head interior is inboard.
- **Two horn screws could not be driven.** The skin wall lay across the axes of the 45° and 135° horn-to-leg screws even with the ear off. The −Y D-pin's Ø6 path clipped the skin edge (axis 2.4 mm from it). Its retainer (R10.9) had no way in at all.
- **The roll spindle had no joint to the cradle.** It stopped at the cradle's rear face (X −40), touching it, with no bore, key or pin. The fabrication audit listed it as not released.
- **Nothing held the display from behind.** Its only rear contact was the −Y connector strip, 0.3 mm from a cradle rail. The glass could move about 1.25 mm.

**1. Skin split (M019a).**
- The skin is now two prints split at the ear line, **Z 42**, through the stalk ports. `main_octagonal_skin` is the upper half; `main_octagonal_skin_lower` is new.
- Each half has a straight path: the upper half lifts clear for 120 mm and the lower half drops clear for 120 mm.
- **Joint.** The bezel and rear cover each screw to both halves: front receivers at Z 16 are in the lower half, those at Z 64 and 78 in the upper; rear receivers at Z 26 lower, Z 65 upper. The ear inner mounts clamp across the seam at mid-length.
- **Lap lip.** A 1.2 × 4 mm lip on the lower half rises inside the upper wall with 0.15 mm clearance, rooted 2 mm into the lower wall. It stops short of the recessed side lands (X −104…−81), whose inner doubler fills that band.
- The split is cut after the motion reliefs, so the reliefs are unchanged and cut once on the whole skin.

**2. Pitch-stop entry channel (M011-Y).** A 2.4 mm vertical channel runs from the dowel's neutral position (180°) out through the top of the −Y leg's ring, 4 mm deep in Y. The dowel now drops in as the head is lowered. It joins the slot mid-travel, so both stops are unchanged: no overlap at −25° and +43°, overlap 1° beyond each. The skin relief tool keeps the closed slot.

**3. Pivot service ports (M019a).** An R12 port through each skin side wall on the pitch axis, under the ear cap. With the ear off:
- **+Y:** all four horn screws (Ø5.9 head path) and the horn centre screw have straight paths.
- **−Y:** the D-pin (Ø6.2) and the whole retainer (R11) have straight paths.
The ports sit inside the ear web's R20.3 and the inner mount's R28 seat.

**4. Roll spindle joint (M010, M016).**
- The spindle runs 9.8 mm further forward (now Ø6 × 44.4) into a **D-bore** (Ø6.1, flat at 2.55, +Z at neutral) in a new **R8 boss** on the cradle, X −36…−28. Its front 10 mm carry the D-flat, ahead of the front bearing's inner ring.
- An **ISO 4029 M3 × 5 cup-point set screw** (HD-012) in an M3 × 4 insert (HD-013) from +Z bears on the flat. The flat carries the roll torque; the set screw holds the cradle on axially. The insert keeps 0.95 mm of plastic above the bore.
- The boss is on the roll axis, so its swept volume is itself. It keeps 1.5 mm from the roll stop pin and 2.6 mm from the front retainer screws.

**5. Display retention (M002).**
- The Waveshare board has four **M3 standoffs** behind its PCB (Ø5.5, rear faces at X −16.3, Y ±49.0, Z 9.88 / 69.85; found in the vendor STEP). A printed **display rear frame** presses them forward through **closed-cell foam pads** (HD-015, 1.5 mm free, 0.7 mm installed). The display's forward stop is the bezel pocket face 0.3 mm ahead, so the pads stay about 33% compressed there.
- **The frame hangs from the four upper front receivers.** Their screws become **M2 × 18** (HD-014) through Ø2.3 clearance bores the full boss length into M2 × 3 inserts (HD-016) in the frame's tabs. One screw clamps the bezel, the skin half and the frame.
- The two Z 16 screws stay M2 × 8 into skin inserts. A frame tab behind those bosses touches the +Y leg at pitch 43°.
- Two feet at Y ±26…34 bear rearward on the cradle's bottom rail (0.1 mm nominal), so rearward loads go into the cradle, not the screws. A notch clears the −Y connector strip.
- The frame keeps 2.17 mm from the yoke legs and 7.0 mm from the pitch frame over the 7 × 8 grid.
- **Order.** The frame goes in after the lower skin half and before the upper one: its upper tabs sit right behind the upper half's bosses. The display then slides in from the front.

**Assembly order.** See the [head CAD README](03-head/v1/cad/README.md#assembly-order-d-053). The head goes into the yoke with the skin on and the ears off; the horn screws, D-pin and retainer go in through the ports; then the ears.

**Also corrected.** The body v1 README's yaw-stage step 2 still described the XC330 mounted from below. It now gives the D-048 ST3215-HS mount: four M2 × 8 from above through the plate, before the cartridge.

**Checks.**
- **`run_checks.py`, full 7 × 8 grid (head v1 and body v1 hand-off): PASS.** Mass, envelope, revision, mounts, integration, clearance, fasteners, body layout and yaw stage pass. `busy_minute.py` fails in the runner only because the CAD runtime lacks `openpyxl`; run with it, validation passes. `fea/run_fea.py` is still missing (D-050).
  - **Revision:** 56 poses, no motion, harness, static or service hits; every part, including both skin halves and the frame, is one valid solid. Hard stops are unchanged.
  - **Mounts audit:** passed, minimum 0.99 mm, no new pair under 1 mm.
  - **Fasteners:** all 46 M2 screws pass. Each M2 × 18 has 3.0 mm in its frame insert, no plastic cut, tip in the relief.
- **`check_d051_joints.py`: PASS**, no new pair under 1 mm. **`check_ears.py`: PASS**, output unchanged.
- **Assembly paths (rigid straight-line probes, neutral pose):**
  - lower skin half up from below, frame in from above, upper half down over the frame: all clear for 120 mm;
  - display out forward with the bezel off: clear;
  - pitch-stop dowel lowered into the yoke: clear at 0, 0.6 and 1.0 mm Y offset;
  - all four horn screws, the horn centre screw, the D-pin and the retainer: clear apart from the ear parts.
- **Not re-run:** the leg FEA (legs and their joints are unchanged apart from the 2.4 mm channel in the −Y leg's stop ring, which is not on the +Y leg the FEA covers).

**Mass.**
- **Head (`mass_layout.py`, plain run; A0 not re-solved):** roll-carried 388.8 → **392.1 g**, pitch-carried 536.3 → **539.6 g**, yaw-carried 651.8 → **655.1 g**. The cradle boss adds 1.6 g and the longer spindle 2.1 g; the two skin halves (34.7 + 18.6 g) weigh 0.3 g less than the one-piece skin. The display frame (about 8 g) is inside the M002 display allowance. The pitch-carried CoM moves 0.025 mm off the A0 axis, so `axes.json` stands.
- **Body (`check_body_layout.py`, all true):** a_tip is **1.619** neutral (was 1.621) and **1.600** at the worst head pose (was 1.604), against 1.582. The 95 g harness allowance must now stay forward of X 14.3 (was 13.2).

**BOM.** HD-012 to HD-016 are added. The frame, both skin halves, the cradle boss and the leg channel are prints (M002, M019a, M010, M011-Y).

**Open:**
- **One real assembly** in this order, with the real servos, display, bearings and tools. Record any screw a tool cannot reach. The probes are rigid, straight-line and at neutral; they do not prove hand room, wire slack or tilt.
- **Coupons:** the split seam and lap lip in the skin material; the cradle D-bore on the real spindle; the M3 × 4 insert above the bore; the frame tab inserts.
- **Received display:** confirm the standoff positions and thread, the pad seating and that the board stops on the bezel pocket face.
- **Appearance:** the seam is visible at Z 42 on the front and rear of the side walls, outside the ears. Judge it in the presentation export.
- **Not changed here:** the head harness route up the +Y leg and across the pitch and roll axes (D-052 open), the leg key's 0.15 mm side clearance (B6), and the body-to-chassis J13 washers.

## D-054

**2026-10-10 · Head / camera housing restyle: slim raked fin (M019a; head v1 CAD) · ACTIVE; CAD and checks complete**

**Why.** The builder found the camera housing too heavy visually. It was a 46 mm crown with sloped sides on the front bezel, plus a hipped roof cap in the skin that ran 54 mm back to X −78 with triangular side facets. The camera cannot drop into the face: the display fills Z 6–74 and the camera clamp reaches Z 102.3 against an 86 mm roof, so about 18 mm of housing must stand above the roof at the front. Three concepts were rendered against the current design (slim raked fin, integrated forehead, soft blister). The builder chose the slim raked fin.

**Decision.**
- **Crown (`front_bezel_integral_camera_crown`):** `CROWN_OUTER` becomes 40 mm wide (Y ±20, was ±23 sloping in from Z 85 to ±17), vertical sides to Z 101 and 3 mm × 45° top chamfers to the Z 104 top. It keeps its 24 mm depth, flat top, front optics cut, LED hole, rear CSI opening and the 1.3 mm normal walls from `crown_inner`.
- **Hood (`main_octagonal_skin`, `crown_roof_cap`):** the same section, above the roof, runs back from the crown's rear face at X −24 and rakes down at **35.5°** (`CROWN_RAKE_DEG`). It meets the Z 86 roof about 25 mm behind the crown (base edge at X −50.6). It is hollow (1.6 mm wall), open to the crown and to the roof it is fused into. It replaces the hipped cap to X −78 and its 0.4 mm top panel.
- **Roof notch:** follows the crown width plus the 0.8 mm seam (Y ±20.8, was ±23.8).
- **Unchanged:** the camera, its edge clamp and bracket screws, the LED and diffuser, the CSI exit and roof guide, the crown height (104 mm) and the bezel/skin joint.

**Fit.** Inside the fin the clamp keeps 3.7 mm a side and the LED reserve 1.0 mm. The camera bracket receiver bosses (Y ±16, R2.8) now fuse into the side walls. The camera's nearest gap to the bezel stays 0.723 mm and the bracket's 0.2 mm, the same as before.

**Mass.** The printed volume falls by 0.21 cm³ (bezel +0.09, skin −0.30; about −0.3 g PLA). `mass-placement.json` and `axes.json` are not regenerated, by the standing rule that head edits do not silently move the body hand-off; the change is far below the register's resolution.

**Checks (head v1).**
- `check_revision.py`: **PASS.** 56 roll/pitch poses run this time (not reused), 3,936 mechanism pairs per pose. Same-frame, motion, harness-pinch, service-extraction, retention and C2 service lists are all empty. Bezel and skin are one valid solid each (`revision-checks.json`).
- `check_fasteners.py`: **PASS**, 46 screws; output unchanged.
- `write_dimensions.py`: `dimensions.json`/`.md` regenerated. They were last written at the 2026-10-07 fabrication fixes and still carried pre-D-049 XC330 rows and axes. This refresh brings them to the current source.
- Not rerun: the mounts audit, D-051 joint sweep, leg clearance and FEA (no part they cover changed), and `compare_golden.py` (goldens are the D-049 set).

**Views.** `head-v1.step`, `head-v1-integrated.step` and `head-v1-presentation.step` regenerated locally (untracked); new presentation snapshots in `03-head/v1/cad/snapshots/`.

**Next.** Judge the fin on the first skin and bezel print.

## D-055

**2026-10-10 · Body / shell review fixes: front badge, fan grille height, fan collar, mic ports (BO-019, BO-024; body v1 CAD) · ACTIVE; CAD and targeted checks complete; HOLD on a printed shell or grille coupon**

**Why.** The builder reviewed the opaque presentation model (`head-v1-presentation.step.py`) and raised five points. Measuring them against the body v1 source found:
- **Front badge land.** The square amber block over the speaker was `FRONT_BADGE_LAND`, a 30 × 4 × 2 mm box carried over from Layout 02 (`BODY_X_FRONT + 3.4`, Z 124), where the front panel was flat. The exposed-speaker panel later added a cup up to Z 128, so the box ended up inside the cup, behind the lip (X 91.1–93.1 against the lip at X 100.8–102.6). It overlapped the cup wall by 58.6 mm³ and the speaker acoustic-cavity keep-out by 153 mm³, sat 2.9 mm from the K 50 WP, and could not be printed. No check covered it.
- **Fan grille.** The 28 mm grille circle was cut off 1 mm above the wheel-arch pod (window cut at R55 about the axle, pod outer R54), so in the model the grille seemed to touch the arch. Moving the fan and its screws up in 1 mm steps, nothing but the fan web (which moves with the fan) is hit up to +10 mm. At +5 mm the fan frame reaches the web's upper rail root (Z 126).
- **Fan collar.** In the roof-down print, a measure of the grille and collar region (triangle normals, 45° limit) found 309 mm² of overhang. Most of it was the bore floor (145 mm², 2–4 mm off the skin) and the top of the outer face (72 mm²).
- **Mic ports.** Ø2.0 is acoustically sufficient. The Ø0.8 PCB-06 hole is the narrowest point, and the D-037 Helmholtz estimate is 13–23 kHz. But a Ø2 hole lying horizontal in the roof-down print comes out under size.
- **Shell-to-frame screws.** The four outside-driven M3 × 16 screws (BO-029) are the shell's only retention to the frame. They stay.

**Decision.**
- **Badge:** delete `FRONT_BADGE_LAND`. BO-024 is now the rear-button bezel only.
- **Fan:** `ENCLOSURE_FAN_CENTER` moves from (17.5, 107) to **(17.5, 110)**. The web opening, the two fan screw holes, the grille and the collar follow it. The whole grille circle now clears the pod by 2.2 mm, and the fan top stops 1 mm under the upper rail root. The W41 lead reserves (Z 118–124) are unchanged; they still run beside the fan's front face to its top-front corner.
- **Collar:** `_fan_collar()` becomes a teardrop. The outer face gets a 45° peak on top, the bore a 45° peak at the bottom, and the outer face a matching peak below to keep the 1.5 mm wall (new `_teardrop_y()`).
- **Mic ports:** unchanged at Ø2.0. Drill them to Ø2.0 after printing (`MIC_PORT_RADIUS` comment, README).

**Checks (body v1).**
- `check_cooling_path.py`: **PASS.** Fan, W41, intake path, grille-to-pod and lowering-sweep clash lists are empty. Grille free area is 382 mm² (was 373). Collar to the 90° pod boss is 4.6 mm (was 2.55) and to the FRONT_L mic boss 12.0 mm. Grille edge to FRONT_L is 23.4 mm (was 24.1; the gate is 22) and to REAR_L 25.9 mm. Fan-on rise at 8.5 W is 6.8 K (was 6.9).
- `check_body_panel_fit.py`: **PASS.**
- `check_body_layout.py`: **PASS** once the shell row was updated to 248.4 g at (18.09, −0.05, 92.92) (was 248.7 g at (18.17, −0.09, 92.95)). The fan row's centroid moves to Z 111. On the branch, the whole robot was unchanged to three places (2,645.1 g; neutral a_tip 1.621 m/s²). Re-run after merging with the D-053/D-054 head mass tree: 2,647.8 g at CoM (18.07, 1.15, 109.45); neutral a_tip 1.620 m/s² and pose-conservative 1.596 m/s², both above the 1.582 m/s² screen.
- **Shell-frame fit, targeted:** the full `check_shell_frame_fit.py` was stopped after about an hour of CPU. It sweeps the whole shell against every Pi 5 STEP leaf, which stalls. The collar is the only shell geometry changed, so it was run alone through the same tests. It does not overlap the frame, chassis or joint hardware, nor the pods, trims, their screws and inserts, or the mic boards. It clears every fixed part at each 5 mm lowering step from 0 to 120 mm, and both the pod-screw and frame-screw driver paths. The shell stays one solid. `check_cooling_path.py` also sweeps the shell past the fan, its screws, W41 and the web with no clash.
- **Printability (my triangle-normal measure, roof-down, 45° limit):** grille and collar region 309 → 81 mm². What remains is the slot ends (34 mm², 2.5 mm bridges) and a 13 mm² line where the top peak meets the skin. The whole shell is 2.93% → 2.77%.
- **Not rerun:** `check_mic_mounts.py` (no mic geometry changed) and `check_yaw_stage.py` (the fan sweep found no yaw-stage part near the fan). `check_feetech_yaw_fit.py` is a superseded D-048 trial; its regenerated JSON is not committed.
- **Not refreshed:** `write_outputs.py` reports (`dimensions.json`, `frames.json`, `mass-properties.*`) were already stale on main (they list 2,530.7 g against the current 2,644.8 g). They are left for a separate refresh.

**Views.** `body-v1.step` and the head presentation and integrated STEPs need regenerating to show the change.

**Next.** Print a grille-and-collar coupon roof-down to confirm the slot bridges and the peaks. Drill-test a Ø2 port in the same coupon.

## D-056

**2026-10-11 · Head / camera fin front section: trapezoid (M019a; head v1 CAD) · ACTIVE; CAD and checks complete**

**Why.** Reviewing the D-054 fin in the presentation model, the builder wanted the camera bump trapezoidal from the front, not rectangular.

**Decision.** `CROWN_OUTER` becomes a trapezoid: vertical below the roof to Z 85 at Y ±22, then straight sides sloping in to a **34 mm flat top at Z 104** (Y ±17). D-054 had 40 mm vertical sides with 3 mm × 45° top chamfers. The crown depth, flat top to X −24, the hood's 35.5° rake and length, and the 1.3 mm crown / 1.6 mm hood walls are unchanged; the hood and the roof notch (now Y ±22.8) follow the section. `crown_roof_cap` now drops the repeated corner that clamping the section at the hood base creates.

**Fit.** The slope is set by the LED reserve's outer top corner (Y 17.7, Z 94.3), which keeps **0.49 mm** to the sloped inner wall (1.0 mm in D-054). The camera clamp keeps 1.1 mm under the wall at its top corners, and the camera bracket receiver bosses (Y ±16) stand free inside the 41.4 mm cavity again, as they did in the original crown. Camera 0.723 mm, bracket 0.2 mm, diffuser 0.141 mm and CSI reserve 2.2 mm to the bezel are unchanged.

**Mass.** Printed volume −0.22 cm³ (bezel −0.12, upper skin −0.10; about −0.3 g PLA). `mass-placement.json` and `axes.json` are not regenerated.

**Checks (head v1, on the D-053 split skin).**
- `check_revision.py`: **PASS.** 56 poses run (not reused), 4,328 mechanism pairs per pose; same-frame, motion, harness-pinch, service-extraction, retention and C2 service lists all empty.
- `check_fasteners.py`: **PASS**, 46 screws; output unchanged.
- `write_dimensions.py`: regenerated.
- Not rerun: mounts audit, D-051/D-053 joint sweeps, leg clearance, FEA (no part they cover changed).

**Views.** Integrated and presentation render packages rebuilt; new snapshots in `03-head/v1/cad/snapshots/`.

## D-057

**2026-10-13 · PCBs / register numbering: nose Hall carrier becomes PCB-15 (CH-064; final v1 CAD) · ACTIVE; numbering only, no design change**

**Why.** The nose Hall carrier came out of the chassis nose work ([D-013](#d-013)) before the [04-pcbs board register](../../archive/custom-pcbs/04-pcbs/README.md#board-register) existed, and the register took it in under its BOM ID. It was the only custom board without a `PCB-xx` number, which made it read as something other than a custom PCB in the board list and in the whole-robot CAD's `Custom PCBs` group.

**Decision.** The 6.0 × 4.6 × 0.8 mm DRV5055A3 nose Hall carrier is **PCB-15**. PCB-15 is the board ID and CH-064 stays its BOM line, the same pairing as PCB-12/CH-086 and PCB-14/BO-062. The board, its design and its open work are unchanged.

**Changed.**
- [04-pcbs/README.md](../../archive/custom-pcbs/04-pcbs/README.md): the register row is PCB-15.
- [BOM.csv](BOM.csv): CH-064 is named "Nose Hall board PCB-15"; its spec path is corrected to `01-chassis/v1/research/nose-hall-board.md` (the note moved to `research/` earlier and the BOM path was stale).
- [01-chassis/v1/BOM.md](../../archive/build-records/chassis/BOM.md) and [nose-hall-board.md](../../archive/build-records/chassis/nose-hall-board.md): PCB-15 added next to CH-064.
- `final/v1/cad/makad-v1.step.py`: the `Custom PCBs` subgroup is `PCB-15 nose Hall carrier`. The CAD part labels (`BALL_NOSE_HALL_CARRIER_PCB`, `BALL_NOSE_HALL_DRV5055A3_SOT23`) are unchanged, so no chassis or body check is affected.

**Not changed.** Earlier entries that say CH-064 are left as written.

**Next.** None for the numbering. The board's own open items (layout, cap trip and wire-break fault bench) stay as listed in the register.

## D-058

**2026-10-14 · PCBs / design toolchain: KiCad 10, Freerouting, JLCPCB (all custom boards; [04-pcbs workflow](../../archive/custom-pcbs/04-pcbs/workflow.md)) · PARTLY SUPERSEDED by [D-060](#d-060): KiCad version and autorouting. `kicad-cli` checks and outputs and JLCPCB stay ACTIVE**

**Why.** The [PCB workflow](../../archive/custom-pcbs/04-pcbs/workflow.md) takes each custom board through design, procurement and integration into the final CAD, and stage 1 needed a design tool. Three options were checked:

- **Fusion Electronics** cannot be driven by the agent. The Fusion MCP's electronics tool only reads designs, and the Fusion Python API's `adsk.electron` module is a read-only preview: nothing in it places a part, draws a net or routes a track. Its designs also live in Autodesk's cloud, not in the repo.
- **text-to-cad (cadgen)** models solids only. Its KiCad support ([PR #518](https://github.com/earthtojake/text-to-cad/pull/518), `cadgen.pcb`) was open and unreleased on 2026-10-14; the latest release was 0.7.21.
- **KiCad** keeps schematic and board as plain-text files that can be written, diffed and committed. `kicad-cli` runs every check and export without the GUI, and the GUI is there for review and hand routing.

**Decision.**

- **Design tool: KiCad 10** (10.0.6, Homebrew cask, `/Applications/KiCad`). Each board's KiCad project lives in its folder's `design/`. The global symbol and footprint tables are KiCad's defaults.
- **Checks and outputs: `kicad-cli`.** ERC on the schematic. DRC with `--schematic-parity` on the board, which also catches any difference between schematic and board. Gerbers, drill, pick-and-place and BOM for fab. The populated board as STEP for stage 3.
- **Autorouting: Freerouting 2.5.0** (`~/.local/share/freerouting/freerouting.jar`, SHA-256 checked against the GitHub release; runs on the Homebrew OpenJDK). The board goes out as Specctra DSN and comes back as a session, then KiCad's DRC checks the result. Small boards (PCB-06, PCB-11, PCB-14, PCB-15) may be fully autorouted. On PCB-02, PCB-03, PCB-04 and PCB-13 the high-current and switching paths are routed by hand and locked first; the autorouter then routes only the signal nets. Track widths and clearances come from KiCad net classes set before routing.
- **Fab and assembly: JLCPCB PCBA by default**, as [audiosystem.md §5](../../archive/build-records/body/audiosystem.md#5-how-the-boards-will-be-made) already planned for PCB-05 to PCB-08. Layout follows JLCPCB's limits. A board goes elsewhere only by decision.

**Evidence (2026-10-14, throwaway board in the session scratchpad, not in the repo).** A three-part board (2-pin header, 1 kΩ 0603, 0603 LED) went through the whole flow. Schematic written as text, then ERC: 0 violations. Netlist exported, then the board built from it in KiCad's Python: DRC 0 violations, 0 unconnected, 0 parity issues. Gerbers, drill, pick-and-place and BOM exported. The STEP loaded in the project's 0.4.28 build123d runtime, with one labelled child per part. With its tracks removed and the connector moved so that straight tracks would cross, Freerouting routed all three nets in 0.19 s, and KiCad's DRC on the result was again clean.

**Integration notes for stage 3.**
- KiCad's STEP has Y flipped: board Y points down, so the test board came out at Y −12…0.
- The board solid runs Z 0…1.51 mm because copper isn't modelled. The CAD placeholders assume 1.6 mm.
- The default Gerber export writes every layer, including user layers; fab exports must name JLCPCB's layer set.

**Changed.**
- [04-pcbs/README.md](../../archive/custom-pcbs/04-pcbs/README.md): a Tools section.
- [04-pcbs/workflow.md](../../archive/custom-pcbs/04-pcbs/workflow.md): the tools replace "choose the EDA tool and fab house by decision", and `design/` is the KiCad project.

**Not changed.** No board is drawn. Each board folder still holds only its README.

**Unverified.** Freerouting on a dense two-layer board. JLCPCB's assembly checks on WLCSP and bottom-port MEMS parts (PCB-05, PCB-06), already open in audiosystem.md §6.

**Next.** Start stage 1 on the first board. When text-to-cad releases its KiCad support, decide whether boards move to `cadgen.pcb` scripts.

## D-059

**2026-10-14 · PCBs / PCB-15 component relief in the nose seat (CH-064; final v1 CAD) · ACTIVE; cut measured; schematic and layout not started**

**Why.** Freezing PCB-15's design inputs showed that the seat has room only for U1 and the three wire pads. On the front face, the only opening is the sensor notch. U1's SOT-23 pads fill it to local Z 3.9, which leaves 0.7 mm under the top edge, and that is too little for an 0402 part with its edge clearance. Behind the board, the slot leaves 0.1 mm per side, and the only open space is the lead groove, which the wire pads fill. The spec's C1, at local Y 5.2, falls outside the notch. Its R1 and C2, at local Z 1.0–2.0, face solid seat. The CAD drew the board as a plain block carrying only U1, so no check could see the problem. The datasheet requires C1.

**Options.**
- **A (chosen):** a relief pocket behind the board, with all three passives on the back face.
- **B:** the same pocket, with R1 and C2 moved to PCB-10. C1 still needs the pocket, and another board's spec would change.
- **C:** a taller board reaching above the seat top. It would run into the GP2Y pocket and the cap.

**Decision.**
- **Pocket:** cut from `BALL_POD_PRINTED_SEAT` at world X 125.7–126.6, Y 7.8–12.2, Z 30.3 to the seat top (Z 35). It is 0.9 mm deep behind the board's back face, open at the top, and joins the lead groove.
- **Parts:** C1, R1 and C2 all go on the back face. C1 sits behind U1 and connects to it through vias.
- **Back-face part zone, board-local:** Y 0.8–5.2, Z 0–4.6, parts at most 0.9 mm tall. 0402 parts with solder are about 0.55 mm.
- **Support:** the board's ends, local Y 0–0.8 and 5.2–6.0, still rest on the slot's back wall. The front slot wall still holds the board on either side of the notch.
- **Unchanged:** board outline, U1 position, notch and trip-point model.

**Where the cut lives.** The builder ruled on 2026-10-14 that droid CAD changes are made only in `final/v1/cad`. `DROID_CUTS` in [makad-v1.step.py](final/v1/cad/makad-v1.step.py) cuts the box from the seat when the droid is built. `body_chassis_model.py` and `body_v1_model.py` are unchanged, so the chassis checks (`check_layout.py`, `check_nose_joints.py`) do not see the pocket. Its own check is [check_pcb15_relief.py](../../archive/custom-pcbs/final-cad/check_pcb15_relief.py).

**Evidence (2026-10-14).** `check_pcb15_relief.py` run on the chassis tree, PASS:
- 13.304 mm³ removed. That equals the box less the slot strip and lead groove it overlaps, so the pocket opens into no other cavity.
- No seat material is left inside the box.
- A 0.6 mm shell around the pocket is solid.
- The seat is solid behind the slot wall at both board ends.
- Board-to-seat clearance is still 0.1 mm.

**Changed.**
- [makad-v1.step.py](final/v1/cad/makad-v1.step.py): `DROID_CUTS` and `_apply_droid_cuts()`.
- [check_pcb15_relief.py](../../archive/custom-pcbs/final-cad/check_pcb15_relief.py): new.
- [nose-hall-board.md](../../archive/build-records/chassis/nose-hall-board.md): C1, R1 and C2 placement.
- [pcb-15-nose-hall/README.md](../../archive/custom-pcbs/04-pcbs/pcb-15-nose-hall/README.md): envelope, gap 1 closed.
- [04-pcbs/README.md](../../archive/custom-pcbs/04-pcbs/README.md) and [workflow.md](../../archive/custom-pcbs/04-pcbs/workflow.md): the rule that droid CAD changes go in `final/v1/cad`.
- [final/v1/README.md](final/v1/README.md): the folder now holds droid-level changes.

**Not checked.** Printability of the 0.9 mm open-top pocket. It has the same form as the existing 1.0 mm board slot.

**Next.** PCB-15 schematic, then a layout inside the back-face zone above.

## D-060

**2026-10-14 · PCBs / layout method: KiCad 10.99 nightly, no autorouter (all custom boards; [04-pcbs workflow](../../archive/custom-pcbs/04-pcbs/workflow.md)) · ACTIVE; nightly and KiPy installed 2026-10-25; no board laid out**

**Why.** The builder supplied layout tips from someone else's experience of LLM-driven KiCad layout and ruled that they take priority over D-058 (2026-10-14).

**Decision.** When an LLM lays out a board:

- **Tool:** KiCad 10.99, the nightly build, which adds scripting features. Drive it through KiPy and computer-use tools. Replaces D-058's KiCad 10.0.6 as the layout tool.
- **No autorouter.** Freerouting and other autorouters are not used. Replaces D-058's autorouting bullet, including the full autoroute of small boards and the signal-net autoroute on power boards.
- **Placement:** place components one at a time or in small functional groups. Adjusting placement after routing is acceptable.
- **Routing:** octolinear traces, organised into buses of parallel, equally spaced tracks. Plan fanouts first. Keep detours and roundabout routes to a minimum, especially on signal nets. Size track widths and pours for each net's current.
- **Self-checks (optional):** write reusable scripts that check these routing properties, and use them to check the layout.

**Removed (2026-10-25).** At the builder's request, Freerouting is deleted from the machine: the 2.5.0 jar and its symlink in `~/.local/share/freerouting`, plus its settings and log under `~/Library/Application Support/freerouting` and `~/Library/Logs/freerouting`. The path in D-058 no longer exists. No Makad board was ever autorouted. The Homebrew OpenJDK it ran on is left installed.

**Unchanged from D-058.** `kicad-cli` ERC, DRC with `--schematic-parity`, fab and STEP outputs; JLCPCB as the default fab and assembler; each board's project in its folder's `design/`; the stage-3 STEP integration notes.

**Changed.**
- [04-pcbs/README.md](../../archive/custom-pcbs/04-pcbs/README.md): Tools table and the *Layout rules* section.
- [04-pcbs/workflow.md](../../archive/custom-pcbs/04-pcbs/workflow.md): tools line and stage 1 layout step.

**Installed (2026-10-25).** KiCad 10.99.0 nightly (build 20261024, `de08734017`) in `/Applications/KiCad-nightly`, beside 10.0.6 in `/Applications/KiCad`. Its `kicad-cli` ran ERC on a scratch copy of the PCB-15 schematic: 0 violations. The bundle has no Python framework, so the SWIG `pcbnew` module D-058's flow used is gone and boards are scripted only through KiPy against the running GUI. KiPy (`kicad-python` 0.8.0, Python 3.13) is in `~/.local/share/kipy/venv`, the API server is on in the 10.99 preferences, and KiPy connects (`GetVersion` returns 10.99.0-5923-gde08734017).

**Unverified.** Files saved by the nightly may not open in 10.0.6, so `kicad-cli` must come from the same install as the layout. KiPy's coverage of placement and routing in the nightly is untested.

**Next.** Install the nightly and KiPy, and repeat D-058's throwaway-board flow with hand routing before the first Makad board.

## D-061

**2026-10-25 · PCBs / fab-neutral design rules (all custom boards; [04-pcbs workflow](../../archive/custom-pcbs/04-pcbs/workflow.md)) · SUPERSEDED by D-062**

**Why.** D-058 set JLCPCB as the fab and said layouts follow its limits. Importing from China adds courier duty: about 31% under heading 9804 since IGST fell to 18% in September 2025. A 30% anti-dumping duty on Chinese PCBs, in force since March 2024, may also apply. Brokerage is ₹500–3,000 on top. Indian fabs avoid all of that, and the builder ruled that every board should be makeable by either kind of fab.

**Decision.**
- Each board's layout meets the **strictest standard limit** of JLCPCB, Lion Circuits (Bengaluru) and PCB Power (Gujarat), 2-layer, 1 oz copper. The values and their sources are in the [04-pcbs README](../../archive/custom-pcbs/04-pcbs/README.md#fab-neutral-design-rules).
- Each board carries them as a KiCad custom rules file, `design/<board>.kicad_dru`. KiCad applies it on top of the board's own settings, and the open PCB editor does not overwrite it.
- The fab is chosen **by quote at procure**: JLCPCB with duty, Lion Circuits and PCB Power, for the same revision. JLCPCB stays the default. A board goes elsewhere by decision, as D-058 says.
- Each board's order states the thickness tolerance its mounting needs. PCB Power's standard ±0.20 mm on 0.8 mm would not fit PCB-15's 1.0 mm slot.

**Not decided.** Assembly. Lion Circuits' PCBA minimum board size is 50 × 100 mm, and JLCPCB's is 10 × 10 mm, so small boards need panels either way. Whether a fab will assemble 0402 parts in prototype quantities is settled by quote.

**PCB-15 change.** Vias grow from 0.5/0.3 to 0.62/0.3 mm. The HALL_RAW via moves to (102.93, 103.95), wire pads P1–P3 move 0.05 mm down to keep 0.3 mm from the top edge, and R1 moves 0.19 mm right. DRC against the custom rules: 0 errors, 0 unconnected, schematic parity clean ([PCB-15 README](../../archive/custom-pcbs/04-pcbs/pcb-15-nose-hall/README.md#layout)).

**Unverified.** Lion Circuits' minimum drill: its capabilities page gave 0.25–6.3 mm on 2026-10-25, while an earlier search snippet of the same page said 0.35 mm. The rule uses 0.3 mm (the spec's via). Confirm at quote. The limits were read from the fabs' web pages and none has been confirmed with a fab.

**Changed.**
- [04-pcbs/README.md](../../archive/custom-pcbs/04-pcbs/README.md): new *Fab-neutral design rules* section; Tools row for JLCPCB.
- [04-pcbs/workflow.md](../../archive/custom-pcbs/04-pcbs/workflow.md): stage 1 checks and stage 2 sourcing.
- [pcb-15-nose-hall](../../archive/custom-pcbs/04-pcbs/pcb-15-nose-hall/README.md): `design/pcb-15-nose-hall.kicad_dru` and the re-routed layout.

## D-062

**2026-10-25 · PCBs / fab shortlist and design rules: JLCPCB, PCBWay, Lion Circuits MII (all custom boards; [04-pcbs workflow](../../archive/custom-pcbs/04-pcbs/workflow.md)) · ACTIVE; PCB-15 re-laid to it, DRC clean**

**Amended 2026-12-19 by [D-145](#d-145):** Lion Circuits only; JLCPCB and PCBWay are dropped. The design rules below are unchanged.

**Why.** The builder ruled on 2026-10-25 that only three fabs will be used: Lion Circuits, JLCPCB and PCBWay. D-061 listed JLCPCB, Lion Circuits and PCB Power. It also took Lion Circuits' limits from the wrong column. Lion's capabilities page has three columns, one per service: **MII** (Make in India), **Custom** and **Rush**. D-061 used the Custom column (0.25 mm drill, 10 mil via spacing). MII is Lion's base service, and its Indian manufacture is the reason D-061 brought in an Indian fab: it avoids the import duty on Chinese boards. MII's limits are tighter (0.35 mm drill, 12 mil via spacing).

**Decision.**
- **Fabs:** JLCPCB (China, the default), PCBWay (China) and Lion Circuits (Bengaluru). No other fab is used. PCB Power is dropped.
- **Rules:** each layout meets the strictest standard 2-layer, 1 oz limit of JLCPCB, PCBWay and **Lion Circuits MII**, as the [04-pcbs README table](../../archive/custom-pcbs/04-pcbs/README.md#fab-neutral-design-rules) lists them. Lion MII sets every via rule: hole ≥ 0.35 mm, annular ring ≥ 0.16 (pad ≥ 0.67), and via copper and hole ≥ 0.31 mm from other-net copper. Lion's "12 mil, via to trace" is read as via copper to trace, the stricter of the two readings, and the hole is kept 0.31 mm away as well. Hole to hole is also ≥ 0.31 mm.
- **Lion Rush is not a target.** Its 0.4 mm minimum drill and 8 mil tracks would grow every board. A board that needs Rush is checked against it first.
- Each board still carries the rules as `design/<board>.kicad_dru`. The fab is still chosen by quote at procure, from these three only, and a fab other than JLCPCB still needs a decision. D-061's *Not decided* (assembly) stands.

**PCB-15 change.** Vias grow from 0.62/0.3 to 0.67/0.35. C1 moves 0.2 mm left, to (102.55, 102.0). The GND via moves to (103.85, 102.02), and the HALL_RAW via to (103.05, 103.1), under U1 between pins 1 and 2. The +3V3 via moves to (101.2, 103.275). Every via also stays 0.16 mm from its own net's pads, a solder-mask web that keeps solder from wicking into the hole. A grid search over the board found the only legal via spots before the re-layout. DRC against the new `.kicad_dru`: 0 errors, 0 unconnected, schematic parity clean, and the same 4 nightly `lib_footprint_mismatch` warnings. A scratch copy with the hole minimum set to 0.4 mm flagged all three vias, which proves the rules file is enforced.

**Unverified.** The limits come from the three fabs' web pages, read 2026-10-25, and none has been confirmed with a fab. PCBWay's page gives no solder-mask web and states thickness tolerance only for boards 1.0 mm and thicker. PCB-15 is 0.8 mm in a 1.0 mm slot, so confirm the tolerance at quote.

**Changed.**
- [04-pcbs/README.md](../../archive/custom-pcbs/04-pcbs/README.md): Tools row and *Fab-neutral design rules* table.
- [04-pcbs/workflow.md](../../archive/custom-pcbs/04-pcbs/workflow.md): tools line and stage 2 quoting.
- [pcb-15-nose-hall](../../archive/custom-pcbs/04-pcbs/pcb-15-nose-hall/README.md): `design/pcb-15-nose-hall.kicad_dru`, the re-laid board, Layout section and log.


## D-063

**2026-10-25 · Chassis / nose: PCB-15 and its slot move 0.4 mm back, so U1 clears the magnet at the cap stop (CH-064, CH-065; final v1 CAD) · ACTIVE; fit and relief checks pass; trip point to re-measure on the bench**

**Why.** PCB-15's stage-1 fit check ([check_pcb15_fit.py](../../archive/custom-pcbs/final-cad/check_pcb15_fit.py)) placed the KiCad board STEP in the nose seat. At the cap's 3 mm stop, the magnet face reaches the pod face, X 128.5. D-013 kept 0.1 mm of air there, but only for a 1.0 mm sensor block on a board that never moves in its slot. The real stack-up:

| Case | U1 top, world X | Air at the stop |
|---|---|---|
| D-013 placeholder, 1.0 mm block | 128.400 | +0.100 |
| Real part: 1.0 mm nominal, plus copper and solder, board at X 126.6–127.4 | 128.465 | +0.035 |
| KiCad's 1.2 mm SOT-23 model | 128.640 | −0.140 |
| TI DBZ0003A at 1.12 mm max, 0.88 mm board against the front slot wall | 128.705 | **−0.205** |

So a full press could drive the magnet into U1.

**Options.**
- **A (chosen, builder 2026-10-25):** move the board back 0.4 mm. The slot keeps its 1.0 mm width and the relief deepens with it.
- **B:** recess the magnet 0.4 mm into the cap and relieve the cap's inner face. This changes the cap and moves the magnet part.
- **C:** add stop ribs, so the stroke shrinks to 2.6 mm from D-013's 3 mm.

**Decision.**
- **Board:** world X 126.2–127.0, from 126.6–127.4. The outline, the U1 position in Y/Z and the PCB-15 design are unchanged.
- **Slot:** X 126.1–127.1, still 1.0 mm wide. Its back wall moves 0.4 mm back (cut X 126.1–126.5, Y 6.9–13.1). Its front wall moves 0.4 mm back beside the notch (material added at X 127.1–127.5, Y 6.9–8.3 and 11.7–13.1). The slot locates the board by itself, so no assembly care is needed.
- **Relief:** D-059's pocket deepens 0.4 mm to X 125.3–126.6 (1.3 mm). The back parts keep 0.25–0.50 mm of clearance.
- **Sensor notch:** unchanged at Y 8.3–11.7, Z ≥ 31.2. It now opens from the new front wall.

**Where it lives.** All in `final/v1/cad` ([makad-v1.step.py](final/v1/cad/makad-v1.step.py)). `DROID_CUTS` holds the deepened relief and the back-wall cut. Two new tables join it: `DROID_ADDS` unions in the front-wall material, and `DROID_MOVES` shifts the `BALL_NOSE_HALL_*` placeholder board and sensor 0.4 mm back. `body_chassis_model.py` and `body_v1_model.py` are unchanged, so their checks still see the D-013 slot.

**Evidence (2026-10-25).**
- `check_pcb15_fit.py`, PASS. With KiCad's model, U1's top is at X 128.240, which leaves 0.260 mm of air, and nothing touches the magnet or the cap at the stop. The real part has 0.435 mm nominal and 0.195 mm in the worst case (1.12 mm part, 0.88 mm board against the front wall). The board and all four parts clear the seat by 0.10–0.50 mm.
- `check_pcb15_relief.py`, updated and PASS. 17.896 mm³ net removed, which equals the cut boxes less the old slot and groove, less the added front wall, so no other cavity opened. Nothing is left in the pocket, and the 0.6 mm shell is solid. Both board ends are backed by the new back wall, and the front wall is solid. The notch is open, and the board-to-seat gap is 0.100 mm.

**Trip point.** The on-axis model for the Ø3 × 1.5 mm N35 magnet (Br 1.19 T, Hall plate 0.65 mm under U1's top) gives these numbers. The rest gap grows from 3.75 to 4.09 mm, and the field at rest drops from 19.7 to 16.1 mT. The +12 mT bench starting threshold trips at about **0.89 mm** of travel instead of 0.73 mm, which is still inside bench item 19's 0.4–1.2 mm window. At the stop the field (166 mT) is still past the linear range. These are model figures; the bench measurement decides.

**Not checked.** Printability of the 0.4 mm front-wall strips beside the notch, which are 1.4 mm wide and 4.7 mm tall in the printed seat.

**Changed.**
- [makad-v1.step.py](final/v1/cad/makad-v1.step.py): `DROID_CUTS`, new `DROID_ADDS` and `DROID_MOVES`, and `_apply_droid_cuts()`.
- [check_pcb15_relief.py](../../archive/custom-pcbs/final-cad/check_pcb15_relief.py) and [check_pcb15_fit.py](../../archive/custom-pcbs/final-cad/check_pcb15_fit.py).
- [nose-hall-board.md](../../archive/build-records/chassis/nose-hall-board.md): board position, retention and trip point.
- [pcb-15-nose-hall/README.md](../../archive/custom-pcbs/04-pcbs/pcb-15-nose-hall/README.md): envelope and fit.
- [final/v1/README.md](final/v1/README.md).

**Next.** Bench item 19 measures the trip with the moved board. Stage 3 places the PCB-15 STEP at X 126.2–127.0.


## D-064

**2026-10-25 · PCBs / workflow order: design all boards first, then procure together (all custom boards; [04-pcbs workflow](../../archive/custom-pcbs/04-pcbs/workflow.md)) · ACTIVE; PCB-15 rev A designed, its procurement waits for the batch**

**Why.** The workflow took each board through design, procurement and integration before starting the next. PCB-15 finished design on 2026-10-25, and the builder asked to design the other boards before buying any.
- **Cost.** Each import order from China pays shipping, about 31 % courier duty and brokerage ([D-061](#d-061)). PCB-15 is below every fab's assembly minimum and needs a panel anyway, so it can share a panel and an order with other boards.
- **Interfaces.** Boards connect to each other. PCB-10 is the far end of PCB-15's cable and carries the wire-break pull-up that PCB-15's design deferred to it. Both ends should be designed before either is bought.
- **Lessons carry over.** PCB-15's design traps are written down and handled in the tooling: KiPy's flip strips 3D models, F8 drops the position-file flag, the seat keep-outs work, and so does the fit check.

**Decision.**
- **Design first.** Boards are designed one at a time, each in its own session if the builder wants, to a committed revision with schematic, layout, fab outputs and board STEP, as stage 1 says. The suggested order runs from simple to complex: PCB-11, PCB-06, PCB-10, PCB-13, then PCB-05, PCB-09 and PCB-12, then the power boards PCB-02, PCB-03 and PCB-04. PCB-07, PCB-08 and PCB-14 each need a decision before they can be designed.
- **Then procure.** Stage 2 starts when the design batch is done. Boards on HOLD do not hold up the batch. Boards from the same fab go on one order, panelised together where that helps.
- **Then integrate**, as stage 3 says.

**Risk accepted.** No board is bench-checked until the batch is ordered, so a mistake common to several boards would surface late. Datasheet pinout checks, ERC and DRC with schematic parity, and the 3D fit check in each board's subsystem stay mandatory in stage 1.

**Changed.**
- [04-pcbs/workflow.md](../../archive/custom-pcbs/04-pcbs/workflow.md): intro, stage 2 start and the PCB-15 row.
- [04-pcbs/design-playbook.md](../../archive/custom-pcbs/04-pcbs/design-playbook.md): new. The per-board design steps proven on PCB-15.
- [04-pcbs/tools/kp.py](../../archive/custom-pcbs/04-pcbs/tools/kp.py): new. The KiPy layout helpers, which restore models after a flip.
- [pcb-15-nose-hall/README.md](../../archive/custom-pcbs/04-pcbs/pcb-15-nose-hall/README.md): stage 2 status.

## D-065

**2026-10-26 · Head / crown: PCB-11 status LED socket, LED part and circuit (CH-085; final v1 CAD) · ACTIVE; socket check passes; India V6 stock to confirm at procure**

**Why.** Freezing PCB-11's stage-1 inputs ([PCB-11 README](../../archive/custom-pcbs/04-pcbs/pcb-11-status-led/README.md#inputs)) turned up five problems with the RP-06 selection (`HEAD-CAD-12`):

1. **Nothing holds the board or the light pipe.** The 5 × 5 × 0.8 mm board is a free block in the crown cavity, 0.49 mm from the crown's sloped wall. The Ø3.4 × 2.9 pipe sits at X −5.0…−2.1, entirely behind the 2 mm crown front wall (X −2…0) that carries its Ø3.6 bore, and touches nothing.
2. **The camera bracket's front lip** (`removable_camera_edge_bracket_trial`, X −8.6) sits 0.6 mm behind the left half of the board's back (Y 12.7–15.0). The spec's three back-face wire joints don't fit there.
3. **The BOM named the wrong LED.** CH-085 says WS2812B-2020-V6 but cites LCSC C965555, the pre-V6 WS2812B-2020, which is rated 3.7–5.3 V. The V6 is LCSC C52917434, rated 3.3–5.3 V. D1 powers the LED at 3.3 V.
4. **The V6 datasheet's application circuit gained a 100 nF VDD capacitor** (V1.1, 2025-12-01; V1.2, 2026-03-18). The spec had relied on the earlier "no external components" claim.
5. **No series resistor on the data line.** A broken 3V3 wire with GPIO6 high would push current into the LED's input clamp.

**Options (mounting).**
- **A (chosen, builder 2026-10-26):** a printed socket fused to the inside of the crown. It holds the board in a pocket and the pipe in a full-length bore.
- **B:** a sleeve only, with the board glued to its back end. Front parts would then have to move to the back's narrow right half.
- **C:** no CAD change, the board and pipe glued by hand. LED-to-pipe alignment would be uncontrolled.

**Decision.**
- **Socket** (`PCB11_SOCKET` in [makad-v1.step.py](final/v1/cad/makad-v1.step.py), head frame R). A 6.8 × 6.8 mm block from X −8.0 to −1.9, clipped to the crown's outer surface and fused into `front_bezel_integral_camera_crown`. Its 0.8 mm walls merge into the front wall and the sloped side wall. Inside it:
  - **Board pocket:** X −8.1…−7.2, 0.1 mm per side, open at the back. The board's front edge rests on a 0.5 mm shoulder all round.
  - **Front cavity** for the parts: board-local u, v 0.5–4.5 mm, 1.8 mm deep (X −7.2…−5.4).
  - **Pipe stop lip:** X −5.4…−5.0, with a Ø2.6 window.
  - **Ø3.6 bore** from X −5.0 into the crown bore. The pipe's position, X −5.0…−2.1, is unchanged.
- **Assembly.**
  1. Bond the light pipe in from the front until it rests on the lip.
  2. Fit PCB-11, already wired, into the pocket from behind and glue it at its edges (UV glue or CA).
  3. Fit the camera and its bracket last: the bracket lip covers part of the pocket mouth.
- **PCB-11 board.**
  - LED at the centre of the front face, inside the shoulder ring (u, v 0.5–4.5). C1 and R1 were placed beside it here; the layout amendment below moves them to the back.
  - The three wire pads go on the back's right half (u 2.3–5.0), and the wires leave straight back, rearward of X −8. Nothing goes on the back's left half.
- **LED part: Worldsemi WS2812B-2020-V6 only.** Worldsemi moved all WS2812B production to V6 on 2025-09-30. The datasheet footprint and pinout are unchanged.
  - **For fab assembly:** LCSC/JLCPCB **C52917434**, 783k in stock on 2026-10-26.
  - **In India:** only **Hubtronics** (Pune, SKU 07957, ₹10 incl. GST) lists the V6, and it showed 0 in stock on 2026-10-26. Confirm by RFQ before procurement.
  - **Not a substitute:** the pre-V6 WS2812B-2020 that Robu, Evelta, Hubtronics, Quartz Components, Punoscho and Sharvi stock fits the same footprint but is rated 3.7–5.3 V. It is not used on D1's 3.3 V. Using it would mean a 5 V feed to the crown, which is a new decision.
- **Circuit.**
  - **C1:** 100 nF X7R 0402 10 V across VDD–GND at the LED.
  - **R1:** 330 Ω 0402 in series with DIN at the LED. With the LED's 15 pF input this is a 5 ns time constant against the 220 ns shortest pulse.

**Where it lives.** All in `final/v1/cad`.
- `DROID_ADDS` now accepts a world-frame shape as well as a box. The socket is defined in head frame R and moved by `HEAD_ORIGIN_IN_CHASSIS`; at the neutral pose the head adds no rotation.
- `_apply_droid_cuts(strict=False)` lets the subsystem check scripts skip entries for parts outside their tree.
- `layout_model.py` and the head checks are unchanged, so they still see the free block.

**Evidence (2026-10-26).**
- [check_pcb11_socket.py](../../archive/custom-pcbs/final-cad/check_pcb11_socket.py), all 8 checks PASS:
  - **Fused:** the bezel gains 189.85 mm³, the socket less what the bezel already had, and stays one solid. Nothing pokes out of the crown skin.
  - **Board:** no overlap with the bezel. The shoulder is under all 8 ring points, all four walls are present, and the edge-to-wall gap is 0.100 mm.
  - **Front parts:** a 0.99 mm (maximum) LED leaves 0.81 mm to the lip, and 0.55 mm 0402s fit anywhere in u, v 0.5–4.5.
  - **Light pipe:** it rests on the lip with a 0.100 mm radial gap, the bore wall runs its full length, and the window is open.
  - **Nearest parts:** camera bracket 0.60 mm, camera 2.06 mm, skin 4.90 mm.
  - **Wire zone:** Y 15.0–17.7, back to X −34, is clear.
  - **Insertion path:** the way in from behind is blocked only by the camera bracket, which is fitted later.
- `check_pcb15_relief.py` and `check_pcb15_fit.py` still pass, with the same figures as D-063.

**Mass.** +0.19 cm³ of bezel material, about 0.2 g of ASA. This is below the head mass register's resolution and is not entered there.

**Not checked.**
- Printability of the 0.8 mm walls and the 0.4 mm lip in the bezel's print orientation.
- **Light bleed through ivory ASA:** 0.8–1.3 mm walls may glow. Paint the cavity matte black if the G03 bench shows a halo.
- The pipe's exit face sits 2.1 mm behind the crown face, as `HEAD-CAD-12` drew it. A pipe flush with the face would be an optics change.

**Supersedes (read-only per [D-001](#d-001), not edited).** The LCSC number C965555 in RP-06 [peripheral-selection.md §3](../02-prototypes/RP-06-cad/peripheral-selection.md#3-status-light--ws2812b-2020-behind-the-existing-light-pipe) and in RP-06 body-chassis layout-02 `india-availability.md`. The "built-in capacitor" and "three back pads" wiring there too.

**Changed.**
- [makad-v1.step.py](final/v1/cad/makad-v1.step.py): `PCB11_SOCKET`, `pcb11_socket_local()`, a `DROID_ADDS` entry, `_tool()`, and `_apply_droid_cuts(strict=)`.
- [check_pcb11_socket.py](../../archive/custom-pcbs/final-cad/check_pcb11_socket.py): new. [check_pcb15_relief.py](../../archive/custom-pcbs/final-cad/check_pcb15_relief.py) and [check_pcb15_fit.py](../../archive/custom-pcbs/final-cad/check_pcb15_fit.py): `strict=False`.
- [BOM.csv](BOM.csv) CH-085, [03-head/v1/BOM.md](../../archive/build-records/head/BOM.md) CH-085, the [04-pcbs register](../../archive/custom-pcbs/04-pcbs/README.md#board-register), [workflow.md](../../archive/custom-pcbs/04-pcbs/workflow.md), the [PCB-11 README](../../archive/custom-pcbs/04-pcbs/pcb-11-status-led/README.md), [final/v1/README.md](final/v1/README.md) and the [sourcing matrix](../01-system/candidate-sourcing-matrix.md) status-light row.

**Amended 2026-10-26, at layout (builder's choice).** C1 and R1 move to the back's right half, beside the wire pads. Inside the 4.0 × 4.0 mm ring, the centred LED's courtyard (3.04 × 2.50 mm) leaves strips only 0.75 mm tall above and below it, but an 0402's courtyard needs 0.92–0.94 mm. The evidence above checked part heights against the cavity, not footprint areas. Other options were narrowing the shoulder to 0.3 mm (a socket change) or waiving courtyard overlaps. The socket and its check are unchanged, and the front now carries only the LED. C1 reaches the LED's VDD and GND through one via each, a loop of a few millimetres, which is fine for a 2 kHz, 36 mA load. Placement, routing and DRC are in the [PCB-11 README](../../archive/custom-pcbs/04-pcbs/pcb-11-status-led/README.md#layout).

**Next.** Lesson 5: checks and outputs. At procure, RFQ Hubtronics for the V6, or have the fab supply C52917434. Run the G03 brightness, colour and stray-light bench with the socket printed.

## D-066

**2026-10-26 · Body / audio: PCB-06 L/R strap, mic source and sound-hole ring (BO-005, BO-012) · SUPERSEDED by [D-093](#d-093)**

**Why.** Freezing PCB-06's stage-1 inputs ([PCB-06 README](../../archive/custom-pcbs/04-pcbs/pcb-06-pdm-mic/README.md#inputs)) left two choices open:

1. **The LR strap.** The four boards are one design. Two mics on each ADAU7002 lane share a PDM data line, and each mic's LR pin picks the clock edge it drives on. FRONT_L and REAR_L strap LR to GND; FRONT_R and REAR_R strap it to 3V3 ([audiosystem.md §2.2](../../archive/build-records/body/audiosystem.md#22-how-the-four-mics-share-two-converters)). If both mics on a lane carry the same strap, they drive the line on the same edge.
2. **The mic's source.** BO-012 names element14 India 4125831. On 2026-10-26 its 19,310 parts are listed as **UK stock** (delivery 4–6 business days), and no stock held in India was found (Evelta, Hubtronics). JLCPCB, meanwhile, now stocks the part itself (C5563886, 4,561 in stock), where the BOM had recorded 0.

**Options (strap).**
- **A1 (chosen, builder 2026-10-26):** an assembly variant. Two 0402 footprints, and the fab fits one.
- **A2:** a three-pad solder jumper bridged to GND in copper. The R boards are cut and re-bridged by hand.
- **A3:** an open jumper bridged at install. An unbridged board leaves LR floating and spoils its lane.

**Options (source).**
- **B1:** the fab buys the mic from its own stock (JLCPCB C5563886, or Lion Circuits on MII).
- **B2 (chosen, builder 2026-10-26):** the builder buys it from element14 India and supplies it. The builder counts element14 India as an India source, even when it ships from UK stock: it invoices in rupees and handles the import itself.

**Decision.**
- **Strap.** Two 0402 footprints on PCB-06: **R_L** from LR to GND and **R_R** from LR to 3V3, each **1 kΩ**, and exactly one fitted per board. LR is a static CMOS input, so 1 kΩ holds it firmly, and fitting both by mistake can't short the mic rail. One Gerber set, two placement variants: L (R_L fitted) for FRONT_L and REAR_L, R (R_R fitted) for FRONT_R and REAR_R. Two BOM/CPL sets, or one panel that mixes L and R boards: settle that at the fab outputs. The fitted resistor marks which board is which. Either footprint's pads can also be bridged with solder by hand, which serves as a fallback.
- **Source.** The builder orders BO-012 from element14 India 4125831 and supplies the parts to whichever fab assembles PCB-06 (D-062; check each fab's consigned-parts terms at procure), or reflows them by hand. Order quantity follows the number of boards at procure (element14's price drops from ₹305.52 to ₹232.24 at 10). JLCPCB's own stock is not used.

**BOM changed:** [`BOM.csv`](BOM.csv) BO-005 (strap variants, fab route), BO-012 (element14 stock and route of 2026-10-26; MSL 1). [`02-body/v1/BOM.md`](../../archive/build-records/body/BOM.md) is updated to match.

**Also confirmed by the builder (2026-10-26), outside the decision:** C1 1 µF and C2 100 nF at VDD, and R1 100 Ω on DATA (all datasheet values; the spec had 0.1 µF and an estimated 33 Ω).

**Unverified:** element14 stock and price at order; the fab's handling of consigned parts for a reflow-only bottom-port MEMS part (no-clean, no wash); which edge the ADAU7002 calls left, which the array tap test settles. A wrong guess only swaps a lane's channels in software.

**Next.** PCB-06 lesson 2: the schematic.

**Amended 2026-10-26, at board set-up (builder's choice, option C2).** Infineon's land pattern (Fig. 13) puts MK1's GND seal ring 0.18 mm from the Ø0.8 non-plated sound hole (ring R 0.58, hole R 0.40). That is under JLCPCB's published "NPTH to track 0.2 mm" and the fab-neutral 0.31 mm ([D-062](#d-062)); PCBWay and Lion Circuits publish no NPTH-to-copper limit. The project footprint pulls the ring's inner edge to **R 0.63** (0.23 mm from the hole). The seal still covers 0.37 of the 0.40 mm of the mic's own port ring (R 0.6–1.0). A rule in `pcb-06-pdm-mic.kicad_dru` gives that one hole 0.2 mm; every other hole keeps 0.31. The other options were: keep the datasheet's 0.18 mm with an exception (C1); 0.31 mm, fab-neutral, with a 0.29 mm seal (C3); or plate the hole, which risks solder wicking in and narrowing the port (C4). **Unverified:** PCBWay's and Lion Circuits' acceptance, in their DFM checks.

## D-067

**2026-10-27 · Body / audio: PCB-05 inputs, mounting and CR-01 (BO-002, BO-006, BO-064 new; final v1 CAD) · PARTLY SUPERSEDED by [D-093](#d-093): PCB-05 is replaced by bought breakouts; CR-01 (GPIO22 SDI1, GPIO23 `AMP_SD`) stands**

**Why.** Freezing PCB-05's stage-1 inputs ([PCB-05 README](../../archive/custom-pcbs/04-pcbs/pcb-05-audio-front-end/README.md#inputs)) left the open items of [audiosystem.md §6](../../archive/build-records/body/audiosystem.md#6-open-items-for-the-pcbs), two new ones from the datasheets, and one from the CAD:

- **Datasheets.** The MAX98357A (ADI Rev 16) rates DIN, BCLK and LRCLK to 6 V whatever VDD is, so the Pi can stream into an unpowered amp. SD_MODE is rated only to VDD + 0.3 V; the datasheet's remedy is about 2 kΩ in series. ADAU7002 Fig. 12 latches L on the rising edge, which matches the PCB-06 straps (IM73D122 Table 8: LR = GND is L).
- **CAD.** `COMPUTE_SHIFT_X` moved the Pi and cooler 10 mm forward after PCB-05 was placed. The Pi's USB jacks are now 2.10 mm under the board, and the compute tray, which slides in from the front 2 mm high (D-042), passes 0.10 mm under it. PCB-05 had no fixing.

**Decision** (builder, 2026-10-27, the recommended option of each):

- **A. 5 V on W12 only.** The GH 10 (`W26`, `J9-3` → `J5-1`) carries signals, the Pi's 3V3, two GND and a spare. 5 V on it could only come from the Pi's header 5 V and would bypass `PB-AUDIO-OUT`'s e-fuse and its CHARGE-off.
- **B. `CA-06` CR-01 accepted:** GPIO22 → I²S0 SDI1, GPIO23 → `AMP_SD` (plain output, default low). RP1's function table gives GPIO22 `I2S0_SDI[1]` as function 2. No collision with UART0/2, I²C1, SPI0 or CR-02 (GPIO24 `FAN_EN`, D-042). RP-02 `compute-control-architecture.md` is read-only ([D-001](#d-001)); this entry is the acceptance.
- **C. No power-good path.** `AMP_SD` drives SD_MODE through **2.2 kΩ**, with the 100 kΩ pull-down kept (the chip has its own 100 kΩ). A 3.0 V high gives 2.87 V at SD_MODE, above B2 (1.5 V max): left channel. With the branch off, the pin current is about 1.2 mA, under its 20 mA rating. The 100 Ω resistors on BCLK/LRCLK/DIN stay as edge damping. An **unfitted** 5V-present divider goes on the `J5-1` spare pin, so a later `CA-06` change can bring it to the Pi without a new PCB-05.
- **D. Mic map:** `J5-2` REAR_L, `J5-3` FRONT_L, `J5-4` REAR_R, `J5-5` FRONT_R (within D-037's +Y/−Y split). ADAU7002 #2 (SDI1) sits between `J5-2` and `J5-4`, #1 (SDI0) between `J5-3` and `J5-5`.
- **E. Mounting: hung from the frame.** Three **Würth 9774080243R** M2 SMT steel spacers (Ø4.35 × 8 mm, through thread, element14 India 2497611) reflowed on the board's top face at world **(48.5, ±11.0)** and **(63.0, 0.0)**, board-local (3.5, 30.0), (3.5, 8.0) and (18.0, 19.0) from the corner at (45, −19). Printed bosses (Ø7) on `BODY_FRAME_MAIN_PRINT` come down to the spacer tops at Z 123.6: 2.4 mm under the front upper cross rail, 10.4 mm under the yaw plate. **ISO 7380 M2** screws (BO-064, new) go down from above through Ø2.4 bores: two M2 × 16 from Ø4.0 × 1.5 counterbores in the rail top (Z 134.0), under the yaw housing seat (Z 135.5, R36.6), and one M2 × 20 from the yaw plate top (Z 138.0), which is open above. Each ends 5.6 mm into its spacer (tip Z 118.0). 0.2 N·m maximum (the spacer's rating).
- **F. Mic rail filter:** ferrite bead (600 Ω at 100 MHz, 0603, DCR ≤ 0.5 Ω) + 2.2 Ω + 10 µF from the Pi 3V3, with 100 nF at each ADAU7002 and mic connector. Passive, so never above the Pi's 3V3 or the parts' 3.6 V limit. The 2.2 Ω takes the bead/capacitor resonance (about 34 kHz) from Q 1.6 to 0.12. About 9 mA load; 40 mV drop at 15 mA.
- **G. Two layers**, 1.6 mm, near-solid ground plane on the bottom, which carries no parts. The ADAU7002's eight balls are all on the outside of its array and fan out on the surface.

**Assembly** (adds to the body CAD order): after the compute tray, PCB-09 and its plugged leads, and before the yaw cartridge: slide PCB-05 in from the front, 1 mm low over the Pi's USB jacks, lift it onto the bosses and drive the three screws from above (1.3 mm hex key). The rear pair is then covered by the yaw cartridge housing; removing PCB-05 later means lifting the cartridge. Plugging and unplugging the leads does not.

**Options not taken.** A2: 5 V on the GH 10 as well. C2: fit the divider to a Pi GPIO now (CR-03, PCB-09 trace); C3: a 74LVC1G08 interlock on SD_MODE. D2: `J5-2`/`J5-4` front. E2: card guides from the rail with one front screw; E3: posts from the compute tray in front of the Pi (board grows to X 81, blocks the USB/Ethernet jacks). F2: a 3.0 V LDO. G2: four layers.

**CAD:** [`makad-v1.step.py`](final/v1/cad/makad-v1.step.py) `PCB05_MOUNT`: `DROID_CUTS` (three bores, two counterbores) and `DROID_ADDS` (three bosses) on `BODY_FRAME_MAIN_PRINT`, and the three spacers on `PCB05_AUDIO_FRONT_END_PCB` (they are part of the assembled board). The screws are modelled only in the check. New `check_pcb05_mount.py` (removed with the board; in Git history): 7/7 pass (about 28 min, most of it the install sweep). The bosses fuse into the one frame print (volumes compared round each point, exact). The three bores are open with full 1 mm walls (10.4, 10.4 and 14.4 mm of print). Each screw ends 5.6 mm into its spacer; the rear heads sit 0.40 mm under the yaw housing, with the counterbore edge at R36.31 inside the R36.6 seat. The spacers are 0.88 mm from the `J5-2`/`J5-4` headers (their Ø5.3 solder rings 0.40). The nearest other part is 0.40 mm away (a rear screw head to the yaw housing). The board, spacers and J5 headers slide in from 40 mm in front, 1 mm low, and lift into place, at least 0.50 mm from every part fitted by then. The driver paths are open from above; the rear pair is later covered by the yaw cartridge and its clamp ring, the front one stays open. An earlier run found the bosses' 0.2 mm overlap into the frame stood proud of the cross rail's rear face; the bosses now end at the frame's underside.

**BOM changed:** [`BOM.csv`](BOM.csv) BO-002 (circuit, map, mounting), BO-006 (W26 without 5 V, W27 map), **BO-064 new** (3 × ISO 7380 M2 screws). [`02-body/v1/BOM.md`](../../archive/build-records/body/BOM.md) and [audiosystem.md](../../archive/build-records/body/audiosystem.md) §1.3, §2.1, §2.3, §2.4, §4.2 and §6 are updated to match.

**Mass:** about +3 g (three steel spacers about 0.6 g each, three screws, bosses), not yet in `BODY_AUDIO`'s hand-kept 6 g PCB-05 estimate; update it with the weighed board at stage 3.

**Unverified:** PDM_CLK duty at the mics (48–52 % above 3 MHz; not in the ADAU7002 datasheet); the Pi 5 3V3 rail's maximum; the fabs' placement of an 8 mm spacer from 24 mm tape and of the 0.4 mm WLCSP (JLCPCB requires X-ray; Lion Circuits MII unverified); printed boss strength under 0.2 N·m and plug mating forces; the real lead routing over PCB-09's top-entry plugs (stage 3).

**Next.** PCB-05 lesson 2: the schematic, with the `J5-1` pin order.

**Amended 2026-10-27, at board set-up (builder's choices H1 and I1).** Setting up the PCB-05 board ([README](../../archive/custom-pcbs/04-pcbs/pcb-05-audio-front-end/README.md#layout)) found two parts that broke the envelope or the fab rules:

- **H1: `J5-7` stays the through-hole Molex 43650-0200, with its tails clipped.** Its pins sit 9.9 mm in from the −Y edge, over the Pi's USB stack (2.10 mm below the board). Molex's 3.18 mm tails come about 1.6 mm out of a 1.57 mm board, about 0.5 mm from the jack, and the Ø3 snap-in peg about 0.4 mm. After soldering, both tails are clipped to ≤ 0.5 mm below the board and the peg is cut flush, leaving about 1.2 mm: an assembly note on J7 and the fab order, or the builder solders J7 by hand. The board's `USB_JACKS_NO_THT_1` rule area is notched round J7's position only. Not taken: H2, the surface-mount 43650-0212 (15.2 mm wide with its tabs; about 11 mm is free beside `J5-5`); H3, swapping `J5-7` with `J5-4` (spacer H2 is there).
- **I1: the spacer holes are plated.** KiCad's stock Würth land pattern has its solder ring at the Ø3 non-plated hole's edge (0 mm; anchor pads 0.254 mm), against JLCPCB's 0.2 mm and the fab-neutral 0.31. The project footprint `pcb05:Wurth_WA-SMSI-M2_H8mm_9774080243_PTH` plates the hole as pad 1, so the ring is its annular ring: ordinary for every fab, and more solder area. Nothing passes through the hole. Spacer H3 sits over the USB stack; its ring is flush, so the rule area is notched round it too. Not taken: I2, the ring pulled back to R 1.81 (59 % of the solder area; about 22 MPa shear at the rated 0.2 N·m against about 14); I3, a DRC exception.

DRC re-run: the empty board is clean; on a scratch copy, J7 at its CAD position and the plated spacers pass, and the same header anywhere else over the jacks is still flagged. **Unverified:** the tail clipping on the received boards (measure the bottom), and whether the fab will clip (else the builder fits J7). BO-002 is updated.

**Amended again 2026-10-27, at placement (builder's choice J1).** Placing the fixed parts on the board showed the lesson-1 fixing collided with the real footprints: spacer H1's Ø5.3 ring overlapped `J5-2`'s signal pads (and H2 `J5-4`'s) by up to 0.1 mm, and both spacers' Ø5.8 courtyards overlapped `J5-1`'s and `J5-2`/`J5-4`'s. The mount check had measured the spacers against the CAD's connector bodies; the GH footprints' pads run 1.1 mm further inboard than those bodies. The Micro-Fit's housing is also 9.65 mm wide (Molex SD-43650-001), not the placeholder's 7.26.

- **J1: three points in a new triangle.** H1 rear at **(48.5, 9.8)** under the cross rail (counterbore edge R35.95 inside the R36.6 seat); H2 and H3 front at **(61.3, ±9.8)** under the yaw plate, open above until the yaw cartridge is fitted (a Ø5 driver path clears the shell by 4.8 mm; the cartridge's flange then covers them, as it covers the rear screw, so removing PCB-05 means lifting the cartridge). Board-local (3.5, 28.8), (16.3, 28.8), (16.3, 9.2). Screws: one M2 × 16 from a counterbore in the rail top (rear), two M2 × 20 from the yaw plate top (front). **BO-064 becomes 1 × M2 × 16 + 2 × M2 × 20.** The rear corners cannot hold a second spacer: `J5-1`'s 17 mm courtyard and the corner headers' leave 4.3 mm each side for a 5.8 mm courtyard, and the counterbore limit (inside R36.6) keeps the spacer at X ≤ 48.9.
- **`J5-1` slides 2.0 mm toward −Y** (centre Y −2.0); its plug reaches 0.9 mm past the old rear plug reserve, which moves with it. **`J5-7` moves 1.5 mm forward** to fit its real 9.65 mm housing (X 64.8–74.46, inside the −Y plug reserve). **`J5-2`, `J5-4` move 0.225 mm toward −X and `J5-6` 0.225 mm toward +X**, so the GH footprints' courtyards stop touching.
- Not taken: J2, two rear spacers with `J5-1` split into two GH 5 (changes W26 and PCB-09 `J9-3`); J3, the old points with a smaller custom ring and accepted courtyard overlaps (copper 0.1 mm from `J5-2`'s pads).

**CAD:** `PCB05_MOUNT` takes the new points (`rear=1`, one counterbore); `DROID_MOVES` moves the `J5-1`, `J5-2`/`J5-4` and `J5-6` headers, plugs and the rear plug reserve; `DROID_ADDS` widens the `J5-7` header and plug blocks to the real housing. `check_pcb05_mount.py`: 7/7 pass. The bosses fuse into the one frame print (local volumes exact). The three bores are open with 1 mm walls (10.4, 14.4, 14.4 mm of print). Each screw ends 5.6 mm into its spacer; the rear head sits 0.40 mm under the yaw housing, its counterbore edge at R35.95 in the R36.6 seat. The spacers are at least 1.03 mm from every CAD connector (their solder rings 0.55). The board slides in from the front 1 mm low and lifts into place with at least 0.50 mm to every part fitted by then. The driver paths are open from above; the yaw cartridge covers all three later. The first run failed the slide on the CAD's 10 mm `J5-7` block, which met the front −Y boss; the real Micro-Fit is 6.98 mm tall mated (Molex), 1.0 mm under the boss, so the block is cut to that height (`DROID_CUTS`). **Board:** the USB rule areas are re-notched round J7 and spacers H2/H3 (both sit over a USB stack; their plated rings are flush). Placement DRC: no copper, clearance or courtyard violations.

**Lesson:** an envelope check against CAD placeholder bodies is not a footprint check. Fixings and connectors are now checked against the real footprints' pads and courtyards in KiCad as soon as they are placed (added to the playbook's traps).

**Amended again 2026-10-27, at routing (builder's choices L2 and the `J5-1` reorder).** Routing the left half on two layers needed a crossing at each converter (the ADAU7002's BCLK and LRCLK balls are neighbours on one side while both clocks run on to the next chip) and one for every mic feed to the far edge (each converter serves a header on the +Y and on the −Y edge, across the clock bus): about 12–16 hops through the bottom ground plane, slotting it under the clock lines. G1 had been chosen on the WLCSP fan-out alone.

- **L2: four layers**, 1.6 mm: F.Cu parts and signals, **In1.Cu solid GND**, In2.Cu GND, B.Cu signals (still no parts). 35 µm outer, 15.2 µm inner copper, 0.2104 mm prepreg and a 1.065 mm core (the JLCPCB 7628 build). Every crossing becomes a via to B.Cu over an unbroken plane. The fab-neutral rules stand: Lion Circuits' MII service makes 2 and 4 layers with the same 6/6 mil, 0.35 mm drill, 12 mil via-to-trace and 1 oz limits; JLCPCB's and PCBWay's 4-layer limits are looser. Not taken: L1, two layers with the hops; L3, re-pairing the mic lanes by side (removes the feed crossings only, and changes the PCB-06 variant positions and the ALSA map).
- **`J5-1` reorder: 1 +3V3, 2 LRCLK, 3 GND, 4 BCLK, 5 GND, 6 SDO0, 7 SDI1, 8 SDI0, 9 AMP_SD, 10 spare (5V_SENSE).** LRCLK above BCLK, the order both converters' balls and the amplifier's inputs have, so the bus leaves `J5-1` without a crossing; BCLK keeps a ground on each side. SDI1 above SDI0 (set while routing): U2, the nearer converter, takes the upper In2 row, so U1's longer row passes under U2's drop without a crossing. W26 and PCB-09 `J9-3` follow (PCB-09 is not designed yet).

The amplifier corner routed on two layers carries over unchanged. **BOM changed:** BO-002 (4 layers). **Unverified:** each fab's 4-layer price and its DFM on this board.

## D-068

**2026-10-27 · Body / electronics: PCB-10 C3 carrier inputs, mounting, DevKitC and parts (CH-044, CH-045; final v1 CAD) · ACTIVE; `check_pcb10_mount.py` passes; PCB-10 inputs frozen, schematic next**

**Why.** Freezing PCB-10's stage-1 inputs ([PCB-10 README](../../archive/custom-pcbs/04-pcbs/pcb-10-c3-carrier/README.md#inputs)) in the built body CAD found:

- **The two upper M2.5 screws (Z 116) sit under the DevKitC.** Once it is soldered on, no driver reaches them, so the carrier and DevKitC could not go in as one module (`CN-06`).
- **The DevKitC's pin tails land on the printed uprights.** Neither CAD model has header pins; 14 joints stand 4 mm or more proud of the back face, where the uprights bear on it.
- **The CAD DevKitC is a generic board's STEP** (FreeCAD model, rows 25.4 mm apart on a 28.3 mm board). Espressif's v1.1 drawing has rows **22.86 mm** apart on 25.40 mm, USB fronts 8.0 mm past pin 22, and Espressif's own KiCad footprint (`espressif/kicad-libraries`, `ESP32-S3-DevKitC`) agrees. Espressif publishes no 3D model. On v1.1 the RGB LED is on **GPIO38**, not 48, and the 5V header pin is `VCC_5V` after the USB Schottky diodes, so a service USB cable back-feeds `J10-1`.
- **TPS3436CFDBEDDFRQ1 (`BD-10`) cannot be bought**: none in India (element14 India lists no TPS3436), none at LCSC/JLCPCB, out of stock at TI, and 0 at Mouser (Findchips, 2026-10-27). The builder reports DigiKey does not ship to India. **THVD1451** is not on element14 India; JLCPCB stocks only the VSON-8.

**Decision** (builder, 2026-10-27: "do whatever you feel is best"; Espressif's board only; the TPS from the next best source):

- **A. Mounting: two screws and two hooks** (CAD below). The upper screws and their inserts are deleted. Each upright gets a hook over the board's top edge (lip 1.7 mm thick, 0.1 mm off the front face, 1.9 mm engagement; bridge 0.1 mm over the edge, tied into the upper rail) and a relief under both header rows (3 mm deep, from 3.7 below to 1.75 above each row). The module goes in 2 mm low, slides up under the hooks, and the two Z 86 screws fix it. DevKitC pin tails are clipped to 1.5 mm after soldering. **Assembly order:** the module goes on before the compute tray; with the tray in, a driver still has 17 mm of reach to the lower screws (enough for a 1.5 mm L-key's short leg), so service does not need the tray out.
- **B. DevKitC: genuine Espressif ESP32-S3-DevKitC-1-N8, board v1.1, no clones** (CH-045). Bought in India with a GST invoice: Tech Depot ₹2,273.70, Sharvi ₹1,678.45 + GST, Compoindia ₹2,410 + GST. The carrier uses Espressif's footprint, with the drill opened from 0.8 to about 1.0 mm (the pre-soldered 0.64 mm square pins are 0.9 mm across the diagonal; settled at the footprint). The final CAD replaces the generic STEP with a v1.1 model built from Espressif's drawing (board, WROOM-1 module, two USB-C, header plastic, 44 pins), keeping the subsystem's pin columns.
- **C. Watchdog: TPS3436CCCBGDDFRQ1**, the fallback `BD-10` already names (RP-02 board-specs §7), for PCB-10 and PCB-12. Same pinout C and DDF package, so the footprint is unchanged. Timing: 500 ms startup delay, tWC 5 ms, open ratio 4 at `SET[1:0]` = 00 (tWO 15 ms), 200 ms `WDO` assert. Feed window 5.5–18 ms, late fault at most 22 ms after the last edge (was 44), feed every 10 ms: every second 200 Hz hazard cycle. **The first `WDI` edge must come within 500 ms of power-up** (firmware: feed from early boot; `MCU_RDY` still stays low until a healthy loop). Stock 2026-10-27: Mouser 1,710 (595-S3436CCCBGDDFRQ1, US$3.25 each), DigiKey 8,239. **Source: Mouser India** (mouser.in, Mouser Electronics (India) Pvt Ltd, INR). With a GST business invoice Mouser ships DDP and pays the duty; on a standard (card) invoice it ships FCA and duty and GST are collected at delivery. The builder chooses which at the order.
- **D. Base-link transceiver: SOIC-8 footprint** taking either THVD1451DR (`CA-05` lead; Mouser India with the watchdog) or MAX3490EESA+ (element14 India 2518822, same pinout, 12 Mbps; open-input fail-safe only, so its idle-bias resistor footprints are fitted only with it).
- **E. USB back-feed:** a Schottky diode from `J10-1` to the DevKitC 5V pin; the GP2Y stays on the `J10-1` side.
- **F. Defaults adopted:** GPIO map v0.2 (`HALL_OUT` GPIO10, `TCRT_LED_EN` GPIO47, IMU `INT2` not connected, GPIO38 left to the LED); `J10-2` pairs named by direction (`C3TX±`, `C0TX±`) so `W25` is wired 1:1, recorded at PCB-09 and 05-harness §5.2; `J10-8` and `J10-10` orders kept; `MR` pulled up; 10 µF at both ends of the GP2Y feed; `JP_SVC` reachable outside the DevKitC's shadow.
- Not taken: a socketed DevKitC (lifts it into the Pi USB-C plug reserve, 1 mm away); upper screws above the DevKitC (2.45 mm free); a slower India-stocked watchdog (TPS3813, MAX6323: windows of hundreds of ms against `BD-10`'s tens).

**CAD** (`final/v1/cad/makad-v1.step.py`): `PCB10_MOUNT`; `DROID_CUTS` (four reliefs) and `DROID_ADDS` (two lips, two bridges) on `BODY_FRAME_C3_CARRIER_UPRIGHT_1/2`; two new edit kinds, `DROID_REMOVES` (the generic DevKitC STEP, its header blocks and the upper screws) and `DROID_INSERTS` (the v1.1 DevKitC into `C3_CARRIER_PCB10_WITH_DEVKITC`), both strict like the others. **`check_pcb10_mount.py`: 8/8 pass**, including pins 1.38 mm from the uprights through the slide, hooks 0.55 mm from the DevKitC, the slide clear, approach clear to 5.0 mm from the wall (then PCB-08), screws reachable, and the DevKitC 2.95 mm from the frame. Information only: the v1.1 board's USB end now reaches into `C3_DEVKITC_USB_SERVICE_CORRIDOR_KEEP_OUT` (as intended) and touches `HARNESS_HEAD_RISER_LOWER` (0.5 × 0.6 mm), which already crossed the corridor. Re-route the head riser at stage 3. The subsystem source and its checks still have the clone and four screws.

**BOM changed:** CH-044, CH-045. **Unverified:** the received board's revision and bottom-side protrusions; hook strength and print orientation; the 500 ms first-feed on real boot times; Mouser's stock on the order date.

**Amended 2026-10-28 (PCB-10 board set-up): the board grows 6 mm down for a third connector row.** The real connector footprints, placed at the CAD positions on a scratch board, gave 23 courtyard overlaps in KiCad DRC. The CAD's GH rows are 6 mm apart against a 6.6 mm courtyard, and the real Micro-Fit `J10-1` (9.65 × 9.9 mm, Molex SD-43650-001) is larger than its 7.26 mm placeholder and lands on three GH headers.
- **Board 70 × 49.5 mm (Z 76–125.5), notched** over the right DRV8833's terminal block (chassis; X 43.5–50.5, top Z 76.1, 0.11 mm in front of the board plane): the bottom edge steps up to Z 79 over X 42.5–51.
- **Three rows:** A `J10-7`, `J10-3`, `J10-4`, `J10-10`; B `J10-2`, `J10-5`, `J10-6` (with the screws); C `J10-12`, `J10-8`. `J10-1` keeps its right-angle Micro-Fit mating +X and spans B and C, housing Z 78.6–88.26. Positions in the [PCB-10 README](../../archive/custom-pcbs/04-pcbs/pcb-10-c3-carrier/README.md#board-set-up), proved by KiCad DRC.
- **CAD:** `PCB10_GH`, `PCB10_J10_1`, `PCB10_BOARD_GROWTH` in `makad-v1.step.py`: the board and the plug-layer reserve grow (`DROID_ADDS`), the headers, plugs and `J10-1` reserve move (`DROID_MOVES`), and the `J10-1` blocks are replaced by the real housing (`DROID_REMOVES`/`INSERTS`). **`check_pcb10_mount.py`: 9/9 pass**, with the grown board 0.52 mm from the terminal block and `J10-1` 0.7 mm above it.
- **Harness (stage 3):** `J10-8`, `J10-12` and `J10-10` moved, so the `HARNESS_NOSE_J10_8_*` and `HARNESS_REAR_TCRT_J10_10_*` drops need re-routing with the head riser. Mass: about +0.9 g of board, inside the 20 g `C3_CARRIER_PCB10` row's estimate.
- **Lesson:** a CAD connector row is not a footprint check. Place the real footprints at the CAD positions on a scratch board before trusting a placeholder layout, and survey the chassis as well as the body below a board (playbook PCB-10 traps).

**Amended 2026-10-28 (PCB-10 placement): four layers, J10-2 order, GPIO map v0.3.**
- **Four layers** (builder, the recommended option): F.Cu parts and signals, **In1.Cu solid GND**, **In2.Cu +3V3 plane**, B.Cu signals with no parts; 1.6 mm, 35 µm outer and 15.2 µm inner copper, 0.2104 mm prepregs and a 1.065 mm core (PCB-05's build). Why: under the DevKitC the front is full of parts and a fence of 44 header pins splits the board from the three connector rows; on two layers the +3V3 and GND networks (about 40 points) and about 25 crossing signals would not route without long detours and a broken ground return. With the planes every supply pad is one via, and only signals are routed. The fab-neutral rules stand (all three fabs make 4 layers to the same limits, as for PCB-05).
- **`J10-2` reordered** to 1 GND, 2 `C0TX+`, 3 `C0TX−`, 4 `C3TX−`, 5 `C3TX+`, 6 spare: U2's own pin order seen from J2, so the pairs run straight (PCB-09 `J9-2` and 05-harness §5.2 follow).
- **GPIO map v0.3**: the roles of v0.2, with the pins reassigned so each track runs from its DevKitC pin to its connector without crossings (table in the PCB-10 README). Same rules: no strapping or USB pins, analog on ADC1, at least two safe spares (35, 39, 40).

### CAD integration follow-up — 2026-11-01

Replacing PCB-10's placeholder with its released KiCad STEP exposed JP1's two pin tails intersecting upright 1 by 0.5524 mm³; the earlier DevKitC-row reliefs did not cover this header. The builder requested integrating the completed boards and checking the final assembly. Add a local upright relief at world X −8.52…−5.92, Y −61.4…−58.4, Z 89.2…95.8 mm. This uses the existing 3 mm relief depth and covers the header's bounding box plus 0.3 mm and the 2 mm installation drop. The released PCB and mounting datums stay unchanged.

`final/v1/cad/check_pcb10_jp1_relief.py` reproduces the old collision and verifies zero corrected overlap, ≥1.05 mm sampled pin/header clearance, one valid upright solid, 4.6 mm back material, ≥1.92 mm side material and 1.95 mm to the lower screw bore. This is a geometric fit correction, not a strength certification or received-board acceptance. The final CAD source alone carries the cut; subsystem CAD remains unchanged.

## D-069

**2026-10-29 · Body / electronics: PCB-13 charge inlet inputs (BO-015; final v1 CAD) · SUPERSEDED by [D-093](#d-093)**

**Why.** Freezing PCB-13's stage-1 inputs ([PCB-13 README](../../archive/custom-pcbs/04-pcbs/pcb-13-charge-inlet/README.md#inputs)) against the makers' datasheets and the built droid CAD found:

- **The pin relief is narrower than GCT's land pattern.** D-040 cut the relief in the rear-panel inlet pad 9.60 mm wide (`CHARGE_INLET_PIN_RELIEF`, Y ±4.80). GCT's recommended layout (USB4140 drawing A3, 29/08/24) puts the outer shell-stake copper at Y **±4.87**. Probing the real land pattern against the built panel gave 0.005 mm³ of overlap for the copper alone and 0.032 mm³ with a 0.3 mm fillet. So PCB-13 would sit on two solder fillets, not flat on its seat. The inner stakes and the SMT pad row clear in either orientation.
- **J1 is the only part on the −X face**, so a fab-assembled board would be two-sided.
- **The board carries 3 A** (J1's `VBUS` rating; 1.38 A normal), the first to do so.
- **JLCPCB/LCSC cannot supply the actives:** USB4140 0 at JLCPCB, STL6P3LLH6 1, and no genuine TI TVS2200 (clones only). element14 India has the USB4140 (3955430), STUSB4500 (2980889), STL6P3LLH6 (3132757) and ESDA25W (2341655). Mouser India has the TVS2200DRVR.
- **PCB-02's −X face is 3.9 mm from PCB-13's +X face**, over the whole board.

**Decision** (builder, 2026-10-29, gaps 1–5 of the PCB-13 inputs):

1. **Relief 10.60 mm wide** (Y ±5.30), Z 5.60 and depth 1.2 unchanged. That leaves 0.43 mm from the copper to the wall and 4.9 mm of print to the screw pilots.
2. **J1 is hand-soldered by the builder**: the six SMT tails, which reach 0.62 mm past the shell, and the four stakes from the +X side. The fab assembles the +X face only. J1 is left out of the fab's BOM and position file, and the builder buys it.
3. **Copper: 1 oz on two layers, 1.6 mm board.** Power nets are pours ≥ 2 mm wide, with ≥ 4 vias per net between layers (IPC-2221: 1.37 mm for 3 A at ΔT 10 °C). 1.6 mm suits the 1.70 mm stake and keeps the screw engagement ≥ 3.24 mm at +10 %.
4. **NVM test pads on a 2.54 mm grid**, Ø1.0, for P75 pogo pins (Robu, Evelta). This replaces charge-path §3's 1.27 mm grid. The five programming pads (`VBUS`, `GND`, `SCL`, `SDA`, `RESET`) stay on the grid; the five probe pads (`VSNK`, `CC1`, `CC2`, `ATTACH`, `POWER_OK2`) may sit anywhere. The jig is a printed base and pogo plate located on the two M2 holes, drawn after layout (CP-OI-05).
5. **Sourcing:**
   - element14 India: USB4140-GF-0170-C, STUSB4500QTR, STL6P3LLH6, ESDA25W.
   - Mouser India: TVS2200DRVR.
   - All but J1 are consigned to the fab; passives come from fab stock.

**Interface fixed for PCB-02** (recorded in the PCB-02 log):

- `J2-8` pin 1 `VSNK`, pin 2 `GND`, as in 05-harness §5. PCB-13's pads are P1 `VSNK`, P2 `GND`.
- `VSNK` is 9 or 15 V, 20 V on a blank NVM, 28.35 V at most in a surge.
- 1.38 A normal, 3 A design.
- PCB-02 carries no parts and no through-hole tails over 1.0 mm on its −X face over PCB-13's area (world Y −14…14, Z 56.5…71.5).

**Datasheets** (CP-OI-03 closed): the ESDA25W (ESDAxxxWx Rev 2) and STL6P3LLH6 (DS9257 Rev 4), read from mirrors of ST's PDFs, confirm charge-path §3; their labels are now `D`. The TVS2200's clamp is 28.35 V at most at 125 °C after a 35 A surge from VRWM, against the 28 V in charge-path §5.3. Only a hot-part surge reaches the STUSB4500's 28 V `VDD` rating, as before.

**CAD changed** (`final/v1/cad/makad-v1.step.py` only; the body source keeps the 9.60 relief and the droid edit supersedes it):

- `PCB13_RELIEF` = X −56.3…−55.0, Y ±5.3, Z 61.2…66.8.
- The `DROID_CUTS` entry on `REAR_SERVICE_PANEL_OCTAGONAL`.

**Checks:**

- New `final/v1/cad/check_pcb13_relief.py` (about 10 s): **13/13 PASS**.
  - The panel stays one solid.
  - Exactly the two 0.5 mm strips are removed (6.720 mm³).
  - The land pattern and 0.3 mm fillets are clear with the SMT pads toward +Z and toward −Z.
  - Relief wall to copper 0.430 mm.
  - The board still seats (0.000 mm) with no overlap.
  - 4.90 mm of print to the screw pilots.
- **Planted:** the same probes against the panel without the cut catch the old relief (0.0104 mm³, both orientations).
- `check_charge_inlet.py` is unaffected: it builds the body source, and the cut only removes print beside the relief.

**BOM changed:** BO-015's supplier and procurement fields name the sources above, with J1 bought and hand-fitted by the builder.

**Open:**

- PCB-13 schematic and layout (CP-OI-01).
- Project footprints for J1 (from GCT's drawing) and Q1 (ST Fig. 16).
- NVM image, jig and read-back (CP-OI-05).
- The BQ25798 and Würth inductor sourcing for PCB-02 (CP-OI-04 stays open for them).
- Full `makad-v1.step` rebuild after the next droid change.

**Amended 2026-10-29 (PCB-13 schematic): R1 is a 1 kΩ 0805 anti-surge resistor (Panasonic ERJ-P06J102V, 0.5 W), not a 0603.** It drops the whole `VBUS_VS_DISCH` discharge: 20 mA at 20 V is 0.4 W, four times a standard 0603's rating. charge-path §3 checked only the pin's 50 mA limit. Schematic: ERC 0/0, and all 18 nets match §3 ([PCB-13 README](../../archive/custom-pcbs/04-pcbs/pcb-13-charge-inlet/README.md#schematic)).

**Amended 2026-10-29 (PCB-13 `W16` strain relief, builder: the recommended option).** `W16` is lap-soldered to two SMD pads (J2) and held by a bead of neutral-cure silicone over the joints and 5 mm of insulation. D-040's tie through two slots is dropped: its strap would cross PCB-13's −X face, which sits flat on the printed pad, and the slots would leave thin webs at the board's +Y edge. No CAD change: the bead stays inside the `W16` reserve, 0.4 mm short of PCB-02.

**Amended 2026-10-29 (PCB-13 placement, builder: the recommended options).** U1's 4.75 mm pad span left no room for exit tracks from its corner pins, so:

- **ADDR0, ADDR1 and RESET are tied straight to GND** at the QFN, and R5–R7 are deleted. ST says to ground them with no MCU; the address stays 0x28, and NVM programming over I²C does not need RESET.
- **TP5 (RESET), TP6 (`VSNK`), TP7 and TP8 (CC) are deleted.** `VSNK` is probed on J2's lap pad, and CC on D2's leads or with an inline PD tester. The programming block is TP1–TP4 (`VBUS`, `GND`, SCL, SDA) on the 2.54 mm grid.
- **D2's two identical inputs are swapped** (1 CC2, 2 CC1), and **J2 is turned 180°**. Neither changes the circuit or the `J2-8` pin order.

Layout: DRC 0 errors, 0 unconnected, parity clean ([PCB-13 README](../../archive/custom-pcbs/04-pcbs/pcb-13-charge-inlet/README.md#layout)).

## D-070

**2026-10-29 · Chassis / wheels: print fixes (CH-004, CH-005, CH-056, CH-058; J03, J14; final v1 CAD) · ACTIVE; `check_wheel_print.py` 29/29; physical fits open**

**Why.** Walking the wheel's assembly and print steps against the CAD before the chassis STL export ([wheels page](../04-print/01-chassis/wheels/README.md#6-gaps-found-on-2026-10-29-and-their-fixes)) found:

- **The rim's print orientation leaves a fit face on supports.** The wheel README said "outer face down". That way, the ring-seat face, which holds the six insert holes, floats 3 mm above the bed (1,137 mm²), and the lip's tyre face is a bare 2 mm ledge 22 mm up.
- **The hub cap can't print without supports on its visible face.** Face down, its outer ring is 1 mm above the bed (364 mm²). Underside down, the two pegs (1.5 mm) and the screw column (0.4 mm) stand out below it.
- **The tyre fit is only in the README.** The Ø73.6 bore and 19.3 mm width were print notes; the CAD is line-to-line. Applying them in the slicer would change geometry outside the CAD ([04-print rule 2](../04-print/README.md#rules)).
- **The "handed" tyres are one part.** D-009 assumed the right wheel is the left one turned round, so identical tyres would lead backward. But the tyre is symmetric about its mid-plane. The right tyre in the CAD is the left one moved across, unturned (0.000 mm³ difference), and `tyre("R")` is `tyre("L")` turned over. Both lead forward on the robot; the CAD was right, the wording wasn't.
- **Nothing locks the three wheel screws.** The heads clamp on PETG, which creeps, with 2 mm of thread in the stub flange.

**Decision** (builder, 2026-10-29: "make b and c in cad … do the doc changes"):

1. **Hub-cap pegs onto the hub** (`DROID_ADDS`/`DROID_CUTS`, `WHEEL_PEGS`):
   - Each Ø2.1 × 1.8 hub hole is filled and carries a Ø1.8 × 1.5 peg at R12.2, 30° and 210°.
   - The cap gets the Ø2.1 × 1.8 holes. Each sits in a Ø3.7 boss up to the recess roof, because a bare hole broke 0.05 mm into the R11.2 screw-head recess.
   - The cap's centre column is trimmed flush at its underside; it stood 0.4 mm into the hub bore.
   - The fit is unchanged: 0.15 mm radial, 0.3 mm at the tip.
   - The cap prints underside down with no supports. The recess roof bridges 6.7 mm.
2. **Tyre print state** (`WHEEL_TYRE_PRINT`, `wheel_tyre_print()`, `PRINT_STATES`):
   - The tyre is built from the wheel source with a Ø73.6 bore and 19.3 width: a 0.54 % stretch onto the Ø74 seat and a 0.3 mm squeeze by the ring, which stops on the rim.
   - The droid assembly keeps the fitted state. The STL export uses `PRINT_STATES` for the tyre labels.
3. **Rim prints lip side down.** Only the spoke backs (1,188 mm²) and the hub web's underside (766 mm²) need support. The web face carries the stub flange, so it gets a PLA support interface or a flatness check.
4. **One STL per wheel part.** The rim, clamp ring, hub cap and tyre each serve both sides. The tyre's fitting rule is "the chevron V at the top points forward", checked on each wheel. There is no face mark, because the same face goes outboard on one side and inboard on the other. D-009's "one left and one right, not interchangeable" is withdrawn; its CAD stays.
5. **Loctite 222 on the three wheel screws (CH-056)**, re-checked after the first runs.

**CAD:** `makad-v1.step` rebuilt with this change (2026-10-30, 5 min). `makad-v1.step.py` gains `WHEEL_PEGS`, `wheel_peg_edits()` (two rim adds, three cap cuts and two cap adds per side), `WHEEL_TYRE_PRINT`, `wheel_tyre_print()` and `PRINT_STATES`. The wheel source (`01-chassis/v1/cad/wheel/wheel_model.py`) is unchanged, so `check_wheel.py` still describes the subsystem wheel.

**Checks:** [`final/v1/cad/check_wheel_print.py`](final/v1/cad/check_wheel_print.py) passes 29/29 on the chassis tree with the droid edits:

- Cap underside flat at y 12.000. The old pegs and the column stub are gone. The holes are open, roofed and walled 0.80 mm.
- The hub holes are filled and the pegs stand on the face.
- The cap is clear of the rim, the wheel screws, the cap screw and the stub.
- The print-orientation overhangs are only the faces listed above.
- One print serves both sides for all four parts (0.000 mm³).
- Tyre print state: Ø73.60, 19.30 wide, no rib overlap. The assembled tyres are unchanged.
- **Planted:** the unedited subsystem cap fails the flat-underside test (it reaches y 10.5).

**Docs:** the [wheels page](../04-print/01-chassis/wheels/README.md) holds the parts, printing, joints, assembly, service and the gap table. Corrected to match:

- The [wheel README](01-chassis/v1/cad/wheel/README.md) print notes and tyre wording.
- J14 in the [joint register](01-chassis/v1/joint-register.md): 6 inserts per wheel, not 12.
- [axle-stack.md](01-chassis/v1/research/axle-stack.md): Loctite on the wheel screws, and the cap comes off before the wheel.
- The chassis [BOM](../../archive/build-records/chassis/BOM.md), `BOM.csv` rows CH-005, CH-056 and CH-058, and the [chassis print parts](../04-print/01-chassis/README.md).

**BOM changed:** CH-005 is one part printed twice (was one left, one right), with the print state. CH-058's pegs are now on the hub (CH-004). CH-056 gets Loctite 222 (CH-057).

**Open:**

- The fitted tyre's OD is about 84.4 (the stretch moves the tread out about 0.2 mm). That's an estimate, folded into the open loaded-radius measurement.
- The CH-049 insert: the ordered OnlyScrews M3 × 4 slant-knurled insert is listed at OD 4.4 (0.2 mm bite in Ø4.0, 0.8 mm left under the seat, under a rib). Measure one on arrival.
- First-print fits: tyre on and clamped, the pegs, the web's flatness and runout.

## D-071

**2026-10-30 · Chassis / axle stack: assembly fixes (CH-001, CH-012, CH-051, CH-089; J01, J02, J03; final v1 CAD) · ACTIVE; `check_axle_stack.py` 21/21; stub drawing and physical proof open**

**Why.** Checking every step of the D-007 assembly against the CAD, with keys modelled across their corners ([axle page](../04-print/01-chassis/axle/README.md#6-gaps-found-on-2026-10-30-and-their-fixes)), found:

- **The housing screws can't be reached with the stub in.** The four M3 × 18 sit at R12. The stub's Ø24 flange (R12) sits 1.6 mm in front of their heads and covers half of each socket: a straight 2 mm key hits it (4.1 mm³), and a ball-end key would need about 30°. The screws clamp the cap, so they can only go in with the stub already in the housing. The documented order (§5 step 4) could not be done.
- **The motor face screws can't be reached once the bearings and stub are in.** At R8.5 the key path is crossed by both 688 ZZ outer rings (R8, 0.65 mm into the key) and by the flange. D-007's "motor floats, face screws tightened last" (§5 step 6, J01) was impossible.
- **The set-screw key rubs the plate hub** by 0.07 mm (0.34 mm³).
- **No print orientation was recorded** for the housing or carrier. The housing printed outboard face down puts the bearing shoulder (75 mm²) on supports.
- **axle-stack.md still planned bore coupons**, which [04-print rule 5](../04-print/README.md#rules) replaces with the real parts as the test.

**Decision** (builder, 2026-10-30: "fix everything and commit properly"; option B1 of the review):

1. **Stub flange Ø24 → Ø21** (`DROID_CUTS` on `WHEEL_[LR]_STUB_SHAFT_8MM`). A straight 2 mm key clears it by 0.345 mm at the housing screws. 1.0 mm of steel stays outside the wheel-screw threads (M3 at R8). The wheel web's clamp face on the flange becomes R5–10.5. The stub has no drawing or quote yet, so this costs nothing.
2. **Motor alignment with a printed plug** (CH-089, `axle_alignment_plug()`, listed in `PRINT_TOOLS`):
   - A Ø15.8 body in the bearing seat and a Ø12.2 nose in the housing's inboard cavity, with a Ø4.05 bore that takes 6.9 mm of the motor shaft.
   - Notches outside R7.2 at the two face-screw key paths.
   - Housing, plug and cap go on, and the face screws are tightened through the cap key holes, housing slots and notches. The housing then comes off for the cartridge.
   - The cap holds the plug in, with 0.2 mm axial play.
   - This keeps D-007's intent: the motor is fixed only once its shaft is on the bearing axis.
3. **Housing screw holes Ø3.4 → Ø3.2** (`DROID_ADDS`), 0.1 mm radial on the M3 shank. The housing refits to within about 0.1 mm of where the motor was aligned to it.
4. **Set-screw key notch** in the carrier hub over the set screw, 3 × 0.5 mm (`DROID_CUTS`).
5. **Print orientations:**
   - Housing: inboard face down, no overhangs.
   - Carrier: outboard plate face down, supports only under the square plate's corners (260 mm², 2.5 mm up).
   - Plug: on its outboard end, no overhangs.
6. **No bore coupons.** The first housing is tried with the real bearings, and the seat is corrected with the slicer's XY hole compensation. This replaces axle-stack §8 item 2 and §9 gate 2's coupon series.

Option B2, locating the motor by a close-fit plate pilot and tightening the face screws first, was not taken. It reintroduces the over-constraint D-007 removed.

**CAD:** `makad-v1.step.py` gains `AXLE_FIX`, `_axle_cyl()`, `axle_edits()` (per side: one stub cut, one carrier cut, four housing adds), `axle_alignment_plug()` and `PRINT_TOOLS`. A new view, [`axle-alignment.step.py`](final/v1/cad/axle-alignment.step.py), shows the left side at the alignment step beside the finished stack. The chassis source is unchanged; its `_check_wheel_interface()` still holds the subsystem flange at R12, and the droid overrides it. `makad-v1.step` was rebuilt with this change.

**Checks:** [`final/v1/cad/check_axle_stack.py`](final/v1/cad/check_axle_stack.py) passes 21/21, both sides:

- Flange Ø21.
- All four housing screws reachable with a straight key with the stub in.
- Ø3.2 holes over the full housing.
- Set-screw key clear.
- The plug clear of every part present when it's used, with its fits.
- Both face-screw keys clear through the plug, and blocked by the bearings and stub without it.
- Housing and plug print with no overhangs.
- **Planted:** the Ø24 flange blocks every housing-screw key (4.126 mm³), and the unedited carrier blocks the set-screw key (0.338 mm³).

**Docs:**

- The [axle page](../04-print/01-chassis/axle/README.md): parts, printing, how it works, the full assembly and service sequence, gaps and order list.
- Corrected: [axle-stack.md](01-chassis/v1/research/axle-stack.md) §3, §5, §6, §8 and §9; J01, J02 and J03 in the [joint register](01-chassis/v1/joint-register.md); the chassis [BOM](../../archive/build-records/chassis/BOM.md); `BOM.csv` rows CH-001, CH-012, CH-051 and the new CH-089; and the [chassis print parts](../04-print/01-chassis/README.md).

**BOM changed:**

- CH-012: flange Ø21.
- CH-051: Ø3.2 holes, printed inboard face down, no coupons.
- CH-001: the carriers' set-screw notch and print orientation.
- New **CH-089**: the axle alignment plug, a printed tool.

**Open:**

- **The stub drawing**, then a quote. This is the critical path.
- The DXF for the aluminium caps (CH-052).
- Ordering the bearings and motors.
- The physical gates in axle-stack §9: the 100 N bearing pull test, the J04 carrier fit, the axle rig, and powered acceptance including no-load current after the face screws are tightened.

**Amended 2026-10-30 (builder: "so do the f and g"): fabrication files, and the outward retention closed by calculation.**

- **F, fabrication files:** generated from the final droid geometry into `final/v1/fab/` by [`export_axle_fab.py`](final/v1/cad/export_axle_fab.py) and [`stub_drawing.py`](final/v1/cad/stub_drawing.py).
  - The stub: [`CH-012_stub_drawing.pdf`](final/v1/fab/CH-012_stub_drawing.pdf) (rev A, A3 2:1) and `CH-012_stub.step`.
    - The sheet carries Ø8 k5 (8.001/8.007), Ø10 g6 (9.986/9.995) and the Ø4.05 H8 bore (4.050/4.068), all turned in one setup and concentric within 0.02.
    - The shoulder and flange faces are square to the axis within 0.02, and the shoulder corner is sharp or undercut (≤ R0.15).
    - Threads: the radial M3 through one wall only, 3 × M3 on Ø16 PCD, and the spigot end M3 8 deep.
    - Material EN8 or C45, quantity 3, ISO 2768-m.
  - The cap: `CH-052_cap.dxf` (eight circles, mm) and `CH-052_cap.step`, in 1.2 mm 5052-H32 or 6061-T6.
  - Placing orders and getting quotes is the builder's ([axle page §7](../04-print/01-chassis/axle/README.md#7-to-order-or-make)).
- **G, outward retention:** the [Loctite 641 TDS](https://datasheets.tdx.henkel.com/LOCTITE-641-en_GL.pdf) gives ≥ 6.5 N/mm² on steel (ISO 10123, 24 h at 22 °C).
  - Two inner rings (251 mm²) hold ≥ 1,630 N. One ring at half strength holds about 410 N, about 4× the 100 N design load, without counting the k5 friction.
  - The cap: about 35 MPa bending at 100 N, against ≥ 160 MPa yield (about 4.5×), a rough screen.
  - No load for 24 h at about 22 °C after pressing.
  - G is closed by calculation. The bench pull test (10.2 kg hung from the spigot, < 0.10 mm movement; [axle page §9](../04-print/01-chassis/axle/README.md#9-outward-retention-of-the-bearings-gap-g)) checks workmanship when the parts arrive. The DIN 6799 clip stays the fallback.

## D-072

**2026-10-30 · Chassis / axle stack: motor-to-axle follow-up (CH-053, CH-055, CH-089; J01, J02, J03; final v1 CAD) · ACTIVE; `check_axle_stack.py` 27/27; set-screw reversals open on the rig**

**Why.** A second pass over the motor assembly after D-071, checked against the source, the docs and a clearance probe on the chassis tree, found gaps D-071 left open. The builder (2026-10-30): "fix all the gaps, so do it properly, and commit step by step". Each gap is fixed in its own commit and recorded here as it lands.

**1. Housing screws M3 × 18 → M3 × 16 (CH-053).**

- The M3 × 18 tip sat at |Y| 69.71. The plate's blind tip hole ends at 69.51, leaving 0.51 mm of plastic over the gearbox face (69.0); the screws sit at R12, over the R12.5 gearbox face.
- ISO 7380's length tolerance on 18 mm is ±0.35 (js15), the 1.2 mm cap can be 0.08 thin, and plastic pushed down when the insert is melted in collects below it. A long screw could bottom out before its head clamped the cap, so it would feel tight with the bearings unclamped, and could push the skin onto the gearbox.
- M3 × 16 puts the tip at 71.71: 2.20 mm above the hole bottom against a 0.93 mm stack, and 2.29 mm in the 4 mm insert (1.94 mm with the screw at its short limit, against 1.5 mm minimum). The load is about 21 N per screw (axle-stack.md §4).
- Source: the [OnlyScrews M3 × 16 SS304 button head](https://onlyscrews.in/products/hex-allen-button-head-m3-x-16-screw-pack-of-20), the same shop and family as the M3 × 6 (CH-030, CH-056). The listing was live on 2026-10-30; ISO 7380 head dimensions are checked on the sample. This drops the UAVstore M3 × 18 lead.
- CAD: `makad-v1.step.py` gains `AXLE_FIX["cap_screw"]` and `axle_cap_screws()`: `DROID_REMOVES` drops `AXLE_CAP_SCREW_M3X18_[LR]_[1-4]`, and `DROID_INSERTS` puts `AXLE_CAP_SCREW_M3X16_[LR]_[1-4]` into `AXLE_HOUSING_HARDWARE_[LR]`. The chassis source is unchanged. The blind tip hole stays as it is, 2.2 mm below the new tip. Mass: −0.9 g for the eight screws, not re-totalled in the hand-kept mass rows.
- Check: `check_axle_stack.py` §8, both sides, with the M3 × 18 planted (0.20 mm above the hole bottom, inside the 0.93 mm stack).

**BOM changed:** CH-053 is ISO 7380 M3 × 16 (8), OnlyScrews.

**2. The motor alignment gets an error budget (CH-089; J01).**

- D-071 aligned the motor with the plug, then refitted the housing. Neither error was budgeted: the plug body (Ø15.8) sat 0.10 mm radial in the Ø16 seat plus 0.025 on the shaft, and the Ø3.2 holes let the housing refit within about 0.1 mm. The stub bore has only 0.025–0.034 mm radial play on the shaft (Ø4.05 H8 on Ø4), so up to about 0.2 mm would have gone into the gearbox shaft or its bushing, which D-007 set out to avoid.
- **Budget: 0.05 mm radial**, the stub bore's own play, which the set screw already pushes the shaft across when it is tightened.
- **The plug body goes Ø15.8 → Ø15.96**, a close sliding fit. It is printed after the housing seat has been tuned to the real bearings, with the same settings, and must slide in with no rock you can feel; the bore is drilled Ø4.0 by hand. Its error is then 0.020 + 0.025 = 0.045 mm.
- **The housing takes up its own refit error.** At the refit its screws stay finger-tight while the set screw is tightened and the stub is turned (or the motor run briefly at about 3 V); then they are tightened diagonally in two passes, checking that the stub turns as freely as before. The housing's 0.11 mm hole float covers its refit error; in the worst case (the housing sat at the edge of its float at the alignment step) the plug's own error is what remains, hence the budget on it.
- CAD: `AXLE_FIX["plug_body"]` R7.9 → R7.98 and a new `ALIGN_BUDGET` in `makad-v1.step.py`. Check: `check_axle_stack.py` §9, with the D-071 plug planted (0.125 mm).
- The axle rig (axle-stack.md §6 hold 8: drag, current and runout before and after tightening) remains the physical proof.

**BOM changed:** CH-089 body Ø15.96, printed after the seat is tuned.

**3. Tightening torques, the run-in check, the set screw and the motor's rear (J01, J02, J03; no CAD change).**

- **No axle screw had a torque.** Most clamp printed PETG, which creeps if over-tightened, and the face screws can't be reached once the housing is on, so a relaxed clamp would go unseen until the motor shifted. The [axle page §4](../04-print/01-chassis/axle/README.md#4-assembly-one-side) now sets them (K ≈ 0.2):
  - Motor face screws (CH-030), wheel screws (CH-056) and J04 screws (CH-060): **0.3 N·m**, about 500 N each, 33 MPa under an M3 button head on PETG (yield ~50 MPa). Relaxed to half, the face clamp holds about 3× the 0.4 N·m reaction torque and each wheel screw about 4× its 17 N.
  - Housing screws (CH-053): **0.4 N·m**, head on the aluminium cap; the limit is the insert turning.
  - Set screw (CH-055): **0.6 N·m**, about 1 kN on the flat, 3× the 300 N design load and well under the ~3 kN that strips 2 mm of steel thread.
  - Hub-cap screw (CH-059): **0.2 N·m**.
  - A torque screwdriver covering 0.2–0.6 N·m joins the tools.
- **One check of the face screws after the run-in** (axle page §4E): wheel off, set screw loose, housing off, face screws checked at 0.3 N·m, refit by steps 12–16. Re-tightening a screw in place doesn't move the motor, so the plug is needed only if a screw was found loose.
- **The set screw** (one cup point on the D-flat, 2 mm of thread) stays as designed: 0.6 N·m, Loctite 222 (Henkel's grade for set screws) and a painted witness mark. The axle rig's 200 reversals (axle-stack.md §9 gate 7) remain the proof; this gap stays open until then.
- **The motor's rear is unsupported** (the clearance probe: the cheeks 1 mm off the gearbox, the J04 heads 1.5 mm, nothing below). Closed by calculation: 110 g with its centre 28.8 mm behind the face (mass register Y 40.2, face 69), at 5 g, is 0.16 N·m. The face screws sit on the motor's horizontal centreline, so the clamp resists it about the gearbox edge on a 12.5 mm lever: 12.5 N against 500 N of preload relaxed to half (40×), and 5.4 N of shear against 150 N of friction (28×). No support is added; the torque and the run-in check keep the clamp. **Changed by [D-159](#d-159) (2026-12-31): foam cushions added; the run-in check can't be done on a side whose stub is glued.**

**4. The encoder plug's direction joins the motor assumptions (axle-stack.md §7; PCB-04).**

- The CAD assumes the 6-pin header on the face-hole line, plug pointing −X (`MOTOR_CONNECTOR_X`), and the cable reserve and harness follow it. That was on the motor sheet (B6) but not in axle-stack.md §7, the list of what to re-check when the motor arrives. Two face holes let the motor sit only at 0° or 180°.
- Checked on the chassis and body trees (2026-10-30), plug moved to each direction about the axle:
  - −X (as drawn): 3.0 mm to the rear module. +X (header 180° off): 3.0 mm to the front module, the battery-tub hatch and the IMU screw; the cable reserve and harness move forward.
  - Down (−Z): nothing within 5 mm. Up (+Z): the plug meets PCB-04's underside at Z 63, so a header at 90° to the holes means mounting the motor plug-down.
  - Any other angle would need the face holes turned, which puts a face-screw key slot on the set-screw slot at +Z: a new decision.
- The 27 mm gearbox (the drawing gives 19–27) was checked in the same pass: both rears end at |Y| 2, 4 mm apart, 6.9 mm from the IMU board, the plug still 3.0 mm from the rear module. Nothing to change; §7's row said "adjust the carrier", but the carrier holds only the face.
- **PCB-04 underside keep-out.** The cable reserves (`MOTOR_[LR]_PIGTAIL_RESERVE`, Z 56.5–62.5) sit 0.5 mm under PCB-04 (underside Z 63.0). PCB-04 isn't designed yet; its README now carries the keep-out: no THT tails or bottom-side parts over those areas, or raise the board.
- Docs: axle-stack.md §7 (two rows), the motor sheet's B6, the axle page §6 and order list, and the [PCB-04 README](../../archive/custom-pcbs/04-pcbs/pcb-04-branch-converters/README.md).


## D-073

**2026-10-31 · Body / electronics: PCB-09 header-audit dispositions (CH-084; CA-06; D-042 / D-067) · ACTIVE for design inputs; CR-02 OPEN pending boot/overlay and fan-current checks**

**Decision.** The builder selected “Use all three recommendations” after reviewing the [PCB-09 header audit](../../archive/custom-pcbs/04-pcbs/pcb-09-c0-link-adapter/README.md#pi-5-header-audit--2026-10-31):

1. **Preserve I²C1 access** on PCB-09 with labelled **SDA, SCL and GND service pads**. Header pin 3 / GPIO2 goes to SDA, pin 5 / GPIO3 to SCL. Add no pull-ups: the Pi already has fixed ones. CA-06's housekeeping reservation remains; no attached v1 consumer, connector or bus harness is selected by this decision.
2. **Fit 4.7 kΩ pull-ups on both UART TX lines**, GPIO14 / header pin 8 (head) and GPIO4 / header pin 7 (base), to the same Pi 3V3 rail powering the two transceivers. The head TX defaults pulled down, which an always-enabled THVD1451 forwards as a UART break; the base TX otherwise relies on a weak internal pull-up. Verify worst-case Pi-specific bias and startup waveform before release. Pull-ups do not suppress actively transmitted console text.
3. **Retain GPIO24 / header pin 18 as FAN_EN**, with D-042's 100 Ω series gate resistor and **100 kΩ gate-to-source pull-down**. GPIO24's reset pull-down agrees with off. The 100 kΩ resistor does not overpower an internal pull-up; firmware and overlays must not enable one or take this pin for another function. Keep the flyback diode, local bypass and D-043's actual 3010 fan as the design basis. **CR-02 remains OPEN until the remaining boot/overlay and fan-current checks pass.**

**Why.** PCB-09 covers the whole Pi header, so reserved buses need deliberate access. The official header map and RP1 function table show no collision among the two UARTs, audio and GPIO24, but pin allocation alone does not establish safe behaviour from power-on. GPIO23 must stay a plain AMP_SD output and GPIO24 a fan output when the custom audio pin group adds GPIO22 for the second capture lane.

**Scope.** These choices establish PCB-09's allocation baseline v0.2 and circuit requirements. They do not claim that a schematic, layout or physical board implements them. CR-01 remains accepted under D-067. RP-02 remains read-only. J9-3.10 remains an isolated test pad with no Pi GPIO connection; any future sense input still needs CR-03.

**Docs changed:** PCB-09 README (40-row allocation map, findings and log), the PCB register and workflow tracker, and D-042's CR-02 cross-reference. No BOM procurement status or CAD geometry changed.

**Open / next:** measure the CAD envelope and check socket orientation/physical numbering, then carry these inputs into the schematic. Before audit/release closure, compile and inspect the audio overlay on the exact target device tree; verify console/getty configuration and pin ownership; scope TX, AMP_SD and FAN_EN through cold boot, reboot and halt; measure the selected fan's running/start/stall current and compute-rail margin; verify bias, switch ratings and rail sequencing. D-042/D-043's thermal and noise bench gates remain open.


**2026-10-31 follow-up evidence (no new envelope decision):** the [PCB-09 mechanical input survey](../../archive/custom-pcbs/04-pcbs/pcb-09-c0-link-adapter/README.md#mechanical-inputs-and-socket-orientation--2026-10-31) found that 16 stock socket pads extend past the 4.6 mm strip, the head IC overlaps socket copper, the GH rows' courtyards overlap by 0.1 mm, and the base-IC placeholder occupies the fan-header reserve. A proposed strip edge at world Y 22.4 (was 20.9) passes the 0.3 mm pad-edge screen and has no static body/chassis clash; builder decision is pending. The selected socket/installed height, real-footprint packing, support and assembly checks remain open. The survey changed no robot geometry and does not close CR-02.


## D-074

**2026-10-31 · Body / electronics: PCB-09 strip widened for the complete Pi socket land pattern (CH-084; final v1 CAD) · ACTIVE; socket pad-edge and static-core checks pass; remaining mechanical inputs OPEN**

**Decision.** The builder approved the recommended strip extension after the mechanical input survey: move only PCB-09's strip +Y edge from world **Y 20.9 to 22.4 mm**, a width change **4.6 → 6.1 mm**, over X −4.7…36.0. Keep board Z 106.4…108.0, the bridge and the wide connector area unchanged.

**Why.** With the stock 1.7 mm socket pads aligned to the actual Pi header, outer-row pads 2, 4, …, 32 reached Y 21.451690, outside the old edge. The fab-neutral 0.3 mm copper-edge clearance requires at least Y 21.751690. The selected 22.4 edge supports all 40 pads and preserves space around the nominal socket body.

**CAD.** A `DROID_ADDS` entry unions X −4.7…36.0, Y 20.9…22.4, Z 106.4…108.0 into `C0_LINK_ADAPTER_PCB09_BOARD` in `final/v1/cad/makad-v1.step.py`. No subsystem or historical RP source changes. Added core volume **97.68 mm³**, final core **1,299.344 mm³**, one solid; unchanged thickness 1.6 mm and overall bounding box.

**Checks.** `check_pcb09_inputs.py` applies the current droid edits to body/chassis and verifies all 40 numbered socket positions, full pad envelopes with 0.3 mm edge margin, added volume and one-solid core, and zero static core intersections with external body/chassis solids or reserves. The original outline is planted as a failing case (the same 16 pads); a wrong row reflection fails on 20 pins. Measurements are in [mechanical-audit.json](../../archive/custom-pcbs/04-pcbs/pcb-09-c0-link-adapter/mechanical-audit.json). The focused `pcb09-inputs.step.py` review model shows the updated core, the vendor Pi header, numbered land markers and an orange highlight over the addition; it is not a KiCad layout or drilled PCB.

**Open.** This fixes ME-01 only. The head SOIC/socket copper conflict, GH courtyard overlap, base-IC/fan-header conflict, exact socket MPN/mating height, retention and populated-board/harness/assembly checks remain ME-02…07 in the [PCB-09 README](../../archive/custom-pcbs/04-pcbs/pcb-09-c0-link-adapter/README.md#mechanical-inputs-and-socket-orientation--2026-10-31). CR-02 remains OPEN. Recheck final copper and courtyards using the selected parts' real footprints; no schematic, fabrication release, purchase or commit is implied.

**Focused artifact verification:** CAD inspection reports 43 occurrences and zero validity failures; the core face area is 812.09 mm² and the measured distance between its Z faces is 1.600 mm. The [top snapshot](../../archive/custom-pcbs/final-cad/snapshots/pcb09-strip-d074-top.png) was rendered and visually checked: both pad rows sit inside the extended strip; the orange overlay identifies the addition and red marks pin 1. The whole-robot STEP was not regenerated.


**KiCad implementation follow-up (2026-10-31 session):** the actual [PCB-09 Nightly project](../../archive/custom-pcbs/04-pcbs/pcb-09-c0-link-adapter/README.md#schematic) now contains the D-073 review circuit and D-074 outline. Created through the Nightly project manager, circuit transferred with GUI F8, footprints/outline placed through KiPy, socket-only B-side rule proved with a planted scratch component, and native library refresh used to clear post-flip warnings. ERC 0 errors / 0 warnings; placement DRC 0 violations and 0 schematic-parity issues, **67 unrouted**. Numbered socket positions and 111 exported circuit pins checked. D1 candidate is package-matched 1N5819HW/SOD-123. This records implementation work, not a release: socket installed height, retention, populated fit, component sourcing/ratings, head far-end contract and CR-02 evidence remain open.

## D-075

**2026-10-30 · Chassis / frame print review: insert and screw pilots, coupons, hatch (CH-001, CH-011, CH-039, CH-061, CH-077, CH-080; J04, J11A, J15A, J15B; final v1 CAD) · ACTIVE; `check_frame_print.py` 29/29; module orientation and physical proof open**

**Why.** Laying out the frame for the print review ([frame page](../04-print/01-chassis/frame/README.md)) found:

- **The M3 × 6 frame inserts barely grip.** The 8 J04 rail-end and 4 J11A boss pilots are Ø4.3 (D-030) for the OnlyScrews insert in hand, OD 4.4: 0.05 mm of knurl a side. The rims, motor plates, pod seat and keel use Ø4.0 for the same OD. The J04 pilots were also only 0.1 mm deeper than the 6 mm insert, leaving nowhere for the plastic it pushes ahead.
- **The M2.5 × 4 driver-post inserts (CH-080) sit in Ø3.9, their own listed OD:** no bite at all.
- **The IMU's M2 × 5 thread-forming screws (CH-039) had no pilot** in the deck, while the BOM spoke of a "current Ø1.6 pilot".
- **D-033 still asked for junction and insert coupons**, which [04-print rule 5](../04-print/README.md#rules) replaces with the real parts as the test (as D-071 did for the axle).
- **The 1.5 mm hatch carries the strapped pack** on four screws through 1.5 mm of PETG; its strength had not been looked at.

**Decision** (builder, 2026-10-30: address the frame issues before the orientation review):

1. **Pilots** (droid edits, `FRAME_FIX` and `frame_pilot_edits()` in `makad-v1.step.py`; the chassis source is unchanged):
   - J04 rail ends, 8: **Ø4.3 → Ø4.0**, and **7.0 mm deep** (was 6.1 plus a Ø3.4 tip relief): the 6 mm insert plus 1 mm. A ring fills the old pilot; a Ø4.0 cut runs on to the new bottom.
   - J11A tub bosses, 4: **Ø4.3 → Ø4.0**, depth unchanged (6.5 mm for the 6 mm insert; the boss wall grows from 1.35 to 1.5 mm).
   - J15B driver posts, 4: **Ø3.9 → Ø3.5** (insert OD − 0.4, the rule the M3 pilots follow), 4.1 mm deep.
   - J15A IMU: **Ø1.6 through the 4 mm deck** at (22, ±7.5) for the M2 thread-forming screws (0.8 × d, the usual pilot for thread-forming screws in plastics). The tip ends at the deck underside, with nothing below it.
   - Volumes: front module 75.84 → 75.94 cm³, rear 50.37 → 50.41 cm³; both stay one solid. The mass register is not changed for 0.15 cm³.
2. **No frame coupons** (D-033's coupon hold is lifted for the pilots and junctions). The fits are tested on the real parts first:
   - The M3 × 6 insert in a Ø4.0 pilot is first tried in the pod seat (CH-063, plate P02), which uses the same insert in the same hole; the modules are printed after.
   - The M2.5 × 4 has no small stand-in. It is measured when bought (rule 5) and the post pilots corrected before export if the OD is not 3.9.
   - The rail-to-crossmember junctions are proved on the assembled frame by the [chassis test system](../../archive/build-records/chassis/testsystem.md) load tests, as the register already plans.
3. **The hatch is closed by calculation.** Pack (about 110 g) and hatch (about 9 g) at a 10 g shock is about 12 N, 3 N per screw. Pulling an ISO 7380 head (Ø5.7) through 1.5 mm of PETG shears about 27 mm²; at a conservative 15 MPa across printed layers that is about 400 N per screw, over 100× the load. The plate is 1.5 mm, above the lab's 1.2 mm minimum, and prints flat. The inversion and shock test in J11B stays the physical proof.
4. **Tracked, not changed here:** deck coplanarity across the two modules (J13, ≤ 0.20 mm) is measured at the J04 dry fit; the module orientation (the D-033 hold) and the fuse-shelf cantilever go to the orientation review.

**Check:** `final/v1/cad/check_frame_print.py` **29/29** (2026-10-30). Every pilot is probed at three depths and eight directions: open inside the new radius, material just outside it. The J04 bottoms sit 0.3 mm past 7.0 mm. Both modules stay one solid. Planted: the unedited pilots are open at Ø4.2 / Ø3.8, and the unedited deck is solid at the IMU screws.

**BOM changed:** CH-061 and CH-077 Ø4.0 pilots (J04 7 mm deep); CH-080 Ø3.5 pilot; CH-039 Ø1.6 pilot modelled.

**Not changed:** the body's service-panel inserts (BO-063) are the same OD 4.4 insert in Ø4.3 pilots. They belong to the body print review.

## D-076

**2026-10-30 · Chassis / frame print orientation; flat-bottom fills (CH-001, CH-011; D-033 orientation hold; final v1 CAD) · ACTIVE; `check_frame_print.py` 36/36; first print open**

**Why.** D-033 left the frame modules' print orientation on hold. Every face facing the bed was measured for all six orientations of the three frame prints ([frame page §5](../04-print/01-chassis/frame/README.md#5-printing-d-076)):

- **Front module:** deck-down is impossible (the driver posts, fuse bracket and tie bridges stand on the deck top). On an end or a side, the tub walls become 1400–2000 mm² ledges 20 mm deep. Printed as it sits (tub bottom down), the rails, J13 ribs and crossmember stopped at Z 35, 3 mm above the tub's Z 32, so the part stood on the 1.5 mm tub walls alone (477 mm² of bed) with 2588 mm² of underside floating 3 mm up.
- **Rear module:** deck-down puts the J13 seat face on the bed, but the crossmember strip behind the deck (X −48 to −41) stopped at Z 48, a 924 mm² ledge 8 mm off the bed. Printed bottom down, the deck is a 15 mm cantilever over the motor bay (1499 mm²) and the rails sit 1 mm above the crossmember.
- **Hatch:** a flat plate; either face down.

**Decision** (builder, 2026-10-30: "let's move to next", the orientation step of the frame review):

1. **Front module prints tub bottom down** (as it sits). The rails, J13 ribs and crossmember run down to **Z 32** (`FRAME_PRINT`, `frame_print_edits()` in `makad-v1.step.py`: +7.23 cm³). The J13 nut sockets and the J10-8 bore stay open; the crossmember fill stops at X 90.5, so its front face keeps 2.2 mm to the shell (a 1.5 mm ledge at its foot, under the 2 mm that prints unsupported). Nothing else is within 1.5 mm: the shell is 11.7 mm below the rails, and the carriers only meet the rail ends at X 17, as before. Bed: 469 → **2879 mm²**.
2. **Rear module prints deck top down.** The crossmember strip behind the deck rises to the deck top, **Z 56** (+7.39 cm³; body frame and PCB-02 2.0 mm away, shell 2.6 mm). Bed 3567 mm², all of it the J13 seat face and the strip.
3. **Hatch prints outer face down** (the visible face takes the bed texture). No support.
4. **What still needs support** (tree supports, PETG; all hidden faces, all open from below or the side for removal):
   - front: the deck underside at X 17–24, a 7 mm ledge on the motor bay; the two corner pockets beside the tub's front corners and round the J13 sockets (1040 mm² together); the fuse shelf (215 mm², 15 mm up); the tub window head (28 mm²); 1299 mm² in all;
   - rear: the four crossmember ends beyond the deck (|Y| 56–66) and the tie lug, 202 mm². Filling them up to the deck would touch the carriers and the body frame.
   - A 45° wedge under the X 17–24 ledge was considered and dropped: it would meet the encoder plug if the motor arrives with its header turned +X (D-072 §4).
5. **Layers suit the loads.** Both modules print with their layers in the XY plane: the rails bend along the filaments under the wheel loads, the J04 inserts pull along the layers, and the J13 bolts clamp across them. The hatch-boss and driver-post pilots are vertical (round); the J04 and pod pilots are horizontal, 4 mm arches.
6. **Bed-face care:** the rear module's J13 bolt holes (Ø4.5) and rear pin hole (Ø4.1) open on the bed, where elephant's foot narrows them. Run a Ø4.1 drill through the pin hole by hand after printing; use the slicer's elephant-foot compensation.

**Found, not changed:** the two inner driver posts (Y ±34.04, Ø7) stand half over the battery aperture (edge |Y| 34.0). They print on a little support and carry only a 3 g board, but back each one with a dowel through the aperture (pack out) while pressing its insert. A local deck pad would sit 0.1 mm above the pack strap (J11B).

**Mass:** +14.6 cm³ of printed volume, about +8.4 g at the register's 0.571 g/cm³, low in the frame (front fill Z 32–35, rear strip Z 48–56). The hand-kept mass register (`CHASSIS_PRIMARY_FRAME`, 219.1 g) is not updated here: it lives in the chassis source, which print fixes don't edit (04-print rule 2). Weigh the printed modules (rule 6) and update it from the scale.

**Check:** `final/v1/cad/check_frame_print.py` **36/36** (2026-10-30, about 15 min): D-075's 29 rows plus bed and support area per print (a face sample counts as bridged with walls within 15 mm on both sides, or as a ledge within 2 mm), the sockets and bore open through the fill, the fills clear of every chassis and body part by 1.5 mm (the J04 carriers may touch the rail ends, never overlap), and the unedited modules planted (469 mm² of bed; the rear strip open at Z 54).

## D-077

**2026-10-31 · Chassis / J13 body bolts into M4 deck inserts; rear J04 key seats restored; frame assembly order (CH-035, CH-036, CH-095; J04, J13; final v1 CAD) · ACTIVE; `check_frame_assembly.py` 48/48; M4 inserts to buy**

**Why.** Checking tool access for every frame joint in the state it is done in ([frame page §6](../04-print/01-chassis/frame/README.md#6-assembly-and-service)) found:

- **The rear J13 nuts can't be held.** The three top-driven J13 bolts (−22, ±48) and (64, −48) went into plain M4 nuts held from below through a Ø10.4 socket in the rail. At the rear (X −22) that socket reaches the rail end at X −17, where the J04 key pocket is. The carriers are fitted before the body, and the carrier's key tongue then stands inside the socket: a 7 mm socket (OD 9.5) hits it (4.1 mm³), and the nut itself passes only turned flat-on. Nothing could hold the nut while the bolt was tightened.
- **The rear J04 keys had lost their seat.** The same socket had cut away the rail round the rear key pocket: 6 % of the inner wall and 40 % of the floor and roof were left, against 60–80 % at the front. The rear key did not stop the carrier moving inboard, so the wheel's toe rested on the screws' friction.
- **The front-right nut was reachable only with the hatch off** (the socket overlaps the hatch edge), so every body removal meant dropping the pack.

**Decision** (builder, 2026-10-31: "M4 inserts in the deck"):

1. **M4 × 8 heat-set inserts in the deck** at the three top-driven bolts (CH-095: OnlyScrews, OD 5.9, ₹3.60), pressed flush from the deck top into a **Ø5.5 × 9 mm** pilot (OD − 0.4, as D-075). The M4 × 12 bolt (CH-035) is unchanged: 6 mm of thread in the insert, its tip 3 mm above the pilot floor. The plain nuts at these three points are dropped (CH-036 4 → 1).
2. **The three sockets are filled** back to the rail, rib and deck they were cut from, and the rear J04 key pockets re-cut: the rear keys are walled like the front ones (60 / 80 / 80 / 80 %).
3. **A 45° cone boss under the deck** round each pilot: the old socket ran past the rail's inner face, so the lower half of the pilot stood in air. The boss gives 1.2 mm of wall at the pilot floor (R 3.95 at Z 47), widens to R 8.95 at the deck underside and comes to a point at Z 43.05, so it prints without support on the front module. At the rear it is clipped at the rail end (X −17). The rear and front locating-pin holes stay through.
4. **The front-left bolt (64, +48) is unchanged:** driven from below into the nut in the body frame's foot cassette, its socket kept open. Its 2.5 mm key passes the hatch edge by 0.06 mm, but the bolt's head does not: [D-078](#d-078) notches the hatch.
5. CAD: `J13_FIX` and `j13_insert_edits()` in `makad-v1.step.py`: `DROID_CUTS` (pilots), `DROID_ADDS` (fills and bosses), `DROID_REMOVES` (`BODY_CHASSIS_M4_NUT_[123]`), `DROID_INSERTS` (`J13_DECK_INSERT_M4X8_[1-3]`). The chassis and body sources are unchanged; body v1's `check_body_frame_fit.py` still models the nuts.

**Frame assembly order** (frame page §6), from the tool paths:

- inserts into the loose modules (the inner driver posts backed with a Ø3 dowel through the open tub);
- the ballast bar, from below, while the hatch is off; its screws from above, before the body;
- the IMU and the driver boards, from above, before the body;
- the carriers before the motors (the motor covers every J04 key);
- the body frame (body assembly step 1) before the body electronics and the shell, which cover the top-driven J13 keys.
- **Service:** the hatch and pack come off from below with the body on (J11A keys clear); the ballast, IMU, drivers and J13 need the body off, and the ballast also the hatch.

**Check:** `final/v1/cad/check_frame_assembly.py` **48/48** (2026-10-31): the J13 fills, pilots, engagement, inserts and bosses (1.0 mm from every other part, out of the carriers, pin holes through); the rear key walls, with the unedited rear module planted (6 %); and every tool path in its state, with the motor planted against the J04 keys and the hatch against the ballast. `check_frame_print.py` re-run with the fills and bosses: **36/36**; the front module's support falls from 1299 to 1131 mm² (the J13 pockets are filled; the bosses need none), bed 2901 mm²; the rear 3551 / 194 mm². Printed volume +0.8 cm³ front, +1.4 cm³ rear on D-076 (front 83.97, rear 59.16 cm³).

**BOM changed:** CH-035 (three into inserts, one into the cassette nut), CH-036 4 → 1, new CH-095 M4 × 8 insert (3, not ordered).

## D-078

**2026-10-31 · Chassis / frame review close-out: hatch notch for the front-left J13 bolt, frame screw torques (CH-011; J11A, J12, J13, J15A, J15B; final v1 CAD) · ACTIVE; `check_frame_assembly.py` 50/50; physical proof open (frame page §8)**

**Why.** Two items were left after D-077 ([frame page §7](../04-print/01-chassis/frame/README.md#7-gaps-found-on-2026-10-3031-and-their-fixes)):

- **The front-left J13 bolt can't come out with the hatch on.** It is driven from below into the body cassette's nut. Its key passed the hatch edge by 0.06 mm, but the bolt's Ø8 head overlaps the hatch (edge Y 46.5) by 2.5 mm, so taking the body off still meant dropping the pack.
- **Only the J04 screws had a torque** (D-072). The others clamp printed PETG or an insert in it, which creeps or strips if over-tightened.

**Decision** (builder, 2026-10-31: "proceed"):

1. **A Ø9.2 notch in the hatch edge** round the bolt axis (64, +48) (`HATCH_NOTCH`, `DROID_CUTS` on `BATTERY_TUB_BOTTOM_HATCH`). The head passes with 0.60 mm all round; the key with 3.16 mm. It is in the hatch flange outside the tub, away from the bosses and strap slots. The hatch loses 19 mm² (bed 4915 → 4896 mm²).
2. **Torques** (frame page §6), nut factor 0.2 as D-072, PETG yield about 50 MPa:
   - J11A hatch screws, M3 button on the 1.5 mm hatch: **0.2 N·m**, about 330 N, 20 MPa under the head.
   - J12 ballast screws, M3 countersunk in the deck's 90° seat: **0.3 N·m**, about 500 N, about 23 MPa over the seat's projected area.
   - J13 body bolts, M4 button into the M4 inserts and the cassette nut: **0.6 N·m**, about 750 N, 25 MPa under the head on the body foot. Loctite 222.
   - J15B driver screws, M2.5 into the post inserts: **0.15 N·m**.
   - J15A IMU screws, M2 thread-forming: **snug only**, no torque driver; stop when the head seats.
   - J04 stays at 0.3 N·m (D-072).

**Check:** `check_frame_assembly.py` gains the bolt's path out downward (head R 4.0) past the notched hatch, the key 1.0 mm clear, and the unnotched hatch planted: **50/50** (2026-10-31). `check_frame_print.py` 36/36 with the hatch's bed minimum lowered to 4850 mm² for the notch.

## D-079

**2026-11-01 · Chassis / nose and keel print review: inserts, pilots, TCRT shims, wear-shoe tongue (CH-002, CH-008, CH-009, CH-010, CH-033, CH-062, CH-063, CH-067, CH-068, CH-069, CH-070; J07A, J07B, J08C, J09A, J09B, J10A; final v1 CAD) · ACTIVE; `check_nose_keel_print.py` **42/42**; physical fits open**

**Why.** Laying out the nose and keel for the print review ([nose page](../04-print/01-chassis/nose/README.md), [keel page](../04-print/01-chassis/keel/README.md)) found:

- **Nine insert positions are drawn for the CNC Kitchen M3 × 5.7**, which isn't bought: 3 in the pod seat (CH-063), 2 in the front crossmember (CH-033), 4 in the rear crossmember (CH-067). The OnlyScrews M3 × 6 (OD 4.4) is in hand and fits their Ø4.0 bores (OD − 0.4, as D-075), but it is 0.3 mm longer:
  - the caster seat is 6.0 mm and its bores run through it, so the M3 × 6 fills it, flush at the seat face (where the flange bears on the insert ends) and at the pocket floor, where the GP2Y stands over insert 1;
  - the keel pilots were 6.5 mm deep, 0.5 mm past the insert (D-075 asks for 1 mm);
  - the crossmember pod pilots are already 7.0 mm.
- **The TCRT height shims are 1.0 mm**, under the lab's 1.2 mm minimum wall ([lab.md](../04-print/lab.md)).
- **The M2 thread-forming pilots** are Ø1.6 (0.8 × d) everywhere, but the bezel's ended 0.05 mm past the screw tip at zero shims, so a long screw would bottom before its head seated, and the wear shoe's crossed its 2.5 mm tongue with 0.45 mm of plastic above it: one or two layers, which a thread-former splits.

**Decision** (builder, 2026-11-01: 1.2 mm shims with the sensor flat raised 0.4 mm; plain pilot fixes made directly):

1. **Inserts:** the M3 × 6 (CH-061 stock) goes in all nine positions; CH-033, CH-063 and CH-067 become that part. Droid edits (`NOSE_KEEL_FIX`, `nose_keel_edits()` in `makad-v1.step.py`; the chassis source is unchanged):
   - caster seat: bores unchanged (Ø4.0 through), the insert pressed flush with the seat face; a **Ø5.0 × 0.5 relief** in the pocket floor over insert 1, under the GP2Y, takes the plastic the insert pushes out at the top. Inserts 2 and 3 open on bare floor;
   - rear crossmember: keel pilots **6.5 → 7.0 mm** (Ø4.0), Ø3.4 beyond for the screw tips;
   - the insert models become OD 4.4 × 6.0.
2. **TCRT shims 1.0 → 1.2 mm**, and the keel's sensor flat is **recessed 0.4 mm** under the bezel and shims (belly Z 12 → 12.4, X −61.6 to −47.4, the keel's full width). Two shims still set the optical face at **Z 10** and the guard lips at **Z 7**, so the D-014 nominal and the tip-back order are unchanged. The range becomes Z 12.4 (no shims) to 7.6 (four). The nominal optical working distance is unchanged; other shim counts need real-floor signal qualification.
3. **M2 pilots (Ø1.6, 0.8 × d):**
   - bezel pilot in the keel runs to **Z 21.9**, 1 mm past the M2 × 10's tip at zero shims; the pin hole to Z 19.4, 1 mm past the pin;
   - wear shoe: the tongue grows **1 mm straight up** (Z 8.5 → 9.5, at its top half-width 3.0) and the keel groove with it, so the pilot has 1.45 mm above it. The screw, its axis and its holes are unchanged;
   - the lid boss pilot (J08C) is already right: 13 mm deep, 1.15 mm wall.
4. **TCRT support at the existing pose.** The real rounded vendor case does not contact the old flat end ledges: the sensor can drop 0.2 mm freely and the 1 mm-step sweep first contacts at 4 mm. The earlier bounding-box ledge test did not prove support. Two 1.3 mm-wide **contoured end cradles** rise from the bezel to Z 14 at X −59.8..−58.5 and −49.5..−48.2, Y ±3.8. Subtract the unchanged vendor sensor solid from these pads to make the case seats. The 9 × 7.6 optical window remains open. Widen the shim window to X −59.9..−48.1; clear the keel around the cradles through Z 16.5 for the zero-shim stack. No sensor move or hardware swap. The final check requires zero initial sensor overlap and positive contact after just 0.05 mm downward motion; the unedited bezel is planted. The register's Z 10 remains the existing CAD datum at the lowest projecting STEP feature; qualify actual optical standoff on the received sensor.
5. **GP2Y topology:** the vendor STEP itself validates, but the existing subsystem ear-trim boolean leaves an invalid inspection solid. Replace that leaf via `DROID_REMOVES`/`DROID_INSERTS` with its healed solid (`fix()`), at the same pose. The check requires unchanged bounds within 1e-6 mm, volume change under 0.001 mm³ and valid topology; the unedited trimmed part is planted. No sensor movement. Restore the existing D-027 soldered-lead inspection reserve, which `build_chassis_v1()` had filtered out, into the final chassis tree so the final service sweeps actually include it.
6. **M2 sourcing** (CH-062, CH-069, CH-070), like CH-039 in D-075: the JCPlas B4B66/B4B67 thread-formers are still candidates. The Ø1.6 pilots stand for the usual 0.8 × d; confirm against the maker's PETG pilot when the sample comes, before export.

**Found, kept:**
- Insert 2's knurl leaves 1.15 mm of seat to the Hall-lead groove over the groove's 1.5 mm depth. Press it slowly and check the groove after.
- The bezel pilot has 0.75 mm of keel past its thread toward the TCRT pocket (0.25 mm clearance a side round the sensor). Drive the screw snug only, and check the TCRT still drops freely out of the pocket.
- At three or four shims the guard lips meet the floor before the shoe when the robot tips back (5.39° / 4.28°, against the shoe's 6.05°). This was already so at 1.0 mm. Keep two fitted. Three/four are experimental stacks requiring contact-order and floor-signal requalification before running.

**Mass:** measured CAD changes: seat −0.021 cm³, keel −0.175 cm³, shoe +0.066 cm³, bezel +0.077 cm³, two shims +0.030 cm³ total. Weigh the prints and update the hand-kept register under rule 6; CAD volume is not a measured print mass.

**Check:** `final/v1/cad/check_nose_keel_print.py` **42/42** (2026-11-01).

**BOM changed:** CH-033, CH-063, CH-067 → the OnlyScrews M3 × 6, OD 4.4 (in hand); CH-068 1.2 mm; CH-008/CH-009/CH-010 notes; CH-062/069/070 pilot note.

## D-080

**2026-11-01 · Chassis / nose and keel print orientations (CH-002/003/007/008/009/010/068; final v1 CAD) · ACTIVE; actual slicing and physical print checks remain open**

**Why.** The nose and keel needed the same bed/support/critical-face review as the frame. The register's nose-face-down cap starts the snap fingers 5 mm up, over their slits. The lid's broad faces create large overhangs; the keel and bezel have competing bed and support areas.

**Decision.** Use the final geometry with all droid edits. `check_nose_keel_print.py --survey` surveys six orthogonal bed directions per print. Each downward triangle is measured; the nominal 45° limit uses a 44° normal threshold to allow meshing tolerance. Flat faces bridge within 15 mm between supports or form ledges within 2 mm; short sloped ledges also use 2 mm. Only concave bores under 3 mm radius get the small-hole exemption; convex pins remain in the survey. These geometric surface areas guide the lab's slice, rather than promising a support volume or surface finish.

| Print | Bed direction in chassis coordinates | Critical faces |
|---|---|---|
| Pod seat | −Z, caster seat down | Caster seat, insert mouths, sensor floor, Hall slot and cable groove |
| Lid | +X, front end down, brim | Tongue, pod seating rim, lead hump interior and countersink |
| ASA touch cap | +Z, top down | Finger roots/slits, running faces, magnet pocket, visor; visible bed finish |
| Keel | +Z, crossmember seat down, brim if needed | Crossmember seat, counterbores, sensor/cradle pockets, groove and recessed flat |
| Shoe | −Z, sole down | Tongue flanks/top and M2 pilot |
| Bezel with guards and case cradles | −Z, guard lips down, brim if needed | Case seats, shim face, locating pin and screw recess |
| 1.2 mm shims | ±Z, flat | Thickness, parallel faces, cradle window and holes |

**Support locations.** Lid: the interior hump end wall. Cap: visor underside; keep support out of the finger slits. Keel: upper lead cavity and end recesses. Bezel: underside of the plate between its lips. Seat, shoe and flat shims: no support under the stated survey rules. Bed and support areas, the full six-direction tables and the limits repeated by the check are in the nose and keel pages §5.

**Materials.** Existing print-guide choices: nose seat/lid PETG deep slate, cap ASA ivory on X1E, keel/bezel PETG taupe, shoe/shims PETG deep slate. ASA permission remains open in `04-print/lab.md`. No alternative material is qualified by an unchanged CAD fit alone: shrinkage, sliding friction and snap fatigue need the actual print. No material swap is made here.

**Proof.** `check_nose_keel_print.py` **42/42** (2026-11-01); all 42 bed-direction measurements completed on final prints. Selected-orientation limits and the bad cap orientation are in `check_nose_keel_print.py`; slice inspection, bed finish, support removal and first-part fits remain physical. STLs must be exported from final geometry with droid edits (04-print rules 2/3); no STL export or fabrication release is made by this review.

## D-081

**2026-11-01 · Chassis / nose and keel assembly, service and torques (J07–J10; final v1 CAD) · ACTIVE; physical tool/hand access and screw qualification remain open**

**Why.** The initial final-tree service check found that lifting the lid after an 11 mm slide meets the speaker panel, and a straight key to the −Y pod screw meets the lid-screw boss. A 45 mm alternative lid slide meets the GP2Y starting at 13 mm. These are access problems; no sensor move or hardware swap is needed.

**Decision.**

1. **Lid:** cap off and lid screw out; slide **12 mm forward**, then lift 40 mm. This puts its rear edge at X 104, 0.5 mm beyond the panel's X 103.5 extent, while staying below the 13 mm first collision with the GP2Y. The body stays on. Keep both the 11 mm lift and over-slide as planted failures; do not over-slide the lid during service.
2. **Pod screws:** use a shortened **2 mm L-key**, 8 mm from the screw-head face to the bend (X 104.65), long leg up through the open sensor pocket; roughly 10 mm short leg including engagement. Cap/lid/GP2Y out in the checked state. A straight key remains blocked by the −Y boss. Whole-pod service needs the **body off**: the lower shell band blocks vertical key entry even with the front panel removed. Initial assembly is before the body. Check the actual bend radius and handle access at the dry run; the model encloses the hex across corners at radius 1.155. Entry and an inward 60° operating arc are checked in the body-off state (0..65° at +Y, −65..0° at −Y, 1° samples; use the 5..65° span for re-indexing).
3. **Assembly order:** install inserts in loose prints/modules; caster housing and ball unsnapped for its three keys; mount pod with pocket open; Hall board before GP2Y, then lid, springs and cap. At the rear, crossmember inserts before keel; seat the TCRT in its contoured bezel cradles, two shims initially, then retain with the pin and screw. The pages §6 describe each fitting direction and state.
4. **Service:** caster from below with body on; cap from front with hooks released; lid by item 1; GP2Y up before Hall; pod forward with screws out, after body removal for key entry. Keel keys from below with shoe/bezel fitted; remove the TCRT cable first, then keel down through the shell slot. Bezel/shims and TCRT withdraw below; release PCB-10 J10-10 and the crossmember tie first. Shoe screw from +Y with wheels on, then shoe forward. Cable slack and hands remain physical checks.
5. **Torques, by the D-078 method:** nut factor 0.2, PETG yield assumption about 50 MPa. J07A caster M3 × 8 **0.3 N·m**, about 500 N (head on vendor flange, insert retention limits it). J07B pod M3 × 8 **0.2 N·m**, about 333 N and 20 MPa under a Ø5.7 head around its Ø3.3 hole. J09A keel M3 × 30 **0.3 N·m**, about 500 N and 35 MPa under a Ø5.5 head around a Ø3.4 bore. For J07B use a calibrated adapter or 4 N tangential force at a 50 mm L-key lever arm. All M2 thread-formers (lid, bezel, shoe) **snug only**, stop at seating; CH-062/069/070 samples and PETG pilot/strip/service qualification remain open. No new thread locker is specified for these joints.

**Check.** `check_nose_keel_assembly.py` **53/53** (2026-11-01) builds final chassis and body trees, models 2/2.5 mm keys across corners, a Ø3 PH0 shaft and Ø6 insert-iron tip, and samples removal in 1 mm steps. Planted cases retain the housing, cap, lid, GP2Y, pod/keel/shoe screws and bezel, and use the wrong lid paths and straight pod key. The TCRT support test uses a separate 0.05 mm displacement so service-step sampling cannot miss its free play. Current register text also follows the already-selected Ø3 × 1.5 magnet and RS PRO 821245 springs; no hardware change, and old force/trip estimates are not treated as qualified values. The print check plants the unedited bezel and other unfixed geometry. The check does not prove hands, handle grip, snap deformation or flexible cable behavior.

**Close-out verification:** frame print **36/36**, frame assembly **50/50**, axle **27/27**;
strict final robot build and updated nose-keel STEP passed. The review STEP validates all 104
leaf occurrences (topology/closure/positive volume, self-intersection search skipped), with four
reviewed snapshots. The frame checker now reuses solid classifiers and measures only bed
contact for its raw planted case; its assertions and selected-orientation figures are unchanged.
The nose/keel survey uses ray intersections to find candidate boundaries, then classifies the
same 0.5 mm sample grid; six explicit boundary/thin-feature cases matched the original sampler.

## D-082

**2026-11-02 · PCB-02 fresh-arm and permit-loss feedback (CH-041/CH-042, W21/W23b) · SUPERSEDED by [D-093](#d-093)**

**Why.** PCB-02 must set `SYSTEM_ARM` only on a fresh C2 request and clear it on the D-041 button press or loss of any other motor-permit term. The frozen W23b sideband had no fresh-arm request, and W21 carried `SYSTEM_ARM` out but no permit-loss feedback. `MOTOR_PRESENT` means installation status and cannot stand in for all permit terms. The latch was therefore not implementable as registered.

**Decision** (builder approved, 2026-11-02). W23b/J2-6/J8-5 GH8 pin 8 becomes `ARM_REQ` from C2; pins 1–7 are unchanged. W21/J2-5/J3-6 changes from GH6 to GH8: pins 1–6 are unchanged, pin 7 is `PERMIT_OK` from PCB-03 to PCB-02, and pin 8 is a paired GND return. `PERMIT_OK` is the conjunction of all *other* hardware permit terms and excludes `SYSTEM_ARM`, avoiding a circular latch. It must fail low on a missing term, lost local supply or open return. PCB-02's latch has a physical default-clear and an independent `INT_PB` clear path; `ARM_REQ` is accepted only after `PERMIT_OK` is valid and only as a fresh edge. Release of the button or recovery of a transient is never an arm event.

**Required follow-through.** Update the PCB-02 and PCB-03 schematics, C2-side `J8-5` input/output map, W21/W23b harness build instructions, and board-edge courtyards. Prove the truth table with button, watchdog/READY loss, charge insertion, open W21, loss of `+5V_C2`, and return of each fault. No board layout or harness order using the old GH6 W21 is released.

**Electrical level freeze for follow-through (2026-11-02).** `PERMIT_OK` is actively driven high at **3.3 V nominal, never above 3.6 V** by PCB-03 only when every other permit term is valid. PCB-02 provides a physical pull-down, so an open W21 returns low. This prevents a 5 V PCB-03 output from overdriving the 3.3 V `SN74LVC1G74` clear input. PCB-03 must include the required level conversion or local 3.3 V logic supply; a 5 V direct push-pull output is not acceptable.

## D-083

**2026-11-02 · PCB-02 upper +Y mount-hole correction against J2-9 courtyard · SUPERSEDED by [D-093](#d-093)**

The real stock JST GH2 side-entry courtyard at D-041's fixed J2-9 centre (board +Y edge, Z 88.6 mm) intersects the 3.5 mm keepout around the frame mount's original upper +Y hole at Y 20.5, Z 91.5 mm. The first frame checker used CAD plug-reserve blocks and did not include this footprint courtyard. A planted check of the old hole reproduces the collision.

**Decision** (builder approved, 2026-11-02): move only that hole to **Y 15.0, Z 91.5 mm**; extend its rear boss inward to the moved hole while keeping it tied to the +Y edge rail. The board outline remains 50 × 36 mm and J2-9 stays at the D-041 position. The conservative rectangular courtyard calculation gives 0.85 mm keepout clearance; the actual stepped footprint boundary gives about 1.09 mm. The change is in `final/v1/cad/makad-v1.step.py`, with a dedicated planted-case `check_pcb02_j9_courtyard.py`. The full `check_pcb02_mount.py` passes the revised four-hole mount, inserts, reserves, body/chassis clearance, crossrail tie-in, edge support and fastener stack.

**Remaining gate:** locate the real J2-9 footprint and all other parts on the PCB-02 board, export the populated STEP, and check complete courtyard/height/service clearances against the rear panel, lower rail, PCB-13 and W40. CP-OI-15's 50 × 36 mm packing decision remains open.

## D-084

**2026-11-03 · PCB-02 one-face packing at 50 × 36 mm (CP-OI-15) and J2-8 tail over PCB-13 · SUPERSEDED by [D-093](#d-093)**

**Why.** A KiCad fit study placed the real footprints of J2-1/J2-3/J2-8/J2-9 and the four top-entry GH headers at their CAD positions, with the four 3.5 mm D-083 mount keepouts. That left 971 mm² of front face for 697 mm² of other courtyards (72% fill before routing). Separately, the stock right-angle Micro-Fit 3.0 at J2-8 (KiCad J1) must put its inboard pin 2 (GND) inside the back-face zone over PCB-13, where tails longer than 1.0 mm are not allowed (D-040).

**Decision** (builder approved, 2026-11-03).

1. Keep the 50 × 36 mm board with one-sided assembly. Change only footprints that were oversized: C24 (1 µF 25 V, `SYS`), C26 (1 µF 10 V) and C27 (2.2 µF 10 V) to 0603, and C28/C29 (100 nF) to 0402. C37 (the `Q_dis` timing capacitor) stays 1206 so DC bias does not move the delay. J4, the bench-only charger header, becomes four bare 1.6 mm pads at 2.54 mm pitch (`pcb02:BenchPads_1x4_P2.54mm_SMD`), fitted with nothing and left out of the BOM and position files. J4 and TP1–TP15 go on the back face outside the PCB-13 zone, so probing is a bench operation with the board removed. This brings the front fill to 64%.
2. J2-8 tails are **flush-trimmed to ≤ 1.0 mm after soldering** (assembly step). The back-face PCB-13 rule area is notched around J1 pin 2 only, so the rest of the zone stays bare. The 3.9 mm board gap then leaves at least 2.9 mm.

**Check.** All 119 footprints have legal courtyards. On-board DRC with the fab-neutral rules (D-062) has no courtyard, keepout or edge errors. The remaining items are the U2 stock TSOT-23-8 pad gap (0.15 mm, below 0.16 mm), cosmetic footprint text/label mismatches, and two nightly no-connect name conflicts. The placement is a fit study, not a routed layout.

3. **J2-9 inset** (builder approved, 2026-11-03): the stock GH2 side-entry mount tabs reach 0.25 mm past its mating face, so J9 sits **0.55 mm inboard** of the +Y edge with tab copper 0.3 mm from the edge. Its courtyard is then **0.3 mm** from the H4 keepout; the builder accepted that margin. `check_pcb02_j9_courtyard.py` models the inset and asserts ≥ 0.3 mm (old hole still collides). If routing fails at 50 × 36 mm, return to CP-OI-15 as an envelope decision before growing the board or moving to two-sided assembly.

## D-085

**2026-11-03 · PCB-02 smaller packages for routing room (CP-OI-15) · SUPERSEDED by [D-093](#d-093)**

**Why.** After the D-084 placement and three routing passes, 71 PCB-02 connections remained, almost all logic signals. The pads in the top band and the strip under J6/J3 had no room for escape vias, while B.Cu stayed largely free. A dual flip-flop to merge U5/U9 gives no saving: SN74LVC2G74 is still a single flip-flop, and the dual with preset/clear (SN74LVC74A) is a 14-pin package.

**Decision** (builder approved, 2026-11-03). Same circuit; smaller packages:

| Ref | Was | Now | Footprint |
|---|---|---|---|
| Q1 | Si4401DDY-T1-GE3 (SOIC-8) | **Vishay SQS407ENW-T1_GE3** (PowerPAK 1212-8W, P-ch 30 V, 16 A, 10.8 mΩ at 10 V, AEC-Q101) | `pcb02:Vishay_PowerPAK_1212-8_Single_D5678` (stock land pattern; drain pads 6–8 stacked on pad 5) |
| U6, U8 | TPS3808G30DBVT (SOT-23-6) | **TPS3808G30DRVR** (WSON-6 2 × 2) | WSON-6-1EP 2 × 2; DRV pins 1 VDD, 2 SENSE, 3 CT, 4 MR, 5 GND, 6 RESET, pad → GND (datasheet Rev N Table 5-1) |
| U4 | TPS7A0233PDBVR (SOT-23-5) | **TPS7A0233PDQNR** (X2SON-4 1 × 1) | `pcb02:Texas_X2SON-4_1x1mm_P0.65mm_EP0.48` (stock land pattern, thermal pad 0.58 → 0.48 mm for the 0.16 mm clearance); DQN pins 1 OUT, 2 GND, 3 EN, 4 IN, pad → GND (Rev C Table 5-1); the DBV NC pin is gone |
| U3 | TPS22810DBVR (SOT-23-6) | **TPS22810DRVR** (WSON-6 2 × 2, rated 3 A vs 2 A) | WSON-6-1EP 2 × 2; DRV pins 1 VOUT, 2 QOD, 3 CT, 4 GND, 5 EN/UVLO, 6 VIN; pad → GND (TI E2E and EVM, not stated in the datasheet) |
| U10, U11 | SN74LVC1G17DBVR / 1G08DBVR (SOT-23-5) | **SN74LVC1G17DCKR / SN74LVC1G08DCKR** (SC-70-5) | SOT-353 SC-70-5; same pinout |

The 2N7002BK/BSS84AK FETs stay in SOT-23; Nexperia lists 2N7002BKW as not for design-in. About 73 mm² of courtyard is freed.

**Check.** Nightly ERC 0/0. Comparing the old and new netlists by pin function matched every named net on all seven parts. The only differences are auto-named unconnected-pin nets and the removed TPS7A02 NC pin.

**Open.** SQS407ENW gate drive: the LTC2954 `EN` pulls Q1's gate toward GND from BATBUS, so VGS ≈ −6…−8.4 V, inside ±20 V. Recheck its turn-on and RDS(on) at the minimum pack voltage on the bench. Sourcing: Mouser holds about 70,000 (Mouser India route, D-068); LCSC showed none. No element14 India count was confirmed for SQS407ENW or for the DRV/DQN/DCK suffixes. Recheck all six at the PCB batch order (D-064).

## D-086

**2026-11-03 · PCB-02 two-sided assembly: small logic on the back face (CP-OI-15) · SUPERSEDED by [D-093](#d-093)**

**Why.** After D-085's package shrink, the front of the one-sided 50 × 36 mm board still had no escape channels around the logic (README "Logic re-placement after D-085"). With a 0.2 mm keep-clear margin, 16 parts landed 10–25 mm from their ICs. The compact placement left 128 connections with no legal via spots.

**Decision** (builder approved, 2026-11-03). Keep 50 × 36 mm and put the small logic on the back face: U2, U4–U11, Q2–Q6, D1–D3 and their R/C. The charger block, every connector, Q1 and U3 stay on the front, so every high-current path stays on the front. This supersedes D-084 item 1's one-sided assembly. JLCPCB/Lion two-sided pricing and the stencil for both faces are open items for the batch quote (D-064).

**Back-face envelope** (`final/v1/cad/check_pcb02_back_face.py`, PASS 2026-11-03). Two back-face no-parts zones:

- the PCB-13 facing zone (world Y −14…14, Z ≤ 71.5; D-040/D-084, notched at J1 pin 2);
- a new rear-panel strip (world Y −14…14, Z ≥ 87.5), where the rear service panel comes within 0.5 mm of the back face (2 mm grid map).

Outside them, slabs of 1.0–3.0 mm behind the back face clear every body/chassis solid. Back-side parts are at most 1.2 mm tall, so the gate is 2.0 mm. Planted cases: a 3 mm slab over the PCB-13 zone hits PCB-13, and a 1 mm slab in the panel strip hits the panel. Flush copper (vias, tracks, bare probe pads) is allowed in both zones. The check does not cover cable dress behind the board or assembly hands.

## D-087

**2026-11-03 · PCB-02 back face over PCB-13: 0402 R/C allowed (amends D-040/D-084 "bare face") · SUPERSEDED by [D-093](#d-093)**

**Why.** U1's 0.4 mm-pitch support pins (TS, ILIM, BATP, BTST2, PROG, CHG_INT, SDRV on the left face; QON, CE, SCL, SDA on top) cannot escape on the front. Fab-neutral vias (0.67/0.35 mm, 0.31 mm to other copper, D-062) need about 1 mm spacing, and the only space behind U1 is the PCB-13 facing zone.

**Decision** (builder approved, 2026-11-03). On the back face inside the PCB-13 zone, 0402 resistors and capacitors (≤ 0.55 mm installed height) are allowed. Everything else stays out, as do THT tails over 1.0 mm (J2-8 tails trimmed, D-084). Fab-neutral vias stay; the builder left the via choice open and smaller vias were not adopted, keeping D-062 and the Lion MII route.

**Check.** `check_pcb02_back_face.py` PASS (2026-11-03): 0.55 mm and 1.0 mm slabs over the PCB-13 zone clear every body/chassis solid, including PCB-13's parts envelope and screws; the planted 3.0 mm slab still hits them. KiCad cannot enforce part height in a rule area, so the KiCad rule area is relaxed to allow footprints there. The populated-STEP fit check must confirm that only 0402 parts sit in that zone.

## D-088

**2026-11-03 · PCB-02: BQ25798 CE tied low, QON left open (routing escape) · SUPERSEDED by [D-093](#d-093)**

**Why.** On U1's top face, SDA and SCL can escape through the gaps between J7's pads on two 0.16 mm track levels. CE, QON and the two GND pins (10, 11) need the same gaps and their paths cross, and D-087 kept fab-neutral vias.

**Decision** (builder approved, 2026-11-03). Delete R4 and tie U1 pin 13 (CE, active low) straight to GND. Charging remains switchable over I²C (`EN_CHG`); the datasheet requires CE pulled high or low, never floating, and tying it low satisfies that. Delete TP1 and leave U1 pin 12 (QON) unconnected: the pin has an internal pull-up (datasheet Rev C Table 5-1), so it stays inactive. Lost on the bench only: hardware charge disable through CE, and ship-mode exit/system reset through QON. Neither is used in normal operation. CHG_INT, SCL, SDA, STAT, SDRV (1 nF 0402, as the datasheet requires when the ship FET is unused) and every other U1 connection are unchanged.

**Check.** Nightly ERC 0/0. Old/new netlist diff: only R4 and TP1 removed, U1.13 /CE_N → /GND, U1.12 /QON → unconnected.

## D-089

**2026-11-04 · PCB-02 uses JLCPCB-class design rules instead of the fab-neutral set (amends D-062 for this board) · SUPERSEDED by [D-093](#d-093)**

**Why.** With fab-neutral vias (0.67/0.35 mm, 0.31 mm via-to-other copper, D-062), 39 of the 104 remaining PCB-02 endpoints had no legal via spot. The back face could not open wider channels: only 45 of 61 logic parts fit with a 0.5 mm margin.

**Decision** (builder approved, 2026-11-04). PCB-02 only uses rules inside JLCPCB's standard 4-layer capability (capabilities page read 2026-11-04), with margin above its minimums:

| Rule | PCB-02 | JLC standard minimum | Fab-neutral (D-062) |
|---|---|---|---|
| Track width / copper clearance | 0.127 / 0.127 mm | 0.09 / 0.09 mm (multilayer, 1 oz) | 0.16 / 0.16 mm |
| Via (drill / diameter) | 0.25 / 0.45 mm | 0.15 / 0.25 mm; no surcharge from 0.25 drill at ≥ 0.45 mm | 0.35 / 0.67 mm |
| Via copper to other copper | 0.127 mm | via hole to track 0.2 mm (0.1 mm copper at this via) | 0.31 mm |
| Hole to hole | 0.25 mm | 0.2 mm (vias) | 0.31 mm |
| Copper to routed edge | 0.3 mm (unchanged) | 0.2 mm | 0.3 mm |

Existing 0.67 mm vias stay where placed. The other boards keep D-062.

**Consequence.** PCB-02 can no longer be built at Lion Circuits' MII service (6/6 mil, 12 mil via rules); JLCPCB, or a fab with equal rules, is required. The board's stage-2 fab choice in the README is updated accordingly.

## D-090

**2026-11-06 · PCB-02: two 0 Ω layout links (R41 STAT, R42 CP_DIV) · SUPERSEDED by [D-093](#d-093)**

**Why.** After hand rip-up and re-placement, two PCB-02 connections remained with no legal path. STAT runs from J5.4 to U1.1; KILL's B.Cu column (R11 → R10 → TP6) and the J7 fan's In2 runs wall off J5.4. CP_DIV's divider (R16/R17, Q2) is south of the J5/J6 header, and its loads (U3, Q3, Q4, R40) are north of it; every layer between them is used.

**Decision** (builder approved 0 Ω back jumpers, 2026-11-06). Add two 0 Ω 0402 links; each one straddles a single track:

| Ref | Splits | Placement | Straddles |
|---|---|---|---|
| R41 | `STAT_HDR` (J5.4) / `STAT` (U1.1) | B.Cu (122.455, 117.75), 0° | KILL B.Cu column x 122.455 |
| R42 | `CP_DIV_L` (U3.5, Q3.1, Q4.1, R40.1) / `CP_DIV` (R16.2, R17.1, Q2.1) | F.Cu (135.85, 119.8), 270° | OPBUS_OK F.Cu row y 119.8 |

R41 sits inside the D-087 back-face zone; it is a 0402, so the zone allows it. Both are signal links: STAT is an open-drain status line and CP_DIV is a 100 kΩ divider node. A 0 Ω part adds no measurable error to either.

**Check.** Exported netlist: STAT = U1.1 + R41.2; STAT_HDR = J5.4 + R41.1; CP_DIV = Q2.1, R16.2, R17.1, R42.2; CP_DIV_L = Q3.1, Q4.1, R40.1, R42.1, U3.5. ERC is unchanged from before the edit.

## D-091

**2026-11-06 · PCB-02: bench pads J4 replaced by three test pads beside U1 (clears the 10 A strip) · SUPERSEDED by [D-093](#d-093)**

**Why.** Q1 carries the full operating current, about 10 A peak (power-boards.md §4). Its only copper corridor from J2 is the board's west strip. J4, the 1×4 bench pads at the west edge, pulled SDA_BENCH, SCL_BENCH and CHG_INT runs straight across that strip, and BATBUS was necked to 1.51 mm on In2 and 0.61 mm on B. A 1×4 row near U1 cannot be routed planar: SDA and SCL would have to cross inside U1's thermal-via field.

**Decision** (builder approved, 2026-11-06). Delete J4 (CP-OI-15 bench footprint). Add TP16 (CHG_INT), TP17 (SCL_BENCH) and TP18 (SDA_BENCH): TestPoint_Pad_D1.0mm, not fitted, on B.Cu beside the existing U1-side vias. Bench GND comes from any existing GND pad. The long bench runs are removed, which frees the west strip for BATBUS/OPBUS copper.

**Check.** Exported netlist: CHG_INT = U1.21 + TP16; SCL_BENCH = U1.14 + TP17; SDA_BENCH = U1.15 + TP18; J4 absent. ERC is unchanged.

## D-092

**2026-11-06 · PCB-09 input freeze: Samtec SSW-120-01-T-D socket, HAT standoffs on the Pi's header-side holes, J9-1 order, four layers, headless layout · ACTIVE; CR-02 and the bench items stay open**

**Why.** PCB-09's lesson-1 inputs were still open (README ME-05, ME-06, HA-08). The socket had no MPN or height, and the board hung on the header alone, with its connector bay cantilevered 17 mm off the header line. The J9-1 order was undecided. The D-074 strip is 6.1 mm wide: between and beside the two socket rows, each copper layer fits four 0.16 mm tracks, but ten nets must run along it to the bay (+5V_PI, +3V3_PI, BASE_TX, HEAD_TX, HEAD_RX, BCLK, SDI1, AMP_SD, FAN_EN, BASE_RX). The KiCad Nightly GUI is in use for PCB-02 in a parallel session.

**Decision** (builder approved, 2026-11-06):

1. **Socket: Samtec SSW-120-01-T-D** (2 × 20, 2.54 mm, through-hole, 8.51 mm insulator, matte tin, 2.64 mm tails; Samtec SSW through-hole catalog page). It accepts 3.68–6.35 mm of pin insertion. The Pi 5 header measures 2.5 mm of plastic and 6.11 mm of pin above it in the vendor STEP, so the socket bottoms on the plastic at 6.11 mm insertion. element14 lists the SSW-120-01 family from UK stock (an India source, D-066). The builder chose tin over the gold `-G-D`. Tin contacts on the Pi's gold-flashed pins can fret under vibration; this is accepted, and the bench adds a contact-resistance check after vibration (stage 2).
2. **Retention: two M2.5 × 11 mm round male-female standoffs (Ø ≤ 4.5 mm, 6 mm male thread) at Pi holes 3 and 4** (world (−7.8, 19.33) and (50.2, 19.33)), as on a HAT: 2.5 + 8.51 = 11.01 mm. They replace the Pi's M2.5 × 6 screws there and screw into the same tray inserts (4.0 mm of thread in the insert). M2.5 × 5 DIN 912 screws go down through PCB-09 into them. A hex standoff touches the Active Cooler at hole 4 (planted case), so the standoffs are round. The board rises 0.05 mm onto them, to Z 106.45–108.05.
3. **Outline tabs** to the holes (world XY): (−11.0…−4.7, 16.3…22.4) at the −X end of the strip, and (47.1…53.4, 17.2…22.5) beyond the bridge. The +X tab's −Y edge is raised to Y 17.2 because the cooler reaches Y 16.83 there (Z 104–108.1); that leaves a 0.78 mm web from the Ø2.7 hole.
4. **Assembly order.** The frame's cross rail is 15.4 mm over the hole-4 screw head, so no driver reaches it in place. PCB-09 is screwed to the standoffs on the bench, with the Pi on the compute tray, before the tray slides in (amends the 02-body README step 1 and D-042's sequence: PCB-09 now goes in with the tray, not after it). Harness plugs (W24, W25, W26, W41) still go in afterwards.
5. **J9-1 pin order** follows the W25 rule: 1 GND, 2 `C0TX+`, 3 `C0TX−`, 4 `C2TX−`, 5 `C2TX+`, 6 spare. The THVD1451's Y, Z, B, A pins (5–8) come out straight, and W24 is wired 1:1. PCB-08 `J8-4` and PCB-12 must follow it; the 05-harness row is updated.
6. **Four layers**, as on PCB-05 and PCB-10: F.Cu, In1 solid GND, In2 signal/power, B.Cu, 1.6 mm, on the fab-neutral rules (D-062). That gives 12 track places along the strip and an unbroken return plane under the RS-422 and I²S lines.
7. **Headless layout for this board** (amends D-060's KiPy/GUI route for PCB-09 only). Tracks, vias and zones are written into the `.kicad_pcb` by a script, on coordinates planned by hand: still no autorouter. The Nightly `kicad-cli` refills zones, runs DRC with schematic parity and exports. The builder reviews the result in the Nightly GUI before release.

**CAD** (final/v1/cad only, rule D-063): `PCB09_MOUNT` and `pcb09_mount_parts()` in `makad-v1.step.py`. DROID_REMOVES drops `PI5_M25X6_SCREW_[34]`; DROID_INSERTS adds the standoffs and screws to the PCB-09 group; DROID_ADDS adds the two tabs; DROID_MOVES lifts the placeholder board and its parts 0.05 mm. `check_pcb09_inputs.py` now counts the tabs separately from D-074's growth.

**Check.** `check_pcb09_mount.py` 7/7 PASS (2026-11-06; record in `04-pcbs/pcb-09-c0-link-adapter/mount-check.json`):
- the socket stack is 106.447 vs the standoff top 106.450;
- the standoffs are coaxial with inserts 3/4;
- both tabs carry the Ø2.7 hole with a ≥ 0.5 mm web;
- standoffs, screw heads and tabs clear every body/chassis part (the Pi and cooler as real solids) by 0.2 mm;
- the planted hex standoff and an un-raised +X tab both hit the cooler;
- the bench-assembled unit (board rectangles, standoffs, screws and top/underside part envelopes) sweeps 90 mm along −X at the 2 mm install lift with no clash; PCB-05, the C3 carrier, harness and reserves go in later.

`check_pcb09_inputs.py` reruns with zero core clashes.

**Open.**
- CR-02: boot/overlay and the measured fan current.
- The orderable round standoff (brass or nylon, Ø ≤ 4.5 mm) at the batch order.
- Socket seating on a real Pi and the vibration contact check.
- PCB-08/12 adopt the J9-1 order at their design.
- Populated KiCad STEP fit and integration at stage 3.

**Amended 2026-11-06 at layout** (builder approved). With the D-092 inputs, every strip net had to enter the connector bay through the 11 mm bridge. J9-4's 2.50 mm XH through-hole pins blocked that path on all four layers, and the XH header and plug are too tall to move from under the fan-lead reserve (PCB-05's lead reserve starts 7.6 mm above the board).

8. **J9-4 becomes JST BM02B-GHS-TBT** (GH 2-way, top entry, SMD), like the other PCB-09 connectors. GH contacts are rated 1 A; the fan's current is still to be measured (HA-07). `W41` is the fan's own lead joined to a pre-crimped single-ended GH 2-way lead (HN-004; no GH crimping, D-039). The pin order is unchanged: 1 FAN+, 2 FAN−.
9. **The bay grows 6 mm toward −X**, to world X 30–66 (Y 22.5–39, Z unchanged), from the strip's +Y edge. A real-geometry probe of board, both-side parts and top-entry headers to Z 115.5 is clear of every body/chassis part. The bridge path becomes 17 mm wide, with two more pin-row gaps. The CAD is `PCB09_MOUNT["bay_extension"]` (DROID_ADDS).
10. **Placement**: J2 (J9-1) moves 3.5 mm toward −X to world X 38.3, so U1 (now on the top face) brings its 8–5 pins straight to J2's 5–2 pins. J4 (J9-3) moves to the bay's −Y half and J3 (J9-2) to its +Y half, with U2 under J3. All four mated plugs are rebuilt on the real headers in `pcb_integration.pcb09_mated_plugs()`. The J9-3 plug top (Z 115.5) is 0.1 mm under PCB-05's +Y edge plug reserve; W26's dress is a harness item (ME-07).

**Check.**
- `check_pcb09_mount.py` 7/7 PASS with the extension.
- Nightly DRC with schematic parity, all severities: 0 violations, 0 unconnected, 0 parity issues.
- `check_pcb09_fit.py` 5/5 PASS with the real KiCad parts:
  - the core matches the droid board, underside at Z 106.450;
  - the socket model sits on the Pi header plastic (−0.03 mm, model 8.5 mm);
  - every part and plug clears the robot by 0.2 mm;
  - the real parts slide in with the tray.

## D-093

> **Changed 2026-12-31.** There are no rear charge or balance ports: the pack is charged at its own plugs ([D-156](#d-156), [D-158](#d-158)). No custom boards are left either ([D-157](#d-157)). Minimal safety, bought modules and charging with the robot off stand.

**2026-11-06 · Architecture: minimal safety, off-board charging, bought power and audio modules (replaces RP-02 `BD-01`; CH-021, CH-025, CH-041–CH-043, CH-083, CH-086, BO-002–BO-005, BO-007, BO-012–BO-017) · ACTIVE; nothing applied to BOM, CAD, harness or board folders yet; HOLD on module selection and India stock**

**Why.** Fourteen custom boards, each needing fab, assembly, bring-up and possible revisions, is too slow for v1. The count and almost all of the bring-up risk came from the RP-02 safety architecture, not from the robot's needs. That architecture asks for a hardware permit chain with an LTC4368 surge stopper, latching e-fuses with hold-up and sequencing, a hostless JEITA charger, watchdogs on both carriers, a fresh-arm latch and an `ENERGY_OK` comparator. RP-02 `BD-01` made the power boards custom because no module gives that behaviour. [constraints.md](../00-foundation/constraints.md) asks for safety "proportional to Makad's plausible hazards", which for a ~1 kg desk robot with 1.8 A-stall gearmotors, small servos, a fused 2S1P pack and a bought protection board is much less. The full review and change map are in [simplification-plan.md](../../archive/build-records/simplification-plan.md).

**Decision** (builder, 2026-11-06):

1. **Minimal, scrappy safety.** No permit chain, arm latch, e-fuses, hold-up, sequencing, current comparators or C2 watchdog. **Replaces RP-02 `BD-01`** for the build: bought modules may be installed in the robot, and a custom board is made only where nothing bought fits the geometry or the interface. Kept: PCB-01 TIFPS0629 ([D-019](#d-019)), the 15 A fuse, the AC72ABD cell breaker, the PCB-10 watchdog and AND gate that hold both DRV8833 `nSLEEP` low, and the SMBJ8.5A + bulk at each #3297 `VM` (power-boards §2.2).
2. **The pack is charged outside the robot** by a bought 2S balance charger with a Li-ion 4.20 V/cell mode, through a rear-panel **charge port + balance port** (XT30-class + 3-pin). Modes are `OFF` and `ON`; charging happens only in `OFF` (an operating rule). This closes foundation item CON-TBD-09.
3. **Bought, not designed:** PCB-02 (pushbutton power switch module + INA226/219 monitor; the charger is gone), PCB-03 (two buck-boost modules), PCB-04 (two 5 V bucks), PCB-05 (MAX98357A breakout, BO-007 promoted from bench to installed), PCB-06 (four I²S mic breakouts with an L/R pin, INMP441 class) and PCB-07 (SPI 6-axis breakout on the existing `J10-7` pinout). **PCB-13 is deleted.**
4. **Custom boards that remain:** PCB-08, 09, 10, 11, 12, 14, 15. PCB-09, 10, 11 and 15 keep rev A with no re-spin. PCB-08 drops the permit/status sideband and gains the yaw servo plug (`+11V1_YAW`, GND, `SERVO_DATA`; was PCB-03 `J3-5`). PCB-12 drops the TPS3436 watchdog, `ARM_REQ` and the READY pair. PCB-14 is unchanged. Boards already designed keep their connectors; each module gets a pigtail ending in the connector the board expects.
5. **Sub-decisions:**
   - **Power button:** press-to-on, firmware off. The button is also read by a GPIO; firmware shuts the Pi down, then drives the switch's OFF input. `J-PK` stays the hard isolator.
   - **Monitor:** read by the Pi.
   - **5 V bucks:** two. One for the Pi (5.1 V, ≥ 5 A); one shared by C3, amp, C2 and display.
   - **Pack NTC** (CH-025): dropped.
   - **PCB-12:** fit-check the Waveshare ESP32 Servo Driver in the head first; design the simpler carrier only if it doesn't fit.
   - **Mics:** four, on two I²S lanes (SDI0 front pair, SDI1 rear pair). Spatial hearing (`CAND-01`) stays possible. Needs a custom overlay adapted from the HiFiBerry DAC8x/ADC8x one, on its own GPIO 18–22 group, and an audio hub with a series resistor per clock branch.
   - **Yaw rail:** adjustable buck-boost set to 11.1 V.
   - **IMU mount:** a printed adapter on the existing J15A holes.

**Supersedes:**
- RP-02 `BD-01`, `BD-05`, `BD-07`, `BD-09`, `BD-11`, `BD-13` and `brownout-restart-contract.md`, for the build. `BD-10` stays on PCB-10 only.
- [D-036](#d-036), [D-040](#d-040), [D-066](#d-066), [D-069](#d-069), [D-082](#d-082) to [D-091](#d-091).
- In part: [D-037](#d-037) (the four mic port positions stay), [D-038](#d-038) (DRV8833 facts, `VM` TVS/bulk and TIFPS0629 acceptance stand), [D-041](#d-041) (the mushroom stays and drives the power switch) and [D-067](#d-067) (CR-01 stands).

**Amends:**
- [D-035](#d-035): the bench amp is the installed amp.
- [D-047](#d-047): yaw rail from a bought module at 11.1 V, servo current limit below the module's 2 A.
- [D-064](#d-064): the design batch is PCB-08, 12 and 14.
- [D-068](#d-068): PCB-10 `J10-12` unused; a series Schottky in `W11` against USB back-feed.

The PCB-02, 05, 06 and 13 KiCad work is archived in place as v2 reference.

**Changed now.** This ledger entry, and the PCB-09 branch merged to `main` (D-092 kept). [simplification-plan.md](../../archive/build-records/simplification-plan.md) holds the change map by area (§4).

**Unverified / risks** (plan §5):
- The Pololu Big Pushbutton Power Switch MP is about 8 A continuous against a ~10.2 A peak; pick HP or prove MP on the bench.
- A balance-lead break must fit the ≈ 8 mm pack channel (H-07).
- C3 USB can back-feed a buck output through `J10-1`.
- The four-channel overlay is unproven on RP1.
- I²S clocks fan out to five loads.
- Pololu stock in India is patchy (D-066 source rule).
- Module volume in the PCB-03/04 bays.

**Next.**
1. Select modules and check India stock.
2. CAD in `final/v1/cad`: bays, rear panel, pack channel, mic/amp mounts, IMU adapter, mass/CoM.
3. Rewrite the harness and update the docs.
4. Design PCB-08, 12 (after the Waveshare fit check) and 14; one fab order for the seven boards.
5. Bench: TIFPS0629 acceptance, the four-mic overlay with loose breakouts before the shell is printed, then tests N1–N11.

## D-094

**2026-11-07 · Bought module selection for D-093 (CH-021, CH-041–CH-043, CH-086, BO-002, BO-005, BO-007, BO-016; [module-selection.md](../../archive/build-records/module-selection.md)) · SELECTED, not ordered; not a purchase list yet: M1–M5, M9 and M13 are bench-gated, M6 and M10–M12 have their source open**

**Why.** D-093 replaced seven custom boards with bought modules. Level 3 of the [plan](../../archive/build-records/simplification-plan.md#7-levels-of-work) picked each part, read the India listings and the vendor data, and checked each part against the robot's rails and connectors.

**Decision** (builder approved, 2026-11-07). Details, sizes and sources are in [module-selection.md](../../archive/build-records/module-selection.md) §1.

| # | Function | Part | India source |
|---|---|---|---|
| M1 | On/off latch | Pololu #2813 Big Pushbutton Power Switch **HP** (4.5–40 V; "16 A continuous at 12 V without exceeding 150 °C"; OFF < 0.2 µA), wired press-to-on; firmware turns it off through its OFF input | Fab.to.Lab ₹1,275 |
| M2 | Head pitch/roll 5.5 V | Pololu #2572 S18V20ALV set to 5.5 V | Fab.to.Lab ₹2,700 |
| M3 | Yaw 11.1 V | Pololu #2572 S18V20ALV set to 11.1 V | Fab.to.Lab ₹2,700 |
| M4 | Pi 5 | Pololu #4082 S13V30F5, 5 V buck-boost | Fab.to.Lab |
| M5 | C3, amp, C2, display | Pololu #4082 S13V30F5 | Fab.to.Lab |
| M6 | Pack voltage/current | INA226 board; D-094 initially proposed R010, superseded by the D-096 electrical audit. Full-bus shunt value OPEN, read by the Pi | Open (Probots out of stock, shunt unstated) |
| M7 | Base IMU | Adafruit #4438 LSM6DSOX on `J10-7` (SPI) | ThingBits, Fab.to.Lab, Mouser India |
| M8 | Speaker amp | SmartElex MAX98357A breakout (BO-007, promoted to installed) | Robocraze |
| M9 | Mics | 4 + 1 spare INMP441 I²S modules (front pair SDI0, rear pair SDI1) | RoboBazar, Techiesms, Robocraze and others |
| M10 | Charger (off-board) | ISDT PD60, LiPo mode (4.20 V/cell), 1–2 A; fallback ToolkitRC M4 or genuine SkyRC iMAX B6 class | Open (pre-order / sold out) |
| M11 | Charger supply | BO-016 USB-C PD adapter (≥ 30 W, 15 V PDO, BIS), kept; exact model still to choose | Open |
| M12, M13 | Ports and small parts | XT30 panel port + JST-XH 3P balance port + XT60→XT30 lead; SMBJ8.5A + bulk at each `VM`; SS34-class Schottky in `W11`; perfboard audio hub | Generic |

**Amends D-093:**
1. **Pi supply** is a 5 V, 3 A buck-boost (S13V30F5), not a 5.1 V ≥ 5 A buck. The D24V50F5 needs 6 V in and drops about 1.5 V at 5 A, so it falls out of regulation before the 6.0 V low-battery stop. A Pi 5 on a non-PD supply assumes 5 V / 3 A and limits USB to 600 mA (Raspberry Pi RP-009856).
2. **The shared 5 V rail** uses the same S13V30F5.
3. **Q5 resolves to the simplified custom PCB-12.** The Waveshare ESP32 Servo Driver is 65 × 30 mm against the head's 18 × 23.5 mm C2 bay, and it carries a plain ESP32.
4. **Risk R1 stays open as a thermal check.** The HP's 16 A is rated at a 150 °C board, which a closed PETG body can't accept; test N1 sets the usable rating.

**Changed.**
- [module-selection.md](../../archive/build-records/module-selection.md) is SELECTED.
- [simplification-plan.md](../../archive/build-records/simplification-plan.md) level 3 is done.
- The 04-pcbs register, workflow tracker, and PCB-04 and PCB-12 READMEs are updated for the Pi supply and PCB-12.
- BOM rows follow at plan level 6.

**Unverified** (acceptance gates in [module-selection.md](../../archive/build-records/module-selection.md) §3, pass criteria in the plan's bench register (§4.12); a second review on 2026-11-07 corrected the M1 rating, prices and STEP note before this entry was committed):
- M1 temperature in the closed body (N1).
- M2 head-stall capacity (N2(b), with the servo current limits set; no rated ≥ 3 A fallback chosen yet).
- M3 yaw load and braking at a 6 V pack (N3).
- M4 voltage at the Pi (new N12: ≥ 4.90 V at the module unloaded, ≥ 4.80 V at the Pi through boot and stress, no throttling flag; a ≥ 3 A regulator settable to 5.1–5.2 V if it fails).
- M5 start-up and peak loads.
- `VM` peak under 11.8 V (N4; the SMBJ8.5A alone clamps up to 14.4 V).
- The `W11` Schottky (N8).
- Sources for M6 and M10–M12.
- Outlines of M6, M7 and M9.
- Pololu publishes a STEP for the S13V30F5; the others are checked at level 4.

**Next.** Plan level 4 (CAD) with these outlines, and level 6 (BOM).

## D-095

> **Changed 2026-12-31.** The rear panel is plain, with no charge or balance port ([D-158](#d-158)). The current monitor and the button buffer are gone ([D-157](#d-157)).

**2026-11-07 · Final v1 CAD for D-093/D-094: bought modules, three bays, rear-panel ports, balance lead, mics, amp, IMU, PCB-08 plug (plan level 4; `final/v1/cad`) · ACTIVE; CAD only: all module outlines but the Pololu STEPs and the LSM6DSOX are UNMEASURED; mounts not printed**

**Why.** D-093 replaced PCB-02 to PCB-07 with bought modules and deleted PCB-13; D-094 chose the parts. Level 4 of the [plan](../../archive/build-records/simplification-plan.md#7-levels-of-work) makes the whole-robot model match. The builder asked for it in ten steps (2026-11-07); every edit is in `final/v1/cad/makad-v1.step.py` (droid cuts, adds, inserts and removes); no subsystem source changed.

**1. Module models.** Pololu publishes STEPs for all three Pololu modules (S13V30F5 0J1808, S18V20x 0J1416, #2813 0J1405), now in `final/v1/cad/purchased/` with their drawings; hole positions were read from the STEPs. The INA226 (M6), MAX98357A (M8) and INMP441 (M9) are boards drawn from listings and vendor drawings with a clearance margin, labelled `UNMEASURED`. The LSM6DSOX (M7) comes from Adafruit's EAGLE board file (25.4 × 17.78 mm, two Ø2.5 holes 20.32 apart). A new top-level group, `Bought modules`, holds one subgroup per module (M1–M9, M12, M13) with its fixings, beside `Custom PCBs`.

**2. Dropped boards removed.** `DROID_REMOVES` drops the PCB-02, 03, 04, 05, 06 ×4, 07 and 13 placeholders with their plugs and reserves (and W16). The PCB-02 edge frame, the PCB-05 bosses, spacers and J5-7/J5-x edits, and the PCB-13 relief are gone from the tables. `pcb_integration.py` installs four KiCad boards now (PCB-09, 10, 11, 15). PCB-08 loses its J8-3/J8-5 sideband headers.

**3. Bays.**
- **Rear (was PCB-02).** A printed rear-bay plate in PCB-02's plane carries the switch (M1) and INA226 (M6) in cradles on its +X face: rims 0.25 mm clear, open on the wire edge, 1.5 mm pads for solder tails, board held with VHB foam (E). The #2813 has no mounting holes; its four Ø2.18 holes are the power terminals. Two legs and arms bolt to the rear lower cross rail's −X face with M3 × 16 into M3 × 6 inserts. The screws are driven from the rear through counterbores with the panel off. The charge splice (AWG16 butt splice, heat-shrunk) is tied beside the plate's −Y edge.
- **Tub (was PCB-03).** One printed plate lies on the front deck strips over the tub opening. Its two rear arms run past the IMU to the rear deck strip. Fixings: M3 × 6 into M3 × 4 inserts through the 4 mm deck at the rear, and M3 × 8 into M3 × 6 inserts in the front crossmember. The plate has a 0.6 mm relief over the ballast's countersunk heads. Both S18V20ALVs sit on 2.5 mm bosses with M2 × 5 thread-forming screws, long axis along Y, terminals at the Y ends. The module tops are at Z 70.6, 7.4 mm under the signal trunks.
- **Tray (was PCB-04).** Both S13V30F5s hang from the compute tray, components down, on M2 × 5 F-F round standoffs: M2 × 5 from the tray top, M2 × 4 from below. All four standoffs land on solid tray bars, clear of the vents. The lowest part is at Z 69.9, 7.4 mm over the motor-cable reserves. Nothing new is below Z 63 or over the pigtails (the D-072 keep-out).

**4. Rear panel.** The PCB-13 pad keeps its outline. Its USB-C pocket, receptacle hole, pin relief and pilots are filled. An XT30U female (charge, Y −8) and the body-side balance lead's XHP-3 plug (Y +8.5), parked face-out, go in through openings 0.2 mm clear, with mouths about 1.2 mm inside the sloped skin. The XT30 is epoxied (E). The mushroom well is unchanged (measured against the body source). Polarity marks go on at the print stage.

**5. Balance lead (R3).** The channel is **13.5 mm wide** where the break sits, not 8 mm: the 8 mm figure was the NTC break's reserve (H-07). The break is a **JST PA 2.0 mm wire-to-wire pair** (PAP-03V-S, 8.0 × 5.8 `D`; PALR-03VF, 7.4 × 6.3 `E`; 3 A, locking). It lies where the NTC break was, turned so 6.3 mm crosses the channel, leaving room for the body-side lead's loop beside it. It slides back to the tub window and through it with the pack out, like J-PK. The body-side lead loops back, rises through a new Ø5 hole in the front deck, runs aft under the left driver and under the cross rail, then across the rear deck to the port. A JST-XH 3P (9.9 mm) in the same place does not fit beside the loop (planted in the check). It would fit only with the loop routed elsewhere.

**6. Audio.**
- **Amp (M8).** It sits near the speaker, not on the old PCB-05 bosses (those were removed in step 2): a bracket fused to the frame's front +Y post, with the amp in a cradle facing the speaker.
- **Audio hub (M13).** The perfboard is on the bracket's back on two M2 × 4 screws.
- **Mic bosses.** Redesigned for 14 × 14 mm INMP441 boards at the same four D-037 ports. Each board sits 1.6 mm deep in a 15 × 15 pocket, its inboard face flush with the old seat at |Y| 71.3, so nothing passes |Y| 68.5. A foam gasket ring in the pocket floor seals the port. Two M2 × 4 screws (as PCB-06) with DIN 9021 Ø6 washers beside the board clamp its edges. Worst-case washer overlap is 0.6 mm.

**7. IMU.** A printed adapter on the existing J15A pilots (two M2 × 6 thread-forming) carries the LSM6DSOX on two M2 × 5 into 2 mm bosses. The chip is within 0.1 mm of PCB-07's in XY. The board stays behind the tub-bay plate (X 30), so either can go on first.

**8. PCB-08.** The yaw servo plug (Feetech 5264-3P, `J8-8` proposed) is a top-entry header where J8-3 was, with its mated plug above, clear of the yaw cassette and the riser.

**9. Checks** (all in `final/v1/cad`, about 1–2 min each, JSON reports beside them):

| Script | Result |
|---|---|
| `check_bay_rear.py` | 23/23 |
| `check_bay_tub.py` | 37/37 |
| `check_bay_tray.py` | 24/24 |
| `check_rear_panel_ports.py` | 15/15 |
| `check_balance_channel.py` | 15/15 |
| `check_mic_bosses.py` | 64/64 |
| `check_amp_mount.py` | 14/14 |
| `check_imu_adapter.py` | 18/18 |
| `check_pcb08_servo_plug.py` | 5/5 |
| `check_d095_mass.py` | 5/5 |
| `check_pcb_integration.py` | PASS: 4 boards (PCB-09, 10, 11, 15), no static or cross-board interference, bought modules as obstacles |

Retired, in git history: `check_pcb02_back_face`, `check_pcb02_j9_courtyard`, `check_pcb02_mount`, `check_pcb05_fit`, `check_pcb05_mount`, `check_pcb06_fit`, `check_pcb13_fit`, `check_pcb13_relief`, and body `check_charge_inlet`. Their shared helpers moved to `module_checks.py`, and the PCB-09 checks now import from it. Body `check_mic_mounts.py` still tests the body source's PCB-06 bosses; `check_mic_bosses.py` covers the droid.

**10. Mass and tipping.** The register is still the hand-kept `MASS_ROWS` in body v1. `check_d095_mass.py` applies D-095 on top of it:
- removes the PCB-02, PCB-13, PCB-03, PCB-04 and PCB-07 rows (−94.0 g) and the PCB-05/06 shares of `BODY_AUDIO` (−9 g);
- adds the modules (D for the Pololu parts, E for the rest), the measured prints and hardware, the balance lead and the measured printed-part volume changes against `a6affd42`, the last commit before D-095 (pinned, since HEAD now includes D-095).

**Mass: 2647.8 → 2628.5 g. CoM (18.07, 1.15, 109.45) → (18.68, 1.28, 109.70) mm. a_tip neutral 1.620 → 1.670 m/s², worst head pose 1.596 → 1.646, against 1.582.** The heavy rear boards left, so the CoM moved forward.

The 1.763 quoted for this step is the chassis-only D-026 figure. Body v1's whole-robot register had read 1.620 before this change.

**Changed.**
- `final/v1/cad`:
  - `makad-v1.step.py` (D-095 section, tables, `Bought modules`; emptied groups now drop out);
  - `pcb_integration.py`, `check_pcb_integration.py`;
  - the new checks and `module_checks.py`;
  - `finish_colours.py` (the three prints deep slate);
  - `purchased/`.
- [final/v1/README.md](final/v1/README.md).
- [module-selection.md](../../archive/build-records/module-selection.md) §3: STEPs, M12, outlines.
- [PCB-08 README](../../archive/custom-pcbs/04-pcbs/pcb-08-yaw-junction/README.md).
- [simplification-plan.md](../../archive/build-records/simplification-plan.md): level 4 done.
- Both whole-robot STEPs rebuilt (`--force`, 2026-11-07; the build needed `makad-v1.step.py` to put its own folder on `sys.path` for `pcb_integration`).

**Unverified.**
- Every UNMEASURED outline (M6, M8, M9) and the INMP441 port position: re-measure on receipt and re-run `check_rear_panel_ports`, `check_bay_rear`, `check_amp_mount` and `check_mic_bosses`.
- The JST PA plug dimensions (PALR-03VF read from a garbled datasheet table) and its India source.
- XT30 epoxy retention and the cradle VHB hold.
- Thread-forming M2 in PETG bosses (BO-013 family) and M2 × 5 F-F standoff engagement (2.0 mm).
- Wire bend room at the S13V30F5 pins and the S18V20ALV terminals beyond the measured corridors.
- The new mass rows are estimates except the Pololu masses and the measured prints and hardware.

**New parts for level 6 (BOM).**
- Rear bay: 2 × M3 × 16 ISO 7380, 2 × M3 × 6 inserts.
- Tub plate: 2 × M3 × 6 and 2 × M3 × 8 ISO 7380, 2 × M3 × 4 and 2 × M3 × 6 inserts.
- S18V20ALVs: 8 × M2 × 5 thread-forming.
- S13V30F5s: 4 × M2 × 5 F-F standoffs, 4 × M2 × 5 and 4 × M2 × 4 screws.
- IMU: 2 × M2 × 6 and 2 × M2 × 5 thread-forming.
- Mics: 8 × M2 × 4 thread-forming, 8 × DIN 9021 M2 washers, 4 foam gaskets.
- Audio hub: 2 × M2 × 4 thread-forming.
- Balance and charge: JST PA pair (PAP-03V-S, PALR-03VF, SPHD/SPAL contacts), XHP-3 with SXH contacts, XT30U female, an AWG16 butt splice, VHB foam.
- Three new prints: tub-bay plate (8.3 cm³), rear-bay plate (5.5 cm³), IMU adapter (1.0 cm³).

**Next.** Level 5 (harness) routes from these reserves: the balance lead, the charge splice and the module pigtails. H-07's NTC break is now the balance break. Level 6 adds the parts above.

## D-096

> **Changed 2026-12-31.** There is no charge branch and there are no star splices: the power switch board joins the rear wires ([D-158](#d-158)). The signal plugs are the five of [D-157](#d-157).

**2026-11-07 · Harness / D-093 body-lift and distribution (plan level 5) · TOPOLOGY ONLY; electrical HOLD lifted 2026-11-15 by [D-108](#d-108); no harness built or fit-checked**

**Decision.** The fused AWG16 pack pair crosses the chassis/body joint at `J-BAT` and reaches the rear unswitched charge splice. The XT30 charge port branches there. M1 switches the other branch; M6's shunt (CH-099 value OPEN) is in series with **all** switched positive loads. An insulated crimped AWG16 positive star sits directly after M6 `IN−`, beside a negative return star on the rear-bay plate. One AWG16 switched pair crosses back to the tub plate at `J-CHASSIS`, where rated splices feed both #3297 drivers and both S18V20ALV modules. The S18 outputs each cross the joint at a separate Micro-Fit 3.0 pair (`J-S18-H`, `J-S18-Y`). M4/M5 remain body-side. This keeps the existing D-095 module locations and avoids separate body breaks for four chassis input branches.

**Body lift.** After `J-PK` and the PA balance break have been opened to remove the pack, unplug four power pairs (`J-BAT`, `J-CHASSIS`, `J-S18-H`, `J-S18-Y`) and seven signal leads (`W29/30/31/32/33/34/36`) at the body. **11 plugs** total; a rear-panel charge-lead service pair, if needed for panel extraction, is additional. The head and body connectors retain their designed far ends. [05-harness](05-harness/README.md) is the wire, pinout, calculation and service schedule.

**Implementation and limits.** JST PA/XH balance contacts are pre-crimped AWG24 tails, avoiding a third crimp tool. Pi I²C1 uses GPIO2/3 for INA226; GPIO12 senses the button through a measured/qualified pack-voltage interface and GPIO13 commands M1 OFF. Do not tie the M1 ON pad directly to a Pi GPIO. The rear star and four new body-lift plugs are **not yet reserved in D-095 CAD**; mock up, then add a targeted final-v1 CAD check if geometry must change. Cut lengths, connector part numbers, M6 board/shunt, switch interface and 11-plug access remain open. N1, N2, N3, N4, N8 and N12 in the simplification-plan bench register gate the relevant power paths.

**Electrical audit correction (2026-11-07).** The first Level 5 draft reused the superseded 10.2 A pack peak. Recomputing the D-093 modules at 6.0 V, 90% conversion efficiency, 3 A Pi, 2.8 A head, 2.4 A yaw, 1.5 A shared 5 V and 4 A drives gives **about 16 A coincident demand**. The chosen S18 modules may current-limit before delivering those stalled outputs; that does not validate the rails. The 10 mΩ M6 shunt would dissipate **2.56 W** at 16 A, while the selected minimum is 1 W; the assumed Micro-Fit+ 13 A contact rating is exceeded and the 15 A fuse needs time-current coordination. The three external balance taps also bypass the main fuse/PCB-01 output FETs, so cell-end short protection and charger fault behaviour need a design and current-limited fault test. [Harness §6](05-harness/README.md#6-electrical-and-mass-estimates) marks the path HOLD until these are resolved.

**Candidate resolution reviewed, not adopted.** A proposed 1.0 A limit per head servo plus 1.5 A yaw gives ~13 A *if those limits act immediately* at a true 6.0 V module input. Received-servo current waveforms, register behavior and torque margin are not yet known. The 13 A Micro-Fit+ rating is for continuous temperature rise; a short 16 A pulse may be acceptable after repeated-pulse thermal checks. The 15 A fuse also needs its time-current curve **and ambient derating**, and Pololu's HP switch is only 6 A continuous at its published 55 °C board condition in still air. A 5 mΩ/2 W INA226 shunt would dissipate 1.28 W at 16 A and reach the INA226's ±81.92 mV input limit at 16.4 A, leaving little range for source sag; select a measured shunt value with margin and recalibrate. Three cell-end balance fuses are a design candidate, not a BOM line until their clearing behavior, charger compatibility, insulation and pack CAD fit are checked. No D-097 is recorded as accepted on these assumptions alone.

## D-097

**2026-11-07 · BOM reconciled to D-093–D-096 (plan level 6) and firmware requirements recorded (plan level 8); PCB-09 GPIO access gap found · ACTIVE for the register; nothing ordered; the D-096 electrical HOLD stands**

**Why.** [BOM.csv](BOM.csv) still listed PCB-02, 03, 04, 05, 06, 07 and 13 and the pack NTC as live items, and had no rows for the D-094 modules or the D-095 prints and hardware. The protection jobs D-093 moved into firmware had no written requirements.

**BOM (level 6).** Only the rows below changed; every other line is byte-identical.

**Superseded (14 rows), status `SUPERSEDED`, procurement `DO NOT ORDER`, each naming its replacement:**
- CH-041, CH-042 and CH-043 (PCB-02/03/04);
- CH-025 (pack NTC);
- BO-002, BO-003, BO-004, BO-005, BO-012, BO-015, BO-017 and BO-064 (PCB-05/06/13 and their parts);
- HN-005 (the NTC break).

CH-046 was already superseded.

**Rescoped (12 rows):**
- CH-021: the bought LSM6DSOX, SELECTED.
- BO-007: promoted from bench to the installed amp.
- BO-006: audio cables to the hub.
- BO-013 and BO-014: INMP441 clamps and gaskets.
- BO-016: the charger's PD adapter.
- BO-018: drives the switch's press-to-on input.
- CH-083 (PCB-08): adds the yaw plug.
- CH-086 (PCB-12): drops the watchdog.
- HN-001, HN-002, HN-003 and HN-006: D-096 topology and counts.

**New (18 rows):**

| Rows | Item | Status |
|---|---|---|
| CH-096 | Power switch | SELECTED |
| CH-097 | 2 × S18V20ALV | SELECTED |
| CH-098 | 2 × S13V30F5 | SELECTED |
| CH-099 | INA226 | **OPEN**: shunt value not chosen |
| CH-100 | ISDT PD60 | CANDIDATE |
| CH-101 | XT30 port and adapter lead | CANDIDATE |
| CH-102 | JST PA break and XH port | CANDIDATE |
| CH-103 | Cell-end balance tap fuses ×3 | **OPEN** |
| CH-104 | VM protection sets | CANDIDATE |
| CH-105 | `W11` Schottky | CANDIDATE |
| CH-106, CH-107, CH-108 | The three D-095 prints | DESIGN |
| CH-109, CH-110 | M3 and M2 mounting hardware | CANDIDATE |
| BO-066 | 5 × INMP441 | SELECTED |
| BO-067 | Audio hub | DESIGN |
| BO-068 | Mic clamp washers | CANDIDATE |

The SELECTED rows are design choices with bench gates in their `release_check`; they are not purchase approval. CH-099 and CH-103 are `OPEN` placeholders that keep the D-096 shunt and balance-fuse gaps visible in the register. They are not orderable lines; D-096 sets what closes them.

**Firmware (level 8).** [04-software/firmware-requirements.md](04-software/firmware-requirements.md), 26 requirements with their tests:
- **C0 power and battery:** INA226 loaded-voltage stop and shutdown with peak filtering, button-off through M1's OFF input, non-PD 3 A mode, throttle logging.
- **C2 servos:** the Feetech max-torque register as the first-instant current cap, with protection current/time as backstop; a measured yaw torque check; 11.1 V tables.
- **C3 base:** watchdog as the hardware motor stop, `MOTOR_PRESENT` always low, `V_bus` from C0, LSM6DSOX on `J10-7`.
- **Audio:** the custom GPIO 18–22 I²S0 overlay for four mics plus playback, proved on loose breakouts before the shell is printed.

**Found: PCB-09 rev A cannot reach D-096's control pins.**
- D-096 puts the button sense on GPIO12 (header pin 32) and the M1 OFF drive on GPIO13 (pin 33). PCB-09 rev A leaves both unconnected, and its full SSW-120 socket covers the header (PCB-09 HA-02).
- I²C1 reaches the INA226 only through PCB-09's SDA/SCL/GND service pads (D-073). TP5 already carries Pi 3.3 V, but it and the I²C points are 1 mm probe pads, not qualified permanent harness terminations; TP1/TP2 lie in the socket strip.
- **Disposition:** [D-098](#d-098) selects PCB-09 rev B. The board is not fabricated; rev B must be designed, checked and integrated before W40/W44 can be built.

**Also corrected.** The other session's D-096 work added supersession banners to `02-prototypes/RP-02-electrical/README.md` and `power-calculation-ledger.md`. They were reverted before commit (`40a1f8c`) because `02-prototypes/` is read-only ([D-001](#d-001)). The 01-system ledger and 00-foundation edits were kept.

**Not done.**
- The dated subsystem BOM snapshots (01-chassis/v1/BOM.md, 02-body/v1/BOM.md) are not refreshed; refresh them deliberately before a release.
- Plan level 7 (other docs) and level 9 (custom boards) are next on paper. The D-096 electrical HOLD needs bench measurements.

## D-098

**2026-11-07 · PCB-09 rev B service access for D-096 · SELECTED design input; rev B board and CAD proof pending**

**Decision.** Revise PCB-09 before fabrication. Route Pi header physical 32 / GPIO12 to a labelled button-sense termination and physical 33 / GPIO13 to a labelled M1 OFF termination. Provide a mechanically supported, accessible four-wire INA226 termination for I²C1 SDA (physical 3), SCL (physical 5), Pi 3.3 V and GND. A separate controller would add a shutdown command and power-state dependency to an interface the Pi already owns. This is the first deliberate revision of a designed board under D-093; rev A remains the historical verified design, not the fabrication release.

**Why more than three nominal pads.** Rev A already has +3V3_PI on TP5, but TP5 is a 1 mm probe pad. TP1/TP2 are also 1 mm pads inside the full socket's strip and cannot be treated as accessible solder lands after assembly. A design that adds only GPIO12/13 pads while referring W44 to those rev-A points would still leave the INA226 harness unresolved. Rev B may use a compact low-current connector if the populated bay and cable exit pass CAD, or dedicated wire lands with positive strain relief. Freeze its exact footprint, pin order, insulation and service access at level 9; do not count a bare probe pad as a wire termination.

**Electrical boundary.** The M1 ON node may sit at pack voltage. W40 must sense it only through the measured, high-impedance level-shift/buffer interface; the PCB-09 GPIO12 net itself must remain in the 0–3.3 V domain and must not back-power an unpowered Pi when the button is pressed. GPIO13 drives OFF only through a verified M1-compatible interface, with a defined inactive state during Pi reset, boot and halt; check that M1 cannot inject current into GPIO13 while the Pi is unpowered. Do not route pack voltage or switched load current through PCB-09. Confirm INA226 pull-ups, address, and Pi 3.3 V current allowance; label the four service nets so 3.3 V cannot be mistaken for Pi 5 V.

**Release gate.** Update the PCB-09 schematic, layout, generated board outputs and final-v1 assembly model as rev B. Pass ERC/DRC, continuity and short checks on the six nets, populated connector/wire-exit clearance and body-lift access checks, then N1 button/OFF and INA226 tests. W40/W44 and PCB-09 fabrication wait for that evidence. This decision does not lift the separate D-096 pack-current, shunt, fuse, switch or balance-tap HOLD.

**2026-11-08 amendment — INA226 bus.** The rev B routing study found that the two ~40 mm I²C1 runs collide with LRCLK, BASE_TX, a 5 V via, the SDI0 via and ground socket pads at the strip-to-bay transition. An attempted In1 escape also isolated two socket grounds. Use a software I²C bus (`i2c-gpio`) on spare header contacts near the bay for the INA226; leave physical pins 3/5 on their existing TP1/TP2 service routes, without a W44 connection or added I²C1 pull-ups. The draft schematic assigns **GPIO16 / physical 36 to SDA** and **GPIO26 / physical 37 to SCL** and adds two 4.7 kΩ pull-ups to +3V3_PI. GPIO6 / physical 31 is a routing alternate if DRC requires it. These pins are plain GPIO here; UART0/2 `ctsrts` remains prohibited. J6's intended order is 1 3V3, 2 SDA, 3 SCL, 4 GND, 5 BTN_SENSE, 6 PWR_OFF. The bus number is selected from the deployed Pi image and must be verified with the INA226 at address 0x40. The pin pair, connector placement and release remain subject to 0/0/0 parity DRC and populated CAD fit; no new In1 tracks are permitted.

## D-099

> **Changed 2026-12-31.** The star splices are gone from the CAD ([D-158](#d-158)).

**2026-11-07 · Final v1 CAD: D-096 body-lift plugs and star splices placed; chassis front module re-exported with the D-095 features (`final/v1/cad`, `04-print/01-chassis`) · ACTIVE; CAD and export only; harness still on the D-096 electrical HOLD**

**Why.** D-096 defined four body-lift power plugs and two switched star splices with no CAD positions, so nothing proved they fit. The checked-in front-module STL (2026-11-01) predated D-095's balance-lead hole and tub-plate pilots, which put the primary chassis print on hold.

**1. Body-lift plugs and stars.** Placed by surveying the droid tree for free space, as `BODYLIFT` and `bodylift_parts()` in `makad-v1.step.py`, in a new `Bought modules` subgroup "D-096 body-lift plugs and switched star". Mated pairs use the sizes of the existing pairs: Micro-Fit+ 1×2 22 × 8.3 × 10 (as J-PK), Micro-Fit 3.0 1×2 19 × 7 × 10 (as the motor inline pairs). Each is modelled as receptacle and plug halves along X.

| Part | World box (mm) | Notes |
|---|---|---|
| `J-BAT` (MF+) | X −27.5..−5.5, Y −31..−22.7, Z 57–67 | Forward of the rear lower cross rail (X −36..−28, underside Z 61, top Z 69); 0.5 mm from the frame |
| `J-CHASSIS` (MF+) | X −27.5..−5.5, Y 22.7..31, Z 57–67 | Mirror of J-BAT |
| `J-S18-H` (MF3) | X −3..16, Y −38..−31, Z 57–67 | Behind the right motor, under the M5 tray module, toward the −Y head riser |
| `J-S18-Y` (MF3) | X −3..16, Y −29.5..−22.5, Z 57–67 | Beside J-S18-H |
| ± star splices | Ø6.5 × 24 along Y, X −31.75 (+) / −25.25 (−), Z 74.25 | Above the rail, beside M6, clear of the rail uprights at Y ±14 |

The obvious first positions behind the rail failed: the rail fills X −36..−28 from Z 61 to 69. So did the slot between the rear-bay plate and the rail, which is too narrow for two Ø6.5 splices.

**Check.** `check_d096_bodylift.py`, **26/26**:
- every part 0.5 mm or more clear of the robot's parts, and outside every other reserve (harness trunks, motor pigtails, balance lead, charge splice);
- J-BAT and J-CHASSIS draw 40 mm inward to unmate;
- J-S18-H and J-S18-Y unmate in place: the −X half has 12 mm of axial travel, with 22–30 mm of hand room toward −Y. They cannot be drawn 40 mm in any direction, so unmating them depends on that axial travel;
- stars between Z 71.0 and 77.5.

**Re-run after the change:** `check_bay_rear` 23/23, `check_bay_tray` 24/24, `check_bay_tub` 37/37, `check_imu_adapter` 18/18. Their earlier runs today also passed `check_rear_panel_ports` 15/15 and `check_balance_channel` 15/15.

**2. Chassis front module re-exported.** `export_chassis_front_stl.py` writes `CH-001_CHASSIS_FRAME_FRONT_MODULE.stl` from the droid tree in print orientation (tub bottom down, min corner at the origin, as the 2026-11-01 package) and updates its manifest row. **13/13:**
- Ø5 balance hole open at (52, 47.4), in both the B-rep and the mesh;
- two M3 × 4 pilots through the deck strip at (21, ±24.5) and two M3 × 6 pilots 6.6 mm deep in the crossmember at (83, ±20), each with wall on four sides over the insert depth;
- mesh closed (one zero-area sliver dropped; the old STL had the same one) and volume within 0.0001 % of the B-rep.

Volume 83,965.6 → 83,620.6 mm³ (−345 mm³, the hole plus four pilots); size unchanged at 75 × 128 × 41. Orientation and supports are unchanged, since the new holes are vertical. No other existing chassis print changed in D-095, so the rest of the package stands. **Not yet exported:** the new chassis-side prints CH-106 (tub-bay plate) and CH-107 (IMU adapter), and the body-side CH-108 (rear-bay plate).

**Changed.**
- `final/v1/cad`: `makad-v1.step.py`, `check_d096_bodylift.py`, `export_chassis_front_stl.py` and their reports.
- `04-print/01-chassis`: the STL, `manifest.json`, the README (hold lifted for the front module) and the frame README note.
- [05-harness](05-harness/README.md) §9 CAD reserves; [final/v1/README.md](final/v1/README.md); [simplification-plan.md](../../archive/build-records/simplification-plan.md) level 5.

**Unverified.**
- Lead routes (W03b, W05c, W13, W17) are not string-routed.
- Hand reach for the 11 body-lift plugs is checked at first build.
- Connector part numbers, and therefore exact sizes, are still open (05-harness §3).
- Plug and splice masses sit inside the D-096 harness allowance and are not added to `check_d095_mass.py`.

**Amended 2026-11-07: the three D-095 mount prints exported.** `export_d095_prints_stl.py` writes CH-106 (tub-bay plate, 66.5 × 56 × 5 mm, 8.3 cm³) and CH-107 (IMU adapter, 17.5 × 26 × 4 mm, 1.0 cm³) to `04-print/01-chassis/stl/`, and CH-108 (rear-bay plate, 33.7 × 56.5 × 13.6 mm, 5.5 cm³) to a new `04-print/02-body/stl/`, with manifest rows. **27/27:**
- every mesh is closed and within 0.01 % of its B-rep volume, on the bed at the origin;
- all 14 holes and pilots are open on their axis rays.

All three print flat with no supports in PETG deep slate:
- CH-106 and CH-107 bottom down, as they sit;
- CH-108 on its back (−X) face, with the counterbores on the bed.

CH-108's cradles are drawn around the UNMEASURED switch and INA226 outlines; re-check them on the received parts before printing it. The BOM rows CH-106–CH-108 note the STLs; [04-print/02-body](../04-print/02-body/README.md) is started for CH-108.

## D-100

**2026-11-09 · PCB-08 design inputs: head pitch/roll rail at 6.0 V with the 7/7 power map, signal-only `J8-7`, one generic cassette FFC, and a stepped FH34SRJ pair (CH-083, CH-097, BO-050, BO-062; amends [D-094](#d-094) M2) · SELECTED design input; received FFC, populated fit and N2 still decide**

**Why.** The PCB-08 head-power screen (`04-pcbs/pcb-08-yaw-junction/head_power_drop.py`) gives a 0.255–0.297 Ω loop through the cassette FFC, PCB-14 and four ZIF contacts with the original 7 + 7 conductors. At 5.5 V the head terminals fall below N2's 5.23 V at any realistic current. A 13 + 13 map would have put servo current on `J8-7` beside the RS-422 pairs and `SERVO_DATA`. M2 (S18V20ALV) may deliver only about 2 A with its input near its output; its capacity at the selected 2.4 A ceiling needs N2(b). At 2.0 A and 6.0 V the 7/7 terminals are 5.49 V (0.035 mm copper) and 5.41 V (0.027 mm); the 5.23 V target holds up to about 3.0 A and 2.6 A in the cable-only screen. The 13/13 map is a fallback if measured drop invalidates the selected map.

**Decision** (builder, 2026-11-09).
1. **M2 is set to 6.0 V** (was 5.5 V). The STS3045M is specified for 4.8–7.4 V, and D-046 already preferred 6.0 V once yaw had its own rail. The net keeps its name `+5V5_HEAD_PR` in the existing pinouts until the schematic renames it.
2. **`J8-6` keeps 7 + 7 head conductors** (1–7 positive, 8–14 return), with 2 + 2 for C2 and 2 + 2 for the display. **`J8-7` carries no power**: 1/4/7/9 reference, 2–3 and 5–6 the RS-422 pairs, 8 `SERVO_DATA`, 10–22 isolated and labelled.
3. **Condition:** total head pitch/roll current limited to ≤ 2.4 A by the servo protection settings. The received FFC's measured resistance and N2(b) at the servo terminals confirm it; if either fails, revisit this decision (the 13/13 map is the recorded fallback).
4. **Cassette FFCs:** all three cassette runs (power, sideband, CSI) are **one generic 22-way, 0.5 mm-pitch, 0.3 mm-thick FFC** with a stated contact side (type A or B), cut to the cassette length. Only the CSI run's Pi end must also fit the Pi 5 camera socket, which takes the same 0.3 mm FPC. This replaces the search for a branded 22-to-22 mini-mini cable. The head-side CSI run (PCB-14 to the Camera Module 3's 15-way 1 mm connector) still needs a Pi standard-mini cable; its 22-way end (0.309 ± 0.05 mm on Raspberry Pi's drawing) against FH34SRJ's 0.30 ± 0.03 mm acceptance stays open.
5. **ZIF arrangement on PCB-08: stepped stack.** Both FH34SRJ-22S-0.5SH(99) on the top face, mouths toward +X: outer (`J8-6` or `J8-7`, at the layout) at X 15.7–19.5, inner at X 5.86–9.66, straddling the main plate and the extension. The outer solder tab then has 0.35 mm clearance to the board edge, above D-062's 0.3 mm rule. The inner cable has an assumed 1.0 mm straight exit before bending, climbs 0.95 mm in an S-bend (R 3 mm, 3.24 mm run) and passes over the outer body at Z 114.9–115.2. Plug order: outer cable first and latched, then the inner. The FFCs leave the cassette stacked, so the upper one lands on the inner ZIF.

**Check.** `final/v1/cad/check_pcb08_zif_stepped.py`, **14/14**:
- **Pi survey.** The earlier back-to-back failure was the Pi 5 vendor STEP's bounding box. The Pi's own faces under the extension top out at **Z 99.85**, 11.2 mm under a bottom-face ZIF. Back to back is therefore also geometrically open and stays the fallback.
- Both bodies, the inner stiffener, the S-bend, the raised inner cable, the outer cable and both opened actuators (1.8 mm deep, 3.4 mm high, `E`) clear the robot's parts. The column up to Z 117.2 over the stack is free, so the yaw adapter plate does not limit actuator access.
- The Hirose copper land pattern and recommended 0.1 mm-stencil signal apertures are drafted in `04-pcbs/lib/fh34.pretty`; the assembler must review the stencil. Not covered: the D-052-style 45° fold from the cassette's −Y window (X 26–31, Z 119.8–133, cables on edge) down to the ZIF mouths, and the existing `HARNESS_YAW_FFC_TO_PCB08` reserve (Y −27.5..−24), which no longer matches the ZIF Y span (−40..−27). An 11.5 mm-wide physical mock-up must establish the two-cable fold order before the reserve is revised.

**Changed.** [module-selection.md](../../archive/build-records/module-selection.md) M2; [BOM.csv](BOM.csv) CH-083, CH-097, BO-050; the [PCB-08](../../archive/custom-pcbs/04-pcbs/pcb-08-yaw-junction/README.md) and [PCB-14](../../archive/custom-pcbs/04-pcbs/pcb-14-yaw-rotor-joiner/README.md) inputs; [simplification-plan.md](../../archive/build-records/simplification-plan.md) power tree.

**Unverified.**
- FFC copper thickness and conductor resistance: measure the received generic FFC four-wire.
- The S-bend radius, 1.0 mm straight exit before bending and opened-actuator envelope are estimates (`E`); check them with the received connector and FFC. Hirose specifies the FFC end's 1.5 ± 0.3 mm exposed area and 2.5 ± 0.3 mm reinforcing section, not that straight-exit length.
- Generic FFC on CSI-2: run the CSI stream-error test through the loop and both PCB-14 ZIFs (BO-050 release check).
- Pin mirroring of every cable at PCB-08, PCB-14 and the Pi; dual contacts do not undo a pin-1 ↔ pin-22 mirror.
- M2 at 6.0 V from a 6.0 V pack sits in the buck-boost transition; N2(b) decides its capacity.

**Amended 2026-11-09 (builder): PCB-08 signal ground.** One net, `GND_SIG`, on PCB-08: `J8-4` pin 1 (C0 link GND), `J8-7` pins 1/4/7/9 and `J8-8` pin 1 with the W17 yaw return, so `SERVO_DATA` (single-ended, C2 → yaw servo) returns beside its signal and meets the servo's ground. `GND_HEAD`, `GND_C2` and `GND_DISPLAY` stay separate on PCB-08; PCB-12 bonds `GND_SIG` to C2 logic ground, where all head grounds join. The loop Pi → M4 → star → M3 → W17 → PCB-08 → W24 → PCB-09 → Pi is accepted, with a ferrite/resistor footprint between `J8-4` pin 1 and `GND_SIG` as the fallback. Bench: W24 GND current at yaw stall, C0↔C2 common-mode voltage, `SERVO_DATA` edges at `J8-8`.

**Amended 2026-11-09: FFC fold and conductor convention.** `check_pcb08_ffc_fold.py` (10/10) predicts the W42/W43 path from the cassette window to PCB-08: a 30° on-edge curl, one creased 45° fold down, and a curl to flat; it clears the robot and the CSI drop. **Convention: conductor 1 on the top edge of every cassette FFC.** That gives a straight PCB-08 map (frozen as drawn), and it puts conductor 1 at the −X end of PCB-14's lower ZIF at yaw 0. W42 leaves the window on its clockwise side, so it lands on the outer ZIF (J3). The droid reserves `HARNESS_YAW_FFC_FOLD_*` replace `HARNESS_YAW_FFC_TO_PCB08`. A strip of the received FFC confirms the fold before ordering; it no longer gates the design.

**Amended 2026-11-09 (PCB-08 routed review): M2 at 6.3 V, option A.** The 2.4 A thin-copper FFC screen loses about 0.71 V before PCB-08. At 6.0 V, its 5.29 V cable-only result had just 0.06 V above N2's 5.23 V target. M2's selected setpoint is now **6.3 V**, and the head net is `+6V3_HEAD_PR`. The STS3045M input range includes 6.3 V ([Feetech specification](https://www.feetechrc.com/Data/feetechrc/upload/file/20260622/6391772450858502508927604.pdf)); M2's 4–12 V adjustable range includes it ([Pololu #2572](https://www.pololu.com/product/2572)). The current 7/7 map and ≤ 2.4 A design allowance remain. PCB-08 now has same-net copper fields parallel to its head trunks, but its J5 row narrows both filled fields to about 1.8 mm; **0.02 V board drop is an estimate, not a proven bound**. Even the earlier 0.10 V narrow-trunk estimate leaves about 5.49 V at the servo in this voltage screen. The received FFC's four-wire measurement and N2(b) at 6.0 V pack must confirm terminal voltage and M2 current capacity. Pololu specifies around 2 A when input is near output and warns that its plotted thermal limit is not a continuous rating; if M2 cannot deliver the selected 2.4 A allowance, choose a higher-capacity module or lower the verified current limit by a further decision. This amendment does not clear D-096's electrical HOLD.

## D-101

**2026-11-10 · PCB-14 rev A: straight-through joiner map and a 4.5 mm board pitch (BO-062, BO-058 posts in final CAD, CH-086 input; amends [D-052](#d-052) §3) · SELECTED design input; FH34SRJ sample, FFC fold mock-up and the BO-050 CSI test decide**

**Why.** Laying out PCB-14 turned up two consequences of D-052's drawing that its envelope check could not see:
1. **"1:1" has two meanings on this board.** Both ZIFs are on the +Y face; the lower faces down and the upper faces up, so the upper footprint is the lower turned 180°. With lower contact 1 at −X (the D-100 fold convention), upper contact 1 is forced to +X. Joining contact *n* to contact *n* therefore swaps every lane end for end: 231 crossings and at least 42 vias in an 8 × 14 mm strip at 0.5 mm pitch, hardly routable on two layers. Joining each contact to the one straight above it (*n* → 23 − *n*) needs no vias. Each conductor keeps its X, so electrically the board is one continuous cable.
2. **FH34SRJ's actuator does not open in the stack.** It is a back flip that opens to 90° (Hirose: open depth 3.45 mm; height not published, about 3.4 mm, `E`, as PCB-08 assumed). At D-052's 3.3 mm pitch each ZIF faces the next board's back at 2.5 mm. Boards 1 and 2 could not be opened in place, either the lower ZIFs on the bench or the upper ZIFs through the disc bore. D-052's limit ("≤ 2.0 mm with its actuator open") is a ZIF-height limit that FH34SRJ's closed body (1.0 mm) meets and its open actuator does not.

**Decision** (builder, 2026-11-10).
1. **Straight-through map.** PCB-14 joins lower J1 contact *n* to upper J2 contact 23 − *n*, one straight F.Cu lane each. Nets are named by cassette conductor (`FFC01`…`FFC22`). Cassette conductor 1 enters lower contact 1 at −X and leaves on upper contact 22, also at −X. **PCB-12 input:** the head FFC carries conductor 1 (= cassette conductor 1, = `J8-6`/`J8-7` contact 1 at PCB-08) on its **−X edge**. Travelling +Y in the disc channel at yaw 0, conductor 1 is on the −X side.
2. **4.5 mm pitch.** Board back faces move from Y −4.7/−1.4/1.9 to **−5.725/−1.225/3.275**, putting the FFC planes at −4.5/0/+4.5. The board body narrows from |x| 8.5 to 7.25 (the tabs are unchanged), so its corners keep 1.2 mm to the disc's R10.5 bore. The rotor's two slotted posts are rebuilt for the new slots and widened to Y −6.9. In the droid CAD (`final/v1/cad/makad-v1.step.py`, `PCB14_*`) the old posts come off the rotor (`DROID_CUTS`), the new ones are fused on (`DROID_ADDS`) and the placeholders move (`DROID_MOVES`). Body v1 sources are unchanged.

**Check.** `final/v1/cad/check_pcb14_fit.py` **22/22**, with the rev A KiCad STEP placed three times:
- Cores and ZIFs placed. All three boards clear the robot, the hub, the rebuilt rotor, the disc (measured bore R10.45, pilot to Z 144.4) and each other.
- Tabs sit on the slot floors, with a 0.457 mm shoulder overhang and a 1.0 mm lift gap. The posts stand 0.6 mm from the hub and 1.31 mm inside the spigot. The rotor carrying the boards rises 15 mm into the bench cartridge without a hit.
- Board corners are at R9.24 and upper ZIFs at R8.24, inside the R10.45 bore.
- Opened actuators (3.4 mm high, 1.8 mm behind the body, `E`) keep 0.3 mm to the next board, and 0.87 mm to the bore on board 3. A 3 mm tool column reaches each upper actuator from the disc top.
- Head FFCs rise in their planes and lie flat in the channel. Board 3's cable is lowest, and the stack top is 0.35 mm under the disc top. The cassette tails are 1.55 mm.
- Drum-core fold: square at R7.61 (3.39 mm inside the drum bore); fan-out S-bend R2.57 (`E`, ≥ 2.5).
- Conductor-1 frame as above.

**PCB-14 rev A.** ERC 0/0; netlist audit PASS (44 pins); Nightly parity DRC 0/0/0 on 0.8 mm FR4 with the fab-neutral rules. Lanes are 0.3 mm (the pad width, with a 0.2 mm gap), about 13 mΩ each for 0.5 A on every contact. Fab outputs are marked do not order.

**CSI.** PCB-14 preserves conductor order, so the CSI path is 1:1 to the camera if two things hold, and neither is decided by this board:
- **Pi end:** cassette conductor 1 must land on Pi 5 camera-socket pin 1. That depends on the drop path from the cassette window, which is still a reserve (`HARNESS_CSI_FFC_DROP_TO_PI_CAM`). Verify it when the drop is drawn; a contact-side choice plus one fold fixes a mirror.
- **Head end:** the standard-mini cable's 22-way end goes into the upper ZIF with its pin-1 conductor at −X (contact 22). FH34SRJ's dual contacts accept either face, so this is an installation rule, marked on the silkscreen ("22"). A mirrored CSI cable puts the camera's 3.3 V on a ground conductor; check it with a meter before power.
- The standard-mini end's 0.309 ± 0.05 mm against FH34SRJ's 0.30 ± 0.03 mm remains a sample check (D-100).

**Unverified.** The open-actuator height (`E` 3.4 mm) needs an FH34SRJ sample. If it opens taller than about 3.6 mm, the pitch grows again. The fan-out S-bend and the head-FFC stack are paper geometry; the D-052 fold mock-up now uses the 4.5 mm planes. Mass: three boards at about 0.47 g (was 0.51 g `E`) and six FH34SRJ at about 0.1 g (was 0.4 g `E`); the hand-kept body register is not updated.

**Service order (head off).** Lift board 1's head FFC first: it lies on top of the channel stack. Then do board 2, then board 3.

**Changed.** [PCB-14](../../archive/custom-pcbs/04-pcbs/pcb-14-yaw-rotor-joiner/README.md) design, `cad/` and `fab/revA`; `final/v1/cad/makad-v1.step.py` (`PCB14_*`, rotor posts, placeholder moves) and `check_pcb14_fit.py`; [workflow.md](../../archive/custom-pcbs/04-pcbs/workflow.md); [board register](../../archive/custom-pcbs/04-pcbs/README.md#board-register); [BOM.csv](BOM.csv) BO-062; [PCB-12](../../archive/custom-pcbs/04-pcbs/pcb-12-c2-head-carrier/README.md) input.

## D-102

**2026-11-10 · PCB-12 rev A: signals-only C2 carrier replacing the C2 tray (CH-086; head CAD in final/v1; head harness) · SELECTED design input; received Zero, ST3215-HS bus levels (B5), the head-harness break and bench tests decide**

**Why.** Starting PCB-12 found three gaps in its inputs:
1. **Nothing defined the head harness past PCB-14.** The head FFCs stop at a keep-out under the +Y leg (D-052 open item). Both servos ride the pitch frame, while C2 and the display ride the roll frame.
2. **The C2 bay had no carrier envelope.** The printed tray holds only the bare ESP32-S3-Zero. Its components face the rear, its flat side bears on the tray's 1.2 mm front wall, and the roll crossbar sits 2.6 mm behind.
3. **The Zero's pinout sources disagree.** All agree on the left row (5V, GND, 3V3, GPIO1–6) and on GPIO7–12, but not on the order of TX, RX and GPIO13.

**Decision** (builder, 2026-11-10).
1. **Signals only.** The W42/W43 head FFCs end at a separate FFC-to-wire break in the pitch frame (a head-harness item, still to be designed or bought). That break sends servo power to the two servos, display power to D1, and the rest to PCB-12 on wires. PCB-12 carries:
   - J1 GH7: head link plus C2 power. Pins 1 `GND_SIG`, 2 `C0TX+`, 3 `C0TX−`, 4 `C2TX−`, 5 `C2TX+` (the J9-1 order, D-092), 6 `+5V_C2`, 7 GND.
   - J2 GH2: servo bus. 1 `GND_HEAD_REF`, 2 `SERVO_DATA`.
   - J3 GH3: display RS-485. 1 `GND_DISPLAY`, 2 B, 3 A.
   - All head grounds join here (D-100), each through its own 0 Ω link (R1, R7, R10), so a ferrite can replace any one at the bench.
2. **Envelope.** One 0.8 mm board in the tray's front-wall plane, head-local X −25.0…−24.2, **30 × 43.5 mm** (Y −44…−14, Z 8…51.5). The survey found that space free; the tray was 22 mm wide.
   - The Zero solders by its castellations onto the board's rear face at its old seat. Its position, USB-C and BOOT/RESET access don't change.
   - The transceivers, buffers and headers sit below the Zero (Z 8…28), and the plugs mate from the rear.
   - The **printed tray and its two screws are removed** (`DROID_REMOVES`). Two M2 × 4 button screws at Y −41.5/−16.5, roll-axis height, go through the board into two new crossbar bosses with M2 insert pockets (`PCB12`, `pcb12_world()` in `makad-v1.step.py`).
3. **Circuit.** THVD1451 for the head link, as on PCB-09. C0TX is terminated here (120 Ω) because PCB-09 terminates C2TX, and a 4.7 kΩ pull-up holds the idle state. The servo bus uses SN74LVC1G126 (TX, enabled on DIR high) and SN74LVC1G125 (RX, enabled on DIR low):
   - LVC inputs and disabled outputs tolerate 5.5 V, with Ioff for an unpowered port.
   - There is one 10 kΩ pull-up to 3.3 V and no 12 V pull-up (feetech-link-contract), plus a 47 Ω series resistor and a 10 kΩ DIR pull-down.
   - THVD1450 drives the display RS-485 with DE and /RE tied (10 kΩ pull-down) and no termination. It relies on its fail-safe receiver; the run is short at 115 200 baud.
4. **Zero pins.** Only pads all sources agree on are used: GPIO1 DISP_TX, GPIO2 DISP_DE, GPIO4 DISP_RX, GPIO5 LINK_TX, GPIO6 LINK_RX, GPIO7 SERVO_RX, GPIO8 SERVO_TX, GPIO9 SERVO_DIR. GPIO3 (strapping) and the right-row pads 13–18 are not used. The land pattern (`04-pcbs/lib/generate_esp32s3_zero.py`) is the 2 × 9, 2.54 mm grid of the two community footprints, viewed from the module's component side. The bottom pads are not landed, and the ceramic antenna gets a copper keep-out on both layers.

**Check.**
- **Board:** ERC 0/0. Netlist audit 13/13 on 76 pins, covering the J9-1 order, pair polarity, termination location, the single bond per ground, the single 3.3 V pull-up, complementary buffer enables, the agreed Zero pads and no servo or display power on the board. Nightly parity DRC 0/0/0 with the fab-neutral rules; a scratch copy at a 0.8 mm via minimum flags all 20 vias.
- **Fit:** `final/v1/cad/check_pcb12_fit.py` **7/7**:
  - core placed; the Zero model on its seat;
  - every part and each mated GH plug envelope (9 mm rearward, `E`) clear at neutral;
  - screws through the holes, 1.75 mm from the Zero;
  - bosses 0.09 mm behind the board, fused to the crossbar, 1.8 mm from the display frame;
  - the USB-C and BOOT/RESET reserves free;
  - a 25-pose roll × pitch grid clamped to the motion envelope, closest approach **1.57 mm** (−Y yoke leg at roll −21°, pitch 43°).
- The first layout put J2 in the board's low −Y corner. A placement map showed that corner sweeps into the −Y yoke leg at the roll stop, so J2 moved up into the servo group.

**Unverified.**
- The received Zero's pad positions and pin labels (meter 5V to USB VBUS; GPIO1–9 by firmware toggle) before the land pattern is ordered.
- ST3215-HS VIH/VIL, output high and unpowered leakage (B5), which decide the LVC bus interface.
- Whether the carrier's 20 mm cantilever below the Zero needs support while plugs are mated: about 0.7 mm deflection at 5 N (`E`).
- The Zero's antenna sits over the carrier. Wi-Fi/BLE isn't needed for the wired links, so this is accepted.
- The head harness: the FFC-to-wire break, the routes across the pitch and roll joints, and the head-side reserves `yaw_FFC_x3_*` (still at D-052's planes, not D-101's).

**Changed.** [PCB-12](../../archive/custom-pcbs/04-pcbs/pcb-12-c2-head-carrier/README.md) design, `cad/` and `fab/revA`; `04-pcbs/lib/pcb12.pretty`; `final/v1/cad/makad-v1.step.py` (`PCB12`, tray removal, bosses, screws) and `check_pcb12_fit.py`; [workflow.md](../../archive/custom-pcbs/04-pcbs/workflow.md); [board register](../../archive/custom-pcbs/04-pcbs/README.md#board-register); [BOM.csv](BOM.csv) CH-086; [05-harness](05-harness/README.md) pinouts.

## D-103

**2026-11-10 · PCB-16 head junction: the head FFCs end on a passive board on the yaw disc (new CH-111; head disc M012 and head FFC reserves in final/v1; head harness) · SELECTED design input; the wire-bundle crossings, the CSI path and an FFC strip mock-up decide**

**Why.** D-102 left the head FFCs' far end to a separate head-harness break. The survey for it found that D-052's riser (FFCs up the +Y leg into the pitch frame) is blocked: the pitch servo fills the inside of the leg from Z ≈ 15 to 65 (head-local), against the leg's inner face. A roll × pitch sweep of the head shows the band from the disc top (Z −34.5) to about Z −24 stays clear of every moving part beside the leg foot. The head already reserves everything below Z −30.5 (`SWEEP_FLOOR_Z`) as moving-part clearance above the disc.

**Decision** (builder, 2026-11-10).
1. **A custom passive board, PCB-16, in the yaw frame.** It lies flat on the disc top past the channel's outer end, beside the +Y leg foot: head-local X −62.4…−26, Y 35.5…54, Z −34.5…−33.7, stepped to X −47.6 past the foot's flare. Everything on it, and both FFC arrivals, stays under the sweep floor.
2. **Two FH34SRJ, stepped as on PCB-08.** The near ZIF J1 (mouth at Y 36.0) takes the **lower** channel FFC, which must be **W43 signal**. The far ZIF J2 (mouth Y 43.4) takes the upper one, **W42 power**, by a raised run over J1. The CSI is the **top** FFC and leaves the channel before Y 29.8 (`HARNESS_HEAD_CSI_EXIT_UNROUTED`).
   - **Cassette input:** at PCB-14 this puts W43 on board 3, W42 on board 2 and the CSI on board 1 (D-101's channel stack, board 3 lowest). Confirm with the fold mock-up.
3. **Conductor numbering.** The head FFC reaches PCB-16 with conductor 1 at −X (D-101), and the ZIFs' contact 1 is at +X. So contact *m* carries conductor 23 − *m*. Nets are named by conductor, matching PCB-08's `J8-6`/`J8-7`.
4. **Wire pads, not connectors.** The tilting assembly comes off by unplugging at the far ends: PCB-12 J1/J2, the pitch servo's 5264 and D1. So the junction ends are soldered, with each pad sitting where its net is:
   - J3 (2.2 × 3.5 mm): `+6V3_HEAD_PR` and `GND_HEAD` for AWG20. The GND pad also takes PCB-12's AWG28 `GND_HEAD` reference wire.
   - J4 (1.0 × 2.5 mm column): `GND_SIG`, C0TX±, C2TX± (PCB-12 J1 lead wires 1–5) and two `SERVO_DATA` pads (the servo bundle and PCB-12's J2 lead).
   - J5: `+5V_C2`/`GND_C2` (PCB-12 J1 lead wires 6–7).
   - J6: `+5V_DISPLAY`/`GND_DISPLAY` to D1.
   - The four grounds stay separate on the board; PCB-12 bonds them (D-100).
5. **Fixing.** Two M2 × 4 button screws go into M2 inserts in the disc plate (3.2 mm pockets leave a 0.8 mm floor).

**Check.**
- **Board:** ERC 0/0; netlist audit 10/10 (W42/W43 conductor maps against `J8-6`/`J8-7`, W43 without power, pad maps, grounds separate, `SERVO_DATA` hub); Nightly parity DRC 0/0/0; the rules probe flags all four ZIF tabs.
- **Fit:** `final/v1/cad/check_pcb16_fit.py` **7/7**:
  - board, ZIFs and mouths placed; clear of the yaw-frame parts, 0.3 mm from the leg foot and 0.83 mm from J2;
  - everything under the sweep floor, the highest item being the CSI-exit reserve;
  - 10 mm clear of the moving head over 30 poses;
  - FFC reserves into both mouths, the raised run 0.055 mm over J1;
  - inserts in the plate;
  - conductor 1 on contact 22.
- The head FFC reserves are re-drawn in the droid CAD at PCB-14's D-101 planes (bore riser Y ±4.65, channel to Y 30). The head subsystem's own `yaw_FFC_x3_*` reserves are superseded there and left unchanged.

**Open.**
- The wire bundle's routes across the pitch joint (near its axis, outboard of the +Y leg) and the roll joint, from the two labelled exits.
- The CSI's path to the camera, as an FFC across both joints.
- A strip of the received FFC to confirm the S-bends: about R3 (`E`), 1 mm straight into J1, none into J2.
- Pad sizes against the received wire.
- Mass: +1.34 g (`check_batch_mass.py`).

**Changed.** [PCB-16](../../archive/custom-pcbs/04-pcbs/pcb-16-head-junction/README.md) (new); `04-pcbs/lib/pcb16.pretty`; `final/v1/cad/makad-v1.step.py` (`PCB16`, `PCB16_RESERVES`, disc pockets, screws) and `check_pcb16_fit.py`; [board register](../../archive/custom-pcbs/04-pcbs/README.md#board-register); [workflow.md](../../archive/custom-pcbs/04-pcbs/workflow.md); [BOM.csv](BOM.csv) CH-111; [05-harness](05-harness/README.md) pad map; [PCB-12](../../archive/custom-pcbs/04-pcbs/pcb-12-c2-head-carrier/README.md) input.

## D-104

**2026-11-10 · Head wire bundle across the pitch joint through a hollow −Y trunnion, inside the −Y leg (HD-008, HD-009, HD-010; head −Y leg M011-Y and pitch frame M011-P in final/v1; head harness; amends [D-051](#d-051) −Y pivot; closes D-103's bundle crossings) · SELECTED design input; a wire torsion cycle test, a printed leg-channel coupon and a pull-through mock-up decide**

**Why.** D-103 left the wire bundle from PCB-16 to the pitch servo and PCB-12 unrouted. `final/v1/cad/study_head_cable_passage.py` maps free space in each head frame over 234 clamped roll × pitch poses at 1.25 mm. It found no passage across the pitch joint inside the head: the only crossings are 50 mm or more off the axis, outside the shell, and none reach PCB-12 at 2 mm clearance. Crossings exist within 0.5 mm of the roll axis. The builder chose a hollow −Y trunnion. A survey of the −Y leg then showed the moving head within 0.63–1.0 mm of the leg from Z −15 to 38 (head-local; ear inlay, cradle, skin, saddle). The bundle therefore cannot run beside the leg, and the leg cannot grow without changing head-owned reliefs. An outboard cap over the pad does not fit either: the ear trim band recesses the outer face to Y −56.8. So the bundle runs **inside** the leg, and the trunnion is turned inside out.

**Decision** (builder, 2026-11-10: hollow −Y trunnion; flat bundle inside the leg).
1. **Inverted hollow trunnion.**
   - **Tube:** a Ø10 × 1 aluminium tube (HD-009) is pressed into the −Y leg pad from the outer face and stays yaw-carried (Y −58…−42).
   - **Bearing:** a 6700-2Z (10 × 15 × 4, HD-008) has its outer ring in the pitch frame's boss, which grows from r 6.2 to r 9.5 at Y −51…−43. The seat is Ø15.1, there is a Ø12.6 clearance to the tube, and the boss keeps the stop dowel's hole. The inner ring slides on the tube, so the frame keeps its axial float.
   - **Removed:** the D-051 pin, MR106ZZ, retainer and its two screws (HD-010 superseded). The old recess and insert pockets are filled back to the leg faces.
2. **Closed channel inside the leg.** A 6.4 × 2.6 mm void at Y −55.8…−53.2:
   - **Entry:** from a tunnel through the plinth at Z −27.6…−24.6, 0.6 mm over the D-051 key socket.
   - **Run:** vertical in the waist (X −63.1…−56.7), then straight to the axis.
   - **Exit:** through a 6.4 mm side window into the tube.
   - **Designed walls:** 0.8 mm across, 1.0 mm outboard and inboard. The tube's outboard end is open for pulling the wires and takes a printed plug afterwards.
3. **Bundle.** 2 × AWG24 silicone (`+6V3_HEAD_PR`, `GND_HEAD`; OD 1.4 `E`) and 11 × AWG30 silicone (signals, C2 and display power; OD 0.8 `E`), laid in two rows, about 6.0 × 2.2 mm.
   - **Yaw frame:** from PCB-16's +X exit, along the disc top under the sweep floor (X −25.9…−19.9), across to the −Y leg (Y −46.5…−40.5), up a riser beside the plinth into the tunnel, then the channel and the tube.
   - **Pitch frame:** the wires leave the tube at Y −42 with a free length, so the pitch turn is torsion about the axis. They split there into a servo branch (r 1.2) to the pitch servo lead and a PCB-12 branch (r 1.1).
   - **Roll frame:** the PCB-12 branch crosses the roll joint 1 mm off its axis and runs down to J1/J2.
   - The fan-out at each end, the display leads to D1 and the servo daisy chain stay dressing.
4. **CAD.** All edits are in `final/v1/cad/makad-v1.step.py` (`D104`, `d104_local`):
   - `DROID_CUTS`/`DROID_ADDS` on the −Y leg and the saddle;
   - `DROID_REMOVES` for the D-051 parts;
   - `DROID_INSERTS` for the tube, plug, bearing and nine labelled bundle reserves.

   The head sources are unchanged; the head's own `check_d051_joints.py` still describes D-051.

**Check.** `final/v1/cad/check_d104_head_routes.py` **7/7** (about 1.7 h):
- **Leg edits:** the leg is cut and the D-051 recess filled with 268 mm³; nothing is left in the channel or bore.
- **Channel walls:** grown by the designed walls, they stay inside the leg as drawn (0 mm³ outside). The tunnel floor is 0.6 mm over the key socket.
- **Trunnion:** tube and bearing are seated with no overlap; the boss is 1.0 mm from the leg.
- **Neutral pose:** every yaw-carried item is clear of the yaw parts and PCB-16 (the disc run is 10 mm from J1).
- **Motion:** 30 clamped poses with no clash across frames, including PCB-12 in the roll frame. Nearest gaps:

  | Item | Gap | Nearest part |
  |---|---|---|
  | PCB-12 pitch branch | 1.06 mm | cradle |
  | Boss and bearing | 1.0 mm | −Y leg |
  | Tube | 1.3 mm | boss, through its clearance |
  | Leg channel | 1.5 mm | stop dowel |
  | Servo branch | 2.42 mm | — |
  | Roll branch | 4.7 mm | — |
  | Disc riser | 5.4 mm | — |

- **Assembly:** the tube inserts from outside the leg, and the bundle fits the channel, the tunnel and the Ø8 bore.

**Unverified.**
- **Wire torsion:** 68° of pitch twists the wires over about 4–6 mm of free length past the tube end. This needs a cycle test with the chosen silicone wire before freeze, and the PCB-12 branch at r 1.1 depends on PTFE or thin-wall AWG30 if silicone runs fat.
- **Leg strength:** the closed channel reduces the waist to a box section with 0.8 mm side walls; print a coupon and load it before freeze.
- **Current:** AWG24 on `+6V3_HEAD_PR` covers running current; both servos stalling together relies on the stop limits.
- **Fits:** press fit and tube window alignment are `E`.
- **Mass:** about −1 g net (`E`; pin, MR106ZZ and retainer out; tube, 6700-2Z and the larger boss in). The head A0 register is not updated.
- **CSI:** the CSI FFC still has no path across the joints (D-103 open).

**Changed.** `final/v1/cad/makad-v1.step.py` (`D104`, `D104_Y_RESERVES`, `D104_BRANCHES`, droid tables), `check_d104_head_routes.py`, `study_head_cable_passage.py`; [BOM.csv](BOM.csv) HD-008, HD-009, HD-010.

## D-105

> **Changed 2026-12-31.** The copper balance bar is no longer used either: stick-on wheel weights, only if the robot tips ([D-158](#d-158)).

**2026-11-11 · Camera ribbon across pitch and roll in a free loop behind the head (HD-017–HD-020, BO-062 ×4, BO-050 stock for W45; head rear cover M019, roof guide M010 and yaw disc M012 in final/v1; harness W45/W46; closes D-103's CSI path) · SELECTED design input; a loop flex-cycle test, the full-chain CSI stream test and a printed bracket decide**

**Why.** D-104's free-space study found no internal passage for the CSI's 11.5–16 mm ribbon across the pitch joint, and the hollow trunnion is a Ø8 bore. The builder accepted a visible ribbon outside the head (function over form) and asked for the design best for the ribbon's life and the camera connection.

**Decision** (builder, 2026-11-11).
1. **The yaw crossing stays in the cassette** (W37 → PCB-14 board 1). A loop hung from the body would have to wind through the full yaw travel. The outside loop spans only pitch and roll, from a yaw-carried bracket to the head.
2. **The loop meets the head on the roll axis**, at the rear cover (head-local X −119, Y −1, Z 48.16), and leaves heading straight back along it.
   - Roll turns that point in place, so the ribbon only twists (±21°, 0.3°/mm over the 140 mm free length).
   - Pitch moves it on a 73 mm arc in the X–Z plane, bending the ribbon in its easy direction.
   - The ribbon never bends edgewise.
   - The sides are blocked by the yoke legs; the bottom and off-axis points sway edgewise.
3. **The loop is a 140 mm C-loop** in the head's X–Z plane. The bracket clamp is at X −150, Z 110, heading 15° (forward, slightly up). The loop runs back to X −190, and the cable is clamped at both ends, so all flexing happens between the clamps.
4. **Bracket** (HD-018/019, 15.0 g):
   - **Base:** a printed foot on the disc top behind the head, with 4 × M2 × 6 into inserts in the disc plate (0.8 mm floor). Two rails and an FFC tray run 48 mm past the rim.
   - **Tubes:** two Ø4 × 2 carbon tubes at Y −15 and +13, either side of the loop band.
   - **Top:** a bridge, the loop clamp and a cradle carrying a **fourth PCB-14 rev A** (BO-062 ×4, the same board).
   - **Joiner:** J1 takes the loop cable 2.5 mm past the clamp; J2 takes the static FFC.
5. **Two cables, split at the joiner.**
   - **W45 (static, yaw-carried):** generic 22-way FFC (BO-050 stock), about 355 mm (`E`). It runs from PCB-14 board 1 up the bore and channel, folds 45° out at D-103's CSI exit, lies flat on the disc top and the bracket tray (Y 16.6–28.6, under the sweep floor and clear of PCB-16's rise reserves), climbs beside the +Y tube and folds over the joiner into J2.
   - **W46 (the wear part):** a Raspberry Pi standard-mini 300 mm (HD-017), with its 22-way end in J1 and its 15-way end in the Camera Module 3. It passes the bracket clamp, the loop and the head clamp. Then it climbs the outside of the rear cover under the clamp's 1.2 mm strip, because the roll servo fills the cover's inside on the roll axis. It enters through a slot at Z 80 and runs forward under the roof at Z 80 into the head's own `camera_CSI_exit_and_bend_reserve`. Route length is 292 mm. Replacing it needs only the rear cover open.
6. **Head end** (HD-020):
   - The clamp base is bonded to the 1.6 mm rear cover. The cover can't take inserts, and the roll servo's sweep leaves no room for bosses behind it.
   - The upper jaw pinches the ribbon with 2 × M2 × 6 into inserts in the clamp's own lower jaw (1.3 mm floor).
   - The round `CSI_roof_straight_exit_guide` (sized for a 2 mm jacket) is replaced by a slotted FFC guide.
7. **CAD.** All edits are in `final/v1/cad/makad-v1.step.py` (`D105`, `d105_local`, `d105_loop`, droid tables):
   - cuts: the cover slot and the disc pockets;
   - removes: the old guide;
   - inserts: the bracket, the joiner from the PCB-14 STEP, the clamps, the guide, and the static, inside and neutral-loop reserves.

   `ribbon_elastica.py` solves the loop.

**Check.** `final/v1/cad/check_d105_csi_loop.py` **10/10** (about 13 min):
- **Loop shape:** solved as a planar elastica, with the cable's own weight, at 36 pitches and stiffness 50/100/200 N·mm² (`E`). Minimum bend radius is **15.4 mm** (≥ 15 target; 1.0 % outer strain), at pitch 43°.
- **Loop clearance:** clear of the posed head (3.39 mm to the clamp jaw at roll −21°, pitch 43°), the bracket tubes (4.0 mm) and the yaw parts over 15 roll × pitch poses.
- **Bracket on the yaw frame:**
  - clear of the yaw parts, PCB-16, its reserves and the D-104 bundle;
  - 7.2 mm from the moving head;
  - 13.5 mm over the body at any yaw (body and chassis box survey, radius 114.7 mm).
- **Joiner:** seated in the cradle, with its mouths facing the two runs.
- **Head end:** clamp, guide and inside runs clear of the roll-frame parts. Over the envelope the outside run is 2.6 mm from the roll servo.
- **Cable lengths:** loop cable 292 mm against the 300 mm cable.
- **Mass and tipping:** +19.1 g (bracket 15.0 g, head end 4.1 g). a_tip is **1.6023 neutral** (was 1.6695). With the bracket and head swept together over yaw, the **worst is 1.5901 at yaw 24°** against the 1.5823 minimum (was 1.6453).

**Unverified.**
- **Flex life:** the official cable is polyester FFC and isn't rated for continuous flexing. Run a jig cycle test at R 15 mm while streaming (target 50k cycles). If it fails, the drop-in upgrade is a polyimide flex cable in the same joiner.
- **Signal integrity:** the CSI chain is now about 850 mm with four extra ZIF transitions (`E`). The BO-050 stream test must run on this exact chain. If it's marginal, drop the bracket joiner and use one longer cable.
- **Tipping margin:** it is now 0.5 % at the worst yaw. Any bracket growth must be re-checked, and the front ballast (D-026) is the lever if margin is needed.
- **Fold and bond:** the static top folds and the 45° fold-out are reserve boxes for a paper mock-up. The bonded clamp needs a pull test.
- **Head mass register:** the head A0 register is not updated (head end 4.1 g).
- **Grouping:** the fourth PCB-14 sits in "Yaw mount", not the Custom PCBs group.

**Changed.**
- `final/v1/cad/`: `makad-v1.step.py`, `ribbon_elastica.py`, `check_d105_csi_loop.py`.
- [BOM.csv](BOM.csv): BO-062 (×4), BO-050, HD-017–HD-020.
- [05-harness](05-harness/README.md): W37, W45, W46.

**Amendment 2026-11-12 · Head weight recheck, copper ballast (amends [D-026](#d-026) material), PCB-14 grouping, bench tests** (builder: recheck the head weight, ballast at Claude's discretion, research flex life, do the bookkeeping).
- **Head weight.** `check_d105_csi_loop.py` mass_and_tipping now carries D-104's measured deltas next to D-105's:
  - leg and boss volume changes, measured;
  - pin, retainer and screws out, measured;
  - MR106ZZ out at 1.1 g, 6700-2Z in at 2.2 g, both catalogue values (`E`);
  - tube (6063) and plug in, measured.

  Net **−1.9 g**. The head's own working masses (`mass-placement.json`) are not re-solved, because the head sources are unchanged.

  On the head servos, the 4.1 g head end sits 73 mm from the pitch axis, about 0.003 N·m. The loop's elastic end moment is about EI/R ≈ 0.005 N·m. Both are negligible against the STS3045M.
- **Ballast.** The bracket left a 0.5 % worst-yaw margin. The steel bar cannot grow: the frame is 0.8 mm away on both Y sides and the tub hatch 1 mm below. CH-013 becomes a **C110 copper** bar in the same envelope with the same two tapped M3 holes, +11.1 g (90.6 g).
  - The droid CAD swaps `BALLAST_STEEL_BAR` for `BALLAST_COPPER_BAR_C110` (`D105_BALLAST`).
  - a_tip: **1.6290 neutral**, **1.6152 at the worst yaw (28°)**, **2.1 %** over 1.5823. The check now requires ≥ 1.5 %.
  - Lead in the same envelope (+35 g, about 5.6 %) is the further option. It needs through-fixing (it won't hold tapped threads) and encapsulation.
- **Grouping.** The camera-loop board is now instance `JOINER_4_CSI_LOOP` of PCB-14 in `pcb_integration.py` (group `PCB-14 FFC joiners x4`), installed from the KiCad STEP like the rotor boards. `check_pcb_integration.py` **PASS with 11 boards**. The rebuilt-STEP result is recorded in `pcb-integration-report.json`.
- **Flex life and signal (web research).**
  - Raspberry Pi does not recommend camera cables over 500 mm. Failures show as magenta bands. Users report 1–2 m working; Arducam reports corruption beyond 1 m. Our chain is about 890 mm with four FH34SRJ transitions, so **the stream test gates D-105**.
  - Flex reports vary from "broke after a few dozen flexes" on a tight pan-tilt to a year or more of daily use. FFC datasheets give 100k–3M cycles at R 10–15 mm, depending on construction.
  - The official Pi 5 cable is **shielded**: stiffer, with thinner outer layers. Measure its thickness before the flex test.
- **Bench tests.** [05-harness/csi-chain-tests.md](../../archive/build-records/harness/csi-chain-tests.md) defines four tests with pass criteria and ranked fallbacks:
  - the full-chain stream test (gate), under motor EMI and loop flexing;
  - a 50k-cycle loop jig at the real arc and twist;
  - the W45 fold mock-up, with the fold sequence and a ≤ 360 mm length;
  - a VHB pull test on the head clamp (≥ 20 N normal, 10 N shear).

## D-106

**2026-11-13 · Chassis harness routed in CAD, with the print features and plug moves it needs (`final/v1/cad`, `04-print/01-chassis`: CH-001 front module, CH-106; harness W03a/b, W05c/t, W06–W09, W13, W17, W34, W36) · ACTIVE; CAD and export only; harness still on the D-096 electrical HOLD**

**Why.** Before printing (nothing printed yet), the builder asked whether the chassis STLs account for the whole harness. Only the motor pigtails, the GP2Y lead, the D-095 balance lead and the charge splice had reserves in the final droid. Nothing had checked W01–W17's chassis runs, the TCRT lead or the nose cable against the D-076 print fills.

**Found** (a 1 mm occupancy map of the droid tree, then exact B-rep checks):
1. **J10-8 nose cable blocked.** D-076 took the front crossmember down to the bed (Z 32) for printing and buried the D-011 run under it (Z 32.8–34.9) between the pod channel mouth and the Ø5 bore at (86, −31). The bore stayed open, but nothing reached it. This was in the 2026-11-07 STL.
2. **No way up for W03a.** J-PK sits below the deck in the +Y channel and the fuse sits above the deck on its shelf. The deck closes the channel everywhere except the D-095 balance hole.
3. **Body-lift plugs with no room for their leads.** At the D-099 positions, J-BAT's ends were 1 mm from the rear lower cross rail and 3 mm from J-S18-Y, J-CHASSIS's body end was 1 mm from the rail, and J-S18-Y's −X end was 2 mm from J-BAT. D-099 checked unmating, not lead exits.
4. **Right motor inline pair on PCB-10.** The D-031 position (X 50.9–57.9, Y −59.5..−38.5, Z 69.6–82) now overlaps the C3 carrier and its J10-1 header.
5. **TCRT riser in the shell.** The Layout 02 riser (X −55.2..−51.2, Y −34..−26) runs into the final body shell.
6. **Fuse holder untied.** D-032 left open how the holder is held on its shelf.

**Changed in `makad-v1.step.py`** (`D106`, `D106_NOSE`, `D106_ROUTES`, `D106_CHAINS`, droid tables):
- **Front module (CH-001):**
  - a 4.5 × 3 mm tunnel along Y under the crossmember from the channel mouth to the bore. It has a 1 mm floor on the bed and a 1 mm front wall, its roof is a 4.5 mm bridge, and a notch through the wall joins the channel. It is cut from the crossmember and kept out of the D-076 fill;
  - a 4.5 × 4.5 mm slot through the deck at X 49.5–54, Y 37.5–42, just past J-PK's +X end, for W03a+ and W03a−;
  - a 3 × 1.6 mm tie tunnel along Y through the fuse bracket column under the shelf: one 2.5 mm tie round column, shelf and holder at X 76.5–79.5;
  - two J15B-style tie lugs (3 mm tall, 3 × 1.5 mm tunnel along Y) on the deck: one at X 64–69, Y 33.5–37.5 under the W03b run, one at X 24–29, Y 29–33 under the +Y trunk.
- **Tub-bay plate (CH-106):** the same lug on each arm (X 25–30, |Y| 22.5–27.5) for the leads leaving the plate.
- **Body-lift plugs (`BODYLIFT`):** J-BAT and J-CHASSIS move 8 mm forward (X −19.5..2.5), leaving 8.5 mm to the rail for the body leads to turn up. J-S18-Y takes J-S18-H's old place (Y −38..−31), and J-S18-H moves outboard (Y −45.5..−38.5). Both J-S18 rise 2.4 mm (Z 59.4–69.4) so their chassis leads pass over the right motor tie bridge, 0.5 mm under the M5 tray module. On all four, the chassis half is +X and the body half −X.
- **Routes** (`D-106 chassis harness routes` group, `HARNESS_D106_*`, 45 boxes plus the nose bore):
  - **W03a+:** J-PK up the slot, under the left driver board between its posts, up behind it and over it into the fuse holder's −X lead.
  - **W03b:** the holder's +X lead drops in front of the column, runs back along Y 33–38.5 between the tub plate and the J13 foot, over the deck lug, and then joins W03a−.
  - **W03a− and W03b together:** the +Y trunk to the motor bay, across it at X 6–12, and into J-BAT's chassis end.
  - **W05c:** from J-CHASSIS's chassis end into the trunk and on to the plate's +Y strip.
  - **W13/W17:** the plate's −Y strip, off the plate edge to the J-S18 chassis ends.
  - **W06/W07:** risers from the strips to the driver boards.
  - **W08/W09:** pigtail, tie bridge, and the MF3 inline pair on each board. The right pair moves on top of the right board (X 37–56, Y −46..−39, Z 70–80), mirroring the left.
  - **W34:** the nose tunnel, bore and riser.
  - **W36:** the TCRT slack loop, the tie at the lug at Z 37–42 (4.4 mm to the shell), and the riser just inboard of the lug.
  - **Plug exits:** J-BAT, J-CHASSIS and J-S18 body-lead exits.

**Check.** New `check_d106_harness.py`, **134/134** (about 3 min):
- every D-106 route and every older chassis harness reserve is clear of every part;
- the D-106 routes are outside every non-harness keep-out;
- all 11 chains are continuous, plus the nose bore;
- 8 mm (Micro-Fit+) or 6 mm (Micro-Fit 3.0) of lead room past both ends of all four body-lift plugs;
- the slot, tunnel, notch, bore and column tunnel are open on their axes, and all four lugs stand with their tunnels open.

**Re-run after the change:**

| Check | Result |
|---|---|
| `check_d096_bodylift` | 26/26 |
| `check_bay_tub` | 37/37 |
| `check_balance_channel` | 15/15 |
| `check_nose_keel_print` | 42/42 |
| `check_nose_keel_assembly` | 53/53 |
| `check_frame_print` | 36/36 |

`check_frame_print`'s volume tally now counts the D-095 and D-106 cuts and lugs (−0.546 cm³). Front-module supports are 1109 mm² (was 1131); the tunnel roof is a 9 mm² bridge. `check_frame_assembly` stops at `BALLAST_STEEL_BAR`, which the D-105 amendment replaced; that predates this change.

**Exported.**
- **CH-001 front module:** `export_chassis_front_stl.py` **20/20**, now with mesh rays through the slot, tunnel, notch, bore, column tunnel and lug tunnels. 83,620.6 → 83,101.9 mm³.
- **CH-106:** `export_d095_prints_stl.py` **29/29**, with the lug tunnels. 8,288.5 → 8,393.5 mm³ and 5.5 mm tall. It still prints bottom down with no supports.

CH-107 and CH-108 re-exported unchanged. Mass changes by about −0.3 g of PETG, inside the register's rounding; `check_d105_csi_loop` was not re-run.

**Not done.**
- **Tub splices (HN-006) and cell-end balance fuses (CH-103):** not placed, because neither part is selected (builder: skip for now). Placing them can still change the front module or CH-106.
- **J-PK pack lead (W01) and the body-side ends:** W01 stays with the pack and its slide path. Body-side ends past the plug exits are body routing.

**Unverified (`E`).**
- **Lead entry points:** the S18V20 VIN/VOUT ends (assumed VIN at +Y), the fuse holder's lead height (Z 73–80 at both ends; the holder is still CH-028 HOLD), and the driver VM pin positions.
- **Fill and pinch points:** route boxes include bend room, but bundle fill is not proved. Tightest: the shared +Y trunk (4 × AWG16 plus the left motor cable) and the right motor lead beside W13/W17. String-route on the assembled chassis as 05-harness §4 requires.
- **Ties:** five more 2.5 mm ties (CH-082). The column tie must not cross the fuse opening on the received holder.

**Changed.**
- `final/v1/cad/`: `makad-v1.step.py`, `check_d106_harness.py`, `check_frame_print.py`, `export_chassis_front_stl.py`, `export_d095_prints_stl.py` and their reports.
- `04-print/01-chassis/`: the two STLs, `manifest.json`, the README and `frame/README.md`.
- [05-harness](05-harness/README.md) §9; [final/v1/README.md](final/v1/README.md); [BOM.csv](BOM.csv) CH-082.

## D-107

> **Changed 2026-12-31.** The camera link is a flat ribbon with two small HDMI plugs, on trial until its desk test, and the split clamp is a printed wall with one cable tie ([D-158](#d-158)). Seven loose wires instead of twelve ([D-157](#d-157)). The route up the yaw axis stands.

**2026-11-13 · Head umbilical: one rear hose replaces the head ribbon, joiner, trunnion and bracket path (harness W37, W42, W43, W45, W46 → W47; PCB-08, PCB-14, PCB-16; head −Y leg, pivot, rear cover; body rear panel and shell rim; supersedes [D-103](#d-103), [D-104](#d-104), [D-105](#d-105) route, and the head-cable parts of [D-052](#d-052), [D-100](#d-100), [D-101](#d-101), [D-102](#d-102)) · SELECTED design input; nothing implemented; the camera gate, the hose study and the bench tests decide**

**Why.** The builder reviewed the head harness and rejected it as too complicated: 8 ribbon pieces, 13 wires, four PCB-14 joiners, PCB-16, 12 ribbon sockets, a camera path of about 890 mm (`E`) against Raspberry Pi's 500 mm guidance, a −Y leg cut to 0.8 mm walls, wires twisting in an 8 mm bore, a flexing camera ribbon on a bracket behind the head, and a wire split that was never finished. The builder proposed a C-shaped tube from the body's rear, above the mushroom button, to the head. No affected part has been ordered.

**Decision** (builder, 2026-11-13). The full plan, numbers and gates are in [head-umbilical-plan.md](../../archive/build-records/head/head-umbilical-plan.md); this entry records what was chosen.
1. **One rear umbilical (D1).** Every wire between body and head runs in one flexible hose outside the robot: out of the rear top edge above the mushroom button, up behind the yaw disc rim, into the head's rear cover. The hose must be flexible: the span from the exit to the rear cover runs from about 75 mm to 172 mm over the motion envelope (`E`, axis arithmetic).
2. **The visible loop is accepted (D2).** About 195 mm of free hose, bowing 65–75 mm behind the head at neutral (`E`). The builder reviews pictures of the solved loop before any part changes.
3. **Camera link (D3).** The camera stays the locked Raspberry Pi Camera Module 3 Wide, SC0874 ([camera candidate study](../01-system/camera-candidate-study.md)). Its link becomes the **Arducam U6248** kit: a transmitter board in the head, a receiver board at the Pi, a network cable in the hose. It is the first candidate, subject to packaging and cable tests and to camera gate C1–C5 in the plan §3.5. Sharpness and acquisition at 0.6 and 0.9 m (CON-19's stop band) are pass conditions. A USB camera is a contingency only, after a recorded hard failure of this link, and only through the same gate; Arducam states the B0305's focus range as 1.5 m to infinity.

**Superseded.**
- **D-103:** PCB-16 and its disc pockets.
- **D-104:** the hollow trunnion, the 6700-2Z, the leg channel and the grown boss. The D-051 pin pivot and the solid −Y leg return; the head sources still describe them.
- **D-105:** the bracket, carbon tubes, head clamp, cover slot, W45 and W46. Its 2026-11-12 copper-ballast amendment stays until the mass check says otherwise.
- **D-052, D-100, D-101:** the cassette ribbons, the three hub PCB-14 boards and their posts, the disc channel's job, PCB-08's two ribbon sockets and the ribbon fold.
- **D-102:** only its item 1's "FFC-to-wire break"; PCB-12 rev A is unchanged.

**Carried forward.** D-100's grounding (`GND_SIG`, R1) and the surviving PCB-08 connector maps (`J8-1`, `J8-4`, `J8-8`); D-102's PCB-12 rev A and its pin maps; the yaw stage's bearing, hub, gear, servo and stops (D-044, D-048).

**Order of work** (plan §7). Each level ends at a gate.
- **Level 1, paper:** the U6248 drawing or measurements, cable and hose candidates, and the W47 wire schedule with every conductor pin to pin.
- **Level 1b, camera sample:** SC0874, U6248 and the candidate cable on the Pi 5 already in hand; gates C1, C2, C3 and C5.
- **Level 2, study:** read-only surveys of the body exit and the rear cover, a cable solver over the yaw, pitch and roll envelope, and pictures of the loop.
- **Levels 3–7:** PCB-08 rev B, the droid CAD edits, mass and tipping, records, bench tests.

**Unverified.** Everything numeric is `D` or `E`; nothing is measured. In particular: the hose length, bow and stiffness limit (24 000 N·mm² from an assumed 0.30 N·m yaw ceiling); U6248's board size, cable requirements and power draw; the body exit position (three candidates); the head entry height; the network plug's passage through the hose.

**Not changed by this entry.** No CAD, board, BOM, harness or print file. The droid CAD still carries the D-103, D-104 and D-105 geometry until Level 4. The harness stays on the D-096 electrical HOLD.

**Changed.** [head-umbilical-plan.md](../../archive/build-records/head/head-umbilical-plan.md) (new); this ledger's index rows for D-052, D-100–D-105.

**Amended 2026-11-13 (Level 2 study): the rear loop is much larger than estimated; route under review.** Read-only study, no geometry changed ([plan §11](../../archive/build-records/head/head-umbilical-plan.md#11-level-1-and-2-results-2026-11-13); `final/v1/cad/study_umbilical_geometry.py`, `study_umbilical_span.py`).
- **Rear loop.** The exit-to-rear-cover span runs 72–178 mm over the hard stops, and pitch drives most of it. With 10 % slack the hose kinks at the corner pose. With 30 % slack (about 235 mm) and a soft sleeve (EI 3 000 N·mm², `E`): smallest bend 23 mm, loop 88 mm behind the exit at neutral, ±115 mm sideways sweep, cuff end above the head at chin-down, yaw torque 0.08 N·m against the 0.05 N·m budget, and the hose lies on the head's rear at the envelope corners. A stiffer hose (EI 12 000) takes 0.31 N·m, the whole assumed yaw ceiling.
- **Centre route (plan F2).** From the disc bore into the head's underside, the span is 50–73 mm and yaw becomes a twist. Bends are about R 10 mm at every pose, which suits loose wires and not a camera cable. It needs an opening of about 24 × 20 mm in the head's underside.
- **Camera link.** U6248's receiver is a Pi HAT on header pins 1–6, where PCB-09 and the yaw servo sit. Arducam's passive HDMI pair (B0091, two 25.2 × 27.8 mm boards) is recorded as an alternative.
- **Gaps outside the hose:** PCB-11 has no driver assigned on PCB-12; D1's power input is not recorded.

D2 (the visible rear hose) was accepted on the 65–75 mm estimate, which the study does not support. The route (rear, centre, or split: wires centre, camera cable rear) goes back to the builder before Level 3.

**Amended 2026-11-13 (builder): centre route; the rear hose is withdrawn.** After the Level 2 study the builder chose the centre route for everything and accepted that nothing can be bench-tested first.
1. **Route.** All head wires and the camera link rise through the yaw disc's Ø21 bore on the yaw axis, cross the neck gap and enter the head through an opening in its underside, clamped in the roll frame. Yaw only twists the bundle. D1's rear umbilical, D2's visible hose, the exit hood, the head cuff and the rear-panel notch are withdrawn.
2. **Bundle.** Loose fine-strand wires, no hose and no jacketed cable in the neck: the study gives bends of about R 10 mm there (`E`).
3. **Camera link.** Still SC0874 with the Arducam U6248. Over the neck section the network cable's outer jacket is removed, so it flexes as four loose twisted pairs. The cable unplugs at both ends and is a replaceable wear part.
4. **No bench gate.** The builder has no test equipment or sample parts. The plan's Level 1b bench gate moves to the first power-up of the built robot (camera gates C1–C4 there). One check needs only the parts: stream on the table while bending and twisting the stripped section by hand, before assembly.
5. **Fallback for the camera link only:** a longer cable in a loop behind the head. It needs a notch in the rear panel and a hole in the rear cover, both cut after printing, so nothing is designed in for it now.

**Risk accepted knowingly.** The camera link through a stripped, flexing section is untested, and whether U6248 runs on unshielded pairs is inferred from Arducam's photographs. The receiver board cannot sit on the Pi and still needs a home in the body (survey next). The superseded list, carried-forward items and the D-096 hold above are unchanged.

**Packaging survey (2026-11-13), read-only** ([plan §11.7](../../archive/build-records/head/head-umbilical-plan.md#117-packaging-survey-for-the-centre-route); `final/v1/cad/study_umbilical_homes.py`).
- **Bundle path:** clear. Within 14 mm of the yaw axis above the Pi the body holds only the cassette stator's floor, which D-107 removes. PCB-08 is 23 mm from the axis. The underside opening (about 28 × 24 mm) cuts the lower skin only.
- **U6248 head-side board:** fits under the head's roof (122 positions with its jack and plug, 56–64 mm from the camera).
- **U6248 receiver:** no position anywhere in the body as shipped (65 × 56 × 18 mm, `E`). With its jack removed, one 7–10 mm slot under the compute tray.
- **B0091:** its 25.2 × 27.8 × 12.6 mm boards fit at both ends with their plugs.

The kit choice (plan K1) is open again and goes back to the builder.

**Amended 2026-11-13 (builder): camera link kit is the Arducam B0091.** U6248 is dropped on packaging: its receiver has no position in the body as shipped. B0091 is a passive pair of 25.2 × 27.8 × 12.6 mm boards joined by an HDMI cable; Arducam lists Raspberry Pi 5 and the Camera Module 3. The camera stays SC0874. The cable's outer jacket and braid are removed over the neck section, leaving its foil-wrapped pairs and single wires loose. The body end also needs a Raspberry Pi standard-mini ribbon (22-way to 15-way), which the kit does not include. Untested, as recorded above; U6248 with its jack removed is the kit fallback.


### D-107 implementation amendment — 2026-11-13

Full-path exact checks supersede the sampled study's clamp at Z13: the actual clamp is head-local (−50.4,0,6), free bundle95mm/Ø7, opening34×30.2. The split jaw uses two recessed M2×8, M2×3 inserts and silicone liners, with a straight horizontal tool path. PCB08 is34×25×1.6 on four35µm copper layers: the old32×21 outline could not contain the connector courtyards. All power returns remain separate through PCB08. The original rotor posts are source-integral and must still be removed by renamed final cuts. HD008/009 are the restored D051 bearing/solid pin, not the unregistered D104 hollow replacement. B0091 boards sit in integral edge cradles retained by ties; body CSI goes to the actual imported Pi mouth, replacing the inaccurate old reserve. PCB08's removable keeper defines an actual service sequence. See [execution evidence](../../archive/build-records/head/d107-execution.md) and current checks; no procurement or physical acceptance is implied.


**D107 functional correction,2026-11-14:** [Correction record](../../archive/build-records/head/d107-corrections.md) supersedes the first clearance-only implementation: PCB08 broad web/deep beams/second frame root and body-saddle gusset; rotor-seated liner flange; separate150mm head15-way and Pi15-to22 ribbons (HD-026/027); isolated head-power fills and1.5mm yaw tracks with >=35µm finished inner copper; relocated servo roll anchor. Current clamp is head-localZ6, opening34×30.2, finished passageØ18 inside bareØ21. HDMI passage, printed-process strength/proof, actual ribbon/contact dress, clamp grip, loaded PCB temperature, camera/wear and received mass/tipping remain physical gates. Steel stays selected; the all10g-in-head original-register sensitivity is2.38%, below3% buffer, whereas moving-frame sensitivity is3.47%; both are reported rather than quoting the earlier differently placed cable estimate. Nine unchanged BOM rows retain their original quoting.

## D-108

**2026-11-15 · Harness: D-096 electrical HOLD lifted (05-harness; M1 CH-096, M6 CH-099, W01–W17) · ACTIVE; builder decision**

**Why.** The D-096 HOLD rested on one screen: about 16 A coincident demand at a 6.0 V pack (Pi, head, yaw, shared 5 V and both drives all at peak at once) against the assumed 13 A Micro-Fit+ continuous rating, the 15 A fuse, the R010 shunt and the #2813 switch (16 A only at a 150 °C board; about 6 A at a 55 °C board in still air). The builder reviewed it and judged the case — flat pack plus every load stalled at the same instant — very unlikely in use.

**Decision** (builder, 2026-11-15). The HOLD is lifted. The chassis and body harness in [05-harness](05-harness/README.md) §4 may be cut, crimped and built, with three conditions that do not depend on the worst case:

1. **W02P balance taps stay unbuilt** until cell-end tap protection (CH-103) is selected and fitted. Those leads are ahead of the fuse and PCB-01, so a short in them is unprotected in any operating state. This was never part of the D-096 HOLD and is unchanged.
2. **No R010 shunt in the full switched-bus path.** It clips near 8.2 A. Fit a plain link at M6 until a shunt is chosen (CH-099 stays OPEN), or choose one with range and thermal margin.
3. **One M1 heat check at first power-up:** about 30 minutes of normal running with the body closed, then measure the #2813 board (IR thermometer or touch). Accept below 70 °C. Normal running is estimated at 4–6 A (`E`, unmeasured), near the point Pololu's open-air table puts the board at 55 °C, so everyday duty, not the stall, is the case checked. If it fails, fit a higher-current switch or limit servo/drive currents.

**Accepted risk.** A sustained near-16 A event can overheat M1 or the Micro-Fit+ contacts, or open the 15 A fuse. The 15 A ATOF fuse is short-circuit protection only: per Littelfuse it holds at least 100 h at 110 % (16.5 A) and may take up to 600 s at 135 % (20.25 A), so it does not interrupt a sustained 7–20 A overload (correction, 2026-11-17 review). Overload is limited by the loads: Feetech protection-current/overload registers on all three servos and the drivers' current chopping, set and verified at first power-up, plus the M1 heat check below. The 10 A/10 s and 16 A/2 s N1 pulse cases are no longer release gates. Voltage-drop and M2/M3 delivery gates (N2, N3) are unchanged.

**Changed.** [05-harness](05-harness/README.md) status; [README](README.md) harness line; [chassis design review](../../archive/build-records/harness/chassis-design-review.md) main-current-path row; D-096 status.

## D-109

> **Changed 2026-12-31.** The mics use jumper wires, the shared 5 V wires go straight onto their regulator, and the bar is gone ([D-158](#d-158)). W24, W40 sense, W44 and the J6 lead are gone ([D-157](#d-157)).

**2026-11-15 · Harness: body harness design choices ([body-harness-plan.md](../../archive/build-records/harness/body-harness-plan.md) §4) · ACTIVE; builder decision; CAD Levels 0–6 done 2026-11-16**

**Why.** The body is the last unrouted harness segment. Preparing it found gaps that block drawing it: the shell-mounted mics (D-037) lost their disconnect when PCB-05 became a perfboard hub; M4 (Pi 5 V) sits at +Y while the Pi USB-C is on the −Y edge; W17 is soldered to PCB-08 J6 but PCB-08 removal only unplugs five plugs; the shared-5 V node, SS34, J6 rear break and the − charge splice have no CAD envelope.

**Decision** (builder chose B-01, B-03, B-04, B-06 on 2026-11-15; the rest take the plan's recommendation):

- **B-01** W27: four 6-way 2.54 mm-pitch locking headers (KK 254 class, `U`) on an enlarged audio hub, plugged through the front aperture in the D-037 order.
- **B-02** Shared 5 V: two insulated splice envelopes beside M5 under the tray (HN-006 pattern).
- **B-03** M4/M5 roles: decided from CAD wire lengths of both variants (Level 4); no hardware change either way.
- **B-04** J6 rear service break: Micro-Fit 3.0 1×6 inline pair with AWG26–28 contacts (`U`); PicoBlade if no such contact exists.
- **B-05** Dress: D-106-style tie lugs fused into body prints.
- **B-06** W17 stays soldered and leaves with PCB-08 after unplugging J-S18-Y; an inline MF3 break only if the sweep fails.
- **B-07** A separate − charge splice beside the + splice.
- **B-08** W28 gets a 2-way inline break; the amp screw terminal is not a service connector.
- **B-09** Signal/audio envelopes keep ≥ 5 mm (`E`) from power envelopes except named crossings.
- **B-10** The camera FPC surplus dress stays a D-107 fix; body routes reserve its fold volume.

**Changed.** [body-harness-plan.md](../../archive/build-records/harness/body-harness-plan.md). CAD and 05-harness updates follow per the plan's levels.

**Amendment, 2026-11-16 (CAD Levels 0–6; [design review](../../archive/build-records/harness/body-design-review.md)).**

- **B-01 refined:** the hub cannot grow down (fuse-holder envelope tops out at Z 99) or toward +Y (frame post at Y 58.5), so audio hub v2 is 18.5 × 23 mm with four 2.54 mm **2×3 latching headers (Molex C-Grid III class, `U`)** in a 2×2 grid, 0805 resistors on the bracket side in the boss gap, held in a printed cradle with VHB; its two M2 screws are dropped.
- **B-03 resolved: keep roles.** A swap saves about 35 mm in total and moves the shared node away from C3 and J8-1.
- **Button buffer reserve** moved to (−43.5…−36.5, −18.5…−11.5, 94…100), out of the mushroom keep-out.
- **Tipping:** routed body harness mass (50.7 g `E`) moves the CoM 0.42 mm rearward; full sweep steel 2.15 %, copper 3.72 %. Below the 3 % steel buffer, so **copper ballast (C110) is the release configuration**, per the D-107 rule, until the built harness is weighed.
- **Open:** J10-1's +X lead exit faces the J101 reserve; W27 must be dressed untied for shell lift; PCB-08 rev A connector shapes remain in the droid tree.

**Changed (amendment).** `final/v1/cad`: `body_harness_endpoints.py`, `d109_body_parts.py`, `d109_routes.py`, `body_harness.py`, `body-harness.step.py`, five `check_*` scripts and reports, `makad-v1.step.py` (drops, buffer move, D-109 parts and body wires), `check_d095_mass.py` (hub row), `check_d107_mass.py` (`MAKAD_D109_MASS` option). [05-harness](05-harness/README.md) §4.4 and §7.2a.

**Amendment 2, 2026-11-16 (open items).** Body wires clear the D-107 head harness (31/31) after lowering W24 and moving W25 outboard of the Pi FPC. A **mic-end W27 break was screened and rejected** (anything riding with the shell inboard of |Y| 70.3 meets the upper side rail); hub-end plugs stay, but they cannot be drawn back through the FR/RR/RL passages, so shell lift is **OPEN** for the D-037 mock-up. Tray removal unplugs W10 and the four PCB-09 leads; the W40 mushroom lead takes a 2-way header at the buffer for panel withdrawal. Two fused tie lugs added to the frame print (a riser lug was rejected for blocking PCB-08 removal). `check_pcb09_*` entry loading fixed. One cut list for all three harnesses (`harness_cut_list.py`).

**Amendment 3, 2026-11-16 (open items closed in CAD).** **W27 is shell-dressed:** each mic lead exits its boss through a notch cut in the boss, is clipped to the shell's inner skin in the band outboard of the frame, and reaches the open front (X 77.5); only short free tails run over the hub bracket to the hub v2 headers. Leads and clips ride the shell through 0–140 mm of lift; every tail passage admits the plug (`check_d109_mic_leads` 16/16, `check_d109_service` 13/13). This supersedes the hub-end routing and the earlier W27 tie lugs (none remain). The J10-1 "J101" conflict was J10-1's own lead reserve (resolved). `module_checks.droid_tree()` now carries PCB-08 rev B. Tipping with the final routing: steel 2.79 %, copper 4.36 %, so copper ballast remains the release configuration.

**Amendment 4, 2026-11-17 (review of D-106..D-109).** The wire clash checks intersected each whole tube compound in one Boolean, which reads 0 for about half of real hits; `module_checks.piece_clashes`/`piece_common` now test piecewise and every harness check uses them (`check_chassis_harness` now covers all 34 chassis wires, chassis-vs-body pairs and signal separation). Fixed with it: W30/W31 rise through the motor-bay opening instead of the solid rear deck; W29/W32/W33 rerouted (SS34 joint, W03a+, W11 contacts); W05c− clear of the CH-106 lug; W34/W36 now run to their C3 plugs; W27 rear-left passes over the fan collar ring at 0.6 mm (collar print peak cut back, X 9–26, Z 126.55–129.1); W24 leaves the side-entry J9-1 along +Y; the W40 switch lead leaves the NO terminals; W28 stays outside the speaker cavity except its last 6 mm. Tray removal needs body-off, C3 carrier out and M4/M5 detached from below (05-harness §7.2a). Ballast CH-013 is C110 copper in the BOM. Cut list: W47 conductors include their head fan-out (servo power 346 mm), partly modelled chassis wires floor at their §4.1 allowances. Checks: chassis 80/80, D-106 134/134, routes 100/100, body 77/77, body-vs-head 35/35, mic leads 20/20, mic bosses 64/64, service 16/16, mass 3/3. Whole-robot STEPs not rebuilt.

## D-110

**2026-11-17 · Head inventory and speaker receipt · ACTIVE.** Register [HD-029–031](BOM.csv) from the head v1 mass allowances: Waveshare ESP32-S3-LCD-4.3 **non-touch SKU 30493** (M002, 133 g including retention allowance), Raspberry Pi Camera Module 3 Wide **SC0874** (M005/M006, 10 g + 8 g camera and mounting/cable allowances), and Waveshare ESP32-S3-Zero C2 on CH-086 (M008, 20 g allowance, actual installed mass unknown). The head BOM now points to those procurement rows. The builder reports one BO-001 Visaton K 50 WP 2915 speaker received; [BOM-deliveries](BOM-deliveries.md) records the receipt, independent of the cancelled element14 order. Supplier and measurement evidence remain open.

## D-111

**2026-11-17 · CH-103 cell-end balance protection · SUPERSEDED by [D-115](#d-115)** (placement only; the fuse part and fault contract stand). Use one [Littelfuse 0466001.NRHF](https://www.littelfuse.com/products/fuses-overcurrent-protection/fuses/surface-mount-fuses/thin-film-chip-fuses/466/0466001) 1206 very-fast fuse in each of B−, midpoint and B+ on a small potted, pack-carried card at the +Y service window. The manufacturer rates each 1 A, 63 VDC, 50 A DC interruption, 0.075 Ω nominal cold and 0.0423 A²s nominal melting I²t. This replaces the three Ø4 × 12 mm axial sleeves that failed all four pack-face rows. The fused joint is off the pack face; cell-tab stubs are short (≤15 mm), individually sleeved and restrained; only the protected AWG24 tails reach the PA break. The board envelope is X39–49, Y35–37, Z41–49, with fuse centres Z42.2/44.8/47.4. [Fit/removal screen](../../archive/custom-pcbs/final-cad/check_ch103_protection-report.json) passes 4/4: clear of fixed parts, inside the tub window, withdraws with the pack, and tap separation. This is geometry evidence for an estimated, potted card, not a PCB layout or received-part proof.

**Fault contract.** If an adjacent rear balance-port short drives sufficient current, the affected tap fuse(s) must open before the AWG24 or PA contact overheats. An open tap removes the charger's trustworthy cell-voltage measurement; charging must be stopped, the charger disconnected, the pack inspected and the card repaired before reuse. [ISDT lists](https://www.isdt.co/pd60.html?lang=en) abnormal-voltage and incorrect-cell-count alarms and a maximum 0.5 A/cell balance current, but does not specify the open-tap or short response. It is therefore **unmeasured**, not an assumed charger safeguard. N5 uses a current-limited two-cell simulator to prove it aborts on one open tap, an adjacent-pin short and a disconnected main lead; any continued charge is a fail. Verify fuse-holder/card heating at 0.5 A and measure cell voltages before W02P is released for assembly. Pack withdrawal with the card installed and insulation/potting inspection are first-build gates.

## D-112

> **Changed 2026-12-31.** The current monitor and its shunt are not fitted ([D-157](#d-157)).

**2026-11-17 · CH-099 INA226 shunt · SELECTED ON PAPER.** Use [Littelfuse WPC2512QLR004FWR](https://www.littelfuse.com/products/capacitors-inductors-resistors/resistors/current-sensing-resistors/metal-plate-surface-mount-resistors/wpa-wpb-wpc/wpc2512qlr004f): 4 mΩ ±1 %, 3 W, 2512. At 16 A the drop is 64 mV and dissipation 1.024 W. [TI's INA226 datasheet](https://www.ti.com/lit/ds/symlink/ina226.pdf) gives a +81.92 mV shunt range, so the chosen shunt reaches 20.48 A before the positive input limit; the former 5 mΩ proposal only reached 16.384 A. CH-099 leaves OPEN for a paper selection. The ordered monitor board's unknown/R010 shunt is **not** accepted in the robot path: replace it with this part only after confirming the footprint, sense pickup, copper, terminals and heat path. N1 and first power-up measure peaks and thermal rise, then calibrate against a meter and record the I²C address.

## D-113

**2026-11-17 · HN-006 tub power distribution · TUB SELECTED.** Use two [WAGO 221-415](https://www.wago.com/global/installation-terminal-blocks-and-connectors/splicing-connector-with-levers/p/221-415) five-conductor lever splices, one positive and one negative. Each accepts the switched AWG16 feeder and four AWG18 tails: M2, M3, left drive and right drive. The manufacturer lists 30 × 18.6 × 8.4 mm, fine-stranded copper AWG24–12, 32 A/450 V nominal and 11 mm stripping length. The positive and negative insulated housings occupy X35–65, Y1.5–20.1 and −20–−1.4 respectively, Z74.5–82.9, with 2.9 mm between housings. `chassis_harness.py` shows every tail, including separate M2/M3 pad runs. The CAD harness checker covers part collisions, body-wire crossings, all five tails per polarity, housing-to-housing clearance and opposite-tail contact with either housing. Insulated jacket crossings are allowed and require abrasion sleeve and ties. The actual part, conductor insulation diameters, lever closure, housing retention, tray removal and N1 loaded temperature rise remain first-build checks. Four rear HN-006 splices remain unselected.

## D-114

**2026-11-18 · Review of the D-110–D-113 work · ACTIVE.**

**CH-103 reopened.** The D-111 removal screen swept the card 20 mm in −Y while skipping the cells, straps and foam, so it passed by moving the card through the pack. The pack leaves **downward** through the bottom hatch. Re-run with a −Z sweep that skips only parts moving with the pack: the card meets `CHASSIS_FRAME_FRONT_MODULE` after 1.5 mm (`check_ch103_protection` 3/4). Moving inward is also blocked: the card is 2 mm thick, and the strap face is 1.5 mm away. Two further gaps: (1) the cells lie side by side along Y, so the series link (mid) and B−/B+ are at opposite pack ends, and one tap cannot reach a +Y card with a ≤15 mm stub; (2) the 10 × 8 × 2 mm potted card is an undesigned custom board, too thin for six AWG24 joints plus potting, and fuse ratings assume an uncoated part. A probe of free space that moves with the pack found: the +Y and −Y pack end faces are clear for 1.4 mm only, and a card on the BMS meets `TUB_BAY_MODULE_PLATE` (CH-106). Options to choose from: **(A)** fuses on a card on the BMS at its B−/BM/B+ pads, with a relief in CH-106 (short taps at their real origins; CH-106 re-export); **(B)** grow the tub by about 2.5 mm in +Y so a card rides on the pack end face (changes the chassis tub print); **(C)** a fuse per tap at each tap's own cell end, sleeved flat in the 1.4 mm end gaps, if a fuse that thin exists. W02P stays unbuilt.

**Recorded geometry changes.** The wheel-arch pod top insert pilot is Ø4.10 instead of Ø4.00 to avoid a STEP serialisation seam defect (both pods round-trip valid). Insert retention is a first-print check; restore Ø4.00 if the pull-out is weak and fix the export another way. The invalid ST3215-HS vendor case solid is replaced by its bounding box + 0.2 mm in the droid tree, so both whole-robot STEPs show a box there. It is conservative for clash checks; `check_yaw_stage.py` was not re-run against it.

**Records.** BOM statuses use the README words only (CH-099 and HN-006 tub pair `SELECTED`; CH-103 `OPEN`). CH-099 names the D-098 `i2c-gpio` bus. The D-113 harness drawing lets opposite-polarity jackets interpenetrate (11 pairs, up to 26 mm³) and shares centrelines at the X33 crossover, so the bundle cross-section and WAGO lever access remain first-build checks, not CAD-proved. The body FPC accordion is a length envelope: fold it with a radius of at least 1 mm (`E`), never a hard crease, and verify on the received ribbon. The WAGOs and the CH-103 card are not yet in the mass ledger.

## D-115

**2026-11-18 · CH-103 balance-tap protection: option A · DESIGN SELECTED (builder chose option A of [D-114](#d-114)).**

**Decision.** The three Littelfuse 0466001.NRHF 1206 fuses (D-111 part and fault contract unchanged) sit on a low-profile card lying on the PCB-01 BMS (TIFPS0629) at its +Y end. The taps are taken from the BMS's B−/BM/B+ balance pads, so each tap's stub is a few millimetres long and the series-link geometry no longer matters (the BMS's own BM lead to the cell link is part of the pack build). The card rides on the pack and leaves with it through the bottom hatch.

**Geometry** (`BALANCE_FUSE` in `makad-v1.step.py`). Card X 39.3–48.8, Y 14–24, Z 54.2–56.0: 0.6 mm board, 0.55 mm fuses at X 41.5/44.5/47.5 (3.0 mm pitch, along Y), thin potting, 1.8 mm overall (`E`). The CH-106 tub-bay plate is 2.5 mm thick with its underside at Z 56.0, 1.8 mm over the pack wrap. It gets a 0.6 mm relief pocket (X 38.8–49.3, Y 13.5–24.5, to Z 56.5): 0.5 mm over the card, a full 2.0 mm roof left, clear of the M2 boss pilot at X 50.3. The fused tails leave the card's +Y edge, drop at Y 24.6 and run **under the pack strap** on the cell tops (pack-wrap dressing, like W01). They go down the 1.5 mm +Y end-face gap to window height and join the PA lead. Above Y 34.25 the frame lip closes everything from Z 52 up, so passing under the strap is the only route. `check_chassis_harness` therefore lets W02P touch `PACK_STRAP_HOOK_LOOP_L` and the BMS.

**Checks.** `check_ch103_protection` 6/6: clear of fixed parts, lies on the BMS, 0.5 mm pocket clearance, 2.0 mm solid roof, drops 20 mm with the pack, 3 mm fuse pitch. `check_chassis_harness` 96/96, `check_balance_channel` 15/15, `check_d106_harness` 134/134. CH-106 STL re-exported (`export_d095_prints_stl` 29/29). Whole-robot and chassis-harness STEPs rebuilt.

**Open.** BMS balance-pad positions and the received board's height are `U`: if the pads aren't at the +Y end, the card moves along the BMS inside the plate pocket footprint, or the pocket moves. The 1.8 mm card needs a real layout: six AWG24 joints lying flat and potting no thicker than about 0.6 mm. It's a small custom board, to be added to the board batch or built on 0.6 mm stock by hand. Strap pressure on the dressed tails must be checked at pack build. N5 (PD60 open-tap and adjacent-short abort, fuse heating at 0.5 A) is run with the card potted. W02P stays unbuilt until N5 passes.

## D-116

**2026-11-18 · CH-103 fuse cards split to match the PCB-01 pads · DESIGN SELECTED.** Revises the D-115 placement. The fuse part and fault contract (D-111) and the on-BMS principle (D-115) stand.

**Why.** The Robocraze TIFPS0629 listing photos show the common **HW-391** 2S 20 A board. Its **0V (B−)** and **8.4V (B+)** pads are at the two corners of one short end. The **4.2V (BM)** pad and the **P+/P−** output pads are at the other end. D-115 had assumed all three balance pads at one end. One card can't reach all three taps with short stubs.

**Decision.** The board lies long side along Y with its BM/P end at +Y, toward J-PK. Two potted cards sit on it, one at each end:
- **+Y card (BM):** X 41–47, Y 16–24, one fuse.
- **−Y card (B−, B+):** X 39.3–48.8, Y −24…−14, two fuses 4 mm apart.

CH-106 gets a mirrored 0.6 mm underside relief over each card (2.0 mm roof, clear of the M2 boss pilots at X 50.3; the bosses are symmetric about Y = 0). Pad-to-fuse distances are 11.6 (BM), 5.9 (B−) and 9.8 mm (B+), with pads `E` from the photos. The two fused −Y tails run along the board's −X edge strip (X 37.4/38.5, Z 55.2) to +Y, where all three dress under the pack strap and down the +Y end gap as in D-115. `BMS_PADS` and `BALANCE_FUSE["cards"]` in `makad-v1.step.py`.

**Checks.** `check_ch103_protection` 12/12 (each card: clear, on the BMS, pocket clearance 0.5 mm, 2.0 mm roof, drops 20 mm with the pack; one fuse per tap; every stub ≤ 15 mm). `check_chassis_harness` 96/96, `check_balance_channel` 15/15, `check_d106_harness` 134/134, `export_d095_prints_stl` 29/29 (CH-106 re-exported). Chassis-harness and whole-robot STEPs rebuilt.

**Card build spec** (superseded by [D-117](#d-117): the cards are now fab-made PCB-17; the wire, potting and fixing notes still apply):
- Board: 0.6 mm FR4, single-sided 1 oz copper. +Y card 6 × 8 mm, −Y card 9.5 × 10 mm.
- Per fuse: one 1206 land pair (1.0 × 1.8 mm pads, 2.0 mm gap). A 1.5 × 2.5 mm wire pad continues from each land toward its wire's exit.
- Copper: ≥ 0.8 mm between nets; ≥ 0.5 mm to the board edge.
- Wires: AWG24 PTFE or silicone (OD ≤ 1.2 mm), tinned, laid flat on the pad with ≤ 3 mm of strip. The pad-side stub is sleeved twice.
- Potting: thin silicone or epoxy over the fuse and joints, ≤ 0.6 mm above the fuse; 1.8 mm overall. Mark B−/BM/B+ on the potting.
- Fixing: a 0.25 mm foam pad bonds the card to the BMS components.

**Received-board check (before building the cards).** Confirm the pad corners and the MOSFET end. Measure the full board height. The CAD BMS is a 2.9 mm placeholder; TO-252 MOSFETs on a 1.0–1.6 mm board give about 3.3–4.0 mm. Under the cards, the parts are small SOT/0805, so the card sits on them. If the board plus card exceeds 1.8 mm of pack-to-plate gap at either end, deepen that CH-106 relief, keeping a 1.5 mm roof minimum, and re-run `check_ch103_protection.py`. If the pads differ from the photos, move `BMS_PADS`/cards and re-run.

**Pack build: strap pressure.** The three fused tails lie flat side by side on the cell tops under the strap, never crossed. A 0.5 mm Kapton or fish-paper strip goes over them under the strap. After strapping, check every tail's continuity, and check for no short between taps or to the cell cans. Then flex the strap once and re-measure.

**N5 procedure** (before W02P is connected to live cells):
1. Bench supply limited to 1 A and two cell-simulator resistor strings, or a 2S simulator. No live cells for fault injection.
2. Measure each potted fuse's cold resistance (expect about 0.075 Ω).
3. Run 0.5 A for 30 min through each fuse, potted; record the card temperature.
4. Connect the PD60 through the PA/XHP-3 path. Open one tap: the charger must alarm and stop.
5. Short adjacent XHP-3 pins on the simulator side: the charger must stop. The 1 A-limited test does not demonstrate fuse clearing; see the 2026-11-21 clarification below.
6. Disconnect the main lead while the balance lead is still connected: no charging.

Any continued charge fails N5. W02P stays unbuilt until N5 passes.

**2026-11-21 review clarification to N5:** A 1 A-limited source cannot qualify opening of the selected 1 A fuse (manufacturer minimum hold time at rated current: four hours). N5 charger-response tests require the charger to stop; fuse clearing is a separate qualification with fault-current, interrupt-rating and wire/contact coordination evidence. No live-cell fault injection. A simulator must be rated to absorb charger current. D-123's PH break supersedes PA in the current harness. See [PCB-17 review](../../archive/custom-pcbs/04-pcbs/pcb-17-balance-fuse-cards/review.md); all hardware tests remain NOT RUN.

## D-117

**2026-11-18 · CH-103 fuse cards become PCB-17 · DESIGNED (builder chose to fab them with the batch).**

**Why.** D-116's cards were two small custom boards that weren't in the register. Hand-cutting copper-clad to 0.6 mm risks the pad geometry and the insulation between taps. Panelling them with PCB-11 and PCB-15 costs almost nothing and gives real lands, a polarity silk and a known thickness.

**Decision.** PCB-17 rev A ([board folder](../../archive/custom-pcbs/04-pcbs/pcb-17-balance-fuse-cards/README.md)): two cards in one design, **0.8 mm** to match the PCB-11/15 panel.
- Card A: 6 × 9 mm, F1 (BM).
- Card B: 9.5 × 10 mm, F2 (B−) and F3 (B+), 4 mm pitch.
- Littelfuse 0466001.NRHF 1206 fuses, 2.5 × 1.5 mm bare wire pads, 0.8 mm tracks, silk `BM`/`B-`/`B+`.

Built headless as PCB-16: `build_schematic.py` → Nightly ERC 0/0 → netlist → `layout_pcb17.py` (no autorouter) → parity DRC 0/0/0 → `audit_netlist.py` 13/13 (each fuse pin 1 faces its BMS pad end) → fab/revA and STEP.

**CAD follows.** The thicker board makes each card 2.0 mm with fuse and potting. The droid cards are now Z 54.2–56.2, and card A is 9 mm long (Y 15–24). The CH-106 reliefs deepen to 0.8 mm (to Z 56.7), leaving a 1.8 mm roof. `check_ch103_protection` 12/12 (roof check now ≥ 1.75 mm; stubs ≤ 11.5 mm), `check_chassis_harness` 96/96, `check_balance_channel` 15/15, `check_d106_harness` 134/134, `export_d095_prints_stl` 29/29 (CH-106 re-exported). Whole-robot and chassis-harness STEPs rebuilt.

**Open.** Received HW-391 pad corners and height (if they differ, re-place the cards and reliefs, roof ≥ 1.5 mm). Panel layout at DFM. Swap the board STEP in through `pcb_integration.py`. Potting ≤ 0.6 mm. N5 per D-116. W02P stays unbuilt until N5 passes.

**Amended 2026-12-02: card pockets for an assumed 4.0 mm BMS (builder: print CH-106 now, on `jiyasingh_2dec`).** The HW-391 hasn't been measured. A listing for the 48 × 20 balanced version gives 3.4 mm; the HW-392 is listed at 4 mm. The plate assumes **4.0 mm**, 1.1 mm over the CAD's 2.9 mm placeholder. Too tall is the safe mistake: a lower board only leaves more room over the cards. The CAD BMS stays at 2.9 mm. The cards are drawn 1.1 mm higher (Z 55.3–57.3), so they sit on a 4.0 mm board plus its 0.3 mm heat-shrink.
- Both CH-106 pockets go to **1.5 mm deep** (floor Z 57.5) and leave a **1.0 mm roof**. This replaces the 1.5 mm minimum roof set in D-116. The roof is a load-free cover about 10 × 11 mm, and the foam pad, not the plate, holds the cards.
- Card B's pocket stops at X 49.0 (was 49.3). That leaves 0.5 mm to the Ø1.6 pilot at X 50.3 and 0.3 mm to the formed thread. The M2 × 5 screw's tip is at Z 57.57, above the pocket floor.
- At 4.0 mm, the cards clear the pocket floors by 0.2 mm. At the listed 3.4 mm, the gap is 0.8 mm.
- The board body at 4.0 mm, with heat-shrink, clears the plate underside by 0.7 mm (probe). The plate needs an underside recess only above about 4.7 mm.
- The W02P stubs are unchanged at Z 55.1. On the real board they dress at pack build.
- `check_ch103_protection` **12/12**: clearance check now ≥ 0.2 mm, roof check ≥ 0.95 mm. `export_d095_prints_stl` **29/29**: CH-106 re-exported, CH-107 and CH-108 unchanged. Whole-robot STEPs not rebuilt.

When the board arrives, still measure its height at each card end and its pad corners. If the board is taller than 4.0 mm at a card, or its pads differ from the photos, re-place the cards and re-run the check.

## D-118

**2026-11-19 · Head camera becomes the Camera Module 3 Standard, SC0872 · SELECTED (builder).** Replaces the SC0874 Wide lock in the [camera candidate study](../01-system/camera-candidate-study.md). The builder reports that every Indian Wide listing is sold out or on back order, and that the one Wide they can buy costs about ₹2,000 more than the Standard (about ₹3,200). The study's reopen rule allows this: procurement unavailability is a recorded hard failure.

**What changes.** The sensor (IMX708), driver, Pi 5 pipeline, autofocus, HDR, board outline, M2 holes, CSI connector and the D-107 B0091 link are all the same. The lens is narrower: **66° horizontal × 41° vertical (75° diagonal)** instead of 102° × 67° (120°). The narrower lens has about 1.5× the pixels per degree: a face at 3 m is about 45–70 px wide instead of 30–45. It is also a brighter lens (f/1.8 instead of f/2.2) with less distortion. The module is 0.9 mm shallower (11.5 mm against 12.4 mm).

**Side to side.** The narrower view is made up for by aiming: head yaw ±55° plus the body turning on the spot. Finding someone again takes slightly longer: the robot pans to search instead of seeing the whole room at once.

**Up and down: the stop distance follows the face.** The camera is about 0.28 m off the floor, looks straight ahead in the crown, and the head looks up at most +40° (hard stop +43°, positive = chin up). With the head fully up, the Standard's view reaches 60.5° above level; the Wide's reached 73.5°. A standing adult's face (eyes about 1.55 m up) is 65° up at 0.6 m and 55° up at 0.9 m, so the Standard can't see it at 0.6 m and only just fits it at 0.9 m. Nothing can aim higher, so the robot stands back instead:

- **Stop rule for "come here":** stop at 0.6 m, or earlier, as soon as the face is **50° above level**. The angle comes from head pitch plus the face's pixel offset through the calibrated lens, so no range sensor is needed. Never stop farther than **1.2 m**.
- Resulting stops: standing adult with eyes at 1.55 m, about 1.07 m; eyes at 1.70 m, about 1.19 m; seated adult (eyes about 1.15 m), about 0.73 m; small child (eyes about 1.0 m), 0.6 m. At 50° with the head at +40°, the face sits halfway between the centre and the top of the frame. A face at the top edge (54.5°) still fits eyes up to about 1.96 m at 1.2 m.
- CON-19's "approximately 0.6–0.9 m" stop band becomes **0.6–1.2 m, set by this rule** (note added to CON-19).
- On a table the camera is about 1 m up, and seated people are within about 15° of level, so the tabletop case is unchanged.

**Costs accepted.** With the head level, the bottom of the view meets the floor 0.75 m ahead (the Wide's met it at 0.42 m). Pitching the head down to −22° brings that to 0.31 m, so close obstacle checks need a deliberate look down. The robot attends standing adults from about 1.1 m rather than 0.6–0.9 m.

**CAD.** No geometry change. The head and final CAD keep `camera-module-3-wide.step` as the envelope: the board and holes are identical, and the Wide's lens stands 0.9 mm prouder, so the envelope is conservative. The crown aperture was flared for the 102° × 67° view. At the bezel face (about 8 mm in front of the lens pupil), the Standard's view needs about 8.8 × 6.3 mm half-width against the 12.9 × 8.3 mm the Wide needed, even with its pupil 0.9 mm further back, so it clears. This is a hand calculation; the optics check was not re-run.

**Gates.** C2/C3 sharpness and acquisition distances become 0.6, 0.9, **1.2**, 1, 2 and 3 m (the 0.3 m sharpness row stays; the Standard focuses from 10 cm). RP-07 adds a check of the stop rule: approach a standing and a seated person from 2 m and confirm the face stays in frame at the stop. Mass allowance M005 10 g is unchanged. HD-030 is renamed; supplier and price still need confirming (`NOT_ORDERED`).

## D-119

**2026-11-19 · PCB review corrections · IMPLEMENTED IN PART; physical release gates remain open.** The builder delegated the PCB-08 A/B choice. Retain option B, the fixed Micro-Fit service sockets and existing harness/cradle interfaces. See the [execution record](../../archive/custom-pcbs/04-pcbs/fable5p2-execution.md) for evidence and unfinished items.

PCB-08 gains clip keepouts, corrected yaw/servo routes, functional labels, outer RS-422 lanes, a W17 tie slot and cradle solder relief. Nominal 1 oz inner foil is preferred; the impossible ≥35 µm finished-copper gate is removed. C2/display crossings are provisionally widened to 1 mm; the review's full outer-layer reroute remains open and is not released by this decision.

PCB-09 retains GPIO16/26 software I²C. Fit 100 Ω in service 3V3 and 220 Ω in SDA/SCL, keep pull-ups on the Pi side, and leave R7 DNP pending confirmation of the rear button buffer. Use 1.5 mm socket pads around unchanged 1 mm holes. PCB-10 J12 is DNP; retain the internal READY circuitry. Keep the purchased W11 SS34 until N8 proves the D1-only arrangement.

D1 J6/GPIO6 is the documented status-LED source candidate and Type_C1 is the display-power candidate, conditional on received-board identification, current and firmware checks. PCB-12 R7 is not repopulated from a resistance estimate: measured reference current and servo signalling decide. PCB-11/15 now have two-face wire-pad assembly keys. None of these document or CAD checks substitutes for received-wire, powered or physical-fit acceptance.

**D-119 verification finding:** the fresh PCB-10 fit check is 6/7. Its static checks pass, but the populated carrier installation approach meets BODY_FRAME_MAIN_PRINT after 0.5 mm (required 2.5 mm). Mechanical release remains HOLD until the path is corrected or a validated alternate procedure is documented. D-106 motor connector/harness check passes 134/134.

**PCB-08 routing update, 2026-11-21:** option B is implemented with 1.5 mm outer power trunks and four explicitly audited 1.0 mm connector-gap necks (3.5/2.8/6.5/6.0 mm), rather than uniform 1.5 mm copper. Both inner layers contain only their named head-rail fills. Eight RS-422 vias are retained to achieve this crossing. Production-rule DRC, ERC, netlist/W47/pad/power audits pass. C2/display loop estimates including a 20 µm via-plating scenario are 25.7/35.8 mΩ at 24.9 µm outer copper and 60 °C; K3 and physical checks remain open. See [execution record](../../archive/custom-pcbs/04-pcbs/fable5p2-execution.md).

**Final review dispositions, 2026-11-21:** PCB-08 R1 now 100 Ω ERJP06J101V (0805, nominal 0.5 W) rather than the D-100 0 Ω default, limiting the W24 reference loop; PCB-12 R1/R7/R10 unchanged. PCB-08 probe pads enlarged to Ø1.5 mm; PCB-09 two unconstrained HEAD_TX sections widened. Hardware-I²C remapping and the optional yaw bulk-cap footprint are not selected, with rationale recorded in the [complete disposition matrix](../../archive/custom-pcbs/04-pcbs/fable5p2-closeout.md). The builder has no hardware yet; [acceptance tests](../../archive/custom-pcbs/04-pcbs/fable5p2-hardware-acceptance.md) are prepared, not passed.

## D-120

**2026-11-19 · Head roll output: Probots horn + turned hub collar replace the goBILDA coupler (HD-004; final/v1 droid edit) · ACTIVE; CAD and check complete; HOLD on the received horn and spline fit**

**Why.** The goBILDA 4001-0025-0006 clamping coupler (D-049) is not sold in India: no Indian listing, and xrobots.in (goBILDA's distributor) does not stock it. Importing a USD 9.99 part costs more in shipping and duty than the part. The builder chose to replace it with the same Probots 25T aluminium disc horn bought for the pitch output (HD-002, ₹39) and a small turned collar from the shop that turns CH-012.

**Decision.** In the same 17 mm between the roll servo's spline face and the bearing cartridge:
- **Horn** (second Probots 25T horn, `E` listing values as HD-002): hub on the spline 0.3 mm off the boss, exactly where the coupler's spline face was. Spline engagement 3.3 mm (coupler 2.9). The HD-003 ISO 4762 M3 × 5 centre screw keeps its position: head on the horn web at X −78.1 (the old coupler floor), 3.8 mm into the output.
- **Collar HD-004** (turned 6061/6082): Ø20 × 4 flange on the horn disc, Ø12 × 8.5 shaft (**Ø11.4 since 2026-11-25, rev B: the M2 threads on the Ø14 PCD were tangent to Ø12; now 0.3 mm clear, set screws 0.2 mm below the surface, 4.54 g**), Ø6 H7 bore through. The Ø5.5 centre-screw head passes the bore (0.25 mm radial). 4.8 g. Drawing `final/v1/fab/HD-004_roll_hub_collar_drawing.pdf`, STEP beside it.
- **Horn to collar:** four ISO 7380 M2 × 6 button heads from the servo side through the horn's M3 tapped holes (M2 passes the M3 minor diameter) into M2 threads in the flange: 2 mm horn + 4 mm flange, tips flush. M3 heads (Ø5.5–5.7) at the horn's r 7 PCD would overlap its own Ø10 hub, and screws from the front would sit under the collar's shaft, so the screws go in from behind. The Ø3.5 M2 head clears the hub by 0.25 mm. Horn and collar are screwed together on the bench (Loctite 222), pressed onto the spline, and the centre screw goes down the bore.
- **Collar to spindle:** two ISO 4029 M3 × 3 cup points from +Y, the old clamp screw's access direction, on a new 0.5 mm × 8.7 mm flat on the spindle's rear end (M016), facing +Y at neutral roll. The flat ends 0.4 mm inside the collar and 2.9 mm short of the rear bearing. Roll zero is set by the servo offset: the spline indexes in 14.4° steps and the flat fixes collar to spindle (the goBILDA clamp allowed any angle).

**Where.** Droid-level edit (04-pcbs/README.md#rules): `final/v1/cad/d120_roll_horn_hub.py` supplies the parts; `makad-v1.step.py` removes `roll_coupler_goBILDA_4001_0025_0006` and `roll_coupler_clamp_M4x10` (DROID_REMOVES), inserts the horn, collar and six screws (DROID_INSERTS) and cuts the spindle flat (DROID_CUTS). The head v1 source and its checks (`check_feetech_mounts.py` still measures the goBILDA STEP) are unchanged and no longer describe the build for the roll output.

**Checks.** `check_d120_roll_coupler.py` **19/19** (20/20 after the 2026-11-25 Ø11.4 hub, with an M2-to-hub row): horn 0.3 mm off the boss, engagement 3.3, centre screw seat and 3.8 mm thread, M2 thread 4.0 with flush tips, M2 heads 1.8 mm above the case top, spindle 9.0 mm in the bore, set screws 0.9 mm inside the flat ends and tips on it; no interference at neutral; roll sweep stop to stop (1.5°, 29 poses) against every pitch-frame part, nearest 1.1 mm (rear retainer at −21°), horn hub 0.3 mm from the boss as designed; roll × pitch grid (25) clear of the yaw frame; straight 3 × 3 mm key paths to both set screws from +Y; the edits applied through the droid entry to the real head tree. Mass +0.74 g against coupler and clamp (7.72 vs 6.90 g, flat −0.08 g); A0 and mass-placement.json not re-solved.

**Holds.** Measure the received Probots horn: hub Ø ≤ 10.4 mm (the M2 heads), PCD 14, disc 2.0, total 4.5, holes M3 so M2 passes; snug fit on the STS3045M spline. Bench B4 lash includes the set-screw joint. Set-screw holding torque on the flat is not tested (0.59 N·m stall). The spindle M016 has no BOM row yet; the turning shop grinds its second flat with the CH-012 job.

## D-121

> **Changed 2026-12-31.** HD-010 is an M2 × 4 again, used as bought ([D-158](#d-158)). The Phillips pan heads stand.

**2026-11-20 · Head M2 screws: Phillips pan heads replace the ISO 7380 button heads; HD-010 retainer lugs counterbored (final/v1 droid edit) · ACTIVE; CAD and check complete; HOLD on received screws and the HD-032 horn hub**

**Why.** The builder cannot find M2 hex-socket button heads (ISO 7380) in India. OnlyScrews stocks M3 and M4 button heads but not M2, and its M2 × 6 hex listing is countersunk, which can't seat on the flat faces and washers here. The builder chose the available **M2 Phillips pan-head stainless machine screw** (ISO 7045 class: head ≤ Ø4.0 × 1.6, against Ø3.5 × 1.1 for the button head).

**Decision.**
- **HD-006, HD-011, HD-032 (M2 × 6, 16 off):** pan heads, same lengths and joints. HD-006 sits on the Ø6 HD-007 washer and HD-011 in a Ø4.4 × 3 mm spot face, so both have radial room. HD-032 keeps the same thread length, but the wider head narrows its D-120 gap to the horn hub: for the D-120 check's 0.2 mm radial gap, the received Probots hub must be **≤ Ø9.6** (was ≤ 10.4 with button heads). Between Ø9.6 and Ø10.0 the head clears with less margin; above Ø10.0 it touches, so file the four heads or move the PCD outward in CAD. The CAD keeps button-head models for these 16 screws.
- **HD-010 (pitch pivot retainer, 2 off):** a pan head would stand 0.3 mm proud of the −Y leg face, which the skin passes at 0.98 mm at the roll stops. Each of the 1.0 mm retainer plate's two screw lugs gets a **0.4 mm deep, R2.6 counterbore** from its outer face (the whole lug top, so no printed sliver). The head seats 0.4 mm lower and a k 1.6 head finishes 0.1 mm under the leg face. The plate keeps 0.6 mm (three 0.2 mm layers) under each head and its full 1.0 mm over the MR106ZZ outer ring: the cut stays 5.9 mm from the pivot axis, outside the bearing's R5.0. The bearing seat, recess and inserts are unchanged.
- **HD-010 length becomes M2 × 3.** An M2 × 4 seated 0.4 mm lower would reach the insert pocket floor (0.0 mm, and its ±0.24 length tolerance could bottom it). The M2 × 3 has 2.4 mm in the 3 mm insert (the head's 1.2 d minimum engagement, `fastener-stack.json`) and stops 1.0 mm short of the pocket floor. No M2 × 3 pan head is sold locally (builder, 2026-11-20), so two of the M2 × 6 pan heads are cut to 3.0 ± 0.1 mm under the head. Cut with an M2 nut run up to the head, file and chamfer the end, then back the nut off to clean the thread.

**Where.** Droid-level edit (04-pcbs/README.md#rules): `final/v1/cad/d121_trunnion_pan_heads.py`. `makad-v1.step.py` removes the two `pitch_trunnion_retainer_M2x4_*` button heads (DROID_REMOVES), cuts the lug counterbores in `pitch_trunnion_retainer` (DROID_CUTS) and inserts two Ø4.0 × 1.6 pan-head M2 × 3 envelopes (DROID_INSERTS). The head v1 source and `check_d051_joints.py` are unchanged and still describe the D-051 button heads.

**Checks.** `check_d121_trunnion_pan_heads.py` **15/15**: plate valid, 0.6 mm under the heads, cut 5.9 mm from the axis (bearing R5.0), plate still on the bearing; heads seated, 0.1 mm below the leg face, 0.6 mm radial room in the recess; 2.4 mm thread, tip 1.0 mm short of the pocket floor; no interference at neutral; roll × pitch grid (25 poses) nearest 2.3 mm (roll-servo saddle at −21°/−25°; the D-051 button heads were 1.7 mm); edits through the droid entry; +0.15 g. The whole-robot STEP was not rebuilt.

**Holds.** On receipt, measure the pan heads: ≤ Ø4.0 × 1.6 and a machine thread (M2 × 0.4, not self-tapping). Measure the HD-032 horn hub (≤ Ø9.6). Check that the taller HD-006 heads (+0.5 mm) clear the parts beside the ear slots, which hasn't been measured in CAD. Print the retainer with 0.2 mm layers so that 0.6 mm is three full layers. Tighten HD-010 lightly with Loctite 222, because the 0.6 mm PETG under each head is the weakest part of the joint.

**D-119 verification update, 2026-11-20:** the PCB-10 insertion failure is corrected by shifting/widening the PCB-08 rear beam and adding local USB and camera-ribbon clearances. PCB-10 fit 7/7; PCB-08 cradle/removal 33/33; support/retention screens 10/10. The slotted beam gives 8.78 MPa at the 50 N screening load against the explicitly assumed 10 MPa allowable; first-print proof still applies. Nominal DevKitC clearance at the 2.5 mm insertion pose is 0.313 mm, and the ribbon has 0.294 mm clearance. See the execution record for exact geometry and exported-assembly evidence.

## D-122

**2026-11-20 · RS-422 link transceiver: SN65HVD31DR replaces THVD1451DR on PCB-09, PCB-10 and PCB-12 · ACTIVE; ordered; HOLD on receipt**

**Why.** THVD1451DR (SOIC-8) is out of stock: TI store inventory 0 and Mouser India out (2026-11-19/20). The only stock found was LCSC (import, excluded by D-066). THVD1451DRBR is the VSON-8 package and does not fit the SOIC-8 pads.

**Decision.** Fit **TI SN65HVD31DR** at all four positions: PCB-09 U1/U2 (head and base links), PCB-10 U2 (base link) and PCB-12 U2 (head link). The builder ordered it from Mouser India on 2026-11-20 ([listing](https://www.mouser.in/en/ProductDetail/Texas-Instruments/SN65HVD31DR?qs=UnBokwpwLz%2FqjEnk0%252BUMRA%3D%3D)); quantity not reported, 4 needed, 5–6 advised.

From [SLLS665M](https://www.ti.com/lit/ds/symlink/sn65hvd31.pdf):
- **Pinout** 1 VCC, 2 R, 3 D, 4 GND, 5 Y, 6 Z, 7 B, 8 A, identical to THVD1451 D. No enable pins (driver and receiver always on), which is how all four boards use the part. Footprints, layout, pair routing and the J9-1/J10-2 pin orders are unchanged.
- **Fail-safe** for idle, open and short-circuited buses, so the D-068 "no bias resistors" basis stands; PCB-10 R18/R19 stay DNP.
- **Supply 3.0–3.6 V** (THVD1451: 3.0–5.5 V). All four VCC pins are on 3.3 V (netlists: PCB-09 `+3V3_PI`, PCB-10 and PCB-12 `+3V3`), so the existing "never +5V" rule in the PCB-09 README is now mandatory, not just a logic-level choice.
- **5 Mbps**, against 921.6 kbaud links; slower edges than the 50 Mbps THVD1451. SN65HVD32 (1 Mbps) is too close to the link rate and is not an alternate. SN65HVD30DR (26 Mbps) is an acceptable alternate if the HVD31 runs short.
- Bus pins are rated −9 to 14 V (THVD1451 ±18 V); adequate for the short, same-ground harness runs.

**Where.** Recorded in BOM.csv (CH-044, CH-084, CH-086), the three boards' READMEs and fab READMEs, and the current fab BOM/position CSVs (PCB-09 rev B, PCB-10 rev A, PCB-12 rev A). The pin mapping is identical and the `Interface_UART:THVD1451D` symbol is retained.

Design sources updated and PCB-09/10/12 regenerated on 2026-11-20: SN65HVD31DR values/MPNs, unchanged copper/placement/netlists/revisions, 3.3 V VCC and PCB-10 R18/R19 DNP verified; ERC/DRC and existing audits unchanged ([D-122 audit](../../archive/custom-pcbs/04-pcbs/d122-regeneration-audit.json)).

**Holds.** On receipt, confirm the marking (HVD31, not HVD30/32) and the D (SOIC-8) package. Bench each link at 921.6 kbaud through its real harness before release, with the Pi TX pull-ups fitted (D-073), and confirm the receiver idles high with the far end unpowered.

## D-123

> **Changed 2026-12-31.** There is no rear balance port ([D-158](#d-158)). The power plugs are XT30 ([D-144](#d-144)) and no Micro-Fit plug is left ([D-157](#d-157)).

**2026-11-21 · Harness connectors: Micro-Fit part numbers and genders; JST PH balance break · ACTIVE; ordered; HOLD on receipt**

**Why.** HN-002/HN-003/CH-027 named the Micro-Fit families but left housings, genders and keying open. The JST PA balance break (D-095) is only sold at MOQ 100 for housings and contacts, which is expensive for one break.

**Decision.**
- **Micro-Fit+ (HN-002, CH-027)**, single row, tin, from the Molex series charts: 215759-1002 receptacle housing + 206460-0041 female 16 AWG terminal; 223794-0201 free-hanging plug housing + 215953-0041 male 16 AWG terminal. Single row matches the CAD 1x2 envelopes; the dual-row 206461/215922 2-circuit parts are a different shape. Tin to tin only (Molex: never mate tin with gold).
- **Genders: receptacle on the live side.** J-PK pack half, J-BAT chassis half, J-CHASSIS body half. The black single-row housings are unkeyed; opposite genders make J-BAT and J-CHASSIS impossible to cross-mate (a cross-mate would bypass M1 and the shunt). The CAD labels J-BAT's body half as the receptacle; geometry is unchanged, the label is now wrong for J-BAT and should be corrected at the next harness CAD edit. Coloured sleeve and labels on all three.
- **Micro-Fit 3.0 (HN-003)**, tin: 43025-0600 2x3 receptacle for J8-1 and J8-9 (PCB-08 43045-0621 headers); 43645-0200 receptacle and 43640-0201 free-hanging plug for J10-1 (PCB-10 43650-0200) and the motor and S18 2-way pairs; 43645-0600 / 43640-0601 for the D-109 J6 rear break. Terminals 43030-0007 / 43031-0007 (20-24 AWG, insulation <= 1.85 mm) and 43030-0010 / 43031-0010 (26-30 AWG, <= 1.27 mm). Count rises from 24 to 42 harness contacts with J8-9 (W47) and J6 included. Receptacle on the live side, as above.
- **Balance break (CH-102):** a hobby JST-PH 2.0 mm 3-pin set replaces the PA pair. The female plug with silicone leads goes on the pack (live) side to the PCB-17 cards; the loose male PH header goes on the body side with the three W02B AWG24 wires soldered to its pins, each pin sleeved, the back potted or shrunk, the lead tied 10-15 mm behind. Balance current is well under 1 A behind the 1 A PCB-17 fuses; PH is rated 2 A. It has a friction lock only (PA latched): tape or tie it in the channel. Silicone leads are allowed here (H-05 applies to Micro-Fit+ only). The rear XH port is unchanged.

**Ordered (builder, 2026-11-21; seller and price not reported):** 5 x 215759-1002, 5 x 223794-0201, 20 x 206460-0041, 20 x 215953-0041; 3 x 43025-0600, 7 x 43645-0200, 6 x 43640-0201, 2 x 43645-0600, 2 x 43640-0601, 30 x 43030-0007, 15 x 43031-0007, 20 x 43030-0010, 15 x 43031-0010; one pack (2 sets) of the PH balance set.

**Where.** BOM.csv (CH-027, HN-002, HN-003, CH-102), 05-harness README (H-04, H-07, H-08, section 3, W02P/W02B, section 5 pinouts, section 7.1), TODO.md, 01-chassis/v1/BOM.md.

**Holds.**
- PH break: check the click and cavity order end to end; measure the mated pair with soldered tails and the lead OD; replace the CAD `M12_JST_PA_3P_BALANCE_BREAK_MATED_PAIR` envelope (makad-v1.step.py, check_d095_mass.py) and run `check_balance_channel.py`. W02P stays unbuilt until the PCB-17 cards are fitted and N5 passes.
- W47 silicone AWG26 at J8-9: measure the OD; above 1.27 mm it cannot go in 43030-0010 (use 43030-0007 if the conductor crimps tight, or PVC AWG26 tails).
- Crimp tooling still to buy: Micro-Fit+ (HN-008), Micro-Fit 3.0 20-24 AWG (HN-009) and the 26-30 AWG die; confirm each against the terminals' Molex Application Tooling list.
- Sample mate and pull test three crimps per wire/contact combination (05-harness section 9).

## D-124

> **Changed 2026-12-31.** None of the six rear splices is made any more: each wire has its own hole on the power switch board or the shared 5 V regulator ([D-158](#d-158)).

**2026-11-21 · Rear and under-tray power splices (HN-006) · ACTIVE; practice-splice check open**

**Why.** D-113 selected WAGO 221-415 for the tub pair and left the rear splices open. 05-harness asked for "rated sealed multiwire AWG16 splices". The CAD reserves are small cylinders: the ± charge splices Ø6.5 mm (`CHARGE_SPLICE_HEATSHRUNK_AWG16`, `D109_CHARGE_SPLICE_NEG_AWG16_ENVELOPE`), the shared-5 V pair Ø5.0 × 16 mm under the tray (`D109_SHARED_5V_*_SPLICE_ENVELOPE`), the switched stars beside M6. A WAGO 221 (30 × 18.6 × 8.4 mm) does not fit any of them, and multi-wire crimp splices need tooling for each cross-section.

**Decision.** All six rear splices are soldered inline splices under 3:1 adhesive-lined heat-shrink. No splice part is bought.

| Splice | Conductors (05-harness §4) | Sleeve |
|---|---|---|
| + charge | W03r+, W04+, W05 to M1 VIN: 3 × AWG16 | 6.4 mm 3:1 adhesive |
| − charge | W03r−, W04−, W05 to M1 GND / −star: 3 × AWG16 | 6.4 mm 3:1 adhesive |
| + switched star | M6 IN−, W05c+, W05b M4+, W05b M5+: 2 × AWG16 + 2 × AWG18 | 9.5 mm 3:1 adhesive |
| − switched star | feed, W05c−, W05b M4−, W05b M5−: 2 × AWG16 + 2 × AWG18 | 9.5 mm 3:1 adhesive |
| + shared 5 V | W05s in (AWG18), W11, W12, W14 × 2 (AWG22) | 6.4 mm 3:1 adhesive |
| − shared 5 V | as + | 6.4 mm 3:1 adhesive |

Method: sleeve on first; strip 10–12 mm; lay the conductors parallel and twist; solder with 63/37 rosin core until it flows through, limiting wicking past the strip; recover the adhesive sleeve so the joint is sealed; tie the bundle within about 20 mm on each side so the joint carries no pull; hand pull-test each conductor and meter it. The tub pair stays WAGO 221-415 (D-113; ordered 2026-11-21).

**Buy.** 0.5 m of 9.5 mm 3:1 adhesive heat-shrink added to HN-007; 6.4 mm is already on the list; 63/37 rosin-core solder if not in hand.

**Holds.**
- Make one practice star splice (2 × AWG16 + 2 × AWG18) and one shared-5 V splice before the build; measure the recovered OD. Above Ø6.5 (charge/star) or Ø5.0 (shared 5 V), widen the envelopes in `makad-v1.step.py` / `d109_body_parts.py` and re-run `check_bay_rear.py`, `check_bay_tray.py` and `check_d106_harness.py`.
- Current: the AWG16 splices carry up to the 16 A coincident peak (05-harness §6); check splice temperature in the N2 heat run alongside M1.

**Amended 2026-12-08: no adhesive heat-shrink (builder: "no need for this, plan how to do without").** Every sleeve is plain **2:1** from the builder's 164-piece kit (1.0–14 mm, 40 and 80 mm lengths, five colours) or the in-hand WOER HST 10/14 mm. A 2:1 sleeve big enough to pass the joint's bulge stays loose on a lone wire leaving it (6 mm recovers to 3.0 mm against a 2.5–2.9 mm AWG16), and nothing seals the ends, so the glue's three jobs move elsewhere:

| Job of the 3:1 glue | Now done by |
|---|---|
| Grip the thin side of an uneven joint | A **collar**: a 10–15 mm piece of small 2:1 shrunk onto each lone wire right beside the joint first, so that side matches the bulge |
| Insulate and close the ends | **Two layers**: an inner sleeve over the bare solder, then an outer sleeve reaching **10 mm past the inner on both sides**. Copper is under two layers, and the outer is tight on every wire at both ends |
| Stop the joint flexing at the solder edge | **Ties within 20 mm on each side**, as the method above already required; the sleeve carries no load. Indoors, no moisture seal is needed |

Method, for each splice:
1. Before soldering, slide on (from the wire's free end, in this order) the outer sleeve, the inner sleeve and a collar for every lone wire. A wire whose far end is already terminated cannot take one later.
2. Shrink the collars beside the strip point. Strip 10–12 mm, twist, solder as above; limit wicking.
3. Slide the inner over the bare joint and shrink it. Then slide the outer over everything and shrink it, red on +, black on −.
4. Accept only if the outer cannot slide, no gap shows at either end, and no copper is visible. Then tie, pull-test and meter each conductor as above.

Starting sizes (take the nearest kit size; the practice splice decides):

| Splice | Inner | Outer |
|---|---|---|
| ± charge (3 × AWG16) | 5 mm | 8 mm |
| ± switched star (2 × AWG16 + 2 × 0.5 mm², [D-133](#d-133)) | 6 mm | WOER 10 mm (in hand; replaces the 6.4 mm 3:1 under it) |
| ± shared 5 V (0.5 mm² + 4 × AWG22) | 4 mm | 6 mm |

The same applies outside D-124: the **HN-010** Pi cable joint (2–3 mm on each conductor, then 6–8 mm over the cable jacket and both joints, tied to the tray), the **D-131** head servo splice (1.5–2 mm on each of the three staggered joints; an outer over all three only if it fits the Ø4.4 envelope), and **W11** (Araldite pot as before, 2:1 outer). Two thin layers plus a collar recover to about the wall of one 3:1 adhesive layer, so the envelopes and the practice-splice hold above stand unchanged: measure the recovered OD against Ø6.5 / Ø5.0 before building. Struck from HN-007: 3:1 adhesive 3.2/4.8/6.4 mm and the 9.5 mm.

## D-125

> **Changed 2026-12-31.** The balance bar (CH-013) is not made, and the peg (BO-072) is a glued M2 × 4 grub screw instead of a cut pin ([D-158](#d-158)). The other parts stand.

**2026-11-21 · CNC fab pack; aluminium fixed pinion half on BO-047's D-flat with a pre-wind peg (final/v1 droid edit) · ACTIVE; CAD and checks complete; bench B4 lash open; half 1.5 mm and peg 0.5 mm proud since [D-136](#d-136)**

**Why.** Seven parts are machined or cut, and only CH-012, CH-052 (D-071) and HD-004 (D-120) had fabrication files. The builder has ordered stock for four of them (BOM 2026-11-21): a copper offcut for CH-013, 5 mm ground D-shaft for BO-047, and Ø6 hardened EN-31 rod for HD-009 and HD-034. The parts have to be drawn for that stock. Making the pack exposed three gaps in the D-044 yaw pinion:
- the fixed half is "keyed by a D-flat", but the body source models the shaft and its bore round;
- the M2 countersunk screw "retaining the fixed half" cannot: its head (~Ø3.8) sits wholly on the Ø5 shaft end and never bears on the half;
- the pre-wind peg and arc slot are not modelled.

The key load settled the choice. The spring sits on the hub collar under the sprung half, so the 0.22 N·m preload passes through the fixed half's key all the time. On a 3.0 × 2.0 mm flat, a PETG half sees 49–73 MPa (`E`, uniform to triangular pressure) under the preload alone, against a 15 MPa sustained screen. That rises to 116–173 MPa at the proposed 0.30 N·m ceiling. The half cannot grow (0.4 mm under the disc). **Builder's choice (2026-11-21): a metal fixed half**, D-044's own fallback, over bonding a PETG half.

**Decision.**
- **BO-047:** cut from the ordered D-shaft; its full-length flat (4.45–4.55 across, 0.5 deep) is the part's flat. In the droid it faces world −Y at neutral. **No tapped hole** any more. Ends chamfered 0.3/0.2.
- **BO-046 fixed half:**
  - Material and process: 7075-T6 aluminium (6061-T6 acceptable), 2.0 mm plate, cut by wire EDM (preferred) or fibre laser from `fab/BO-046_fixed_pinion_half.dxf`.
  - Teeth: the model's thinned m1 z37 profile; span over 5 teeth 13.732 −0.03.
  - Bore: Ø5 H7 with a flat 4.55 +0.03 across, 2.05 from the axis. That is the head D-bores' 0.05 mm rule, and line contact at the stock's thickest flat. Play is about 2° each way; it cannot show as lash while the demand stays under the preload, because the preload loads the key one way.
  - Retention: Loctite 641 (CH-057) on the metal-to-steel D-fit.
  - Mass 5.8 g; tooth-edge breaks 0.3 on the lower face as the mesh lead-in.
  - Key stress against aluminium: 173 MPa worst case against 240 MPa yield for 6061-T6 (7075-T6 is about 500).
- **M2 screw dropped** from BO-048; the screws already ordered are spares.
- **Pre-wind peg BO-072:** an ISO 8734 Ø2 × 4 m6 dowel pressed flush into a Ø2 H7 hole at R10, opposite the flat, running 1.8 mm into a 2.3 mm arc slot in the sprung half.
  - The spring turns the sprung half counter-clockwise seen from +Z. The slot's clockwise end stops it 1.2° past the meshed position, 0.39 mm at the pitch circle, inside the 0.5 mm lead-in chamfers; on meshing the flanks wind it back that far.
  - The slot runs about 12.9° the other way, so the half can be wound past and the fixed half dropped on.
  - The spring's leg holes still have to be drawn for the spring maker (BO-048) so that the stop gives the 0.22 N·m wind-up.
- **Unchanged:** the BO-056 hub bore stays round (the shaft is bonded there, and the crescent beside the flat fills with adhesive). The sprung half stays PETG, free on the round part of the shaft.
- **HD-009:** no M2 extraction thread, because hardened EN-31 cannot be tapped. To remove the pin, push it out from the boss side, or pull it with a magnet once the retainer is off. The flat is ground, 5.5 +0/−0.05 across.
- **HD-034:** both flats ground, 5.5 +0/−0.05 across, 90° ± 2° apart. Lengths as modelled: front 9.8 +0.3/−0, from the cradle D-bore start at X −40 to the tip, so it may not be shorter; rear 8.6 ± 0.3. The "10" and "8.7" in D-053/D-120 were the cutting tools' lengths. Both flats stay clear of the 696 journals (0.5 and 2.9 mm).
- **CH-013:** C110/ETP copper milled to 60 × 9 × 19, 2 × M3 × 8, 40 ± 0.1 apart; 90.8 g. Brass and steel are not allowed (D-109 tipping margin).
- **Fab files:** STEP + drawing for every machined part in `final/v1/fab/`, plus the CH-052 and BO-046 DXFs.
  - `export_cnc_fab.py` builds the new STEPs from the droid's constants.
  - `cnc_drawings.py` draws them from `fab/cnc-facts.json`.
  - [04-print/04-cnc](../04-print/04-cnc/README.md) has the order pack.

**Where.**
- `final/v1/cad/d125_pinion_dbore.py` supplies, in `makad-v1.step.py`:
  - DROID_CUTS: the shaft flat and the sprung-half slot;
  - DROID_ADDS: the bore key, and the peg fused into the fixed half.
- `finish_colours.py` shows the fixed half as aluminium.
- `check_d107_mass.py` takes the D-125 mass rows from the check report.
- The body source is unchanged. `d120_collar_drawing.py` now points to the HD-034 drawing.

**Checks.**
- `check_d125_pinion_dbore.py` **10/10**:
  - shaft flat full length; the droid's fixed half equals the fab half plus the peg (0.0 mm³);
  - shaft clear of the half at the nominal and the thickest stock flat; the key engages at ±3° (play 1.95°);
  - the peg is clear at neutral, stops the sprung half at +1.2° and lets it wind to −12.9°, and is clear of every other part; slot ligaments 6.25/6.1 mm;
  - sprung half and hub unchanged; key stress inside aluminium yield;
  - mass rows: PETG half −2.49 g, aluminium half +5.82 g, peg +0.10 g.
- `MAKAD_D109_MASS=1 check_d107_mass.py`, worst-pose margin over the full sweep:
  - **copper 4.27 %** (was 4.35), steel 2.71 % (was 2.79);
  - the camera-sensitivity row stays on its D-107 HOLD, unchanged.
- `check_cnc_fab.py` **14/14**: every machined part against the droid geometry (symmetric difference < 0.01 mm³), the STEPs current, the pack complete (eight parts), and the spindle flats against the journals and screws.

**Holds.**
- Bench B4 lash with the metal fixed half against the PETG hub gear. Wear moves to the PETG hub teeth: check them after the yaw endurance run.
- Draw the BO-048 leg positions for the spring maker against the slot stop.
- On receipt: span-check the fixed half; measure the parts per the 04-cnc receiving table; weigh CH-013.

## D-126

**2026-11-23 · Base IMU: MPU-6050 breakout on PCB-10 J10-7 over I2C, rev A copper kept · ACTIVE for the interface; HOLD on PCB-10 production, W29 and CH-107**

**Why.** On 2026-11-22 the builder identified the ordered base IMU (CH-021) as a "Triple Axis Accelerometer & Gyro MPU-6050 Breakout", not the Adafruit #4438 LSM6DSOX chosen in [D-094](#d-094) M7. The maker and variant are not known (SparkFun SEN-11028 style or GY-521). The MPU-6050 has no SPI interface. PCB-10's J10-7, W29 and the CH-107 adapter were all drawn for the LSM6DSOX over SPI, and the D-064 batch handoff (2026-11-23) was about to quote three PCB-10s.

**Decision.** Keep PCB-10 rev A copper and use I2C on the existing SPI routing. The KiCad board read back:

| J10-7 pin | Existing copper | MPU-6050 use |
|---|---|---|
| 1 | +3V3 | Breakout supply, only after its regulator and VDD/VLOGIC wiring are known |
| 2 | GND | GND |
| 3 | `IMU_SCLK` → R28 33 Ω → U1.12 / GPIO8 | SCL |
| 4 | `IMU_MOSI` → R29 33 Ω → U1.15 / GPIO9 | SDA |
| 5 | `IMU_MISO` → R30 → GPIO10 | Not connected at the IMU; insulate |
| 6 | `IMU_CS` → R31 → GPIO11, with its 10 kΩ pull-up | Not connected at the IMU; insulate; not AD0 |
| 7 | `IMU_INT1` → R32 1 kΩ → U1.18 / GPIO12 | INT, if used |
| 8 | Not connected | Not connected; insulate |

- Nothing else touches the SCL/SDA nets, so **PCB-10 has no I2C pull-ups**. They come from the breakout or are added at the module end, to a verified 3.3 V rail only.
- Firmware: I2C open-drain on SDA GPIO9 and SCL GPIO8, initially 100 kHz; GPIO10/11 stay benign inputs. Address 0x68 with AD0 low at the module. GPIO8/9 are not ESP32-S3 strapping pins.
- The SPI net names stay as copper identifiers; this table supersedes their function for W29.
- Full wiring and test conditions: [imu-mpu6050-decision.md](../../archive/custom-pcbs/04-pcbs/fab-handoff/imu-mpu6050-decision.md).

**Where.** BOM.csv CH-021 and CH-107; [PCB-10 README](../../archive/custom-pcbs/04-pcbs/pcb-10-c3-carrier/README.md) amendment; [04-pcbs README](../../archive/custom-pcbs/04-pcbs/README.md) PCB-10 row; 05-harness README W29; the [fab handoff](../../archive/custom-pcbs/04-pcbs/fab-handoff/README.md) `release-status.csv` and PCB-10 `QUOTE-ONLY.txt`.

**Holds.**
- Identify the module. Record VDD and VLOGIC at the chip (VDD 2.375–3.46 V, VLOGIC ≤ VDD) and where its pull-ups go. No pull-ups to 5 V. Fit 4.7 kΩ pull-ups at the module only if it has none.
- N10 becomes an I2C test at the C3 through the real W29 length and the 33 Ω resistors: idle and low levels, rise time ≤ 1 µs at 100 kHz, WHO_AM_I = 0x68 after repeated cold boots, changing accel/gyro samples, INT if used.
- PCB-10 stays quote-only in the D-064 batch until N10 passes.
- CH-107 stays unprinted and J15A/W29 CAD stay as drawn for the LSM6DSOX until the breakout is measured. Firmware (FW-B4) still to update. (CH-107 superseded by the amendment below.)

**Amended 2026-12-02: CH-107 redrawn for the MPU-6050 (builder: hold the board by its edges, print it today on `jiyasingh_2dec`).** The breakout's variant is still unknown, so nothing depends on its holes. Even GY-521 listings disagree on the hole spacing.
- **First try:** a walled pocket for any board up to 26 × 18 mm. It hit the D-106 runs: `check_d106_harness` 129/134 and `check_chassis_harness` 93/96. The W03 crossing (X ≤ 12), the motor leads (|Y| ≥ 13.5, up to Z 62.5) and the tub-bay plate (X 30) box in the old adapter's footprint.
- **As built:** a wall-free **pedestal** within X 12.3–29.5, |Y| ≤ 13 (`IMU` in `makad-v1.step.py`, label `IMU_ADAPTER_MPU6050_CRADLE`). It has a 2.4 mm base, a moat at Z 58.4 and an island X 13.8–19.8, |Y| ≤ 9, up to Z 62.0. On it, 1 mm VHB foam puts the board's underside at Z 63.0, so any board up to **18 × 26 mm** can overhang the harness runs.
- **J15A screws:** the two M2 × 6 screws seat in the moat, with 3.6 mm engagement and their heads 1.2 mm below the island.
- **Solder tails:** 4.6 mm of room under the board.
- **Cable tie:** one 2.5 mm tie runs along Y at X 16.8, through slots at |Y| 11.2–12.4 and a 1.3 mm groove on the bed face (1.1 mm roof). Thread it before screwing the pedestal down.
- **Board as drawn:** a nominal GY-521 (16 × 21, UNMEASURED) centred where PCB-07's chip was, with its 8-pin row on the +X edge and wires soldered from the top. W29's IMU end is unchanged.
- **Checks:** `check_imu_adapter` **28/28**, `check_chassis_harness` **96/96**, `check_d106_harness` **134/134**, `export_d095_prints_stl` **29/29** (CH-107 1.33 cm³; the LSM6DSOX STL is removed), `check_d095_mass` **5/5** (a_tip 1.673, worst pose 1.649). Whole-robot STEPs not rebuilt.
- **Still open:** identify the module and its rails (holds above). Mount it square to the pedestal edges so its axes follow the robot's; firmware takes the axis map from the fitted board.

## D-127

**2026-11-29 · Yaw preload spring: MISUMI C-UA90R6-4-1 catalogue torsion spring at about 0.053 N·m, caught by a new printed spring seat (BO-048, BO-046, BO-056, BO-057; BO-073 new; final/v1 droid edit) · ACTIVE; CAD and checks complete; spring ordered; HOLD on the received spring's measurements and bench B4**

**Why.** The D-044 preload spring (music wire Ø1.2, OD 8, 4 coils, axial legs, 0.22 N·m) is a custom part. The builder found no maker, online or around CP Tank, and asked for a part they can buy (2026-11-29). No catalogue spring gives 0.22 N·m in the Ø8 pocket beside the bearing. D-044's spring already runs at 1.49 GPa; the largest catalogue spring that fits, MISUMI ID 6 with 1.0 mm wire, is rated to about 0.06 N·m.

The 0.22 N·m was sized to keep the mesh lash-free at the RP-01 screen's peak yaw torque × 1.5 (0.148 N·m with today's 0.00145 kg·m² head). The scissor only has to stay closed at rest and while tracking:
- The ST3215-HS limits its own acceleration whenever its register 41 is set: at most 254 × 8.79 °/s² = 2,233 °/s², which takes 0.057 N·m through the mesh for this head.
- Tracking moves need far less. In a faster glance the scissor opens briefly (D-044's 0.46° nominal lash shows mid-move) and closes when the torque falls.

**Decision (builder, 2026-11-29).**
- **Spring (BO-048):** MISUMI economy **C-UA90R6-4-1**: SUS304-WPB, ID 6, wire 1.0, OD 8, 4 coils, 90° arms, right-hand wound, no alteration. MISUMI India, INR 517; 1 ordered, no spare. The left-hand version is made to order (MOQ 100 at INR 36, 14 days), so the layout is built for the right hand.
- **Preload:** 32° installed wind gives about **0.053 N·m** (`E`: 1.67 N·mm/deg with 4.8 mm arms; MISUMI's 1.4045 N·mm/deg is for 30 mm arms and calibrates E to 186 GPa). That is 608 MPa against MISUMI's 672 MPa rating. With an assumed ±10° free-angle tolerance it spans 0.037–0.070 N·m, so the received spring is measured and the catch angle set from it.
- **Firmware:** cap yaw acceleration for tracking near 1,000 °/s² (register 41 ≈ 115). That is 0.026 N·m of inertia, plus an assumed ≤ 0.02 N·m of bearing and harness drag, under the preload. Fast glances may run uncapped.
- **Side effects, all lighter:** PETG tooth stress at rest 15.5 → about 3.7 MPa (now under the 15 MPa creep screen), servo side load 8.7 → about 2.1 N, scissor drag about a quarter, and the D-125 key carries a quarter of its old load.

**Geometry** (`final/v1/cad/d127_yaw_catalogue_spring.py`). The arms leave the coil sideways, so they need catches. Below the clamp ring the only free side of the pinion is the outward one (+Y); the bearing is 4.5 mm away on the yaw side.
- **Spring seat, BO-073 (new print):** D-bore on BO-047's flat (Ø5.1, flat at 2.05, BO-046's rule), Ø8.2 from Z 138.2 to 141.7, with a lug and a 2 × 2 mm post facing +Y that catch the lower arm on its outer side. Key bearing stress 6.8–10.2 MPa nominal and 13.9 MPa at the assembly wind (`E`, against PETG's 15 MPa).
- **Hub, BO-056:** the collar is cut from Z 140.2 down to 138.2, so the seat gets 3.5 mm of key. The hub bore stays round and bonded (D-125).
- **Spring:** coil on the seat, Z 141.7 to 147.04 (5.34 mm close-wound estimate). Both arms trimmed to 4.8 mm from the coil axis. Installed ID 5.86 on the Ø5 shaft. The upper arm runs 0.44 mm over the clamp ring.
- **Sprung half, BO-046:**
  - it rests on the coil top in a Ø9.1 × 0.69 mm counterbore, leaving 1.31 mm of bore;
  - the upper arm lies in a groove whose outer wall is the catch, with a 0.3 mm lip below the face;
  - D-125's arc slot is mirrored (`d125_pinion_dbore.SPRING_SENSE = −1`): the stop is 1.2° clockwise of mesh seen from +Z, and the 12.9° wind travel is counter-clockwise.

  The aluminium half and its peg do not change, so the S.S. Wirecut job is unaffected.
- **Housing, BO-057:** a half-round notch, R7.76 on the pinion's +Y side, from the flange top down to Z 139.7, for the lug and post to swing ±62.5°. It removes 80 mm³ and leaves 1.7 mm of flange. It stays out of the bearing wall, and the nearest screw is 19.7 mm beyond it.
- **Clamp ring, BO-049:** unchanged.

**Assembly.** On a D-shaft offcut, build the pre-wound unit:
1. seat;
2. spring, lower arm against the post;
3. sprung half, groove over the upper arm;
4. wind the sprung half counter-clockwise past the stop, drop the fixed half on with its peg in the slot, and release.

Slide the unit onto BO-047 with Loctite 641 on the fixed half's fit. The seat's key puts the lug outward, and it drops through the notch. The rest of D-044's order (cartridge, pinion, then head disc) is unchanged.

**Where.**
- `d127_yaw_catalogue_spring.py`, in `makad-v1.step.py`:
  - REMOVES the D-044 spring envelope;
  - INSERTS the spring and the seat into BODY_YAW_STAGE;
  - CUTS the hub collar, the sprung-half counterbore and groove, and the housing notch;
  - ADDS the lip.
- `d125_pinion_dbore.py` mirrors the slot.
- `finish_colours.py` paints the spring steel and the seat deep slate.
- `check_d107_mass.py` takes the D-127 mass rows.
- The body source is unchanged. `check_yaw_stage.py` still describes the D-044 source; the droid's yaw spring is checked by `check_d127_yaw_spring.py`.

**Checks.**
- `check_d127_yaw_spring.py` **13/13**:
  - the edits landed; the coil rides on the shaft with 0.43 mm float;
  - the seat keys on the flat (engages at ±3°) and stands on the cut collar;
  - each arm sits 0.05 mm off its catch, and the catch faces cover the arm centres; the sprung half rests on the coil;
  - no interference at neutral;
  - over the ±62.5° sweep the nearest clearances are 0.40 mm (seat to bearing and housing), 0.44 mm (upper arm to clamp ring) and 0.50 mm (lip to clamp ring);
  - with the coil pushed onto the shaft by the catch forces, it stays 0.24 mm clear of the bearing at worst;
  - the pre-wound unit slides down 30 mm with no contact;
  - post bending 6.3 MPa and groove-wall bearing 4.0 MPa (`E`);
  - mass rows net −0.56 g.
- `check_d125_pinion_dbore.py` **10/10** with the mirrored slot: the half stops 1.2° from mesh in the spring's (clockwise) direction and winds 12.9° the other way.
- `check_cnc_fab.py` **14/14**: the fixed half, the shaft and the rest of the CNC pack are unchanged.
- `MAKAD_D109_MASS=1 check_d107_mass.py`, worst-pose margin over the full sweep: **steel 2.72 %** (was 2.71) and **copper 4.28 %** (was 4.27). The camera-sensitivity row stays on its D-107 HOLD, failing as before.

**Holds.**
- **On receipt of the spring:**
  - confirm right-hand winding, ID 6, wire 1.0 and 4 coils;
  - measure the free arm angle and the coil height, enter them in `SPRING`, and re-run `check_d127_yaw_spring.py` **before printing BO-046's sprung half and BO-073**;
  - trim both arms to 4.8 mm from the coil axis with a cut-off disc.
- **Bench:** measure the installed torque (target 0.053 N·m), the bearing and harness drag (≤ 0.02 N·m assumed) and B4 lash, and run a tracking test with the acceleration cap.
- **Firmware:** set the yaw acceleration (register 41) for tracking moves.
- **Spare:** none was bought. A damaged spring means a reorder at INR 517.
- **2026-11-30:** the order did not go through; MISUMI India will not supply a single C-UA90R6-4-1, and the builder has sent an inquiry. Same-size alternative on MISUMI India: ACCURATE **T047A** (right-hand, 90° arms; TL047A left-hand): SUS304, ID 6, wire 1.0, 4 coils, 24 mm arms, 1.62 N·mm/deg, 62° allowable static deflection. The CAD takes either brand. A left-hand spring needs `SPRING['hand']` and `SPRING_SENSE` flipped and the checks re-run.
- **2026-12-09:** the builder ordered from MISUMI India again. The cart list was 1 × C-UA90R6-4-1 with ACCURATE T047A as the fallback, so check which one arrives. Price not reported.

**BOM.** BO-048 is now the MISUMI spring (ordered). BO-046, BO-056 and BO-057 are amended, and BO-073 (spring seat) is added. TODO, the body BOM and the Lamington Road list are updated; the spring-shop visit is dropped.

## D-128

**2026-12-03 · Inner driver posts: 45° corbels under the two posts that stood half over the battery opening (CH-001 front module, J15B; final/v1 droid edit) · ACTIVE; CAD and checks complete; front module to reprint (jiyasingh_3dec)**

**Why.** On the P-F print (2026-12-01, collected 2026-12-02; lab Creality, settings-free file) the +Y inner driver post came off at the deck. The two inner posts (41.05, ±34.04, Ø7) stand half over the battery opening, whose edge is at |Y| 34.0. Each was held by about 19 mm² of half disc on the deck, and its other half printed on support. D-076 found this and kept it (a 3 g board), with a dowel to back each post while its insert was pressed. Thin default walls and support removal were enough to break one.

**Options looked at.**
- **Rib to the outer post, or gussets along X.** Blocked: the D-106 reserves box each post in on the deck. On +Y, W03 runs under the left board from Y 38, the +Y trunk join ends at X 37.5 (post edge 37.55) and W03b starts at X 45.5. On −Y, MOTOR_R_TO_PAIR and W07 sit beside it.
- **Move the board outward.** The outer post would then hang off the deck edge (|Y| 56) instead.
- **A flat pad under the post at deck level.** D-076 measured it at 0.1 mm from the pack strap (J11B).
- **Chosen: a 45° corbel under the post.** It uses the space between the deck edge and the pack, and its slope keeps it off the strap's corner.

**Decision (builder asked for the fix, 2026-12-03).**
- One corbel per inner post, X 36.05–46.05 (post ±5 mm). Its sloped face is the 45° line |Y| + Z = 87.4: it leaves the deck's edge face (|Y| 34.0) at Z 53.4 and meets the deck top (Z 56) at |Y| 31.4. It runs 0.5 mm into the deck for a sound union and adds 68 mm³ net for the two (about 0.1 g).
- **The post now stands on plastic over 91 % of its footprint** (41 % before). What's left is a 0.86 mm ledge under its inboard edge, about 1 mm in the check's 0.1 mm sampling, which prints without support (LEDGE 2 mm).
- **Clearances.** 1.12 mm to the pack's hook-and-loop straps, where they cross the cell tops at Z 51.9 just inboard of the deck edge, and more to the end straps, foam pads and cells. The corbel never rises above the deck top, so the harness reserves that lie on the deck (0.5 mm above it) are exactly as clear as before (check_d106_harness 134/134).
- **The insert is pressed from above with nothing behind it.** The insert's ring is backed by the corbel. The Ø3 backing dowel of D-076 and the frame page §6 is retired.

**Where.**
- `D128` and `d128_post_corbels()` in `makad-v1.step.py` (DROID_ADDS on CHASSIS_FRAME_FRONT_MODULE).
- `check_d128_driver_posts.py` **11/11**: landed as one solid; footprint and ledge; 45° slope joined to the deck; clearance below the deck top and no rise above it; pilot open and walled; planted half-over-air posts without the corbels.
- `check_frame_print.py` counts the corbel volume, and `check_frame_assembly.py` step 8 now checks the insert ring is backed by the corbel instead of the dowel path. Both checks also register the entry module by name: D-107's inserts look the entry up in `sys.modules`, and both had crashed on load since D-107.
- `export_chassis_front_stl.py` re-exports `04-print/01-chassis/stl/CH-001_CHASSIS_FRAME_FRONT_MODULE.stl` with a mesh check for each corbel.
- Print project `jiyasingh_3dec` (P-R, both modules at the P-F settings) and its `_creality` copy. The rear module is unchanged and leaves the bed if the P-F rear passes its checks.

**Not changed:** the outer posts, the driver boards, the D-106 reserves, the battery tub and the pack.

**Found, not changed.** `check_frame_assembly.py` ran for the first time since D-107 (45/48). Its three failures are elsewhere on the frame:
- **J12, both screws:** the PH1 path from above now meets the D-095 tub-bay plate (CH-106). The ballast screws have to go in before the plate. The ballast bar itself is deferred.
- **J13 rear-right (−22, −48):** the 2.5 mm key from above meets the body frame (7.6 mm³) in body assembly step 1. This needs a look before the body goes on.

## D-129

**2026-12-05 · Body print-release review: a J13 rear-right key slot and a wider PCB-08 keeper pilot (BO-025, BO-054; BO-074 new) · ACTIVE; `check_d129_body_print.py` 11/11**

**Why.** The body STLs were exported and sliced for an A1 on 2026-12-04, before the body had been through the builder's release steps. On 2026-12-05 the builder asked for those steps to be done properly: parts and dimensions, each part, assembly and disassembly, BOM, open items, print plan and cost, export. The record is [02-body/v1/print-release-review.md](../../archive/build-records/body/print-release-review.md). It found two defects in the body frame:
- **J13 rear-right (−22, −48), seen in D-128.** The D-107 PCB-08 cradle's rear channel and its −X end stop (X −26 to −22.15, Y −48 to −43, Z 110.5–114.5) stand over the bolt. With only the body frame on, a 2.5 mm key couldn't reach the bolt from above: 7.6 mm³ of overlap, `check_frame_assembly` step 6.
- **PCB-08 keeper screw.** Its Ø1.6 M2 pilot at (6.5, −19) sat in the 2.85 mm wide front beam, **0.2 mm** from the beam's +Y face, and the keeper's Ø2.2 hole broke out of the keeper's +Y face. The wall-thickness sweep of every body STL found it (the cad plugin's DfAM tool, against the FDM limit of 1.2 mm).

**Decision.**
- **A Ø3.5 key slot** through that corner of the cradle, coaxial with the bolt, with 0.31 mm round the key's corners. It is a bore whose straight sides run out through the 0.9 mm channel lip, so every cut edge is square. A bore on its own either touched the lip face, which left an open mesh edge, or left knife-edge cusps on it. It removes 17.3 mm³ and stays 0.25 mm short of the board. The board's −X edge still meets the end stop over Y −46.25 to −43.
- **The keeper's pilot boss grows 1.4 mm in +Y** (to Y −16.6, Z 111–113.8), over clear space: the Pi underneath reaches only Z 95.45, 14.6 mm below. The pilot keeps 1.6 mm of wall on the +Y side, and 1.05 mm at its thinnest, on the −Y side where the board stops.
- **The keeper grows 1.4 mm to match.** Its hole keeps at least 0.9 mm of wall all round, the M2 head now sits wholly on it, and it still lifts straight off with the screw out.
- **BOM:** BO-074 is added for the two C3 carrier uprights. They are prints, but only the CH-047 hardware row named them. Their STLs are now BO-074_*.

**Where.**
- `D129`, `d129_j13_key_bore()` and the keeper boss in DROID_ADDS (`makad-v1.step.py`); the slot is cut from the D-107 cradle before the cradle is added. The keeper is changed in `d107_umbilical.pcb08_keeper()`.
- `check_d129_body_print.py` **11/11**: the three J13 keys, what the slot takes, the pilot and keeper walls, clearances measured on the real Pi geometry (module_checks treats vendor STEPs as their box), keeper lift-off, and planted checks that reproduce both old defects.
- `check_frame_assembly` is 46/48; the two failures are the chassis-side J12 screws recorded in D-128.
- `export_body_prints_stl.py` 90/90; BO-025 and BO-054 re-exported. The A1 projects are re-sliced: B1 is 10 h 03 m and 174.9 g, was 10 h 02 m and 174.8 g.

**Not changed:** the PCB-08 board and its position, the cradle's beams and D-107 solid-infill zones, the J13 bolts and inserts.

**Found, not changed** (listed in the review):
- **BO-056 drive hub.** The Ø3.6 horn-screw counterbores fit neither an ISO 4762 M2 head (Ø3.8) nor an M2.5 head (Ø4.5), and they break 0.11 mm out of the hub's outer face. Redraw it with the received ST3215-HS horn and the screw chosen for it.
- **The frame's yaw-servo cradle** has 0.2–0.6 mm walls round the servo mount screws. The cradle is provisional until the servo arrives.
- **Slivers the slicer drops,** on the housing and the tray: no function lost.
- **`check_d109_routes` is 98/100.** Route boxes T2_M5_TO_S5 and T2_W10_FROM_M4 under the tray graze the M2 × 6 hex standoffs, since the 2026-11-29 change from round standoffs. They are harness reserves, not prints: nudge them before the harness is built.
- **`check_d107_neck` was 12/13 on a stale label list.** It still expected the M2 × 4 retainer screws that D-121 replaced. The check now accepts the D-121 pan heads and passes 13/13. The 26 body checks re-run for the review are listed in it.
- **Bought parts not yet measured.** Under the print workflow, only the foot cassette, arch pods and trims are print-ready. **The builder gave the body the chassis batch's nominal-CAD exception on 2026-12-05, for all five A1 plates, the shell (S1) and the spring parts (B3) included** ([04-print/workflow.md](../04-print/workflow.md#body-batch-exception--2026-12-05)). The likeliest reprints are listed in the review's Decision section.

## D-130

**2026-12-05 · Main-fuse shelf: off the front module's bracket column, as its own flat print (CH-001; CH-114 new; final/v1 droid edit) · ACTIVE; `check_d130_fuse_shelf.py` 9/9; on the reprint bed `jiyasingh_3dec`**

**Why.** The builder scrapped the P-F front module (2026-12-01 print, lab Creality, settings-free file): the supports were hard to remove, and the main-fuse bracket and a driver post tore off with them (2026-12-05). The post is D-128. The bracket ([D-032](#d-032)) is a 6 × 8 mm column at X 75–81, Y 40–48 with a 2 mm shelf on top (X 52–82, Y 39–49, Z 71–73) for the CH-028 holder. The shelf sticks out 23 mm from the column, 15 mm above the deck top, so it printed on support standing on the deck. It can't be braced from below: the body's front-left foot cassette (BO-026, X 54–74, Z 56–70) sits 1.0 mm under it, which is why the cassette slides in sideways (droid-tree probe, 2026-12-05). Its free end is also over the +Y driver board.

**Decision (builder, 2026-12-05: "make shelf separate n add in the reprint project").**
- **The shelf comes off the module.** The module keeps the column, with a **4 × 6 × 2 mm key** on its top (X 76–80, Y 41–47, Z 71–73), flush with the shelf top.
- **The shelf is a new print, CH-114** (`MAIN_FUSE_SHELF`): the same 30 × 10 × 2 mm envelope, with a 4.4 × 6.4 mm through socket, 0.2 mm clear of the key on each side. It prints flat on its underside: no support, 10 layers at 0.20 mm.
- **Retention is unchanged.** The D-106 tie through the column tunnel (Z 66.5–68.1) still goes round column, shelf and holder, so it now clamps the shelf down onto the column as well. The key keeps the shelf from turning or sliding.
- **Assembly:** drop the shelf onto the key, set the holder on it, then fit the tie. The cassette still slides in under the shelf; with the shelf off, there is more room to do it.

**Where.**
- `D130`, `d130_shelf_cut()` (in `DROID_CUTS` on `CHASSIS_FRAME_FRONT_MODULE`) and `d130_fuse_shelf()` (in `DROID_INSERTS`, under `CHASSIS_PRIMARY_FRAME`), in `makad-v1.step.py`. The chassis source still draws the shelf; the droid overrides it.
- `check_d130_fuse_shelf.py` **9/9**:
  - the shelf is off the module (552 mm³), the key stays, and the module is one solid;
  - no material is left above the deck top in the old footprint (230 rays);
  - the part is a flat 543.68 mm³ prism;
  - the socket is 0.200 mm from the key, and the shelf sits on the column top with no overlap;
  - it overlaps nothing in the droid tree (parts, envelopes, harness reserves);
  - it is 1.0 mm above the cassette, and the holder envelope sits on its top;
  - the column tie tunnel is open through the column;
  - planted: the source module carries the shelf (552 mm³).
- `export_chassis_front_stl.py` **28/28**, now with mesh checks for D-130. It also exports `CH-114_MAIN_FUSE_SHELF.stl` (closed, volume, flat on the bed, socket open). The front module goes from 83,169.0 to 82,617.0 mm³.
- `check_d128_driver_posts` 11/11 and `check_d106_harness` 134/134, re-run.
- **Reprint bed** `jiyasingh_3dec` (P-R): both frame modules, the keel wear shoe and the shelf. Bambu A1 6 h 35 m, 126.4 g; Creality copy 6 h 32 m, 123.9 g (OrcaSlicer, K1C profile, 4 walls, 35 %). 2026-12-06: the lost battery hatch joins the bed (three columns, still inside 220 × 220): A1 6 h 54 m, 135.2 g; Creality 6 h 47 m, 131.9 g. The front module now has no support above the deck in the old shelf footprint. The support under the deck, about 10 g built up from the bed, is unchanged.

**Not changed:** the column, the holder envelope and position, the D-106 tunnel and tie, the body's foot cassette and its M4 joint, the mass register (the shelf only moves from the frame row to its own part; net 8 mm³ less for the socket's 0.2 mm gap, about 0.01 g).

**BOM:** new CH-114 (main-fuse shelf, print). CH-001 notes that its fuse bracket keeps only the column.

## D-131

**2026-12-06 · Head servo bus: Feetech SCS-Y4 hub on the pitch-frame saddle floor (HD-001, HD-021, HN-011; HD-038 new; final/v1 droid edit) · ACTIVE; `check_d131_servo_hub.py` 14/14**

**Why.** Both STS3045M head servos arrived from Evelta on 2026-12-06. Each has **one fixed 150 mm lead** ending in a 5264-3P plug, and no socket on its case. The D-107 head plan (§3.7) said the two head servos were "daisy-chained through their two ports". That is how the bigger ST3215-HS yaw servo works (two sockets on its case), but it was never checked against the STS3045M, and our own reference model (`sts3045m_reference.step.py`, October) already showed a single lead. The join had been left as "dressing" since D-103, and `03-head/v1/cad/harness.py` says the daisy chain is "not yet drawn". At assembly the three W47 servo wires would have had nothing to plug into.

Each servo ships with a Feetech **SCS-Y4-2012** board (sellers list it as the "bus connector board for daisy-chaining"): three identical 5264 sockets wired pin for pin in parallel, plus an empty C+/C− footprint for an optional capacitor. It has no chips. Every servo on the bus hears every packet and answers only to its own ID, so a passive three-way junction is all the bus needs.

**Decision (builder, 2026-12-06: "yes, go ahead, fix the head wiring plan properly, and the bom … update the cad too properly"; board measured by the builder).**
- **One SCS-Y4 in the head**, flat in a printed pocket on the saddle's torsion-box top (head-local Z 35.657 = ROLL_Z − 12.5, X −81.5…−65, Y 14…34.5): solder side down on double-sided foam tape (about 1 mm, `E`), sockets up. The plugs push in from above. The second board and second cable are spares.
- **Board size (builder's callipers):** 20.5 × 16.5 mm overall including the sockets, 8.3–8.5 mm tall laid flat (8.5 modelled); plugs enter perpendicular to the board. The socket layout inside the outline, the plug height above the sockets (7 mm) and the plug-exit rises are `E` from the photo.
- **Socket A: the three W47 servo wires** (`+6V3_HEAD_PR`, `GND_HEAD`, `SERVO_DATA`). They are soldered to a short tail cut from one supplied Feetech cable, under heat-shrink, on the static pitch-frame run, never in the roll loop. The plug stays factory-crimped. The 21 mm tail kept on the plug (26 AWG, `E`) adds about 20 mV of loop drop at a 2.8 A double stall. If a crimper suited to 5264 contacts is at hand, crimping a 5264-3P housing straight onto the wires does the same job without the splice.
- **Socket B: roll servo. Socket C: pitch servo.** The sockets are identical, so the order is only this CAD's.
- **Lead excess.** Each 150 mm lead is longer than its route (pitch about 80 mm, roll about 55 mm). The excess is folded flat, and the two folds stack on the floor at the pocket's +Y end (roll below at X −80…−68, Y 37.6…47; pitch above at X −81…−67, Y 39.1…47, set back so the roll lead climbs between it and the board), held by one 2.5 mm tie through the two slots in the pocket's +Y wall.
- **Roll crossing unchanged.** The same three wires cross the roll joint in the same 30 mm loop (D-107). From its pitch-frame anchor (−33, −18, 64) they now run over the bearing cartridge to socket A (65.8 mm on the pitch frame; the D-107 run to the pitch servo was 46.4 mm).
- **IDs first.** Both servos leave the factory with the same ID. Set different IDs one at a time on the bench before both go into the hub.

**Rejected (builder's questions, same day).**
- **Sockets on PCB-08:** wrong end. PCB-08 is in the body, and the 15 cm servo leads cannot reach it; six wires would go up the neck instead of three.
- **Sockets on PCB-12:** a signals-only board would have to carry up to about 3 A of servo power in a measured, tight slot. It sits on the roll frame, so both servo leads (six wires) would swing across the roll joint. It would also mean a redesign and re-checks, to save three solder joints.
- **Cutting both servo plugs and soldering everything together:** a servo swap would then need soldering.

**Where.**
- `final/v1/cad/d131_servo_bus_hub.py`: geometry, lead routes, pocket (`adds()` → `DROID_ADDS` on `connected_pitch_frame_roll_servo_saddle`), board/tape/plugs (`inserts()` → `DROID_INSERTS`, `Pitch assembly`) and the visible leads, folds and splice (`harness()`).
- `head_harness.py`: `SERVO_P_PATH` now ends at socket A (`SERVO_P_PATH_D107` keeps the old run); a `D-131 head servo bus` subgroup in `Harness → Head wires`.
- The rolling camera cable sweeps a thin fan at X −68 above Z ≈ 56, so every run crosses it at or below the plug-rise height.
- `check_d131_servo_hub.py` **14/14**:
  - the pocket fuses to the saddle as one valid solid (+818 mm³) and stays 1.13 mm from the bearing cartridge;
  - the tape sits on the torsion-box top with floor under the whole outline; the board is 0.30 mm inside the pocket walls, which rise 3.0 mm above its underside;
  - nothing new comes within 1.0 mm of another pitch-frame part;
  - roll sweep, 29 poses to ±21°: nearest 2.65 mm (splice to the camera-link HDMI plug); pitch sweep, 36 poses: 5.0 mm (roll fold to the +Y yoke leg); rolling fan-out leads and the roll loop: 3.34 mm;
  - lead centrelines (r 1.5): ≥ 0.74 mm static (roll lead to the board), ≥ 1.21 mm to rolling parts (W47 run to the upper shell at −21° roll), ≥ 0.87 mm to rolling leads (W47 run to the camera HDMI lead);
  - bend radii 1.75–2.47 mm (static plug-exit bends, `E` gate 1.5 mm);
  - routed lead: pitch 66.1 mm, roll 91.5 mm; the excess (80.4 and 55.0 mm) fits its fold (1106 and 1072 mm³ against 947 and 648 mm³ at 60 % packing);
  - splice centre 21 mm from the plug and 44.8 mm from the roll-loop anchor;
  - the droid entry applies the pocket and the three inserts;
  - mass rows 4.06 g in the pitch frame: board 1.6, plugs 0.75, tape 0.1, splice and tail 0.6 (`E`), pocket 1.02 g PLA.
- Re-run: `check_d107_neck.py` **13/13** (the W47 pitch-frame run is now 1.21 mm from the upper shell at −21° roll; the old run to the pitch servo had 2.12); `check_d107_controller_mount.py` 2/2, unchanged; `harness_cut_list.py`: the three W47 servo wires grow 19.4 mm (power cut 346 → 365 mm, data 380 → 400 mm). The regeneration also picked up chassis, body and HDMI route changes made since its last run. `MAKAD_D109_MASS=1 check_d107_mass.py` now reads the D-131 rows as pitch-frame mass: steel margin **2.42 %** (2.89 % without D-131), copper 3.96 %, worst pose yaw 31°, pitch −12°, roll −21°; the ballast choice stays copper and the original-register 10 g sensitivity row stays the existing HOLD. `check_d107_mass.py` 3/3.

**Not changed:** PCB-08 rev B, PCB-12 rev A, the W47 net map and pins, the roll loop and its anchors, the servos' mounts. The head prints have not started; the saddle must be exported from final/v1 with the pocket (04-print README).

**BOM:** new HD-038 (servo-bus hub, received with HD-001). HN-011 drops to one lead (W15 yaw only). HD-021 now ends at the hub. HD-001 records both servos received.

**Open:** the real socket layout; whether the folds and tie fit at first assembly; hand access to the hub with the head open.

**Bench update (2026-12-07, `bench/README.md`).**
- **Pin order closed.** The supplied Feetech cable is G black, V red, S white on the FE-URT-1's labelled socket, so the W47 tail is spliced by colour. Through it, the hub's capacitor holes read C+ 5.98 V and C− 0.00 V. The servo lead is G black, V black, S white: leave it uncut.
- **IDs set:** pitch 2, roll 3, both labelled on the cases.
- **Both servos run together on one hub.** At 6.0 V they idle at 18 mA each. Each moved ±18° at 30 % torque with 0-count error, driving at 12.5 % or less.
- **Bus-behaviour findings for firmware** (`04-pcbs/feetech-link-contract.md`): no current feedback, torque-on resets the goal, and a stale state after the shaft crosses 0/4095 while powered.

## D-132

> **Changed 2026-12-31.** The mount is settled: the board rests on its four printed posts on foam tape ([D-158](#d-158)).

**2026-12-07 · Yaw servo rail: Pololu U3V70A step-up replaces the second S18V20ALV (CH-097; CH-116 new; CH-106 mount pending) · ACTIVE for the part; the CH-106 mount, the mass row and bench N3 are open**

**Why.** On 2026-12-07 the builder said the Pololu #2572 S18V20ALV boards were **never ordered**: the BOM had carried "ordered 2026-11-08" since that date, but no shop ever held the order. The builder's Robu order (pasted the same day) holds one **Pololu #2890 U3V70A**, a 4.5–20 V fine-adjust step-up regulator (Robu SKU R203311, ₹3,489). The yaw rail was already the weak spot of [D-094](#d-094) M3: the ST3215-HS stalls at 2.4 A (12 V), but Pololu gives the S18V20ALV "about 2 A" only "when the input voltage is close to the output voltage". Boosting 6–8.4 V to 11.1 V gives less, and Pololu says its thermal-limit graphs are not continuous ratings ("several hundred milliamps lower"). module-selection.md had already called M3's capacity at a 6 V pack unproven.

**Decision (builder, 2026-12-07: approved the yaw on the U3V70A, "log this decision").**
- **M3 (yaw 11.1 V) is the U3V70A**, set to **11.1 V** on its 11-turn potentiometer. **M2 (head 6.3 V) stays an S18V20ALV**, and one is to be ordered (Fab.to.Lab, the **ALV 4–12 V** option, not AHV 9–30 V).
- **Why a step-up suits the yaw.** The pack runs 6.0–8.4 V (PD60 LiPo mode, 4.20 V/cell; [D-094](#d-094) M10), always below 11.1 V. Pololu: "If VIN is higher than VOUT, the higher input voltage will show up on the output", so the U3V70A **cannot** serve the head (6.3 V sits inside the pack range) and must never be set below about 9 V.
- **Current (Pololu text; graph values not read, so the outputs are `E`).** Input current is limited to 10 A cycle by cycle, "as high as 8 A for several seconds", and "6 A to 7 A for prolonged durations"; output = input × efficiency × VIN/VOUT (efficiency 80–95 %). At a 6.0 V pack and 90 %: 6 A in gives about **2.9 A** at 11.1 V, and 8 A gives about 3.9 A for seconds; at 7.4 V, 6 A gives about 3.6 A. That covers the 2.4 A stall with margin, where the S18V20ALV did not.
- **Pack side unchanged.** A 2.4 A yaw stall at 11.1 V still draws about 4.9 A from a 6.0 V pack, as in the D-093 screen (4.93 A); the W05t AWG18 input pair stands.
- **Protection.** True shutdown (ENABLE low turns the load off, no pass-through), reverse-voltage protection, short-circuit protection with hiccup recovery, over-temperature shutoff, under-voltage lockout (2.4 V falling, 2.8 V rising). Nothing in the design used the S18V20ALV's EN or PG pins.
- **Size.** 40.6 × 15.2 × 5.5 mm, 3.9 g, **two** M2 holes (Pololu), against the S18V20ALV's 43 × 21 × 10 mm and four M2 holes. It is smaller in every direction, so it fits inside the old M3 envelope, but the holes do not match the printed plate's bosses.
- **Setting it.** Pololu: set the output with the input below 4 V, so a low pot setting cannot pass the input through. On the bench (Lesson 3), set 11.1 V with the Korad at about 3.5 V and a low current limit, then raise the input to 7.4 V and recheck. Label the board 11.1 V.

**Rejected.** A second S18V20ALV for the yaw (₹2,700, its capacity at 2.4 A unproven, and the U3V70A is already in hand). The U3V70A for the head (impossible: step-up only).

**Where.** BOM.csv CH-097 (now one board, head only) and new CH-116 (U3V70A, yaw); module-selection.md M2/M3; 05-harness README power tree and module table; TODO.md.

**Not changed yet.**
- **CH-106 tub-bay plate**, printed 2026-12-05 with four bosses per S18V20ALV. The U3V70A mount (VHB on the plate, an adapter or a reprint) is chosen after its two hole positions are measured in Lesson 3. `check_bay_tub.py` and the `makad-v1.step.py` M3 envelope still model the S18V20ALV.
- **Mass register.** `check_d095_mass.py` `M3_POLOLU_2572` is still 7.5 g; the U3V70A is 3.9 g (−3.6 g low in the tub, which nudges the CoM up very slightly). Update it with the mount.
- **Bench N3** (yaw sustained load and hard stop < 12.6 V) now runs on the U3V70A.

## D-133

**2026-12-07 · 5 V module leads in 0.5 mm² flexible copper instead of AWG18 (W05b, W05s, W10; HN-007) · ACTIVE once the wire passes the receipt checks below**

**Why.** The 2026-11-21 HN-007 wire order was never placed (see HN-007). For Lesson 3 the builder bought **1 m of 0.5 mm² PVC flexible wire, red and black**, at a local electrical shop, about AWG20 (0.52 mm²), one size under the AWG18 (0.82 mm²) the harness gives the S13V30F5 leads. The builder will not make another trip for these leads (2026-12-07).

**Decision.** The M4 (Pi) and M5 (shared 5 V) S13V30F5 leads are 0.5 mm² flexible copper: W05b (both inputs), W10 (M4 → Pi USB-C plug) and W05s (M5 → shared 5 V splices). All other runs keep their gauges: W05t (M2/M3 inputs, AWG18; the U3V70A yaw input draws about 4.9 A from a 6.0 V pack at stall, D-132), W06/07 (AWG18), W13/W17 (AWG20, insulation OD ≤ 1.85 mm for Micro-Fit 3.0).

**Check (copper 0.0172 Ω·mm²/m at 20 °C: 0.5 mm² 34.4 mΩ/m, AWG18 20.9 mΩ/m; out and back).**

| Run | Length | Current | Drop AWG18 | Drop 0.5 mm² | Added | Limit |
|---|---:|---:|---:|---:|---:|---|
| W10 M4 → Pi | 100 mm | 3.0 A (Pi 5 maximum) | 12.6 mV | 20.6 mV | **+8 mV** | N12: ≥ 4.80 V at the Pi from a 5.0 V module |
| W05b each input | 180 mm `E` | 2.8 A (M4 at 6.0 V pack, 90 %) | 21.1 mV | 34.7 mV | **+14 mV** | S13V30F5 runs down to 2.8 V input |
| W05s M5 → splices | 60 mm `E` | 1.5 A | 3.8 mV | 6.2 mV | +2 mV | DevKitC ≥ 4.5 V after W11 and the SS34 (N8) |

Heating: 3 A is the IEC 60227 rating for a 0.5 mm² flexible cord (a long mains cord in an appliance). These are short single leads in the open bay, so it is conservative; the Pi draws well under 3 A at its usual load. CAD keeps the AWG18 tube envelopes (thinner wire only adds clearance) and the mass register is not changed (the difference is under 1 g).

**Receipt checks before soldering (Lesson 3).** Cut one strand: copper-coloured through the middle (tinned copper is silver outside), not aluminium or CCA. About 16 strands; if 10 or fewer, it is undersized and becomes practice wire, and these leads go back to AWG18. Record the insulation OD.

**Cut lengths from the 1 m of each colour.** M4: input 210, output 130 mm; M5: input 210, output 90 mm (design length + 30 mm, trimmed at assembly). That is 640 mm of each colour, leaving 360 mm for soldering practice.

**Where.** 05-harness README W05b/W05s/W10; BOM.csv HN-007; bench/README.md Lesson 3.

**Still to buy for other runs** (HN-007, [lamington-road-shopping.md](../../archive/build-records/harness/lamington-road-shopping.md) §2): AWG18 for W05t and W06/07 and the WAGO outputs, thin-insulation AWG20 for W13/W17, AWG22/24/28, heat-shrink with adhesive and the braided sleeve. The U3V70A's leads (W05t input, W17 output) wait for that wire.

## D-134

**2026-12-08 · Nose return springs: MISUMI C-UY3-15 replaces RS PRO 821245 (CH-066; supersedes D-020's part choice) · ACTIVE; force and trip still to bench-test (nose-hall-board.md item 19)**

**Why.** The RS PRO 821245 pack (D-020) was never bought; the 2026-11-20 "ordered" note in BOM.csv was wrong. Industrybuying asks about ₹500 for the pack plus ₹700 shipping, and the builder will not buy there. The builder selected a MISUMI India part instead (2026-12-08).

**Decision.** Two **MISUMI economy C-UY3-15** round-wire compression springs (O.D. referenced, ultra light load): SUS304-WPB, OD 3.0, wire 0.23, free length 15 ± 1.5, rate 0.098 N/mm ± 10 %, Fmax 11.25 mm (L × 75 %), solid length 3.45 (reference), ends not ground, slightly magnetic. If C-UY3-15 is discontinued, E-GUY3-15 is the RoHS replacement with the same rate table.

**Fit, no print change.** Same Ø3.3 × 6 mm pockets in the pod seat and the same 9 mm rest / 6 mm stop gaps. Radial clearance 0.15 mm; printed pockets often come out small, so run a Ø3.3 drill through by hand if a spring does not drop in. At rest 3 mm of the 9 mm is unguided (1 × OD).

| Free length × rate | Pair at rest | Pair at 0.71 mm trip | Pair at 3 mm stop | Stop as share of Fmax |
|---|---:|---:|---:|---:|
| 15 × 0.098 (nominal) | 1.18 N | 1.32 N | 1.76 N | 80 % |
| 13.5 × 0.088 (weakest) | 0.79 N | | 1.32 N | 74 % |
| 16.5 × 0.108 (strongest) | 1.62 N | | 2.27 N | 85 % |
| RS PRO 821245 (D-020) | 2.41 N | 2.67 N | 3.49 N | |

Every spring in the tolerance band still pushes at rest (at least 4.5 mm compressed) and stays inside Fmax and above solid length at the stop. The weakest pair holds the 2.7 g cap with 30 × its weight. The lighter force answers D-020's worry that the nose might be too stiff. Snap hooks see less load.

**CAD.** Droid edit in `final/v1/cad/makad-v1.step.py` (`NOSE_SPRING_FIX`, `nose_spring_edits()`): the two `BALL_NOSE_RETURN_SPRING_[LR]` models are replaced by OD 3.0 × wire 0.23 tubes, same labels. `check_ch066_nose_springs.py` **11/11** (2026-12-08): model and installed length, pocket clearance, no overlap at rest or at the 3 mm stop, guidance, tolerance band, 4.04 mm from the springs to the Hall sensor. Subsystem sources still say RS PRO (droid edits stay in final/v1).

**Ordered.** 2 × C-UY3-15 from MISUMI India, 2026-12-09 (builder; price not reported).

**Still open.** On receipt measure OD, free length and rate. The item 19 bench sweep (trip 0.4–1.2 mm, release below trip) uses the new force; the springs' slight magnetism is covered by the boot calibration and that sweep.

**Where.** BOM.csv CH-066; 01-chassis/v1/BOM.md; 01-chassis/v1/research/nose-hall-board.md; 04-print/01-chassis/nose/README.md.

## D-135

**2026-12-11 · Axle stub CH-012 in 6061-T6/6082-T6 aluminium (supersedes D-007's EN8/C45); off-axis holes on both turned parts drilled on a CNC mill · ACTIVE; parts turned 2026-12-12, holes with Umesh CNC (agreed 2026-12-15); mass register not yet updated**

**Why.** The builder chose aluminium for the stub (2026-12-11). The turning shop then said its drill cannot place the M2/M3 holes accurately (they are off-axis, on pitch circles or radial), so the lathe does only the turning.

**Decision.**
- CH-012 material: **6061-T6 or 6082-T6 (HE20 / HE30)**; 7075-T6 also acceptable. Not commercial grade, 6063 or 1xxx/3xxx. Geometry and fits unchanged (Ø8 k5, Ø10 g6, Ø4.05 H8, concentricity 0.02). Drawing rev C.
- Process split for CH-012 and HD-004 (HD-004 was already 6061/6082):

| Work | Where |
|---|---|
| All turned diameters and faces; CH-012 Ø4.05 H8 bore (9 deep) and, if the lathe shop agrees, the axial Ø2.5 × 9.5 drill in the spigot end; HD-004 Ø6 H7 bore | Turning shop |
| CH-012: 3 × M3 through the flange on Ø16 PCD, 1 × M3 radial at 1.8 ± 0.1 (one wall into the bore); the axial M3 if the lathe does not drill it | CNC milling shop (one clamping, PCD by coordinates) |
| HD-004: 4 × M2 through on Ø14 PCD (drill Ø1.6; check against the Probots horn first), 2 × M3 radial at 5.8 / 9.7 ± 0.1 | CNC milling shop |
| Tapping (M3 drill Ø2.5, M2 drill Ø1.6) | Milling shop, or the builder by hand (aluminium taps easily) |

Fallback if no milling shop: the builder drills on a good drill press using the mates as jigs (stub clamped to the printed wheel; horn clamped to the collar) and the radial holes in a V-block.

**Checks (hand calculation, `E`).**
- Strength: Ø8 / Ø4.05 tube, Z = 47 mm³; the axle-stack design moment 459 N·mm gives about 10 MPa against about 240 MPa yield for 6061-T6.
- Bearing seats: k5 holds in aluminium; the bearings go on with Loctite 641 (axle page §9), which also stops seat creep.
- Threads: the radial set screw has about 2 mm of wall (about 4 threads) and 1.2 mm to the stub end; the flange M3s about 2 mm. Use Loctite 243 on the set screw and snug, not heavy, torque. A stripped set-screw thread stops that wheel driving: keep the third stub as the spare. **Amended 2026-12-19 (builder has 222 and 641, no 243): use Loctite 222 on the set screw instead.** 222 is the low-strength grade Loctite lists for small set screws and soft metals like aluminium; with about four threads in aluminium its lower breakaway torque is the safer choice for taking the stub off later. The set screw's grip on the shaft flat comes from the screw, not the glue; the glue only stops it backing off.
- Mass: the STEP volume is 1691 mm³, so 13.28 g in steel and **4.57 g in 6061** per stub. The register row `AXLE_BEARINGS_AND_STUB_SHAFTS` carries 29.9 g for two steel stubs; aluminium makes that about 9.1 g (−20.8 g at axle height, z 42).
- Tipping (stationary bound, as `check_d109_mass.py`, from the `check_d107_mass` steel baseline M 2677 g, CoM z 110.4, worst-yaw a_tip 1.6487): the change alone moves the CoM +0.15 mm in x and +0.54 mm up, bound a_tip ≥ 1.628 (2.9 % over 1.5823); with the D-109 routed harness ≥ 1.622 (**≈ 2.5 %**, was 2.69 %). Above the 1.5 % floor. Not a re-run of the full sweep.

**Still open.** Update the mass register row (29.9 → 9.1 g) and re-run `MAKAD_D109_MASS=1 check_d107_mass.py`. Milling: 2026-12-12 (builder), two stubs and one collar are turned (₹1,500, Munna Diemaker, who also supplied the aluminium; grade not reported), with no spares, so the third stub kept as the spare above was not made. Their off-axis holes go to Umesh CNC, Saki Naka: ₹3,000 for drilling and tapping, the shop brings the M2/M3 taps (builder, 2026-12-15; not yet done; 04-print/04-cnc README §8). Confirm whether Munna drilled the axial spigot hole; if not, Umesh CNC adds it (on axis).

**Where.** `final/v1/cad/stub_drawing.py` (rev C) → `fab/CH-012_stub_drawing.pdf`, `04-print/04-cnc/upload/`; BOM.csv CH-012; 01-chassis/v1/BOM.md; 04-print/04-cnc/README.md and RFQ.md.

## D-136

> **Changed 2026-12-31.** The peg is a glued M2 × 4 grub screw, still 0.5 mm proud ([D-158](#d-158)). The 1.5 mm plate stands.

**2026-12-12 · Fixed pinion half BO-046 is 1.5 mm aluminium (was 2.0); the BO-072 pre-wind peg is pressed 0.5 mm proud (final/v1 droid edit) · ACTIVE; CAD and checks done; measure the half on receipt**

**Why.** The builder could not get 2 mm aluminium. They bought 1.5 mm sheet (Rajasthan Metals, 500 g for ₹250, grade not stated), and S.S. Wirecut cut the two bearing caps (CH-052, drawn 1.0–1.5) and the fixed half from it; the parts arrive 2026-12-14. Builder (2026-12-12): "see no option for 2mm, so we have to work with what we have". This amends D-125's 2.0 mm plate, its flush peg and its 5.8 g.

**Decision.**
- **BO-046 fixed half: 1.5 mm aluminium sheet.** Same DXF profile (the file the shop cut from is unchanged), same Ø5 H7 bore with the 4.55 flat, same Ø2 H7 peg hole. It still sits on the sprung half's 0.2 mm thrust land, so it occupies Z 148.6–150.1: its top face is 0.5 mm lower than before and BO-047 stands 0.5 mm proud of it. The D-127 assembly order is unchanged. Mass 4.4 g (was 5.8).
- **BO-072 peg: pressed 0.5 mm proud of the half's top face** (2.0 mm below its bottom), not flush. Its top stays at Z 150.6, where the 2 mm half's face was, so it still runs 1.8 mm into the slot, and nothing above or below it moves. Press it with a 0.5 mm shim (a feeler blade) on the face under the press block. Grip in the half is 1.5 mm; the peg only holds the spring's wind-up (about 5 N at R10) while the unit is put together, and sits 1.2° off its stop in service.
- **Droid:** `d125_pinion_dbore.py` has `FIXED_T` 1.5, `FIXED_Z` 148.6–150.1 and `PEG_TOP` 150.6; a DROID_CUTS box takes the body half's top 0.5 mm off before the key and peg are added (cuts run before adds for each part).

**Checks (`check_d125_pinion_dbore.py` 12/12, two new; `E` = estimate).**
- The droid half is the fab half plus the peg; half Z 148.6–150.1, peg 0.5 proud and 1.8 mm into the slot; only the peg stands above the half. Stop at +1.2° and 12.9° wind travel, peg clear of every part, key engagement and shaft clearance: unchanged.
- **Tooth load on the printed yaw gear** (Lewis, `E`, on the 1.5 mm contact band; the 5.2 mm PETG gear spreads it, so this is conservative). With the D-127 spring at the top of its window (0.070 N·m): 6.6 MPa at preload alone, 20.5 with the peak demand, 34.8 at the 0.30 N·m ceiling. D-044 accepted 15.5 / 26.0 / 36.7 MPa for 2 mm PETG halves with its 0.22 N·m spring, so the lighter D-127 spring more than pays for the thinner half. The sustained stress, which drives creep, is under half of D-044's.
- **Key bearing stress** on the 3.0 × 1.5 mm flat (`E`, uniform to triangular), still computed with D-044's 0.22 N·m preload: 65–98 MPa preload alone, 154–231 MPa at the ceiling, under 6061-T6's 240 MPa yield. With the D-127 spring it is about 21–31 MPa sustained and 110–164 MPa at the ceiling. The sheet's grade is not known: 6061/6082 (HE20/HE30) has margin; a soft commercial sheet (yield about 100–150 MPa) leans on the Loctite 641 bond at peak torque. Ask Rajasthan Metals for the grade.
- Mass: the half goes from 5.82 to 4.37 g (−1.45 g at Z 149.4). `MAKAD_D109_MASS=1 check_d107_mass.py` (2026-12-12): worst-yaw a_tip with copper 1.6450 → 1.6454 (margin 3.96 → 3.99 %), with steel 2.42 → 2.44 %. It reports 2/3, as before this change: the original-register-bound / camera-mass sensitivity row was already failing and is unchanged. The D-135 aluminium stubs are still not in the register.

**Fab pack.** `export_cnc_fab.py` writes the 1.5 mm STEP and `cnc-facts.json` (`t` 1.5, `peg_proud` 0.5); the regenerated DXF differs from the shop's only in its timestamp and handles, so the committed DXF is kept byte-identical. Drawings: BO-046 rev C (1.5 sheet, peg 0.5 proud, 4.4 g), BO-047 rev C (the half's band is Z 15.4–16.9; the part is unchanged). `check_cnc_fab.py` 14/14 (the 1.5 mm STEP is current); `package_cnc.py` refreshed `04-print/04-cnc/upload/` (`--check`: matches `fab/`).

**On receipt.** Thickness 1.45–1.55 and flat; then 04-cnc §5 (span over 5 teeth 13.70–13.73, bore on a BO-047, peg hole on a Ø2 dowel). BO-072 is still not ordered.

**Where.** `final/v1/cad/d125_pinion_dbore.py`, `check_d125_pinion_dbore.py`, `export_cnc_fab.py`, `cnc_drawings.py`, `package_cnc.py`; `fab/BO-046_*`, `fab/BO-047_pinion_shaft_drawing.pdf`, `fab/cnc-facts.json`; 04-print/04-cnc (README, RFQ.md, upload/); BOM.csv BO-046, BO-072; 02-body/v1/BOM.md.

## D-137

**2026-12-13 · PCB-17 fuse interrupt rating accepted at 8.4 V (CH-103) · ACTIVE; accepted risk**

**Why.** The [PCB-17 review](../../archive/custom-pcbs/04-pcbs/pcb-17-balance-fuse-cards/review.md) left one high finding open: no fault-current bound for the balance taps against the fuse's 50 A interrupt rating. The desk bound (2026-12-06) gives the numbers below. Several credible faults exceed 50 A on the strict, prospective-current basis the rating uses. Builder (2026-12-13): "can't we assume the obvious and move on?"

**Fault-current bound** (`E`, desk calculation). Inputs: Samsung 25R 13.2 mΩ AC / 22 mΩ DC per cell (Samsung 2013 data; 13 mΩ used as worst case); fuse 0.075 Ω cold, 50 A at 63 VAC/VDC, 0.0423 A²s melting I²t (Littelfuse 466 datasheet); AWG24 84 mΩ/m; W02P 110 + W02B 390 mm per tap; contacts and nickel links taken as zero.

| Fault | Prospective (fuse shorted, as rated) | With the fuse's own resistance |
|---|---|---|
| Adjacent pins at the rear XHP-3 port | ~43 A | ~17 A |
| B− to B+ at the port | ~76 A | ~32 A |
| Tap wires crushed together near the cards | ~140–195 A | ~23–44 A |
| A fused tap onto W01 + (cell B+, unfused to the 15 A fuse) | ~180–230 A | ~43–76 A |

**Decision.** Keep the 0466001.NRHF and accept operation outside its certified interrupt test, for these reasons:
- An 8.4 V source cannot sustain a metal-vapour arc (about 12 V minimum). Interruption at 8.4 V is far milder than the 63 V test.
- Melting energy in the fuse is about I²t × R = 0.0423 × 0.075 ≈ 3 mJ. That is no credible rupture energy.
- The likeliest fault, adjacent port pins, is inside the rating on the strict basis.
- AWG24 adiabatic withstand (about 500 A²s) exceeds the fuse's I²t by about four orders of magnitude, so the fuse opens long before the wire or contacts overheat.
- Littelfuse lists battery packs as an application of the 466 series. Ordinary hobby balance leads are unfused.

No manufacturer statement or clearing test backs this. It is a builder-accepted risk.

**Condition.** Where W02P runs beside W01, sleeve the three taps as a group, separately from W01 (fault 4 above). This is a harness build note; no CAD change.

**Unchanged.** N5 (charger response to an open tap, an adjacent short and a lifted main lead), the received HW-391 pad and height checks, the installed stack height, panel DFM, and "W02P unbuilt until N5 passes" all stand. No live-cell fault tests.

**Reopen** if the pack goes to 3S or more, the fuse part changes, the tap wiring gets shorter or thicker, or a received fuse fails the N5 heating test.

**Where.** 04-pcbs/pcb-17-balance-fuse-cards (README, review.md), 05-harness README (W02P).

## D-138

**2026-12-13 · PCB-08 hold narrowed to one pre-order check (CH-083) · ACTIVE; J5 check PASSED 2026-12-13, no pre-order gate left**

**Why.** PCB-08's "HOLD — do not order" mixed three kinds of item: checks that could change the board, the supplier's own DFM, and tests that need a populated board. Only the first kind can be done before ordering, and only one item is of that kind. Builder (2026-12-13): "narrow the pcb08 hold".

**Decision.** PCB-08 rev B may be ordered with the D-064 batch once the received ST3215-HS (BO-043, ordered 2026-11-19, not yet received) passes one check: its plug is a 3-way 2.5 mm 5264-style housing that mates with J5 (Molex 5267-03A), and its wires land as pin 1 GND_SIG, 2 +11V1_YAW, 3 SERVO_DATA. If either differs, J5 changes before ordering.
- **In the quote, not a gate:** supplier DFM and stack-up review.
- **Acceptance after arrival, not gates:** N2(b) loaded terminal voltage; W24 ground current, common-mode and bus edges; cradle, keeper, mating and head removal; THT tail trim; AWG20 in J6's 1.15 mm holes; Micro-Fit AWG22/AWG26 contacts and GH leads (harness side, both lots received); camera C0–C4 and wear checks.
- **Not PCB-08 gates:** PCB-12's K2 (LED driver), K3 (display inlet) and R7. PCB-08 passes the same nets whatever they decide; its own R1 is a fitted 0805 whose value can change at assembly.

**Where.** 04-pcbs/pcb-08-yaw-junction (README stage table and "Before ordering" / "After arrival" sections, fab/revB/README.md); 04-pcbs/README.md register; fab-handoff README and release-status.csv (via tools/prepare_fab_handoff.py); BOM.csv CH-083.

**Outcome (2026-12-13).** The ST3215-HS arrived the same day and passed: the supplied 5264-3P cable latches into both 3-pin sockets on the servo case (the same Mini-SPOX family as J5), and held latch toward the viewer with the open cavities down its wires read white, red, black from left to right: data, power, ground, so ground is on the right, where J5 pin 1 GND_SIG sits seen from its ramp side (checked against the 5267-03A model). Feetech's own documents number this plug in opposite directions (STS3215 datasheet 1 GND / 3 signal; Feetech wiki 1 signal / 3 GND), so the physical plug was the evidence. J5 copper is unchanged. PCB-08 rev B has no pre-order gate left and goes in the D-064 quote like PCB-09/11/15/17; the after-arrival list above is unchanged. Powering the yaw servo through J5 still starts at a current limit (bench B1).

## D-139

**2026-12-13 · Body harness ends at the PCB-09 rev B plugs (CAD correction; W24, W25, W26, W41) · ACTIVE; CAD and checks done**

**Why.** Building the PCB-09 visual showed four cables ending in mid-air. The body tree still carries PCB-09's rev A placeholders (headers, plugs, SOICs, socket and the J9-4 fan-plug reserve), lifted by `PCB09_MOVED` but never moved to the rev B places; the full build replaces them through `pcb_integration`, but the D-109 endpoints resolved against the placeholders. The rev B plugs sit 3.3 mm (J9-1), 5.6 mm (J9-3), 11.3 mm (J9-4) and 11.8 mm (J9-2) away, and J9-2 and J9-3 swapped rows. J6 was already right. Builder (2026-12-13): "fix the cad".

**Change (final/v1/cad only; no board, subsystem or print change).**
- `module_checks.droid_tree(revb_pcb09=True)` drops the rev A placeholders and adds the rev B KiCad board and its five mated plugs, as `_swap_pcb08_revb` does for PCB-08. The default stays `False`, so the other droid-tree checks are unchanged; `check_body_endpoints`, `check_d109_routes` and `check_body_harness` pass `True`.
- `body_harness_endpoints`: J9_1–J9_4 resolve to `C0_J9_n_GHRnn_MATED_PLUG` (rev B) instead of the placeholder headers and the J9-4 reserve.
- `d109_routes`: `T4_W24_UP` floor 112.3 → 112.5 (rev B J9-1 header top 112.34); `T4_W25_TO_J9_2` and `T5_W26_UP` moved over the rev B plugs; new `T4_W41_TO_J9_4` carries W41 to the rev B fan plug.

**Evidence.** `check_body_endpoints` 51/51; `check_d109_routes` 99/101 (the two failures predate this change and are not PCB-09's: tray M2 × 6 standoffs touch `T2_M5_TO_S5` and `T2_W10_FROM_M4`); `check_body_harness` 77/77; `check_d109_service` 16/16. Cut list regenerated: W24 143 → 141 mm, W25 212 → 213, W41 78 → 80, W26 57 → 58; conductor mass unchanged at 41.7 g.

**Open.** The two tray-standoff route failures. Other droid-tree checks still see the PCB-09 placeholders; switch them to `revb_pcb09=True` only with their own rerun.

**Where.** final/v1/cad (module_checks.py, body_harness_endpoints.py, d109_routes.py, the three checks, body-harness-lengths.json, harness-cut-list.csv/json, check reports); 05-harness/README.md length table; 04-pcbs/pcb-09-c0-link-adapter/README.md.

## D-140

**2026-12-13 · PCB-09 rev B: no pre-order gate; real-Pi pin-map checks move to bring-up (CH-084) · ACTIVE; ready to quote**

**Why.** PCB-09 was held for "#2813 measurements, Pi-image checks and populated bench gates". Sorted the D-138 way, only one item could change copper: the pin map. It passed its paper check (README §Pi 5 header audit: every pin against the RP1 peripherals datasheet, Raspberry Pi's reset-bias clarification and the official uart0-pi5/uart2-pi5/gpio-fan overlays; the 2026-11-17 review found no wrong connection). Confirming it on a real Pi needs the populated board and a custom I²S overlay, which is bring-up work. Builder (2026-12-13): "yes then".

**Decision.** PCB-09 rev B goes in the D-064 quote with no pre-order gate.
- **After arrival, real Pi:** the five-pin I²S0 overlay (SDI0 GPIO20, SDI1 GPIO22, GPIO23/24 kept out); no boot text on GPIO14 or GPIO4 (BOOT_UART, console, getty); GPIO13 OFF stays low through boot, reboot and halt; INA226 at 0x40 on the GPIO16/26 `i2c-gpio` bus (B07). Accepted risk: a failure software can't fix means a cut-and-jumper rework on three boards or a rev C.
- **After arrival, bench:** #2813 button/OFF (N1a) and the R8–R10 values (fitted 0603s), six-net J6 continuity, TX idle level, fan run/start/stall current, socket seating and the tin-on-gold contact check after vibration, J6 strain relief and pull test.
- **In the quote:** two-sided assembly and the supplier DFM.
- **Consignment, confirmed by the builder:** 3 × SSW-120-01-T-D and 12 × SN65HVD31DR (PCB-09 U1/U2, PCB-10 U2, PCB-12 U2), in transit from Mouser India, exactly three sets with no attrition spare; 3 × RAF M2106-2545-N standoffs in transit.

**Where.** 04-pcbs/pcb-09-c0-link-adapter (README intro, stage table, open items; fab/revB/README.md, which also drops a stale "rear break still to select" line, D-109 selected the Micro-Fit 1×6); 04-pcbs/README.md register; BOM.csv CH-084, CH-044, BO-065; fab-handoff README and assembly-responsibility.csv (via tools/prepare_fab_handoff.py).

## D-141

**2026-12-14 · PCB-10: the motion-sensor check moves to acceptance; the received DevKitC is N8R8, which blocks GPIO36/37 (CH-044, CH-045, CH-021) · HOLD on the module choice, resolved 2026-12-14 by [D-142](#d-142) (rev B)**

**Why.** [D-126](#d-126) held the PCB-10 batch until the unidentified MPU-6050 breakout's rails, pull-ups and N10 passed. Sorted the D-138 way, none of those outcomes changes PCB-10's copper. J10-7 offers +3V3, GND, SCL (GPIO8), SDA (GPIO9) and INT (GPIO12). A breakout without pull-ups gets two 4.7 kΩ at the module or harness end (imu-mpu6050-decision.md, condition 2). A breakout with 5 V pull-ups or an unsuitable supply is replaced by a documented 3.3 V module on the same five wires, such as the LSM6DSOX already in hand, with only firmware changing.

The check that could change copper was the DevKitC itself, which was received on 2026-12-08. Builder (2026-12-14): the module's shield reads `ESP32-S3-WROOM-1` and `MCN8R8`. That is the N8R8 module: 8 MB quad flash and 8 MB octal PSRAM in an ESP32-S3R8. It came on Sharvi's "ESP32-S3-DevKitC-1-N8" listing, whose page also tags N8R8. Espressif's ESP32-S3-WROOM-1/1U datasheet v1.8, Table 3-1 note b, says that on modules with octal PSRAM "pins IO35, IO36, and IO37 are connected to the Octal SPI PSRAM and are not available for other uses"; the DevKitC-1 user guide says the same. PCB-10 rev A (GPIO map v0.3) routes IN1_L to GPIO37 (J3-11) and IN2_L to GPIO36 (J3-12), the left DRV8833's speed and direction inputs. Running them on this module with PSRAM left off is outside Espressif's specification and is not accepted for a motor line. R8 modules are also rated to 65 °C ambient, against 85 °C for N8 and N8R2. Builder (2026-12-14): "do the paperwork right away", taken as agreement to the N10 change.

**Decision.**
- **N10 becomes PCB-10 acceptance after arrival:** identify the breakout and its rails and pull-ups, read WHO_AM_I 0x68 at 100 kHz, and get live samples. The conditions in `04-pcbs/fab-handoff/imu-mpu6050-decision.md` are unchanged. An early breadboard run on the DevKitC in hand is optional.
- **PCB-10 stays QUOTE ONLY, on one gate: the DevKitC module.** The builder chooses between:
  - **(a) rev A unchanged**, with a genuine DevKitC-1 that has no octal PSRAM fitted in the robot. N8 is discontinued (CH-045), so this means N8R2, whose quad PSRAM uses pins the module doesn't bring out, leaving GPIO35–37 free. Buy it from an authorized source and check the shield label on receipt. The N8R8 becomes the bench and firmware board.
  - **(b) rev B**, which moves IN1_L and IN2_L to the spares GPIO40 (J3-8) and GPIO39 (J3-9), so that any 3.3 V DevKitC-1 (N8, N8R2 or N8R8) fits. Scoped from the layout (no change yet): R11 and R13 move under J3-8/9; the two B.Cu descents take the x 130.2 and 132.7 gaps, where two +3V3 stitching vias at y 121.2 must move; the retired MOTOR_PRESENT B.Cu track (J10-12 is DNP) is removed or re-routed. ERC, DRC with parity, the fit check and the fab outputs are then redone. The spares left would be GPIO10 and GPIO11 (the unused IMU lines since D-126) and GPIO17.
- **Still to report from the DevKitC in hand:** the board revision (v1.1), row spacing 22.86 mm, and underside protrusions of 2.0 mm or less. Also the TPS3436 quantity ordered on 2026-11-19 (3 needed).
- **Paperwork, no copper change:** the PCB-10 README circuit table, schematic reference table and netlist check still gave v0.2 pins (for example FLT → GPIO9, TCRT switch on GPIO47, IMU on GPIO35–42). They have been rewritten from the layout's pad nets, and all 44 DevKitC pads match GPIO map v0.3. Also corrected: the THVD1451 purchase line (now SN65HVD31DR, D-122), and the stage-3 harness item. W34 and W36 have ended at J10-8 and J10-10 since 2026-11-17 (check_d106_harness 134/134, check_chassis_harness 96/96), and D-109 deleted the head-riser reserve. The droid CAD still draws a plug on DNP J10-12, which is noted and harmless.

**Where.** 04-pcbs/pcb-10-c3-carrier (README amendment line, GPIO map note, Circuit and schematic tables, netlist check, stages, open items and log; fab/revA/README.md); 04-pcbs/README.md register; fab-handoff README, imu-mpu6050-decision.md and QUOTE-ONLY text (tools/prepare_fab_handoff.py); BOM.csv CH-044, CH-045, CH-021; simplification-plan.md N10; visuals/pcb10-c3-carrier.

## D-142

**2026-12-14 · PCB-10 rev B: the left motor lines move to GPIO40/39 so the builder's N8R8 DevKitC fits (CH-044, CH-045) · ACTIVE; rev A superseded; its pre-order check passed the same day ([D-143](#d-143))**

**Why.** [D-141](#d-141) offered two ways out: (a) a second DevKitC without octal PSRAM for the robot, with rev A unchanged, or (b) a rev B. Builder (2026-12-14): "do option b, i cannot spend money on another esp, we have to work with what we got". PCB-10 isn't ordered yet, so a re-spin costs only design time.

**Decision.**
- **GPIO map v0.4.** IN1_L moves from GPIO37 to **GPIO40** (J3-8, U1 pad 37) and IN2_L from GPIO36 to **GPIO39** (J3-9, pad 36). The pair keeps its left-to-right order, so neither track crosses another on its layer. GPIO35–37 stay unconnected. Every other pin, net and part is unchanged.
- **Copper.** `design/revB_changes.py` makes the change with hand-given coordinates (D-060) and is safe to rerun.
  - R11 and R13 move to x 129.44 and 131.98, under their pins and beside R12/R14. Vias at (130.2, 107) and (132.74, 107) take the lines onto B.Cu.
  - The lines run straight down the J1-row gaps at x 130.2 and 132.74. This copies the right pair's proven pattern (0.17 mm to the header pads). Two parallel 45° lines, 0.88 mm apart, then reach the existing J10-5 vias.
  - R24/R25's +3V3 stitching vias stood in those gaps; they move 0.75 mm up and left.
  - MOTOR_PRESENT crossed the new lines on B.Cu. It is retired, and J10-12 has been DNP since D-093. It now runs 8 mm on In2 to a new via at (135.6, 136.6), as the board already does with WDO, C3_READY and SLP, its other slow static nets.
  - Both planes still fill as one polygon each. Totals: 610/129/467 mm on F/In2/B; 97 vias.
- **GPIO39 at reset.** ESP32-S3 datasheet v2.2, Table 2-1 note 7: MTCK (GPIO39) has its 45 kΩ weak pull-up on after reset while EFUSE_DIS_PAD_JTAG is 0, the factory state. GPIO40–42 are inputs without pulls, and GPIO35–42 have no power-up glitch (Table 2-2).
  - So IN2_L can sit high during boot. U4 holds SLP low until firmware raises NSLEEP (GPIO21) and MCU_RDY (GPIO47). Both are pulled down, and any reset releases them first, so no part is added.
  - Firmware rule: set GPIO39/40 (LEDC at 0 %, or driven low) before raising NSLEEP or MCU_RDY. Acceptance adds a boot check on SLP and J10-5 pins 2/3.
- **Module facts checked** (WROOM-1/1U datasheet v1.8):
  - N8R8 keeps GPIO47/48 at 3.3 V, so WDI and MCU_RDY are unaffected. Note c: only R16V modules run them at 1.8 V.
  - R8 modules are rated −40…65 °C ambient, or 85 °C with PSRAM ECC.
  - Rev B fits DevKitC-1 v1.1 boards with N8, N8R2, N8R8 or N16R8 modules, not R16V.
- **Also corrected (no electrical change):** the schematic notes still gave v0.2 pins (MCU_RDY GPIO2, FLT GPIO9, Q1 GPIO47, TCRT GPIO8, Hall GPIO10). U1's value is now ESP32-S3-DevKitC-1-N8R8, and the back silkscreen reads "PCB-10 B".
- **Results:**
  - ERC: 0 errors, 0 warnings.
  - DRC with schematic parity: 0 errors, 0 unconnected, 0 parity, plus rev A's 57 library-copy warnings.
  - `audit_review.py`: PASS. 65 assembled parts; the BOM is unchanged, and R11/R13 are the only placement change.
  - `check_pcb10_fit.py`: 7/7 on the rev B STEP, with rev A's clearances.
  - `check_pcb_integration.py`: PASS on the current assembly built in memory: 8 boards, 0 cross-board collisions, 0 static interferences, about 4 min. R13's new place shows only as a bounding-box neighbour of upright 2, whose hook reaches the F face; the exact check finds no overlap.
  - Both whole-robot STEPs rebuilt with `--force` (2026-12-14); `check_pcb_integration.py --from-step makad-v1.step` also PASS, with the same 8 boards and no collision or interference.
- **Release.** Rev B is quote only, like the rest of the batch. One pre-order check remains, the only one left that could change copper: the DevKitC in hand must have Espressif's v1.1 layout. That means the silkscreen reads v1.1, the header rows are 22.86 mm apart, and the pin labels follow the README's order. Underside protrusions are checked at fitting, and N10 stays acceptance (D-141). Rev A is superseded: don't quote or order it. *Passed 2026-12-14: [D-143](#d-143).*

**Where.**
- `04-pcbs/pcb-10-c3-carrier/design`: schematic, board, netlist, PDF, ERC and DRC reports; `revB_changes.py`; the label in `review_corrections.py`; `export_fab.py`, replacing `export_revA.py`; `audit_review.py`; `plot_revB_change.py` and `revB-change.png`.
- The rest of `04-pcbs/pcb-10-c3-carrier`: `cad/pcb-10-c3-carrier-revB.step`; `fab/revB` (new); `fab/revA/README.md` (superseded); the README.
- `04-pcbs`: the `README.md` register; `workflow.md`.
- `fab-handoff`: `boards/PCB-10-revB` replaces `PCB-10-revA`; README; `release-status.csv`; `assembly-responsibility.csv`; `file-manifest.json`; `validation.json`; `imu-mpu6050-decision.md`; the zip; `tools/prepare_fab_handoff.py`.
- `final/v1/cad`: `pcb_integration.py`, `check_pcb_integration.py`, `check_pcb10_fit.py`, `pcb-integration-report.json`; `final/v1/README.md`.
- `BOM.csv` CH-044 and CH-045; `visuals/pcb10-c3-carrier`.

## D-143

**2026-12-14 · PCB-10 rev B: the DevKitC in hand passes its layout check; no pre-order gate (CH-044, CH-045) · ACTIVE; ready to quote**

**Why.** [D-142](#d-142) left one check before ordering, the only one that could still change PCB-10 copper. Rev B's footprint is Espressif's own DevKitC-1 v1.1, and boards sold under that name are not always that layout: the clone model this project first drew had its rows 25.4 mm apart ([D-068](#d-068)). Builder (2026-12-14), on the N8R8 received 2026-12-08, "all 3 points are checked and verified":
- the silkscreen reads `ESP32-S3-DevKitC-1` and `v1.1`;
- the two header rows are 22.86 mm apart, centre to centre;
- the J3 labels read G, TX, RX, 1, 2, 42, 41, 40, 39, 38, 37, 36, 35, 0, 45, 48, 47, 21, 20, 19, G, G from the antenna end, as in the PCB-10 README.

**Decision.** PCB-10 rev B goes in the [D-064](#d-064) quote with no pre-order gate, like PCB-08 ([D-138](#d-138)) and PCB-09 ([D-140](#d-140)). Quote rev B only; rev A stays superseded.
- **In the quote:** the supplier DFM check (U3's 0.65 mm pitch, the notch, 97 tented vias). Consignment: U2 is inside the builder's 12 SN65HVD31DR (in transit). U3 (TPS3436CCCBGDDFRQ1) was ordered 2026-11-19 and its quantity is still to report; 3 are needed.
- **After arrival, unchanged:** the DevKitC's underside against the parts under it, at fitting; N10 ([D-141](#d-141)); the rev B boot check and the GPIO39/40 firmware rule ([D-142](#d-142)); F-25/F-26; N8.

**Where.** 04-pcbs/pcb-10-c3-carrier (README amendment line, stages, gap 11, open items renumbered 1–10, log; fab/revB/README.md); 04-pcbs/README.md register; workflow.md; fab-handoff README, and `HOLDS` in tools/prepare_fab_handoff.py, rerun (release-status.csv, QUOTE-ONLY.txt, file-manifest.json, zip); BOM.csv CH-044 and CH-045; visuals/pcb10-c3-carrier.

## D-144

> **Changed 2026-12-31.** The J6 rear break is gone ([D-157](#d-157)). The three XT30 pairs stand.

**2026-12-15 · Harness power plugs J-PK, J-BAT and J-CHASSIS become AMASS XT30U pairs; the J6 rear break becomes a JST-XH 6-pin pair (CH-027, HN-002, HN-003, HN-008, HN-012) · ACTIVE; parts ordered by the builder; HOLD on receipt**

**Why.** element14 India told the builder (2026-12-15) it is deleting two lines of the [D-123](#d-123) order for stock: 5 × 223794-0201 (Micro-Fit+ 2-way plug housing) and 2 × 43640-0601 (Micro-Fit 3.0 1×6 plug housing). The Micro-Fit+ male terminal 215953-0041 was already out of stock (2026-11-24). So the plug side of J-PK, J-BAT and J-CHASSIS had no parts, and the J6 rear break had receptacles but no plug. Replacements found and rejected on cost (builder: "I need to be cost efficient"):
- Micro-Fit+ plug side: RS India 223794-0200 (panel-ear version, ₹98.71 each incl. GST, in stock) plus 215953-0041 from Microplacer (₹86.60 each at 10+, international stock, ~19 days; RS/Mouser sell only 40,000-piece reels). About ₹1,300 plus shop crimping, and the crimped runs still needed thin-wall 16 AWG (OD ≤ 2.0 mm), which is not sold in India (HN-007).
- J6 plug: RS India 43640-0601, packs of 5 only (₹296 for 5; the loose-bag 670-0239P has the same 5 minimum). element14 India 43020-0600 (2×3 plug, ₹36, in stock 2026-12-09) would mate the spare 43025-0600 but a lone order costs more in delivery than the part.

**Decision.**
- **J-PK, J-BAT, J-CHASSIS: AMASS XT30U pairs** (XT30U-F female, XT30U-M male), soldered. AMASS ratings: 15 A with 18 AWG, 20 A maximum with 16 AWG at under 85 °C rise, 30 A momentary, 0.7 mΩ, 100 mating cycles. That is above the 13 A Micro-Fit+ figure the [16 A screen](05-harness/README.md) was weighed against; N1/N2 still log the pulse temperature rise in the closed PETG body. Solder cups take 14–18 AWG, so the AWG16 PVC bought at Lamington Road (2026-11-24) serves; H-05's thin-wall rule and the Micro-Fit+ crimping (HN-008) are retired. Genuine AMASS only (logo on the housing). Plain XT30 and XT30U mate with each other.
- **Genders keep D-123's rule: female on the live side.** J-PK pack half female; J-BAT chassis half female, body half male; J-CHASSIS body half female, chassis half male. Opposite genders still make J-BAT and J-CHASSIS impossible to cross-mate (male to male or female to female). XT30 is D-shaped, so a pair cannot mate reversed. New risk: the charger's male XT30 lead also fits the three internal females. They are only reachable with the body lifted, but label all three internal XT30s "NOT A CHARGE PORT" and keep coloured sleeves; charging stays at the rear port only, M1 OFF.
- **J6 rear service break: JST-XH 6-pin**, made from one JST-XH 5S balance extension lead (6 wires, XH male one end, female the other; Robu ₹88) cut in half. Female (recessed) half on the PCB-09 side, since it carries the 3V3 source; male half toward the W44/W40 tails. Trim each pigtail to about 30 mm so the thicker lead wire and the splices stay in the rear bay, out of the 3 mm lead corridor. Solder the GH6 J6 lead's free end to the female pigtail and the W44/W40 tails to the male one, each joint sleeved and staggered; the J6 pin order (05-harness §5) maps to XH pins 1–6 in order. Signals only (3V3, I²C SDA/SCL, GND, BTN_SENSE, PWR_OFF), well under the 3 A XH rating. Friction lock, no latch, like the XHP-3 balance port: cable-tie the mated pair to its support at the rear plate. The two 43645-0600 receptacles received in the D-123 lot become spares; no Micro-Fit crimping is needed at J6.
- **Micro-Fit+ parts still on order:** ask element14 to cancel 5 × 215759-1002 and 20 × 206460-0041 if not shipped; if they arrive, they are spare.

**Parts (builder, 2026-12-15).** XT30: the 3 AMASS XT30 pairs ordered from fioparts on 2026-11-21 (CH-101; not yet arrived on 2026-12-08) give 3 females and 3 males; the rear charge port takes one female, leaving 2 F + 3 M for the three pairs. The builder added 1 × AMASS XT30U female (₹31) and 1 × XT30U male (₹33, spare) to a Robu cart and ordered 1 × JST-XH Wire Extension 5S 20 cm from Robu (₹88) for J6. If the fioparts parcel never arrives, buy all three pairs (₹31 F + ₹33 M each at Robu).

**CAD (final/v1).** `BODYLIFT` J-BAT and J-CHASSIS become `XT30U`: mated 20.1 × 5.6 × 10.2 (AMASS drawing, contacts stacked in Z), same centres, the 22 mm X span kept for the D-106 lead faces and heat-shrink collars, top 0.2 mm higher (Z 67.2). The half labels are now `_BODY_HALF` / `_CHASSIS_HALF` (D-123 noted the old J-BAT receptacle label was wrong). The body model's `PACK_DISCONNECT_MICROFIT_PLUS_1X2_MATED_ENVELOPE` goes in DROID_REMOVES and `PACK_DISCONNECT_XT30U_1X2_MATED_ENVELOPE` (27–49, 40.85–46.45, 40–50.2) goes in DROID_INSERTS. `d109_body_parts.REAR_BREAK` becomes the XH pair, E 6.5 × 18 × 15 standing in Z (−45.5…−39, 15.5…33.5, 94…109), fed from above; `T4_J6_DROP` and `T6_BREAK_FWD` meet its new faces; mass E 1.2 g (was 1.6). `check_d106_harness.EXIT` keeps 8 mm for XT30U.

**Checks (2026-12-15, in-memory droid tree, legacy runtime).** check_d096_bodylift 26/26 (J-BAT/J-CHASSIS body halves 1.0 mm to the rear frame module, chassis halves 2.8 mm to the motor gearboxes; both still draw 40 mm out); check_d106_harness 134/134 (8 mm lead room past every XT30U end face); check_chassis_harness 96/96 (W01 ends at the XT30U J-PK); check_balance_channel 15/15 (pack-out with the XT30U J-PK); check_d109_placements 8/8 (XH rear break clear, 0.05 mm to the rear-bay plate it sits on, as before); check_body_endpoints 51/51; check_body_harness 77/77; check_d109_service 16/16; check_d109_mass 3/3; check_bay_rear 23/23; check_bay_tray 24/24. check_d109_routes 99/101: the two failures (T2_M5_TO_S5 and T2_W10_FROM_M4 touching the M5/M4 M2 × 6 hex standoffs) are in the committed D-139 report too and come from the standoff change, not D-144; they stay open. The whole-robot STEPs were not rebuilt.

**Where.** final/v1/cad (makad-v1.step.py, d109_body_parts.py, d109_routes.py, body_harness_endpoints.py, check_d096_bodylift.py, check_d106_harness.py, check_chassis_harness.py, check_d109_service.py, check_d109_mass.py); BOM.csv CH-027, CH-101, HN-002, HN-003, HN-007, HN-008, new HN-012; 05-harness README (H-04, H-05, §3 connector table, J6, §6 rating text); final/v1 README.

**Holds (on receipt).** AMASS logo and XT30U-F/-M marking; a dry mate of each pair; solder each cup with the AWG16 fully seated, sleeve, pull test; measure each mated pair with its sleeves against the 22 × 5.6 × 10.2 envelope. XH break: 6 wires at 2.5 mm pitch, wire gauge and OD; measure the mated length (E 15) and the housing section (E 18 × 6.5) and refit `REAR_BREAK`; meter the six circuits end to end; cable-tie support. N1/N2 heat logs at J-PK and J-BAT as before.

## D-145

**2026-12-19 · PCBs / fab: Lion Circuits only (all custom boards; amends [D-062](#d-062)) · ACTIVE; batch quote goes to Lion Circuits**

**Why.** Builder (2026-12-19): "we are going to be working with Lion Circuits only because they are from India." The parts the builder consigns (SN65HVD31DR, SSW-120-01-T-D sockets, TPS3436, DRV5055Z3, the PCB-17 fuses) come from Mouser India. A Bengaluru fab takes them by domestic courier; JLCPCB or PCBWay would need an export parcel to China, and the boards would come back through customs. [D-062](#d-062) already made Lion's MII service the design target, so no layout changes.

**Decision.**
- Lion Circuits, MII service, makes and assembles every custom board. JLCPCB and PCBWay are dropped, and the [D-064](#d-064) batch quote goes to Lion only. Another fab needs a decision.
- D-062's fab-neutral rules stand. The [lab handoff](../../archive/custom-pcbs/04-pcbs/fab-handoff/README.md) names no fab and needs no change; send `lab-pos.csv` as the position file (the JLCPCB-format CPL stays in the package as an alternative).

**Ask in the quote** (items the records leave to the fab):
- Lion's published assembly minimum is 50 × 100 mm and no Makad board reaches it, so every board needs rails or a panel. The handoff already asks for panel tooling and reannotated files ([panel brief](../../archive/custom-pcbs/04-pcbs/fab-handoff/panel-brief.md)).
- PCB-11's LED, WS2812B-2020-V6: the handoff gives LCSC C52917434, which is JLCPCB's stock. Ask Lion to source V6, or consign it (Hubtronics RFQ).
- Four-layer stack-ups for PCB-08/09/10 (1 oz outer; 1 oz inner on PCB-08, 0.5 oz on PCB-09/10), the 0.8 mm boards, ENIG, black mask on the small-board panel, the 0.35 mm minimum drill D-062 left unconfirmed, and PCB-10 U3's 0.65 mm pitch.
- Attrition on the consigned parts, which have no spares.

**Where.** decisions.md (index, D-062 index status and amendment line); 04-pcbs/README.md (tools table, fab rules); 04-pcbs/workflow.md (stage 2 quote, layout note).

## D-147

**2026-12-20 · PCB-12: the yaw servo on the 3.3 V bus and the received Zero both pass; no pre-order gate, R7 chosen at bring-up (CH-086, HD-031) · ACTIVE; ready to quote**

**Why.** PCB-12 was the only board in the [D-064](#d-064) batch still on hold. Two checks could still change its copper or its parts:
- **B5:** does the ST3215-HS yaw servo work on the 3.3 V bus that U3/U4 drive and R5 pulls up?
- **The Zero:** does the received module match `Waveshare_ESP32-S3-Zero_Castellated`?

[Bench lesson 6](bench/README.md), 2026-12-20, answered both.

**B5 (steps A1–A9).** FE-URT-1 switch on 3.3V, Korad at 7.40 V, servo on its own cable.
- `scan`: ID 1, model 777, firmware 3.9, voltage window 5.0–14.0 V, error flags 0x00.
- `talk`: 1,000 position reads, then 10,000 more, with 0 failures.
- A move at a 20 % torque limit ran with no errors.
- Signal wire, S to G: 3.30 V with the adapter alone, 3.3 V with the servo powered, 3.2 V with the servo's supply off. The servo neither pushes the bus above 3.3 V nor drags it down when unpowered.

**The Zero (steps B1–B6).**
- Chip ESP32-S3FH4R2.
- Edge labels match pads 1–18. Left, top to bottom: 5V, GND, 3V3, GPIO1–6. Right, top to bottom: TX, RX, 13, 12 … 7. This settles the order of pads 16–18, which the footprint sources disputed; all three are unused.
- Outline 18.0 × 23.6 mm. USB-C stands 0.7 mm proud, against the 1.5 mm reserved.
- Dry fit: drops onto two 9-pin strips 15.24 mm apart.
- Sits flat: the USB-C shell legs don't rock it.
- On USB, the 5V pad reads 5 V and the 3V3 pad 3.3 V.
- Under MicroPython 1.29.0, the GPIO1–9 levels read in order on their pads, GPIO9 at 3.3 V.
- The back-side pads (GPIO17/18/38–42/45) face only solder mask and tented vias on PCB-12.

**Decision.**
- PCB-12 goes in the D-064 quote to Lion Circuits ([D-145](#d-145)) with no pre-order gate, like PCB-08 ([D-138](#d-138)), PCB-09 ([D-140](#d-140)) and PCB-10 ([D-143](#d-143)). U3/U4 stay 3.3 V LVC parts, and the land pattern stays.
- **R7 is chosen at bring-up, not before ordering.** The J2.1 return current and the bus levels it depends on can only be measured on an assembled board in the head. The lab BOM and CPL already leave R7 off. The builder fits 0 Ω or 10 Ω by hand before servo commissioning, using the README's return-path calculation (R1/R10 included). Only when R7 is chosen changes, not how.
- Rev A (0.8 mm, current handoff) and the 1.6 mm rev B on branch `pcb-budget-mii` share this copper, so this holds for whichever is ordered.
- **After arrival, unchanged:**
  - K2 and K3, which are display (D1) items and add no PCB-12 landing;
  - W47 crimped to J1/J2;
  - the R7 selection;
  - servo commissioning;
  - fit.

**Where.**
- bench/README.md (lesson 6).
- 04-pcbs/pcb-12-c2-head-carrier: README (stages, log, R7 paragraph) and fab/revA/README.md (before ordering).
- 04-pcbs/README.md register; workflow.md.
- fab-handoff README, and `HOLDS` in tools/prepare_fab_handoff.py, rerun (release-status.csv, QUOTE-ONLY.txt, file-manifest.json, zip).
- BOM.csv CH-086 and HD-031.
- visuals/lesson6-yaw-servo-zero.

D-146 is skipped: the budget plan on branch `pcb-budget-mii` holds that number.

## D-148

**2026-12-22 · Driver board leads for bench Lesson 7: W06/W07 into the Vmotor screw terminal, the CH-104 block in VM/GND, the D-031 Micro-Fit 3.0 inline motor pair dropped; W06–W09 rerouted on the whole droid, W32 and W33 starts moved (CH-017, CH-104, HN-003, HN-007) · ACTIVE; the builder to confirm the plug change and measure both motor cables**

**Why.** Lesson 7 builds both Adafruit #3297 boards to robot form. The builder asked for the lead lengths to come from the CAD (2026-12-22), and routing them on the droid found three things the earlier reserves hid:
- **Power entry.** power-boards §2.3 fed W06/W07 to the VM pad, but its hole is 1.0 mm and the AWG16 PVC bought at Lamington Road (2026-11-24) does not go in. Adafruit's board file (dda79a8) shows the Vmotor terminal feeds VM through Q1, a DMG3415U P-FET with its gate on GND: once powered its channel conducts both ways, so braking current still returns to the bus, for about 0.1 V at 2 A, and a reversed lead is blocked. Q1's V_GS sits at −8.4 V on a full pack against its ±8 V rating whichever pin is fed; Adafruit rates the board to 10 V.
- **Motor pair.** The D-031/D-106 Micro-Fit 3.0 inline-pair reserves sat 2 mm over each board with the board end facing forward; the outputs are on the rear edge, so the board's leads had no way in (D-031 already listed the right one as open). Crimping them also needs a tool the builder does not have.
- **Board R.** Its terminal faces outboard. Past the board end the body frame's lower bar fills Y −60…−66 at Z 61–69, PCB-10 with J10-1's header and plug sits 5 mm over the terminal and the VM corner, and the body's W11 drops to J10-1 just in front of the board. The older W07 reserve ended under the board's inboard end.

**Decision.**
- **W06/W07, AWG16:** from the tub WAGO ports (LEFT X 56, RIGHT X 62) into the Vmotor terminal entries (X 48.69 +, 45.19 −, Z 70.4). W06+ flies 18.7 mm from the +Y WAGO to board L's inboard terminal. W06− and W07+ cross behind the WAGOs at X 31.6 (Z 82.7 and 79, between W05c/W05t's X 33 crossing and the body's W12 riser at X 29.5); W07− leaves the −Y mouth over the tub plate. Both W07 leads run along −Y above board R's rear edge (X 37.0 / 39.6, Z 73.4: over the motor legs, under J10-6 and PCB-10, 0.65 mm from W31), loop out over the body frame's lower bar and enter the outboard terminal heading +Y (smallest bend 2.8 mm). Cut = centreline + 30: **L red 50, L black 135, R red 180, R black 100 mm.** (A first chassis-only routing, and a second along the front of board R, failed on the body frame and W11.)
- **CH-104:** 100 µF can on its legs in VM (+) and GND (−), SMBJ8.5A across the spread legs (band on +), 0.1 µF below, the block jogged 1.5 mm toward the terminal end so board L's legs and can stay off the main-fuse shelf and holder (Y 39). Board L's can stands upright (top Z 84.5); board R's is bent over flat toward the middle of the board (Y −45.5…−34.5, Z 73.4–79.7), under J10-1 and clear of W34.
- **W08/W09:** no inline pair. Y legs from the paralleled outputs (red AOUT1/BOUT1, black AOUT2/BOUT2) lap-joined just behind the board to the motor cable's own white/blue, which is cut 110 mm from the motor-end plug (the supplied cable has the same white 6-way plug at both ends: meter white–blue through the motor end before cutting; the far plug comes off when the encoder wires are joined to the GH4 leads). The motor unplugs at its encoder-board socket for service. Legs: board L red 2 × 25, black 2 × 30; board R 4 × 25 mm (both joints at X 30, clear of W13/W17 at X ≤ 22, and low enough to keep 5 mm from the W29 IMU cable). The white/blue leave the plug 2.3 mm beside the encoder wires (W30/W31), which share the cable. The HN-003 pair parts (2 × 43645-0200, 2 × 43640-0201 and their terminals) become spares.
- **W32** now leaves over the middle of board L and rises over the motor legs (it started inside them); **W33** leaves over board R's inboard end and crosses above the W07 leads. W34 keeps its path.

**Checks (2026-12-22, droid tree, .venv build123d 0.11).** New `check_d148_driver_leads.py` **58/58**: no inline-pair reserve left and the four chains end at the leads; both CH-104 envelopes clear of every part, body included (board L's can 0.67 mm from the fuse-holder envelope); W06/W07 end in the terminal entries and the legs start in the pins; every D-148 lead clear of every part except its own board and motor, and of every signal cable (power jackets may touch, as in check_chassis_harness); smallest bends at least one OD (2.5–2.8 mm for the 2.5 mm AWG16). `check_chassis_harness` **120/120** (51 wires; was 96/96 before) and `check_d106_harness` **142/142** (was 134/134). `harness_cut_list.py` regenerated (W06/W07 no longer partial; its generic 2 × 15 terminations overstate the short legs and joints, so Lesson 7 cuts from `bench/lesson7_lead_lengths.py`).

**Where.** final/v1/cad: new `d148_driver_leads.py` (paths, CH-104 envelopes, DROID_INSERTS) and `check_d148_driver_leads.py`; `makad-v1.step.py` (D106_ROUTES: W06_WAGO_TO_TERMINAL_L, W07_WAGO_POS_OUT_R … W07_INTO_TERMINAL_R and W07_NEG_OUT_R, MOTOR_*_TO_BOARD; the two INLINE_MF3_PAIR boxes deleted; chains; DROID_INSERTS); `chassis_harness.py` (W06–W09 from d148, W32 and W33 starts); `check_chassis_harness.py` (51 wires); `harness_cut_list.py`. 04-pcbs/power-boards.md §2.3; 05-harness/README W06/07 and W08/09 rows; bench/README.md Lesson 7; bench/lesson7_lead_lengths.py; visuals/lesson7-driver-boards.html.

## D-149

**2026-12-23 · Thinner harness wire (HN-007; W04, W05t, W13, W17, W27) · ACTIVE (builder approved)**

- **AWG20 / 0.5 mm²:** W05t (amends D-133) and W04. **AWG22:** W13, W17. **Mics:** 5 wires each, L/R strapped on the mic board. The AWG16 trunk stays. AWG18 is no longer bought.
- **W06/W07 keep the fitted AWG16:** the builder's 0.5 mm² is used up, and thicker wire is electrically fine.
- **Floor:** nothing thinner than AWG20 on the 15 A-fused battery side.
- **Lengths:** the builder cuts at their own discretion on the robot: routed path + 30 mm, + 40 mm more at body-lift plugs, once both ends are fitted. Neck, yaw and head wires follow the cut list.

**Numbers:** 05-harness/README.md §6.1, `05-harness/wire_recalc.py`. CAD tubes unchanged (thinner wire only adds clearance).

**Amendment, 2027-01-02 (builder asked to use the wire in hand):** W05t in the spare AWG16; W11, W12, W14 and W28 in AWG26. No wire to buy ([05-harness §6.1](05-harness/README.md#61-thinner-fewer-wires-2026-12-23-d-149)).

**Amendment, 2026-12-23 (builder): no throwaway joints.** Sensors are bench-tested without solder (whole jumpers through the holes, or the legs in the breadboard). Only the final pre-crimped GH leads are soldered on, so nothing is spliced later. W29 is 5 × 150 mm (INT path about 90 mm + 10 + 40 mm lift slack).

## D-150

**2026-12-25 · Rear keel socket for the puttied floor sensor (CH-008, CH-010, CH-020, CH-068, CH-069; J09B; supersedes the pocket, screw and pin of D-014/D-079) · ACTIVE (builder asked for the redesign); ready to print**

- **Why:** the received sensor would not seat in the bezel, so the builder fixed sensor, two shims and bezel together with hard putty (15 mm tall). Its skirt is almost as wide as the shim, and trimming risks the joints.
- **Socket:** 14.8 × 15.8 mm for the plate, plus a rear bay 1.8 mm deeper and 10.8 mm wide for the blob; the same outline, less four 3 mm corner ledges at Z 12.4, runs open to the top. The piece goes in turned 180° about Z: blob rearward, pin to robot-right.
- **Held by** putty through a 5 × 2.2 mm window in each side wall (Z 10–12.2). CH-069 screw deleted. To service, cut the two plugs out from outside.
- **Unchanged:** optical face Z 10, lips Z 7, seat, four M3 bores, shoe. The sensor moves 2.5 mm rearward (X −56.5). Height can no longer be tuned with shims.
- **Shape:** collar 20.4 mm wide to X −67.2, underside Z 8.6; tail top is a 45° slope, seat-down print.

**Checks:** `check_d150_floor_sensor_socket.py` 10/10 (thinnest wall 1.35 mm, to the rear screw counterbores, as before; shell 1.0 mm; tip-back order shoe 6.53°, lips 6.60°, keel 7.61°); `export_keel_stl.py` 26/26; sliced 1 h 10 min, 13.2 g. **Not run:** `check_nose_keel_print.py` / `check_nose_keel_assembly.py` stop on import (KeyError `makad_v1_entry`, from the D-107 insert line, not this change) and still describe the old pocket. **Not verified:** the putty envelope comes from two photos; the builder then reported the piece inside the limits (16 / 15.5 / 10.4 mm, no numbers given) and the meter checks passed. The eyes are clear but sit deep in the holder's window; floor against no-floor signal at that height is still to be tested.

**Where:** `final/v1/cad/d150_floor_sensor_socket.py`, `makad-v1.step.py` tables; `04-print/01-chassis/stl/CH-008_REAR_KEEL_FACETED_BODY.stl`, `slicer/keel-sensor-socket.3mf`.

## D-151

**2026-12-27 · Bearing cap CH-052 goes in as two halves; corrects the axle assembly order of D-071 (axle page §4 step 10, axle-stack §5 step 4) · ACTIVE; builder to cut both caps; droid CAD not yet split**

- **Why:** the cap sits between the bearings and the stub flange (|Y| 86.51–87.71), and its hole (Ø12.5 drawn, 12.4 measured) is smaller than the bearings (Ø16) and the flange (Ø21). It can only be fitted by threading it onto the bare stub before the bearings. Every guide (axle page §4, axle-stack §5, chassis to-do task 6, the chassis build page) said bearings first and "cap over the outer rings" after, which cannot be done. The builder pressed both pairs on dry on 27 Dec and cannot get them off. `check_axle_stack.py` tests key reach, not whether each part can get to its place, so it passed this.
- **Decision:** cut each cap once, straight through the centre at right angles to the line through its two Ø2.6 key holes, so each half keeps one key hole and two Ø3.4 screw holes (the line clears the screw holes by 6.8 mm and the key holes by 7.2 mm). Hacksaw, file the edges straight, deburr. After the stub is in the housing and the housing is on the plate, the halves slide in radially from the front and the back, into the 4.49 mm gap between the bearings' outer face and the flange, and the four M3 × 16 clamp them onto the outer rings as before. Each half is held by two screws.
- **What stays the same:** outward retention (outer rings → cap → screws), the 1.25 mm radial gap to the collar (9.9 measured), screw lengths and torques. The kerf removes about 1 mm of the ring land at the top and bottom; the rest of each outer ring is still covered 1.8 mm deep.
- **Rejected:** pressing the bearings off to fit a whole cap first (the builder can't get them off; spare bearings are in hand, 21); the cap on the motor side of the housing (that side is already held by the housing's printed step, the wheel side would be left unretained, and the stub would move 1.5 mm outboard).
- **Corrected 2026-12-27:** the four M3 × 16 can't go in after the stub, because their heads overlap the Ø21 flange by 1.2–1.3 mm. Put two through each half first, close the halves round the stub, then push the lot into the housing (`check_assembly_paths.py`, [audit](final/v1/assembly-path-audit.md)). The same check now covers the body, yaw stage and head: 44/44.
- **Open:** split the cap in the droid CAD (DROID_CUTS kerf at X 0) and add the missing assembly-path check to `check_axle_stack.py`: each half's insertion path and the whole cap's blocked path. Until then the CAD shows a whole cap; the chassis build page splits it in its own extract.

**Where:** `04-print/01-chassis/axle/README.md` §4; `01-chassis/v1/research/axle-stack.md` §5; `01-chassis/v1/chassis-todo.md` task 6; `visuals/chassis-assembly` phase 7.

## D-152

**2026-12-28 · Yaw drive hub redrawn (BO-056), longer pinion shaft (BO-047), M3 horn screws (BO-061); amends D-048, D-125, D-127 · ACTIVE (builder accepted the redesign); CAD and checks done; hub to print, shaft to cut**

- **Why** ([audit](final/v1/assembly-path-audit.md)): the hub's horn screws were drawn M2 on a 7.11 mm radius, but the ST3215-HS horn has four M3 holes on a 14 mm circle (STEP; Waveshare supplies M3 × 6). Their Ø3.6 pockets fitted no head and broke through the wall. The shaft sat 3 mm deep in solid plastic plus 2 mm in a 0.5 mm-wall collar, in a round bore, so only the CH-112 epoxy carried the torque.
- **Hub:** Ø19 × 3.8 mm base; four Ø6.4 channels so each M3 × 6 and its 2 mm key go straight down; core with four ribs; D-socket Ø5.2 (flat at 2.1) 14.1 mm deep; collar Ø8.2 to Z 138.2, so the spring seat (BO-073) stands on it as before.
- **Screws:** 4 × M3 × 6, 2.2 mm into the 2.2 mm horn. Never longer: Waveshare warns that a screw pressing on the servo body can burn it out.
- **Shaft:** 26.0–26.5 mm (was 17.4), cut from a spare 60 mm D-shaft; its top stays at Z 150.6. The two 17.4 mm shafts are too short. CH-112 epoxy in the hub, both surfaces scuffed.
- **Aluminium half (amends D-125):** no Loctite 641. Henkel advises against it near thermoplastics, and with the pinion fixed on, the shell, bearing cartridge and servo can't come out. The flat drives it, and the head disc, 0.4 mm above the peg, keeps it on.
- **Strength (`E`, bonded FE, worst 0.1 mm³ of plastic):** 4 MPa at 0.30 N·m and 27 at the 1.96 N·m stall (old hub 10 and 64). The gear teeth and the aluminium half are still sized for 0.30 N·m, so FW-S7 limits the servo.
- **Checks:** `check_d152_drive_hub.py` 12/12; `check_d125_pinion_dbore.py` 12/12; `check_d127_yaw_spring.py` 13/13; `check_cnc_fab.py` 14/14; `check_assembly_paths.py` 44/44; `MAKAD_D109_MASS=1 check_d107_mass.py` 2/3 as before (steel margin 2.48 %, was 2.44). The droid STEPs weren't rebuilt.
- **Rejected:** keeping the 17.4 mm shaft in the new hub (41 MPa at stall, and only 5 mm of key).
- **Where:** `final/v1/cad/d152_yaw_drive_hub.py`; `d125_pinion_dbore.py` `Z0`; fab BO-047 rev D; `04-print/03-head/slicer/head-fit-test.3mf` plate F1.
- **Balance bar (CH-013), same day:** the builder leaves it out until the robot has been tip-tested. Adding it later means taking off the body and the regulator plate. Until then FW-B5 caps the acceleration.

## D-153

**2026-12-28 · Stub set screw CH-055 goes in as bought, M3 × 3, not faced to 2.5 mm, and is started in the bare stub; amends D-030 · ACTIVE; droid CAD still draws the 2.5 mm screw**

- **Why:** the builder has neither the time nor the tools to face a 3 mm grub screw down by 0.5 mm. D-030 asked for it only because, in the October layout, an unfaced M3 × 3 cleared the motor face-screw heads by 1.07 mm, under the 1.5 mm rule. The layout has changed since (hole at |Y| 74.8, D-071).
- **Swept clearance in the current CAD** (the screw turns with the stub as a full ring; left side, from the page meshes): faced to 2.5, plate 1.76 mm, housing cavity 1.96, motor screws 2.21. M3 × 3 on the flat (top at r 4.5): plate **1.29**, housing **1.49**, motor screws **1.80**. M3 × 3 on the round (top at r 5.0): 0.81, 1.01, 1.42. The bearing face stays 0.21 mm off axially, as before. So plate and housing are a little under the 1.5 mm rule, but well over the runout (≤ 0.30) and housing refit (~0.1) they guard against.
- **What stays the same:** grip on the flat (the thread fills the stub's whole 1.98 mm wall either way, about four threads), 222, snug, the witness line and the key path.
- **Started in the bare stub, same day:** the builder found starting the thread down the housing groove too hard to see. So the screw goes into the stub in hand, before the cap halves, with its drop of 222: in until the tip just shows in the bore (about four turns), then back half a turn (tip r ≈ 2.25, top r ≈ 5.25). It rides in with the stub: 0.82 mm to the housing bore (r 6.23), 0.65 to the plate as the housing slides on, 0.7 over the shaft's flat. It no longer comes down the groove, so the 0.2 mm catch on the plate notch is gone. Finished at axle step 13: about 1½ turns to snug on the flat, under half a turn (1 mm proud) on the round. One side at a time, so the 222 is still wet.
- **Open, assembly path:** `check_assembly_paths.py` doesn't model the pre-set screw; the clearances above are from the page meshes.
- **Open:** the droid CAD (`WHEEL_[LR]_SET_SCREW_M3X2_5`) and `check_axle_stack.py` still use the 2.5 mm screw; the clearances above are from the chassis page's tessellated meshes, not a STEP rebuild.
- **Where:** `04-print/01-chassis/axle/README.md` §1, §4 step 2, torque table, order list; `01-chassis/v1/research/axle-stack.md`; `01-chassis/v1/chassis-todo.md` task 6; `BOM.csv` CH-055; `visuals/chassis-assembly` phase 7 and the grub-screw section.

## D-154

> **Changed 2026-12-31.** Its plug is changed ([D-157](#d-157)). The bare chips on their wires stand.

**2026-12-30 · Nose sensors wired without a circuit board (CH-018, CH-019, CH-064, CH-065; W34; J08A, J08B; amends D-013 and D-027) · ACTIVE (builder accepted the no-board recommendation); nothing built yet**

- **Touch chip:** the DRV5055Z3 gets its three wires soldered on directly and is glued into the PCB-15 slot with Araldite, printed side forward, two legs up. PCB-15 is not ordered. The marked face must sit about 0.5 mm behind the pod face (X 128.5), as in the CAD; a 0.5 mm card behind tape sets it.
- **One capacitor, not three parts:** 100 nF across 3.3 V and ground, about 3 cm from the chip, in the pocket behind the distance sensor. A through-hole part doesn't fit beside the chip. PCB-15's 1 kΩ and second 100 nF are dropped: PCB-10 already has R41 (1 kΩ) and C12 on that line. TI asks for the capacitor close to the chip, so 3 cm is a compromise (`E`); a steady 1.65 V in step B5 is the check.
- **Distance sensor:** wires go on the three pin tails at the back of the socket's board (Sharp E4-A00201EN), not on the pins inside the socket as D-027 had it. From behind, socket up: 5 V, ground, signal. Not yet seen on the received unit.
- **Magnet polarity:** the side that makes the output rise (south) faces the chip. Falling would end near 0 V at full press, which is also what PCB-10's pull-down makes of a cut wire.
- **Wires:** five at 210 mm (05-harness §6.1). J10-8 order unchanged: 1 +5V, 2 GND, 3 distance, 4 +3V3, 5 touch.
- **Ears stay on (2026-12-31, replaces D-027's trim):** the builder found that the uncut sensor fits the printed nose. The pod still has D-011's ear slots (X 111.4–119.8, |Y| up to 22.9), kept when D-027 cut the ears. The vendor STEP with ears, against the pod, lid and cap: no overlap seated, dropping in, with the lid sliding, or with the cap at its 3 mm stop. Smallest gaps: pod 0.11 mm, lid 4.0, cap 3.9. The CAD still draws the sensor trimmed.
- **Touch chip left out (2026-12-31, builder; the guide no longer covers it):** its SOT-23 legs are too small to solder by hand. The nose gets the distance sensor alone, on three wires. `nose.py` has `TOUCH_FITTED = False`: it ignores pin 2 instead of reporting a fault. Later, a repair shop solders it, or the TO-92 version replaces it (fit not checked in the CAD).
- **Groove under the sensor:** 3.0 × 1.5 mm for the three chip wires. At Ø1.0 they lie flat; thicker ones lift the sensor by about 0.5 mm, and the lid leaves 1 mm.
- **Bench divider:** 10 kΩ over 2 × 10 kΩ, two thirds (PCB-10 has 10/22 kΩ).
- **Proposed limits in `bench/mpy/nose.py`:** stop below 20 cm, go again past 30, slow below 40; a press counts from 0.18 V over rest. A pulled distance wire reads 0 V; whether an open room can read that low too is checked in step D3.
- **Where:** `visuals/nose-sensor`, `01-chassis/v1/chassis-todo.md` tasks 5 and 7, `05-harness/README.md` §6.1.

## D-155

**2026-12-30 · The two cells in hand go unwelded into a bought two-cell holder on top of the chassis (new CH-117; supersedes CH-024, CH-026, CH-103 and D-115 to D-117; amends D-030, D-123) · ACTIVE (builder); holder and 5 A fuses ordered 2026-12-30**

- **Why:** the self-built pack needed spot-welded cells, and the builder can't get to a shop. CH-026 had stayed "unspecified, HOLD" since September. A ready-made pack (Robu, ₹1,199) was chosen first the same day; the builder then preferred to use the cells already paid for.
- **Holder:** SMD/SMT dual 18650 holder with leaf contacts, 78 × 40 × 15 mm, two separate slots, ₹82 at Robocraze. The usual spring box has 26 AWG wires and is good for about 3 A. Published tests of leaf holders (kirich.blog) show about 5 A is fine and more is possible with the wire soldered close to the cell contact.
- **Place:** lengthwise on the regulator plate (CH-106, screwed on), about X 33 to 119 over the solder tabs (body 78 mm, about 86 mm with the tabs; same-type listing at universal-solder.ca). From the chassis meshes: 11 mm to each driver board, 3 mm behind it to the motion sensor's pedestal, 3 mm or more over the nose lid; an 86 × 40 × 20 mm box is clear anywhere from X 30 to 42 at its rear end. Wires and terminals as built not checked; try it on the robot. Cells fit: 25R is 18.33 × 64.85 mm, flat top (Samsung datasheet), and that listing says flat-top cells fit. Not in the tub: 78 mm against 70 mm.
- **Limit:** chassis only, 5 A fuse. With the body on this spot is taken, so the full robot needs a printed insert in the tub (possibly with these contacts) or a welded pack. Open.
- **Wiring:** one cell's + to the other's − is the middle, to the board's 4.2V pad; free − to 0V, free + to 8.4V; board ⊕/⊖ to an XT30U female with the fuse in +. Half of a spare XH lead on the same three pads for the charger. All soldering with the cells out.
- **Fuse:** 5 A slow-blow, 5 × 20 mm (Littelfuse 0215005.HXP), in a BF-013A already in hand. Slow-blow so the motors' starting surge doesn't blow it. Chassis only.
- **Not needed for the first drive:** that runs from the bench supply. Note the highest current it shows.
- **Charging:** ISDT PD60 from the 45 W supply, LiPo setting (4.20 V per cell), 1 A, main and balance leads both on. Never unattended, on tile or concrete with nothing flammable near. No LiPo bag (builder, 2026-12-30): this waives the bag in `01-system/workbench.md` for these two steel-can cells; the rest of that rule stands.
- **Dropped:** PCB-17 cards, PH balance break, W02P and N5; the short XH lead is unfused, like a hobby pack's. A long balance lead to the rear port would need a 1 A fuse per wire at the cell end; 9 are in hand.
- **Accepted:** no separate heat cut-off (AC72ABD); a hard bump may break contact for a moment and reset the robot.
- **Correction:** the BF-013A holders take 5 × 20 mm glass fuses and are rated 6 A. Earlier notes treated them as blade holders.
- **CAD:** unchanged; it still shows the welded pack in the tub.

## D-156

**2026-12-31 · Battery: how it is built, tested and fitted, and its place in the finished robot (new CH-118; amends D-030, D-095, D-155) · ACTIVE; tray on HOLD until the holder's contacts are measured**

The builder asked for the steps, the test, integration and installation plan, the new design, updated context and the final CAD (2026-12-30).

**1. On the chassis alone**
- **One block:** the holder carries everything. Protection board on slot 1's side (robot left) with gel tape, fuse in the ⊕ wire, XT30U female and a short XH lead. Built and tested on the desk, then set down as one piece.
- **Place:** body X 36.5 to 114.5, tabs X 32.5 to 118.5, on the regulator plate's bosses with 1 mm tape. 3.5 mm to the motion sensor board. One strap (the 20 cm × 20 mm LiPo strap in hand, loop about 161 mm) at X 46 to 66: down the 6 mm gap beside the plate, through the empty tub, up the other side. Hatch off while threading it.
- **One plug for both supplies:** the robot side gets the J-CHASSIS chassis half now (XT30 male; red 92, black 151 mm to the WAGOs, the final cut list). The bench supply gets a lead with an XT30 female. Both sources fit the same plug and only one can be in; the plug is also the off switch.

**2. Test order** (guide: [Battery guide](https://claude.ai/artifact/S5SxjYwu9TENKFtit7YoHK), `visuals/battery`)
- Cells within 0.05 V of each other; holder steady when wiggled; the two slots joined and metered **before** the board goes on, so a reversed cell can't reach it.
- This board gives 0 V out until its first charge (seller manuals for the HW-391). Wake it with the bench supply: 8.40 V, 0.10 A, two seconds.
- First charge: ISDT PD60, LiPo 4.20 V, 1 A, both plugs in. The charger only balances lithium packs through the balance plug.
- **Contact test:** each slot's volts at 1 A charging against 10 s stopped: under 0.10 V drop, both slots alike (`P`). It uses the charger as a known current and never touches the cell ends.
- On the robot: first drive on the bench supply (record the highest amps; over 3.5 A sustained, rethink the 5 A fuse, `P`), then battery with wheels up, pull-the-plug test, floor, five 1 cm nose drops, ten minutes.
- Daily: charge at 7.0 V resting, unplug after use, cells out and 7.4 to 7.7 V for more than a week.
- **No charging bag (builder).** Instead: bare tile or metal tray, nothing flammable within arm's reach, someone in the room, USB-C power pulled first if a cell gets hot. This replaces the bag in `01-system/workbench.md`.

**3. In the finished robot**
- The holder can't stay on top: with the body on, the speaker, front panel and both regulators are in that space (CAD, `planted_whole_robot_blocks_holder`).
- **Tray CH-118** (`final/v1/cad/d156_battery_tray.py`): printed, 40.7 × 69.2 × 19.2 mm, about 8.5 g PETG, prints roof down without supports. Cells push in from below and rest on the hatch; the board sits on the roof with 0.2 mm tape, 4.2V end toward the window.
- **Contacts:** the four from the holder. Flat ones on the − ends against a 1.0 mm tray wall, springs on the + ends in open windows, so they bear on the tub's own wall. A flat-top cell's + face is ringed by its − can, so a flat plate must not go there.
- **The number that decides it: 3.1 mm** for one squeezed contact, metal included (tub 70.0 − cell 65.0 − tray wall 1.0 − flat contact 0.5 − half the clearance 0.4). Guide step A3 measures it. Thicker: welded tabs, arranged before the body goes on.
- **Wires:** AWG16 out over the + ends and through the tub's window to J-PK, both plugs unchanged. The XH plug parks where the PH break was.
- **Charging:** hatch screws out (4), tray down, both plugs to the charger. W02B and the PH break are dropped. The rear XT30 and XH ports have no use then; they stay in the CAD until the rear panel is redone (home-build audit 2.6).
- **Dropped from the CAD:** welded pack, CH-078 straps, CH-079 foam, PCB-17 cards, PH break, W02P, W02B. The pockets in the regulator plate stay (they clear the wires at the board's ends).
- **Still open:** the full-robot fuse and holder (after the current is measured); the BF-013A stops at 6 A.

**Checks (2026-12-30/31):** `check_d156_battery` 43/43 (fit, wires, straight drop of 30 mm, holder block on the chassis), `check_chassis_harness` 116/116, `check_d106_harness` 133/133, `check_bay_tub` 37/37. `check_assembly_paths` 44/44, `check_rear_panel_ports` 15/15, `check_d095_mass` 5/5 (tipping limit 1.676 neutral, 1.652 worst head pose, minimum 1.582), `check_pcb_integration` pass with six boards. These prove space, not that the contacts work: every contact size is `E`. `check_ch103_protection.py`, `check_balance_channel.py` and `study_ch103_fuse_fit.py` test parts that are gone; retired.

## D-157

**2026-12-31 · No custom circuit boards: PCB-08, 09, 10, 11, 12 and 15 cancelled, hand-wired replacements designed and put in the CAD · ACTIVE (builder: "we are going ahead with cancelling all custom pcb plans"); nothing built**

How each part is wired and tested: [04-hand-wired/README.md](04-hand-wired/README.md). The board designs, their checks and pages moved to [archive/custom-pcbs](../../archive/custom-pcbs/README.md).

**Why:** four boards were left. Built by hand they cost ₹8,200 to 8,800 and about 500 joints, 44 of them on parts 1 × 0.5 mm. Rechecked twice against the builder's own list of reasons to keep them (30 and 31 Dec): each reason was either met without a board or small.

**What replaces them**
- **Controller (PCB-10):** the received ESP32 on a 5 × 7 cm dot board, one hole row snapped off. It goes on the two uprights printed in December as they are, tied with wire. The ESP32's own watchdog replaces the separate chip.
- **Five signal plugs, 3 to 8 ways, all different sizes,** so the body still lifts off and none can be swapped. 26 wires instead of 34.
- **Pi (PCB-09):** jumper wires on its pins. Pins 2 and 4 (5 V) covered. Fan always on. The Pi gets its own four screws back.
- **Neck (PCB-08):** two plugs of different sizes and three yaw splices on a plastic card in the printed cradle. 100 Ω stays in the servo ground reference. W47 drops from twelve wires to seven.
- **Head controller (PCB-12):** none. The base ESP32 pulls the servo line itself through an open-drain pin with a 1 kΩ pull-up. The display gets RS-485 from a MAX485 chip on the dot board.
- **Status light (PCB-11):** a yellow 3 mm LED in the crown's window hole, optional.
- **Nose (PCB-15):** the bare chip, already decided in D-154.

**Goes with them**
- **INA226 monitor (CH-099) and its shunt:** its plug was on PCB-09, and the shunt swap had failed the home-build audit. Battery voltage goes to the ESP32 through four 10 kΩ resistors. The switched bus current is no longer measured.
- **The button buffer:** the red button goes straight to the power switch. A press cuts power at once.
- **All Micro-Fit plugs:** J-S18-H and J-S18-Y become halves of 2S balance leads. No crimping is left on the robot.

**Corrections to what I told the builder earlier**
- **The uprights are printed** (received 2026-12-14, with the body frame). The audit said they weren't and that they needed a redraw. The dot board is drawn to fit them; no reprint.
- **The servo adapter does not fit in the robot.** The 30 Dec check skipped the two WAGO connectors under the tray, because their labels count as wiring. So the ESP32 drives the servos directly; the adapter stays the desk tool.
- **A whole 5 × 7 cm board would sit 0.1 mm behind the right motor driver's terminal** when the body comes down, hence the snapped row (2.8 mm clear).

**CAD:** `final/v1/cad/d157_no_custom_boards.py` (new group `Hand-wired electronics (D-157)`), `makad-v1.step.py` tables, `d107_umbilical.py`, `head_harness.py`, `body_harness.py`, `chassis_harness.py`, `d109_routes.py`, `body_harness_endpoints.py`, `module_checks.py`; wire paths in `d157-routes.json` (`route_d157.py`). `pcb_integration.py` and the `check_pcb*` scripts are archived. Printed parts keep their old names (`D107_PCB08_REMOVABLE_KEEPER`, `BODY_FRAME_C3_CARRIER_UPRIGHT_*`), and so do two sensor leads (`GP2Y_J10_8_SOLDERED_LEAD_RESERVE`, `TCRT_REAR_J10_10_PIGTAIL`).

**Checks:** run 2026-12-31 on the final geometry. They prove room, not that a circuit works.
- **Boards:** `check_d157_no_boards` 31/31 (nothing of the six boards left, each replacement clear, pin map, arithmetic), `check_d157_head` 7/7.
- **Wires:** `check_body_harness` 68/68, `check_body_endpoints` 39/39, `check_d109_placements` 6/6, `check_d109_routes` 62/62 (two old failures went with the boards), `check_chassis_harness` 116/116, `check_d106_harness` 133/133, `check_d107_body` 25/25, `check_d107_neck` 13/13, `check_d107_functional` 10/10, `check_body_vs_head` 32/32, `check_d131_servo_hub` 14/14, `check_d148_driver_leads` 58/58.
- **Building and service:** `check_assembly_paths` 44/44, `check_d109_service` 15/15, `check_d096_bodylift` 26/26, `check_bay_tub` 37/37, `check_bay_tray` 24/24, `check_bay_rear` 20/20, `check_d129_body_print` 11/11, `check_d156_battery` 43/43, `check_imu_adapter` 28/28, `check_amp_mount` 10/10, `check_rear_panel_ports` 15/15.
- **Mass:** `check_d095_mass` 5/5, `check_d107_mass` 3/3, `check_d109_mass` 3/3.
- **`check_nose_keel_print` 40/42:** it had stopped on an import error for weeks; repaired. The two failing rows want the floor sensor on its shims, which D-150 replaced with putty. Not part of this decision.
- **Found by these runs and fixed:** ten wire paths too close to other parts, a display wire through the camera cable's clamp, and the two body-lift plugs still drawn as Micro-Fit.

**Tipping (steel ballast, worst head pose, full turn):** 4.6 % above the limit, from 4.2 % before; the robot is about 32 g lighter. With the body wires at their routed places it is 3.2 %. One stricter row in that run (it adds 10 g to the camera cable) wants 3 % and gets 2.3 to 2.5 %; it failed before D-157 too, at 1.4 %. Weigh and tip-test the real robot.

**Not proven:** every size of the dot board and plugs (typical, not received); the servo line over about 1 m from the ESP32; the Pi link and sound with the motors running; the freeze test. Order of tests in 04-hand-wired §7. If the servo line fails on both routes, PCB-12 is the one board to look at again.

**Superseded, for the custom boards only:** D-038, D-058, D-060, D-062, D-064, D-065, D-068, D-092, D-098, D-102, D-119, D-122, D-138, D-140, D-142, D-143, D-145, D-147. Amended: D-095 (M6 and the button buffer go), D-107 (twelve wires to seven), D-109 (W24, W40 sense, W44 and the J6 lead go), D-112, D-144 (J6 break goes), D-154 (its plug).

## D-158

**2026-12-31 · The rest of the home-build audit: every part can now be made or joined at home, except one shaft cut · ACTIVE (builder: "the rest of the list, you need to do it rn"); design and CAD done, nothing built; the camera ribbon is on trial until its desk test**

The [audit](home-build-audit.md) of 30 December found 34 rows that needed a tool or a skill the builder doesn't have. [D-157](#d-157) closed the boards, the small power plugs, the current sensor and the button circuit. This closes the other seven problems (3 and 4 below were one).

| # | Was | Now |
|---|---|---|
| 1 | Six soldered rear joints, some of four thick wires (HN-006, HN-001) | **None.** Each wire has its own hole on the power switch board or the shared 5 V regulator |
| 2 | XT30 and balance sockets glued into the rear panel (CH-101, CH-102) | **Gone.** Plain panel; the pack is charged at its own plugs (D-155, D-156) |
| 3 | HDMI cable stripped to its foil pairs in the neck (HD-028) | **Flat Waveshare ribbon** with two small HDMI plugs; only the ribbon passes the neck |
| 4 | Split head clamp with screws, inserts, silicone (HD-024) | **A wall printed with the lower skin** and one cable tie |
| 5 | 24 crimped microphone contacts, mating part never found (BO-006) | **40 cm jumper wires**, five per mic, taped into one block |
| 6 | Yaw booster without a mount (CH-116) | **Rests on the four printed posts**, held by foam tape |
| 7 | Pins and screws to cut or file (BO-072, HD-003, 010, 014, stop pins) | **All used as bought** |
| 8 | Machined copper balance bar (CH-013) | **Stick-on wheel weights**, only if the robot tips, from below with the body on |

**Changed from what the audit proposed**
- **Rear joints:** it proposed two lever connectors in the rear bay. With their wires they don't fit: every place leaves under 5 mm in front of the wire entries. The earlier check had left the wires out. Pololu's own page has the better answer: "Each power node can be accessed through a large hole … or two smaller 0.1″-spaced holes along the sides of the board" ([#2813](https://www.pololu.com/product/2813)). It asks for the large holes above 5 A, so the battery and chassis wires take those; the two 5 V regulators (2.8 A each at a 6 V pack) take the small ones. Hole by hole: [04-hand-wired §5a](04-hand-wired/README.md#5a-rear-power-no-joints).
- **Balance weight:** it proposed about 90 g of steel washers. They don't fit the slot in that weight. Wheel weights are 19 mm wide, the slot is 19.7 mm high, and it is open from below.
- **The shared 5 V joints** (three wire pairs each) weren't in the audit. They go the same way, onto the regulator's own holes.

**Camera ribbon**
- Parts: Waveshare 14722 (20-pin, 500 × 10.7 × 0.5 mm, shielded) and 2 × 14474 (29.5 × 18 × 4.5 mm). About ₹460.
- About 28 cm is routed, so the 200 mm ribbon is too short. The spare 22 cm is folded flat under the body frame's front rail.
- The head's adapter board moves to (−65, 4, 70.8) and turns round, so the ribbon rises behind it with a slight lean: no fold in the head, two in the body. The servo hub's joint moves 7 mm closer to its plug to make room.
- **Not proven.** Arducam only promises normal HDMI cables; the ribbon must twist ±61° with the head. The neck model treats it as a rod of half its width: it can't show a crease. Desk test first ([04-hand-wired §7](04-hand-wired/README.md#7-tests-in-this-order), test 5); the lower skin, camera cradle, bushing and liner don't print before it passes.

**Head as bought:** the cradle gets a boss for the whole 10 mm roll pin and four Ø3 reliefs behind the display screws; the pitch frame's pin lug is 2 mm longer; two holes in the −Y leg go through its last 0.3 mm. No head part was printed yet.

**Shell:** the four microphone notches are 3.8 mm wide instead of 3.0, because five jumper wires are thicker than the six thin wires first drawn. The shell and rear panel aren't printed yet; their STLs and the ASA print project are exported again. **The printed parts are all unchanged.**

**One shop job left, not urgent.** Message for Super Cut Engineering Works, with one of the spare 60 mm shafts by courier:

> Hello, you cut two 5 mm D-shafts for me in December. I'm sending one more, 60 mm long, chrome-plated hard steel. Please cut one piece **26.0 to 26.5 mm long**, square, and take the burr off both ends. Leave the flat and the 5 mm diameter exactly as they are; no holes, no thread. Please don't heat it blue. What will it cost, and when can you send it back?

**BOM:** CH-013, 100, 106, 116, BO-006, 021, 047, 048, 067, 072, HN-001, 006, HD-003, 010, 014, 021 to 025, 028 changed; CH-038, 040, 101, 102 superseded; HD-040 (stop pins) new. To buy: ribbon set about ₹460, jumper wires ₹85, three M2 × 4 grub screws ₹18.

**CAD:** `final/v1/cad/d158_home_build.py`, `d107_umbilical.py`, `head_harness.py`, `makad-v1.step.py` tables, `d109_body_parts.py`, `d109_routes.py`, `body_harness.py`, `body_harness_endpoints.py`; wires in `d158-routes.json` (`route_d158.py`) and `d158-ribbon-routes.json` (`solve_d107_routes.py ribbon`). `check_rear_panel_ports.py` is removed: its part is gone.

**Checks** (2026-12-31; they prove room, not that anything works):
- **New:** `check_d158_home_build` 16/16 (nothing left of the joints, ports and bar; a hole for every wire; plain panel; booster on its posts; weights in from below), `check_d158_head` 17/17 (pins and screws uncut).
- **Neck and ribbon:** `check_d107_neck` 14/14, `check_d107_body` 27/27, `check_d107_seating` 7/7, `check_d107_camera_chain` 5/5, `check_d107_functional` 10/10, `check_d131_servo_hub` 14/14. Tightest: the ribbon's edge to the opening under the head 0.9 mm (sand that edge round); the servo leads to the camera board 0.8 mm.
- **Wires:** `check_body_endpoints` 37/37, `check_d109_placements` 6/6, `check_d109_routes` 44/44, `check_body_harness` 58/58, `check_body_vs_head` 27/27, `check_chassis_harness` 116/116, `check_d106_harness` 132/132, `check_d109_mic_leads` 20/20, `check_mic_bosses` 64/64, `check_d157_no_boards` 31/31, `check_d148_driver_leads` 58/58.
- **Building and service:** `check_assembly_paths` 43/43, `check_frame_assembly` 46/46, `check_d109_service` 11/11, `check_d096_bodylift` 21/21, `check_bay_rear` 18/18, `check_bay_tub` 35/35, `check_bay_tray` 24/24, `check_d156_battery` 43/43, `check_d129_body_print` 11/11, `check_imu_adapter` 28/28, `check_amp_mount` 10/10, `check_cnc_fab` 13/13 (it had stopped working with D-157; repaired).
- **Tipping (worst head pose, full turn, `E`):** limit 1.47 m/s² with no weight, against 1.58 wanted, so firmware keeps its 1.2 m/s² cap (FW-B5) until the tip test. With 68 g of steel wheel weights 1.62, 2.5 to 2.8 % above. The old 80 g bar gave 4.5 to 4.9 %.
- **Found by these runs and fixed:** three signal wires through the ribbon or each other, the ribbon's camera board in the way of two servo leads and the servo hub's joint, and mic notches too narrow for jumper wires.

**Not proven:** the ribbon (above); heat in the power switch with the return current also passing through its board (N1); the foam tape under a warm booster; every size marked `E`.

**Superseded:** the soldered rear splices of D-124, the rear ports of D-095, the 2 × 3 plugs of D-109, the split clamp and stripped cable of D-107, the bar of D-026 and D-105. Amended: D-053 (screws and pins uncut), D-121 (HD-010 is an M2 × 4 again), D-125 and D-136 (the peg is a glued grub screw), D-132 (mount closed), D-093, D-096, D-099 and D-123 (rear ports, charge branch and star splices). **Each of these entries now says so at its top and in the index.**

## D-159

**2026-12-31 · Foam cushions behind and in front of each drive motor; stub glued on instead of the set screw · ACTIVE, as built**

**What happened.** The right motor ran for the first time with its axle on (half power, 6.0 V, 4 s each way, twice). The stub turned smoothly both ways, and the motor's rear end moved as well. The builder pushed foam into the spaces around both motors and ran it again: "working well". The current and the size of the movement were not reported.

**Why it can move.** D-072 left the rear unsupported because the two face screws clamp the motor's face hard enough. That needs them tight. They sit on one horizontal line, so if they loosen, the rear end can nod up and down. Whether they are loose is not known.

**Why the screws can't simply be tightened.** The set screw (CH-055) would not start in the stub on the robot, so the stub was glued to the shaft with Loctite (641 intended; the label wasn't confirmed). With the stub fixed to the shaft, the housing can't come off, and with the housing on, a 2 mm key can't reach the face screws at any angle from 0 to 30° (CAD: the stub, the housing or the cap is in the way). So on a glued side the run-in check of D-072 can't be done.

**The cushions (CH-121).** Black foam strips about 5 mm thick, by hand, no tools:

| Where | Space in the CAD | As fitted |
|---|---|---|
| Behind each motor, to the rear crossmember | 19.8 mm | 4 layers, about 22 mm long |
| In front, to the battery tub's rear crossmember | 11.8 mm | 3 layers, about 13 mm long |

- **Soft on purpose.** The bearings already hold the shaft. A hard wedge, glue or a tight strap would push the motor off that line and load the shaft and the glue.
- **Keep the front foam above the battery hatch's edge.** The hatch runs 3 mm under it, top at Z 32. Foam that hangs lower stops the hatch closing. The drawn foam clears it by 3 mm.
- **Keep it off the speed sensor** at the motor's end: the black disc spins.
- The foam goes in from below; the front pieces with the hatch off.

**CAD:** `final/v1/cad/d159_motor_foam.py`, drawn from the photo: lengths about ±3 mm, the left rear stack really sits about 4 mm further out, **height assumed** (Z 35–49, the photo is from straight below). About 2 g in total (`E`), not added to the mass table. One more small piece between the right front bracket and the frame, seen in the photo, isn't drawn.

**Checks** (room only): `check_d159_motor_foam` 18/18 (touches motor and frame, clear of everything else, 4 mm or more from the speed sensors, goes in from below, hatch closes under it). With the foam in: `check_assembly_paths` 43/43, `check_chassis_harness` 116/116, `check_d106_harness` 132/132, `check_d148_driver_leads` 58/58, `check_d156_battery` 43/43.

**Not proven:** that the face screws are tight, that the foam stays put while driving, and the glue joint (hold test open).

**Open:** the photo shows what looks like a lump of melted plastic where the right motor's **rear bracket** meets the frame, with the bracket leaning away beyond it. If that bracket is cracked, foam is not the fix.

## D-160

**2026-12-31 · Records: one place for each kind of fact · ACTIVE (builder: "lets execute this cleanup now")**

**Why.** The same fact stood in many files, so every new decision left old copies behind. On 30 December there were three answers to "which circuit boards are we making", ten files with open to-do boxes, and parts in use on the robot that the parts list still called candidates.

**Where each fact lives now.** Other files link to it and don't repeat it.

| Question | File |
|---|---|
| What do I do next? | [TODO.md](TODO.md); for the chassis [chassis-todo.md](01-chassis/v1/chassis-todo.md) |
| Do we have this part? | [BOM.csv](BOM.csv), new column `have` |
| Which tests are left? | [bench/register.md](bench/register.md) |
| How is it wired? | [04-hand-wired](04-hand-wired/README.md), [05-harness](05-harness/README.md) |
| What does this code mean? | [codes.md](codes.md) |
| Where is the 3D model wrong? Which check do I run after a change? | [final/v1](final/v1/README.md#where-the-model-differs-from-the-robot) |
| Why is it like this? | This ledger. The index says what holds today |

**Keeping it that way**
- A decision that replaces something corrects the index row here, the parts list and the wiring page in the same change.
- A plan that is carried out, or a review that is closed, moves to [archive/build-records](../../archive/build-records/README.md) with one line on top saying what replaced it.
- No bare HOLD: next step, who, and how it is made at home ([audit §6](home-build-audit.md#6-rule-from-here-on)).

**Moved:** 31 plans, reviews and copies of the parts list, and three checks of parts that are gone (`check_ch103_protection.py`, `check_balance_channel.py`, `study_ch103_fuse_fit.py`). How KiCad is set up and what the boards taught us is now one page, [kicad-notes.md](../../archive/custom-pcbs/kicad-notes.md).

**Parts list:** statuses settled. CH-039 and CH-069 are not used (D-126, D-150), CH-094 and BO-053 need nothing. BO-076, the Pi's microSD card, was missing and is added.

**Found on the way, still open:** the eight wedge washers for the service panels (BO-032) are in no print file, and the head's printed parts have no rows in the parts list. Both are in the to-do list.

**No part, wire or shape was changed by this decision.**

## D-161

**2027-01-01 · Holes for melted-in inserts: wider, deeper, and one test insert first (changes D-075; CH-077, BO-011, BO-063, the head's M2 inserts) · ACTIVE as a rule, sizes not tested yet**

**What happened.** On the battery hatch, the plastic pushed aside by the four M3 × 6 inserts ended up inside them and set there. The M3 × 6 screws don't go all the way in (builder, 1 January). Nothing was done wrong at the bench: the holes were too small.

**Why.**
- **Too shallow.** The four hatch holes are 6.5 mm deep for a 6 mm insert, so the plastic had 0.5 mm to go. D-075 made the frame's other holes 7 mm deep for exactly this reason, and left these four as they were.
- **Probably too narrow as well.** They are drawn Ø4.0 for a 4.4 mm insert. Printed holes come out smaller than drawn: our bearing seats were 0.1 to 0.4 mm tight. These four were not measured.

**Rule for every new print**
1. **Width:** drawn 0.2 mm smaller than the insert (Ø4.2 for our M3). It was 0.4 mm.
2. **Depth:** the insert's length plus 2 mm, or open at the far end. The wall around it stays 1.5 mm or more; if that doesn't fit, the boss grows.
3. **Try one first:** one insert in a small block from the same printer and the same plastic. Pass: flush, no bulge, a screw runs through by hand over its full length, and the insert doesn't turn or pull out.
4. **At the bench:** run a screw through every insert before the part goes on the robot.

Widths and depths are starting values (`E`). Ø4.3 was once judged too loose on paper (D-075), so the test insert decides.

**Same fault in parts not printed yet**

| Part | Holes | Now | Room for plastic |
|---|---|---|---|
| Body shell, service panel bosses (BO-063) | 8 × M3 × 6 | Ø4.3 × 6.5 | 0.5 mm, then a Ø3.2 relief |
| Wheel-arch pods (BO-011) | 6 × M3 × 4, set 0.5 mm deep | Ø4.0 × 5 (one Ø4.1) | 0.5 mm |
| Head (M2 × 3) | 46 | Ø3.2 × 3.5 in most | 0.5 mm |

**The print files are not changed yet.** `body_a1_asa.3mf` must not go out before its 14 holes are redrawn in `final/v1` ([to-do](TODO.md#body)). The head's holes follow its fit test.

## D-162

**Superseded the same day by [D-163](#d-163).**

**2027-01-02 · The head's frames print in PLA-CF, like the yoke legs (changes D-049's material; HD-036, HD-037) · ACTIVE if the stiffness bar passes, nothing printed yet**

**Decision** (builder: "why not just print them both in pla-cf, since we have a lot of that"). Cradle, pitch frame and bearing block move from eSUN dark grey PLA to the 3Idea black PLA-CF. 1 kg of it is here; the grey spool was never confirmed as arrived.

**Why it holds**
- **Stiffness:** the nod needs 30 Hz or more. With D-049's numbers and the *same* plastic in frame and legs, 3.5 GPa gives 31.6 Hz and 3.2 GPa about 30.2 Hz (`E`, scaled with the square root). So the legs no longer need D-049's 4.5 GPa, which was there to make up for a soft 2.3 GPa frame.
- **One bar decides for both:** 1 kg in the middle of a 100 mm span, sag 1.20 mm or less (3.2 GPa). Little margin, so a fail means another filament and both blocks again.
- **Weight:** about the same. Bambu's generic profiles use 1.24 g/cm³ for both; our spool's density isn't stated. No row of the weight table changed.

**What gets worse**
- PLA-CF is usually more brittle and no stronger between layers. Look at the thin walls round the inserts and the stops first.
- It softens near 55 °C, like the PLA it replaces. No gain near the servos.
- Every frame now needs a hardened nozzle; before, only the legs did.
- The frames are black instead of dark grey.

**Not decided:** the small parts that were also planned in grey PLA (display rear frame, ear mounts and centres). Chosen when they are exported.

**Changed:** `head-fit-test.3mf` now has two plates: the neck drive hub in PETG, and both fit blocks with the bar in PLA-CF. The hub stays PETG because it sits on the warm neck servo (D-152). Shapes and hole sizes are as before.

**Next:** the builder sends the file to Gaurav and asks whether he has a hardened nozzle.

## D-163

**2027-01-02 · The head's frames and yoke legs print in normal PLA on the builder's own Snapmaker U1 (replaces D-162, changes D-049; HD-036, HD-037) · ACTIVE, the stiffness bar decides about the legs, nothing printed yet**

**Decision** (builder: "the head fit test thing, print it in normal pla only, not placf, since we cant do that at home"). The U1 comes with stainless steel hot ends, and Snapmaker asks for a hardened one for carbon fibre. The fit test only counts in the plastic and on the printer that make the real parts, so frames and legs go to normal PLA with it.

**Stiffness, calculated (`E`, D-049's numbers, scaled with the square root). Target: the nod at 30 Hz or more**

| Plastic | Bar sag, 1 kg | Nod |
|---|---|---|
| 3.2 GPa, the limit | 1.20 mm | 30.2 Hz |
| Snapmaker SnapSpeed PLA, 2.87 GPa on its data sheet | 1.34 mm | 28.6 Hz |
| Frames in that PLA, legs in a PLA-CF of 3.5 GPa | – | 30.6 Hz |

**So the bar will probably miss its limit by a little.** That is about wobble after quick nods, not about strength.

**After the bar**
- 1.20 mm or less: everything in PLA.
- More: the frames stay PLA. For the legs the builder chooses: PLA anyway and look at the wobble, or PLA-CF from Gaurav, if his P1S has a hardened nozzle. Then the legs block and the bar print there again; that bar has to sag 1.10 mm or less.

**As before:** PLA softens near 55 °C. The hub stays PETG.

**Changed:** `head-fit-test.3mf` is now an OrcaSlicer project for the U1, two plates, built by `04-print/tools/make_u1_project.py`. It is no longer a Bambu file. Shapes, hole sizes and per-part settings are as before.

## D-164

**2027-01-02 · The nose touch sensor is dropped (ends D-013 and D-134, closes the open part of D-154; CH-019, CH-065, CH-066) · ACTIVE**

**Decision** (builder, when the MISUMI order came: the two nose springs are rejected, "the magnet thing isn't installed so that whole part is gone"). The chip was already left out on 31 December because its legs are too small to solder by hand.

- **Not used:** the DRV5055 chip, its 100 nF capacitor, the magnet and the two return springs (C-UY3-15). The springs are paid for and wasted.
- **Stays:** the distance sensor, its three wires, and the printed touch cap as a cover. Without springs the cap can slide 3 mm, so a piece of foam tape goes behind it.
- **The nose plug stays 5-way** with two empty places: 3-way and 4-way are taken by the floor and motion sensors, and no two plugs may be the same size. GPIO2 is free and its 1 MΩ resistor isn't needed.

**What is lost:** the robot can't feel that it has hit something. In front it has the distance sensor, which reads wrong closer than 10 cm and sees one narrow spot, and the camera. SCOPE-12 (stop before harmful contact) now rests on those two. The distance sensor has not given a trustworthy reading yet ([chassis task 5](01-chassis/v1/chassis-todo.md#5-front-distance-sensor-sharp-gp2y0a21)).

**Not changed yet:** the 3D model still draws the chip, the magnet and the springs ([list of differences](final/v1/README.md#where-the-model-differs-from-the-robot)).
