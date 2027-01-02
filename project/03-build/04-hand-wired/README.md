# 04 — Hand-wired electronics (no custom circuit boards)

**Decided 2026-12-31 ([D-157](../decisions.md#d-157)): Makad has no custom circuit boards.** This page says what does each board's job, how it is wired, and how it is tested. The board designs are kept in [archive/custom-pcbs](../../../archive/custom-pcbs/README.md); don't order them.

| Field | Value |
|---|---|
| Status | **Design done, fits in the CAD, nothing built.** Every number is calculated or taken from a datasheet |
| CAD | [`d157_no_custom_boards.py`](../final/v1/cad/d157_no_custom_boards.py), group `Hand-wired electronics (D-157)` in the robot model |
| Check | `check_d157_no_boards.py`, `check_d157_head.py` ([results](#8-check-cycle-board-by-board)) |
| Wires and lengths | [05-harness](../05-harness/README.md) |

## 1. What replaced what

| Old board | Its job | Now |
|---|---|---|
| PCB-10, controller carrier | Holds the ESP32, a plug per motor and sensor, watchdog | **Dot board** with the ESP32 soldered on, **five signal plugs of five sizes**, the ESP32's own watchdog (§2, §3) |
| PCB-09, Pi adapter | Links, sound, fan, power-off | **Jumper wires on the Pi's pins** (§4) |
| PCB-08, yaw junction | Passes power and signals to the neck | **Two neck plugs of two sizes** and three splices, on a plastic card in the printed cradle (§5) |
| PCB-12, head controller | Servo line, display link | **The ESP32 drives the servos itself**; one MAX485 chip on the dot board feeds the display (§2, §6). The ESP32-S3-Zero is a spare |
| PCB-11, status light | One light | **A yellow 3 mm LED** in the crown's window hole, on the display's own pin. Optional (§6) |
| PCB-15, nose touch board | Holds the touch chip | **Nothing:** the nose has no touch sensor ([D-164](../decisions.md#d-164)) |
| PCB-17, battery fuse cards | Fuses on the balance lead | Gone with the long balance lead ([D-155](../decisions.md#d-155), [D-156](../decisions.md#d-156)) |
| PCB-02 to 07, 13, 14, 16 | Power, sound, sensors, joints | Bought modules, or gone, since [D-093](../decisions.md#d-093) and [D-107](../decisions.md#d-107) |

Two bought parts leave with them:
- **The INA226 current monitor (CH-099).** It used PCB-09's plug, and needed a shunt swapped by hand. The ESP32 now reads battery **voltage** (§2).
- **The button's buffer circuit.** The red button goes straight to the power switch's own A/B pads (§4).

## 2. Controller dot board (was PCB-10)

**Board:** a plain 5 × 7 cm dot board. Score along the last hole row of one long edge, snap it off, rub the edge smooth. That leaves 70 × 46.6 mm, 17 rows of 26 holes.
- Why snap it: the right motor driver's screw terminal ends 0.6 mm above where a whole board's edge would be, and 0.1 mm in front of it. The body comes down over it. Snapped, the board clears it by 2.8 mm.
- **It fits the two uprights printed in December, as they are.** Top edge under their hooks, then an insulated wire round each upright through the holes, twisted at the front. No screws, no reprint.
- Keep the three hole columns behind each upright free of solder joints (robot X −12 to −4 and 20 to 28), except in the ESP32's own two rows.

**ESP32:** soldered in the top row and the tenth row, USB sockets toward the back. Clip its pins to 1.5 mm behind the board.

**Pins.** 22 of 25 usable; 38, 47 and 48 are free (38 also drives the ESP32 board's own light).

| Job | GPIO | On the dot board |
|---|---|---|
| Left motor IN1, IN2 | 40, 39 | Straight to the plug |
| Right motor IN1, IN2 | 42, 41 | Straight to the plug |
| Motor sleep | 21 | **10 kΩ to ground**, so the motors are off while the ESP32 restarts |
| Motor fault | 18 | 10 kΩ to 3.3 V |
| Left speed A, B | 15, 16 | 10 kΩ to 3.3 V each |
| Right speed A, B | 6, 7 | 10 kΩ to 3.3 V each |
| Motion sensor SCL, SDA | 8, 9 | Its own board has the pull-ups |
| Floor sensor light | 4 | 100 Ω in line. High = on |
| Floor sensor | 5 | 10 kΩ to 3.3 V |
| Nose distance | 1 | 10 kΩ in line, then 2 × 10 kΩ in a row to ground (two thirds) |
| Free (was nose touch) | 2 | – |
| From the Pi, to the Pi | 13, 14 | 220 Ω in line each |
| Servo line: send, hear | 11, 12 | Both on the line; **1 kΩ from the line to 3.3 V**. Send is an open-drain pin |
| Display data | 17 | To the MAX485's DI |
| Battery voltage | 10 | 10 kΩ to ground. Three more 10 kΩ in a row sit at the battery end of the wire, in the shared 5 V regulator's input hole (§5a) |

**Power:** 5 V through the SS34 diode (CH-105) to the ESP32's 5V pin, the MAX485 and the nose plug. 3.3 V comes from the ESP32's own regulator.

**MAX485 (DIP-8), send only:** VCC 5 V; DE and RE both to 5 V; DI from GPIO17; A and B to the neck; RO left open. 100 nF across its supply. Checked 2027-01-02 on paper, not tried: the display's RS-485 socket sits on its own SP3485 chip and switches direction by itself ([Waveshare](https://docs.waveshare.com/ESP32-S3-Touch-LCD-4.3)); the MAX485 takes 2.0 V or more as high, so the ESP32's 3.3 V is enough. Its datasheet asks for 4.75 to 5.25 V, and behind the SS34 it may get a little less (about 4.7 V, `E`). **So try it on the breadboard first, through the diode:** messages to the display for a few minutes without a mistake, then solder.

**Servo line.** The ESP32 pulls the line low; the 1 kΩ lets it rise. The ESP32 hears its own message first and throws it away. One pin can do both: desk test 2 passed on GPIO12 alone, so the wire to GPIO11 is optional. Before connecting it, meter each servo's signal wire with only the servo powered: **3.4 V at most.**
- **If it gives errors:** drop the servos to 250 kbps, or put a 74HC125 (DIP-14) on the free spot at the board's right. That is the circuit Feetech prints in its datasheet.
- **Why not the servo adapter (FE-URT-1):** there is no room for it. My earlier fit check missed the two WAGO connectors under the tray. It stays the desk tool.

## 3. Five signal plugs (were PCB-10's)

Relimate (RMC) 2.54 mm pairs with wires on both halves. **Each has a different number of ways, so none can go in the wrong place.** They hang in front of the dot board's foot, chassis half down.

| Plug | Ways | Order | Wires |
|---|---:|---|---|
| Motors | 8 | IN1 left, IN2 left, IN1 right, IN2 right, sleep, fault, ground, ground | W32, W33. Sleep is one wire to both drivers; so is fault |
| Speed sensors | 6 | 3.3 V, ground, A left, B left, A right, B right | W30, W31 |
| Nose | 5 | 5 V, ground, distance. The last two stay empty ([D-164](../decisions.md#d-164)); still 5-way, so it can't be swapped with another plug | W34 |
| Motion sensor | 4 | 3.3 V, ground, SCL, SDA | W29. Its green INT wire is not used: sleeve the end |
| Floor sensor | 3 | light (red), ground (black + yellow together), sensor (blue) | W36 |

- **All sensors keep the thin wires the guides use.** Cut the metal contact off each wire and join it to the plug's wire, soldered and sleeved. The nose needs this too: a made-up plug can't pass its 5 mm wire hole.
- The floor sensor's bench program drives the yellow wire (light on when the pin is **low**). On the robot red goes to GPIO4 instead and the light is on when it is **high**.

## 4. Pi pins (was PCB-09)

Socket-to-socket jumper wires, taped into blocks. **Cover pins 2 and 4 first: they are the only 5 V pins, and 5 V on any other pin kills the Pi.** No wire here needs 5 V.

| Pi pin | Job | Goes to |
|---:|---|---|
| 7 (GPIO4) | Pi speaks to the ESP32 | GPIO13 |
| 29 (GPIO5) | Pi hears the ESP32 | GPIO14 |
| 9 | Ground of that link | Dot board ground |
| 17 | 3.3 V for the sound hub | Hub 1 |
| 35, 12 (GPIO19, 18) | Sound LRCLK, BCLK | Hub 2, 4 |
| 14, 39 | Sound ground | Hub 3, 5 |
| 40 (GPIO21) | Sound to the amplifier | Hub 6 |
| 15, 38 (GPIO22, 20) | Rear, front microphones | Hub 7, 8 |
| 16 (GPIO23) | Amplifier on/off | Hub 9 |
| 33, 34 (GPIO13, ground) | Power off | 1 kΩ in line, then the power switch's OFF and GND |

- **Fan:** always on. Its wires join the amplifier's 5 V wires (W12). About 0.5 W.
- **Red button:** its two wires go to the power switch's own A and B button pads. **A press cuts power at once**, so the normal way off is a shutdown on the Pi, which then pulses OFF.
- The Pi is held by its own four M2.5 × 6 screws again.

## 4a. Microphones

Decided 2026-12-31 ([D-158](../decisions.md#d-158)); no crimping.

- **Wire:** 40 cm socket-to-socket jumper wires, five per mic, pulled off the pack as one flat strip. The longest lead needs about 37 cm.
- **Mic end:** cut the sockets off and solder the five wires to the mic board. Its sixth pad, L/R, is joined **on the board**: to GND on one mic of each pair, to VDD on the other.
- **Hub end:** solder a 2 × 3 block of pins for each mic, and pull out the sixth pin. Tape the five sockets into one 3 + 2 block. Paint a dot at the 3.3 V corner of both.

| Pins on the hub | | | |
|---|---|---|---|
| Top row | 3.3 V (dot) | SD | GND |
| Bottom row | SCK | WS | no pin |

Turned round by mistake, the mic gets no supply and nothing is harmed.

## 5. Neck (was PCB-08)

The cradle printed for PCB-08 stays. Glue two old plastic cards (bank-card size, 0.76 mm each) together, cut 33.6 × 24.5 mm with scissors, slide them into the board slot and fit the printed keeper and its screw. The plugs lie on the card, tied through the cradle.

| Plug | Kind | Order |
|---|---|---|
| Servos | 3-way JST-XH: half of a 2S balance lead each side | ground, 6.3 V, data |
| Display | 4-way Relimate pair | 5 V, ground, A, B |

- **Two sizes, two families: they can't be swapped.** Supply side is the half with the hidden contacts.
- Seven wires go up the neck instead of twelve (W47). In the head they lie flat on the relief wall beside the camera ribbon, held by one cable tie ([D-158](../decisions.md#d-158)).
- **Yaw servo:** cut its supplied cable. Red to 11.1 V, black to ground, white to the servo data line. Three joints, soldered, sleeved one by one.
- **100 Ω in the ground wire that comes from the dot board with the servo data.** A plain wire there would carry up to about 1 A of servo current when everything stalls.
- The body-lift plugs J-S18-H and J-S18-Y are also halves of 2S balance leads: ground on pin 1 of both, + on pin 2 for the head and pin 3 for yaw; cut the spare wire off. That is three of the nine leads in hand, plus one for the battery's charger. They are drawn 19 mm long, joined; up to 20 mm fits. Measure one pair before the body goes on.
- The speaker lead and the red button's lead need no plug: both end in screw terminals. Leave 5 cm of slack on the button's.
- With the microphones on ready-made jumper wires (§4a), **nothing on the robot needs a crimping tool any more.**

## 5a. Rear power: no joints

Decided 2026-12-31 ([D-158](../decisions.md#d-158)). The power switch board joins everything: Pololu gives each of its terminals one large hole and two small ones on each side it is brought out ([product page](https://www.pololu.com/product/2813), drawing in `final/v1/cad/purchased`). **One wire per hole.** Solder on the desk, before the board goes in its cradle; trim the ends to 1 mm behind it.

| Power switch hole | Wire | Size |
|---|---|---|
| VIN, large | Battery + (`J-BAT`) | AWG16 |
| GND, large, beside VIN | Battery − (`J-BAT`) | AWG16 |
| VOUT, large | Chassis + (`J-CHASSIS`) | AWG16 |
| GND, large, beside VOUT | Chassis − (`J-CHASSIS`) | AWG16 |
| VOUT, small × 2 | Pi regulator +, shared regulator + | 0.5 mm² |
| GND, small × 2, beside them | Pi regulator −, shared regulator − | 0.5 mm² |
| A, B | Red button | AWG24 |
| OFF, GND | From the Pi, 1 kΩ in line | AWG28 |

Large holes carry the big currents: Pololu asks for them above 5 A, and the small ones here see 2.8 A at most.

| Shared 5 V regulator hole | Wire |
|---|---|
| VIN, large; GND, large | From the power switch |
| VIN, small | The three 10 kΩ in a row, then the thin wire to GPIO10 |
| VOUT, large; the other GND, large | Amplifier and display wires, twisted together first |
| VOUT, small; GND, small | Dot board. The diode sits in the + wire |

**Before power:** beep test 5 V, battery + and ground against each other on both boards. No beeps.

## 5b. Camera ribbon

Decided 2026-12-31 ([D-158](../decisions.md#d-158)), **on trial until test 5 passes**. Two Waveshare HDMI plug boards and one 500 × 10.7 × 0.5 mm shielded ribbon replace the stripped HDMI cable.

- **Body end:** plug into the camera adapter, ribbon out to the front, folded once toward the yaw axis and once toward the back, then up the middle of the neck. Fold the spare 22 cm in a flat stack (2.6 cm long, 8 or 9 layers) and stick it up under the body frame's front rail with foam tape.
- **Head end:** flat on the relief wall with 1 mm foam behind it, straight up behind the adapter board, into the plug. No folds.
- **Handling:** fold it once, flat, with a finger, never with a hard crease. Ribbon contacts face opposite ways at its two ends; the plug boards' latches must close over it squarely.

## 6. Head (was PCB-12 and PCB-11)

- **Nothing to mount.** The servo wires go to the servo hub (D-131), the four display wires to the display: 5 V and ground to its USB-C power socket, A and B to its RS-485 socket. Check the socket's labels on the display itself.
- **Status:** shown on the display.
- **Optional light:** one **yellow 3 mm LED** (about ₹2; kit LEDs are usually 5 mm), pushed in from behind until its flange stops. It fills the window hole, so the printed amber window is dropped. Long leg through 220 Ω to the display's Sensor AD pin 3 (GPIO6), short leg to pin 2 (ground).

## 7. Tests, in this order

1. **All three servos on one line from the Mac: passed on 2 January 2027** ([log](../bench/README.md)). Adapter on 3V3, 7.0 V ([3D steps](https://claude.ai/artifact/6ybzm6wnNyj5yQjEVvxyXQ), `bench/three_servos.py`). Pass: 10,000 reads from each, no failures, also none while all three move.
2. **The same from the ESP32: passed on 2 January 2027** ([log](../bench/README.md)), no adapter, on GPIO12 alone, with the 1 kΩ and the 100 Ω. Still to repeat with the drive motors on ([guide](https://claude.ai/artifact/EjWogJ8ofTZxeMg1FFe73k), `bench/servos.sh`). Pass: the same.
3. **Freeze test:** wheels off the ground, motors on, freeze the program on purpose. Pass: both motors off within 0.1 s, and they stay off until the program starts them again.
4. **Pi link and sound together**, with the drive motors running. Needs the Pi's microSD card. Pass: no bad message in 10 minutes, no crackle.
5. **Camera ribbon, on the desk:** camera → adapter → plug, ribbon, plug → adapter → Pi. Needs the camera set, the ribbon and the Pi's microSD card. Pass: steady picture for 10 minutes, and still steady while you twist the ribbon 60° each way and bend it to a 1 cm curve. **No neck part of the head prints before this passes.**

**Fallbacks:** camera ribbon: Waveshare's other plug shape or a shorter ribbon, then fallback F1 of the [head cable plan](../../../archive/build-records/head/head-umbilical-plan.md#10-fallbacks). Servo line, see §2. A noisy Pi link: a ready-made RS-485 module at each end. If 1 and 2 both fail for good, PCB-12's design is still in the archive.

## 8. Check cycle, board by board

CAD checks prove room, not that a circuit works.

| Board | Gone from the CAD | Replacement fits | Open until built |
|---|---|---|---|
| PCB-10 | Yes | Dot board under the printed hooks; clears the driver terminal by 2.8 mm; comes down with the body; five plugs clear | Real size of the dot board and of the plugs (drawn from typical sizes) |
| PCB-09 | Yes; Pi's own screws back | Jumper sockets clear the cooler and the body | Sockets need a dab of glue or tape |
| PCB-08 | Yes; printed cradle kept | Card, both plugs and the splices clear; both plugs pass the 18 mm neck | Plug sizes; the 1 m servo line |
| PCB-12 | Yes; its two bosses and screws too | Nothing to fit; display wires reach the connector strip | Where exactly the RS-485 socket is |
| PCB-11 | Yes | LED block prints as part of the crown, walls 1.3 mm | Optional |
| PCB-15 | Yes | Dropped with the touch sensor ([D-164](../decisions.md#d-164)) | – |

## 9. Limits accepted

- **No separate watchdog chip.** If the program freezes, the ESP32's own watchdog restarts it. Set it to 50 ms: that is about 14 mm more rolling at 0.5 m/s than the chip gave. The driver boards also switch off by themselves when their sleep pin is not driven.
- **One ESP32 runs wheels and head.** If it restarts, the head servos hold their last position. Store angle and torque limits in the servos.
- **Plain wires pick up more noise than the old links.** Calculated ([numbers.py](numbers.py)): 0.02 to 0.13 V on the Pi link against 0.42 V allowed, and up to 0.47 V on the resting servo line against 1.3 V allowed. Test 4 decides for the Pi link; test 2 is run once more with the drive motors on.
- **Nothing guards the servo pin against a servo without its ground wire** (builder, 2 January 2027; a protection board was looked at and dropped). The white wire then carries the servo's supply: about 7 V on the desk, up to 11.1 V from the neck servo. So: black wire first, the 3.4 V meter check of §2, and a tug on the black joints in the neck.
- **The XH plugs run near their rating.** Each contact is rated 3 A; both head servos stalled together draw 2.4 to 2.8 A. Fine for moments, so set the servos' torque limit before the first move and feel the plugs for warmth.

## 10. To buy

| Part | Qty | About |
|---|---:|---:|
| Relimate pairs with wires on both halves: 3, 4, 4, 5, 6 and 8-way ([3](https://www.electroncomponents.com/3pin-relimate-rmc-connector-creame-with-wire-male-female), [4](https://www.electroncomponents.com/4pin-relimate-rmc-connector-creame-with-wire-male-female), [5](https://www.electroncomponents.com/5pin-relimate-rmc-connector-creame-with-wire-male-female), [6](https://www.electroncomponents.com/6pin-relimate-rmc-connector-creame-with-wire-male-female); 8-way ₹12–26, check that both halves have wires) | 6 | ₹75 |
| Dot board, 5 × 7 cm: cut two from the 9 × 15 cm board of Robu order 3827078. Buy only if it can't be found (₹60) | 0 | – |
| MAX485CPA, DIP-8 ([about ₹35](https://geekobot.in/in/products/max485-rs485-transceiver-ic)) | 1 | ₹35 |
| Yellow 3 mm LED (optional): the builder has LEDs from the Elegoo kit; measure one, the hole takes 3 mm | 0 | – |
| Socket-to-socket jumper wires, **40 cm**, 40 pack: 20 for the mics, 14 for the Pi ([₹85](https://robu.in/product/female-to-female-dupont-line-40-pin-40cm/)) | 1 | ₹85 |
| Pin strip 2 × 40, for the hub's mic pins (a spare strip from any board will do) | 1 | ₹20 |
| Camera ribbon 0.5 m ([₹66](https://evelta.com/diy-hdmi-cable-0-5m-ffc/)) and straight HDMI plug boards × 2 ([₹160–195 each](https://robu.in/product/waveshare-diy-hdmi-cable-straight-hdmi-plug-adapter/)) | 1 + 2 | ₹460 |
| M2 × 4 grub screw, the yaw peg ([₹5.80](https://onlyscrews.in/products/m2-x-4mm-grub-screw-ss304-dia-4mm-length-4mm)): first try a spare M2 × 6 with its head cut off, 3.5 to 4 mm long; buy 1 only if that fails | 0 | – |
| 74HC125, DIP-14 ([₹55](https://compoden.com/products/74hc125-quad-bus-buffer-tri-state-dip14-package)); only if test 2 fails | 0 | – |

About ₹675 plus shipping, ₹460 of it for the camera ribbon, against ₹8,200 to 8,800 for the four boards. Dot board, LED and jumper prices are typical, not quoted. Resistors, the 100 nF capacitors, heat-shrink and the XH leads are in hand.

**Now spare:** ESP32-S3-Zero, servo adapter (desk tool), 12 × SN65HVD31, 3 × Samtec Pi socket, TPS3436, the Micro-Fit lot, the GH housings and leads (use the leads as thin wire), the XH 5S lead, the two nylon Pi standoffs, the INA226 and its shunt.
