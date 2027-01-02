# What the codes mean

**Rule: use the plain name first.** In chat, guides and shop messages say "roll spindle", not HD-034. A code belongs in brackets, where someone has to find a file or a row.

## Codes with two meanings

Read these by where they stand. Don't add new ones.

| Code | Means | Or |
|---|---|---|
| **M2, M3, M4, M5** | Screw sizes, in mm | Bought power modules, below. In a sentence about volts it's the module |
| **B1–B6** | [Servo tests](bench/register.md#head-and-neck-servos) | B1–B3: the three printed PETG plates of the body. Also step numbers in a guide |
| **C0, C2, C3** | The robot's computers, below | C0–C4: [camera tests](bench/register.md#sound-sensors-camera). C1, C2: capacitors in old circuits |
| **A1** | Bambu's A1 printer | Step A1 of a guide |
| **S1, S2** | The two white ASA plates of the body | Buttons in old circuits |
| **F1–F3** | The head fit test's three plates | F1: a fallback, in the old head cable plan |
| **D1** | The display | Step D1 of a guide. `D-001` with a dash is always a decision |
| **J01–J16** | Mechanical joints of the chassis | `J8-1`, `J10-7` and the like: plugs on the cancelled circuit boards |
| **PCB-01** | The bought battery protection board: real, in use | PCB-02 to PCB-17: our own boards, all cancelled or replaced |

## The robot's computers

| Code | What |
|---|---|
| **C0** | Raspberry Pi 5: thinking, seeing, hearing, speaking |
| **C3** | ESP32 on the dot board: wheels, sensors, all three servos |
| **D1** | The 4.3-inch display, which has its own ESP32 and draws the eyes |
| C2 | The head controller. Gone since [D-157](decisions.md#d-157) |

## Bought modules

| Code | What | Set to |
|---|---|---|
| **M1** | Power switch board, Pololu #2813 | – |
| **M2** | Head servo regulator, S18V20ALV | 6.3 V |
| **M3** | Neck (yaw) servo regulator, U3V70A | 11.1 V |
| **M4** | The Pi's 5 V regulator, S13V30F5 | 5 V |
| **M5** | Shared 5 V regulator, S13V30F5: ESP32, amplifier, display | 5 V |
| M6 | Current monitor INA226. Gone ([D-157](decisions.md#d-157)) | – |
| M7 | Motion sensor, MPU-6050 | – |
| M8, M9 | Amplifier; microphones | – |
| M10, M11 | Battery charger; its USB-C supply | LiPo 4.20 V |
| M12 | Rear charging sockets. Gone ([D-158](decisions.md#d-158)) | – |
| M13 | Small protection parts: surge diodes, capacitors, one diode | – |

## Everything else

| Code | What | Where it's kept |
|---|---|---|
| `D-001` … | Decisions, numbered in order | [decisions.md](decisions.md) |
| `CH-`, `BO-`, `HD-`, `HN-` | Parts: chassis and electrics, body, head, wiring | [BOM.csv](BOM.csv) |
| `W01` … `W49` | Wires and cables | [05-harness §4](05-harness/README.md#4-wire-list) |
| `J-PK`, `J-BAT`, `J-CHASSIS` | The three yellow XT30 power plugs: battery, battery to body, body to chassis | [05-harness §5](05-harness/README.md#5-pinouts-and-polarity) |
| `J-S18-H`, `J-S18-Y` | The two small power plugs from chassis to body: head servos, neck servo | same |
| `H-01` … `H-09` | Wiring rules | [05-harness §1](05-harness/README.md#1-decisions) |
| `N1` … `N12`, `B1` … `B6`, `C0` … `C4` | Tests still to run | [bench/register.md](bench/register.md) |
| `FW-…` | Things the software must do | [firmware requirements](04-software/firmware-requirements.md) |
| `J01` … `J16` | Mechanical joints | [joint register](01-chassis/v1/joint-register.md) |
| `P-A`, `P-B`, `P-F`, `P-N`, `P-R`, `P-W` | The chassis print beds | [print log](../04-print/01-chassis/log.md) |
| `T1` … `T7` | The seven assembly traps | [assembly audit](final/v1/assembly-path-audit.md) |
| `CON-`, `SC-`, `SCOPE-` | Limits, success criteria and scope of V1 | [00-foundation](../00-foundation/) |
| `RP-01` … `RP-07` | The August–September prototype studies, read-only | [02-prototypes](../02-prototypes/) |
| `Level 0` … `10`, `Q1` … `Q9` | Steps and questions of November's simplification plan, finished | [archive](../../archive/build-records/README.md) |

**Letters after a number:** `W` measured, `D` from a datasheet, `E` estimated, `P` proposed, `U` unknown.

**a_tip:** how hard the robot can start before its front lifts. Wanted: 1.58 m/s². Estimated without a balance weight: 1.47.

## Parts you'll hear about most

| Plain name | Code | What it does |
|---|---|---|
| Axle stub | CH-012 | The turned metal piece that carries a wheel |
| Bearing cap | CH-052 | Thin metal ring, cut in two, that holds the axle bearings in |
| Keel | CH-008 | The tail under the back that stops the robot falling backwards; holds the floor sensor |
| Touch cap | CH-007 | The printed cover on the nose. It no longer senses anything ([D-164](decisions.md#d-164)) |
| Battery holder, battery tray | CH-117, CH-118 | Holder: on top, chassis only. Tray: inside, for the finished robot |
| Dot board | CH-119 | Carries the ESP32 and its small parts |
| Signal plugs | CH-120 | Five plugs of five sizes between body and chassis |
| Wheel weights | CH-013 | Stick-on steel, only if the robot tips |
| Yaw drive hub | BO-056 | Printed piece on the neck servo that holds the pinion shaft |
| Pinion, pinion shaft | BO-046, BO-047 | The small gear that turns the neck, and its steel shaft |
| Yaw spring, spring seat | BO-048, BO-073 | Takes the play out of the neck gears |
| Roll spindle, roll collar | HD-034, HD-004 | The shaft the head tilts sideways on, and the metal ring that drives it |
| Pivot pin | HD-009 | The head nods on it, right-hand side |
| Servo hub | HD-038 | Small board that joins the two head servos to one plug |
| Camera ribbon | HD-028 | Flat cable from camera to Pi through the neck |
| Neck wall | HD-024 | Printed wall under the head that holds ribbon and wires |
