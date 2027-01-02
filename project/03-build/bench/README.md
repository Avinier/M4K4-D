# Bench: one part at a time

> **Since 2026-12-31 there are no custom circuit boards ([D-157](../decisions.md#d-157)).** Where this record speaks of PCB-08, 09, 10, 11, 12 or 15, or their J8, J9 and J10 plugs, read [04-hand-wired](../04-hand-wired/README.md) for what is built now.

What was tried on the bench, part by part, and what came out. The formal tests that are left are in [register.md](register.md). Readings the design needs also go to the parts list and the decision they belong to.

Tools in this folder:
- `feetech_check.py`: talks to one Feetech bus servo through the FE-URT-1 (scan, info, watch, move, setid). Set up once with `uv venv .venv && uv pip install --python .venv feetech-servo-sdk pyserial`.
- `feetech_check.py talk --id N`: 1,000 position reads, counting missing or corrupted replies (Lesson 6, PCB-12 B5 at the 3.3V switch setting).
- `three_servos.py` (`find`, `read`, `move`, `together`): desk test 1, neck, tilt and roll servo on one line. Refuses above 7.6 V or with a servo right on its zero point; switches torque off at the end of every move. Passed on the real servos on 2 January 2027.
- `servos.sh` (`wires`, `live`, `find`, `read`, `move`, `together`) with `mpy/servo_line.py`: desk test 2, the same three servos from the ESP32. `wires` checks the breadboard with the supply off; `live` shows the same while you push wires in. The send pin is set to open drain through its register, because MicroPython's UART has no such option. It uses one pin for sending and hearing, and refuses to start if something holds the data row up. Passed on the real servos on 2 January 2027.
- `head.sh` (`yes`, `no`, `wobble`, … or `show1`, `show2`; add `full` for the big version) with `mpy/expressions.py`: the [storyboard](../../02-prototypes/RP-01-head/storyboard.md)'s head expressions, played by the ESP32 on the wiring of desk test 2. A new goal for all three servos 100 times a second; prints how far each servo got and how far it was behind. All of them, small and big, passed on the real, unloaded servos on 2 January 2027. Added after that, **not yet run on the real servos**: `left30`, `right30`, `up10`, `down10`, `front` (look there, then play the next moves from there), `follow` (the gaze moves slowly from left to right while the moves play), `wobble2` (the wobble with 3° of neck) and the tour `show3`.
- `mpy/`: MicroPython test programs for the ESP32-S3 DevKitC (Lesson 4). `board_check.py` prints the chip, flash and RAM and cycles the RGB LED; `encoder.py` runs the Lesson 4 encoder tests on GPIO15/16 (`handturn`, `turns`, `run`); `mpu6050.py` reads the base IMU on the D-126 pins (SCL GPIO8, SDA GPIO9, 100 kHz). Tools: `uv pip install --python .venv esptool mpremote`. Firmware: MicroPython 1.29.0 `ESP32_GENERIC_S3-SPIRAM_OCT-20260824-v1.29.0.bin` from micropython.org/download/ESP32_GENERIC_S3 (SHA-256 ab24eadf…1bd176), saved in `firmware/` (gitignored) and flashed at offset 0. It is a test firmware only; the robot's own firmware replaces it. For the ESP32-S3-Zero (4 MB flash, quad PSRAM): the standard `ESP32_GENERIC_S3-20260824-v1.29.0.bin` (SHA-256 1dd9dcd2…85e300), also in `firmware/`; micropython.org marks the separate 4 MB variant obsolete. `mpy/zero_pads.py` gives GPIO1–8 PWM at n × 10 % and GPIO9 a steady high, so a meter on DC names each pad (Lesson 6).

## Log

### Lesson 1: supply, meter, LED (2026-12-06)

The builder's first bench supply session: Korad KA3005D set-up, CV/CC, and an LED with 220 Ω and 330 Ω resistors in series and parallel. Done. The Korad short-circuit CC reading (genuine-supply check) was not reported.

### Lesson 2: head servos, STS3045M ×2 (2026-12-07)

**Set-up.** Korad KA3005D at 6.0 V with a 1.000 A limit, through banana-to-crocodile leads and two breadboard jumpers into the FE-URT-1's V1/G terminal (DC6V–9V). Polarity was checked at a 0.10 A limit: +6.0 V. Slide switch on 5V. The Mac connects through a USB-C to USB-A converter as `/dev/cu.usbserial-110` (macOS 26.1's built-in CH340 driver). Twice the port refused every setting (termios EINVAL, even at 9600) until the USB cable was replugged.

| Check | Servo A, now PITCH 2 | Servo B, now ROLL 3 |
|---|---|---|
| Idle current (supply) | 0.018 A | 0.018 A |
| Model / firmware / phase | 1801 / 3.10 / 0x6C | 1801 / 3.10 / 0x6C |
| Factory ID, baud, mode | 1, 1 Mbps, position | 1, 1 Mbps, position |
| Limits stored | angle 0–4095, 4.0–9.0 V, 80 °C, torque 100 % | same |
| Voltage / temperature read back | 6.0 V / 29 °C | 6.1 V / 30 °C |
| Hand-turn watch | smooth over 1.5 turns, wrap clean, still reading 0 counts of jitter | smooth over 1.2 turns, wrap clean, still reading ±1 count |
| Move test | First try ran away (see below). After a power cycle: ±150 counts at 20 % torque, 200 counts/s, 0-count error | ±200 counts at 30 % torque, 400 counts/s: 0-count error, peak drive 11.7 % |
| ID set and confirmed after power cycle | 2 | 3 |

**Lead colours on the FE-URT-1's labelled G V S socket.**
- Servo lead: G black, V black, S white. Ground and power are both black; leave this lead uncut.
- Supplied Feetech cable: G black, V red, S white. This is the cable cut for the W47 tail (D-131).

**Hub (SCS-Y4-2012) check.** With the cable from the adapter to one hub socket and no servos fitted, measured to the adapter's G screw: C+ hole 5.98 V, C− hole 0.002 V. The supply drew 0.002 A, which is the adapter itself once the switch is on 5V. A first reading of 1.2 V across C+ to C− was most likely poor probe contact: with a firm contact, the two holes measured against the G screw gave 5.98 V and 0.002 V.

**Both servos on the hub.** The supply drew 0.038 A at idle. A scan found only IDs 2 and 3. Each then moved ±200 counts in turn with 0-count error and peak drive 12.5 % (ID 2) and 11.7 % (ID 3). Neither raised an error flag; temperatures were 31 °C and 33 °C.

**First move on servo A failed, then passed.** Before any power cycle, servo A had been hand-turned across 0/4095 twice. Its first move ran steadily one way at the speed limit for about 1.5 turns, at 64 mA on the supply. Logged tries showed the servo's own goal (address 67) ramping away from the commanded goal while the shaft tracked it within about 4 counts. After a power cycle, goals written before torque-on were ignored (torque-on resets the goal). With torque on first, the moves landed exactly. Firmware rules from this are in `04-pcbs/feetech-link-contract.md` (STS3045M bench findings). `feetech_check.py` now turns torque on before sending goals, stops the motor if the shaft runs more than 150 counts past the test span, warns when a watch crosses 0/4095, and reports load instead of current.

**Not done:** the yaw servo (ST3215-HS runs at 11.1 V; the FE-URT-1's V1 input is marked 6–9 V), load or stall tests (B1/B4/B5), and the supply's peak current during the final moves.

### Lesson 3: soldering practice and the S13V30F5 5 V boards (done 2026-12-15)

Guide: [visuals/lesson3-soldering.html](../visuals/lesson3-soldering.html). Leads are the 0.5 mm² PVC wire of [D-133](../decisions.md#d-133).

**Large-hole order on the received S13V30F5, confirmed by the builder (2026-12-14):** VOUT, GND, GND, VIN, the same as Pololu's drawing. Input red to VIN and input black to the GND beside it; output red to VOUT and output black to the GND beside it.

**Pi board (M4), first power-up (2026-12-15).** All four leads soldered. The whole board got hot while the first lead went into VIN; the copper planes spread the heat. At 7.40 V in with a 0.10 A limit and no load, the supply sat in CV and drew 0.009 A. The builder also reported a reading of 0.111 A, most likely the input capacitors charging at switch-on; the steady reading in the photo is 0.009 A, so there is no short on the input. The meter first showed OL because it was on its mV range and its probes were not on the output wires. In Auto, with the probes held by hand on the output wire ends, it wandered between 3.5 and 5 V. With the wire ends wrapped round the probe tips it read a steady **5.025 V** at 7.40 V in: a pass, and above the N12 floor of 4.90 V unloaded at the module. The wandering was hand-held probe contact.

**Both boards, input sweep (2026-12-15).** The second board (shared 5 V, 9 cm output leads) was soldered and powered the same way. With no load on either board, the builder reports the output between 5.00 and 5.05 V at 4.0, 6.0, 7.4 and 8.4 V in, and the supply never went into CC. The readings were given as a range, not per step. Not reported: supply currents other than the Pi board's 0.009 A at 7.4 V, the optional LED test, and the Part B practice results (splice, header row). The builder was asked to label the boards "Pi" and "5V shared" before the leads are trimmed.

### Lesson 4: one drive motor and its encoder (done 2026-12-16)

Guide: [visuals/lesson4-drive-motor.html](../visuals/lesson4-drive-motor.html). Program: `mpy/encoder.py`.

**ESP32 board on the Mac (2026-12-16).** Plugged into the socket marked UART, which the Mac sees as a Silicon Labs CP2102N (`/dev/cu.usbserial-10`); that socket serves the whole lesson. On power-up the red power LED lit and the RGB LED cycled colours (Espressif's factory demo). esptool 5.7.0 read: ESP32-S3 (QFN56) revision v0.2, 240 MHz, 8 MB embedded PSRAM (AP, 3.3 V), 8 MB quad flash at 3.3 V. MicroPython 1.29.0 (`ESP32_GENERIC_S3-SPIRAM_OCT`, SHA-256 checked) was flashed at offset 0 after an erase; `board_check.py` then printed 240 MHz, 8.0 MB flash and 7.93 MB free RAM, so the octal PSRAM works. This is the N8R8 of D-142, now confirmed electrically as well as by the shield marking.

**Found on the board (2026-12-16): `machine.Encoder` forces pull-ups.** With nothing on GPIO15/16, the pins read 0 with `Pin.PULL_DOWN`, and 1 again as soon as `machine.Encoder(0, Pin(15), Pin(16), phases=4)` was created. So the output-type test (`encoder.handturn()`) reads the pins by plain polling and never starts the counter; the ten-turn count and the powered runs use the counter, where a pull-up suits either output type.

**Under the board (step A1, 2026-12-16).** Board 1.6 mm thick at a bare edge (builder, calliper). The USB socket legs barely come through: about 0.1 mm at most, against the 2.0 mm under-board limit of PCB-10 check 11, a pass. Header strips 2.5 mm from the board underside to the bottom of the plastic: the gap PCB-10 assumed, so its tallest parts under the DevKitC (1.45 mm by datasheet) keep about 0.95 mm clear even under the USB legs. The builder saw the RGB LED go red, green, blue during `board_check.py`, which drives GPIO38: **v1.1 confirmed. PCB-10 check 11 is closed.**

**Motor photos (step B1, 2026-12-16).** Label "GA25…, DC: 6V 2…" (the 6 V 230 rpm variant). At the rear, a round blue encoder board marked `A370`: one Hall sensor visible (H1; a second may sit under the magnet disc), R1, C1–C3, the motor's own terminals soldered to pads marked + and −, and a white 6-pin header on the board's edge. The cable is separate: a white 6-way plug with the wires in pin order red, black, yellow, green, blue, white. A second photo shows the board's own labels beside the header, in pin order: **+, −, VCC, GND, OUT1, OUT2**. So the motor is on the two pins at one end and the encoder's outputs on the two at the other end. This is not the common JGA25-370 order (motor, GND, A, B, VCC, motor) that the guide's 3D pictures drew. With the cable plugged into motor L, the red wire sits at **OUT2** (builder; first reported as "+", corrected the same day), so: **white motor +, blue motor −, green encoder VCC, yellow GND, black OUT1 (A), red OUT2 (B)**. Red and black are encoder signals on this motor, not power. The meter test (B2) is to confirm white–blue as the motor pair. The guide's pictures and step text (B2, B3, C1, D1) follow this order. Far end (builder, 2026-12-22): the same white 6-way plug, so the cable plugs in at both ends. Still to report: its length, and which way the plug points relative to the gearbox face holes (motor sheet row B6).

**Motor L winding (step B2, 2026-12-16).** Meter on Ω at the cable's far end: white to blue **3.4 Ω**; every other pair OL. So white–blue is the motor pair, confirming the order read from the board labels. Stall estimate from the winding alone: 6.0 V / 3.4 Ω ≈ **1.8 A** (1.6 A at 5.3 V), the 1.8 A that D-003 estimated from the family data. The probe leads add a little to the reading, so the true stall current is, if anything, slightly higher; the brief current-limited stall stays deferred with the brake rig.

**Encoder on 3.3 V (step C2, 2026-12-16).** Wired green → 3V3, yellow → G, black → GPIO15, red → GPIO16. The output shaft is too stiff to turn through the ~26:1 gearbox, so the test spins the magnet disc at the back of the motor by fingertip instead (`encoder.handturn()` now waits on a live LED and swaps the inputs between pulled up and pulled down every 0.5 s). The DevKitC only made contact while pressed into the breadboard. Run 3: pulled up, A and B switched 300–1,200 times per half-second window for about 3.5 s; every pulled-down window read 0 edges, including the two with switching on both sides. So the encoder pulls its outputs low at 3.3 V but was never seen driving them high: open-collector, so R24–R27 (10 k) would be needed. Not yet decided: A and B counts were uneven (767/295, 428/76), which clean quadrature would not give, so the contact was still chattering. Builder stopped the encoder tests here (the breadboard contact made them impractical). **Decision: fit R24–R27** (PCB-10 README, bench step 10): the evidence says open-collector, and 10 k pull-ups to 3V3 are harmless if it is not. Counts per output turn (C3) and encoder speed (D) move to robot bring-up, with the DevKitC socketed on PCB-10; the 5 V encoder-supply fallback is noted there. The motor runs continue on current only.

**No-load runs (part D, 2026-12-16).** Korad at a 0.50 A limit, clips on white and blue only, ESP32 unplugged. Motor L at 6.0 V: **0.14 A** (0.139–0.14), shaft spinning freely; clips swapped: turns the other way, **0.14 A**. At 5.3 V: about 0.14 A ("same result"). Motor R: builder reports the same results (winding white–blue and the 6.0 V current, about 3.4 Ω and 0.14 A). Equal current both ways means the gearboxes run evenly. Which shaft direction white-positive gives was not written down; firmware sets each side's sign at bring-up anyway. No-load rpm and counts per turn wait for bring-up on PCB-10.

### Lesson 5: the battery protection boards (A1/A2 done, rest skipped 2026-12-20)

Guide: [visuals/lesson5-battery-protection.html](../visuals/lesson5-battery-protection.html). Chosen because the boards' pad layout and height are the last bench measurement the PCB-17 fuse cards wait for, and PCB-17 shares one panel with PCB-15 (nose Hall board, phase 7) and PCB-11; PCB-10 is ready to quote and can go in the same order. Runs after chassis phases 1 to 5 while the axle stubs are at Umesh CNC.

Plan: test one board; the second stays untouched as the spare (the builder's A1 photo shows two boards in hand, 2026-12-20). A, photograph (rule in shot) and calliper it (L, W, thickness, height over the TO-252s; CAD allows 4.0 mm, acceptance 4.5 mm). B, five test tails soldered to 0V/4.2V/8.4V/P+/P−; breadboard rows 8 (B+), 16 (BM), 24 (B−) with 2 × 100 Ω as the stand-in cells, P+ row 34 → 1 kΩ → LED (row 40) → P− row 42; Korad 7.40 V, 0.10 A limit. C, step down until the LED goes out (accept 2.30–2.70 V per cell, power-boards §3), meter both halves, note how it releases. D, 10 kΩ in the 8.4V feed, meter across it: mV/10 = µA (accept ≤ 16 µA). E, send the readings. Not run: overcharge (balancing bleeders load the divider near 4.2 V), overcurrent and short (need 15–40 A).

**A1/A2 done 2026-12-20.** Two boards in hand, both silk-marked HW-391 and 20A, underside "8.4V锂电池保护板 20A 均衡充 REV2.1". Calliper: 48.0 × 19.9 mm, 3.8 mm over the TO-252s (CAD allowance 4.0 mm, acceptance 4.5 mm: pass); board thickness not reported; underside flat (SMD parts on top only). Pads read from the A1 photos with the calliper length and width as the scale (about ±0.3 mm), from the board centre, along the length toward the 4.2V end and across: 0V and 8.4V hole centres at −21.6 along, ∓7.5 across (15.0 mm apart, 2.4 mm in from their end); 4.2V at +22.85, centred across (1.1 mm in from its end, not in a corner as the listing photos suggested); P− and P+ (silk ⊖ and ⊕) at +17.0, ∓2.55 (6.9 mm in from the 4.2V end, pads 1.5 mm apart), P− on the 0V side. Every pad is plated through (holes about Ø1.4 at 4.2V, Ø1.7 at 0V/8.4V, Ø2.0 at P±). The two 430 parts are 43 Ω 2512 balance resistors. The CAD `BMS_PADS` now holds these positions; the guide was redrawn from the photos (artifact Version 3), and step B1 now pushes each tail into its pad's hole.

**Lesson 5 closed after A2 (builder, 2026-12-20).** The builder stopped during B1 (tip oxidised, slow joints on the large pads) and asked to skip the rest. Cut-off, release and standby current are not measured. The low-voltage cut-off is backed by the robot's own low-battery stop, which acts first; shorts and overcurrent by the 15 A main fuse (never bench-testable here); standby drain matters only for long storage. Replacement check at the pack build: with the cells on, ⊕ to ⊖ reads the pack voltage (about 7–8.4 V); near 0 V means swap in the spare board.

### Lesson 6: yaw servo on 3.3 V and the ESP32-S3-Zero pads (done 2026-12-20)

Guide: [visuals/lesson6-yaw-servo-zero.html](../visuals/lesson6-yaw-servo-zero.html). Closes PCB-12's two pre-order checks (CH-086): B5, whether the ST3215-HS understands the 3.3 V bus, and the received Zero (HD-031, arrived 2026-12-19) against the `Waveshare_ESP32-S3-Zero_Castellated` land pattern. The yaw servo had not been powered before this; lesson 2 ran only the two STS3045M with the switch on 5V.

Plan: A, Korad 7.40 V (0.10 A for the polarity check, then 1.000 A) into V1/G, adapter switch on 3.3V; signal S–G with the adapter alone; servo alone on its supplied cable: `scan`, `info`, `talk` (1,000 reads, pass = 0 failed), `move --delta 150 --torque 200 --speed 200`; S–G at the servo's empty second socket, powered (expect ≈3.3 V, flag > 3.6 V) and with the Korad off and USB in (expect ≥ 3.0 V, flag < 2.5 V). B, photos of both faces and an edge; dry fit on two 9-pin header strips in breadboard columns b and f (2.54 mm pitch, 15.24 mm rows); callipers on the outline (18 × 23.5 mm); USB power: left pad 1 ≈5 V, pad 3 ≈3.3 V against pad 2; flash MicroPython (standard S3 build), run `zero_pads.py`, meter each of GPIO1–9 against the expected ladder (0.33 V steps; GPIO9 3.30 V).

**A1–A3 (2026-12-20).** Wired as in lesson 2: Korad red to the adapter's V1 screw, black to G. With the output on and no servo, the Korad read 0.000 A, as expected, because only the servo draws from V1. The builder did not report the A2 polarity reading. Switch on 3.3V. A3: the adapter's empty socket, S to G, measured **3.30 V**, so the switch really sets the bus's resting level to 3.3 V.

**A4–A7 (2026-12-20), switch on 3.3V, Korad 7.40 V.** Servo powered with nothing on the horn: 0.02 A. The first `scan` hit termios EINVAL twice, and a USB replug cleared it, as in lesson 2. `scan`: ID 1, model number 777, 1,000,000 baud. `info`: firmware 3.9, position mode, angle limits 0..4095, max torque 100 %, max temperature 70 °C, voltage window 5.0..14.0 V, EEPROM locked, supply 7.4 V, 29 °C, error flags 0x00. It was sitting at position 0. `talk`: 1,000 reads in 0.4 s, 0 failed; a second run of 10,000 reads in 3.9 s, also 0 failed. `move --delta 150 --torque 200 --speed 200`: goals 200/350/50/200 reached 192/344/71/193 (errors −8/−6/+21/−7 counts), peak drive 20.0 %, error flags 0x00 after. Those errors come from the 20 % torque limit, not the bus. **The ST3215-HS reads and obeys commands on the 3.3 V bus with no lost replies: PCB-12 check B5 passes on the communication side.** A8/A9 (S–G at the servo's empty second socket, powered and with the Korad off) are still to measure.

**A8–A9 (2026-12-20).** S to G at the servo's empty second socket: **3.3 V** with the servo powered, and **3.2 V** with the Korad off (adapter still on USB). The servo doesn't push the bus above 3.3 V, and switched off it doesn't drag the bus down. **Part A done: PCB-12 check B5 passes, and U3/U4 stay 3.3 V parts.** The PCB-12 hold now rests on the Zero check (Part B) and the R7 value.

**B1 photos (2026-12-20).** Chip side and back, from above. Chip marked ESP32-S3 FH4R2 (4 MB flash and 2 MB quad PSRAM in the package), so the standard S3 MicroPython build is right. Back silkscreen: Waveshare, ESP32-S3-Zero. Edge labels with the chip side up and USB-C at the top: left edge top to bottom **5V, GND, 3V3, 1, 2, 3, 4, 5, 6**; right edge top to bottom **TX, RX, 13, 12, 11, 10, 9, 8, 7**. That matches `Waveshare_ESP32-S3-Zero_Castellated` pads 1–9 and 18–10, and settles the order the footprint sources disputed: pad 18 is TX, pad 17 RX, pad 16 GPIO13. All three are unused on PCB-12. Edge type: **both**. Each pad is a half-hole cut into the board edge with a full plated hole just inside it, about 1.3 mm in from the edge (the 15.24 mm header rows). PCB-12's 3.0 mm pads at ±8.7 mm span both. The red ceramic antenna marked "C3" sits at the bottom edge, x ≈ −6.4 to +1.1 mm and y ≈ +9.8 to +11.6 mm from the module centre, inside the footprint's antenna keep-out (−6.75 to 4, 9.25 to 12.25). Top-side extra pads 14/15/16 are irrelevant. Back-side round pads **45, 42, 41, 40, 39, 38, 18, 17** (one column at x ≈ +5.5 mm, y ≈ −3.5 to +8 mm in the top view) face PCB-12 and are not landed. Rev A and the budget rev B have no top copper between the pad rows apart from three stubs at x −8.7 to −6.65, and their vias are tented both sides, so nothing bare touches them. Still open: the edge photo, and whether the four USB-C shell legs (soldered slots on the back, near x ±4.4 mm, y −10.8 and −6.7 mm) stand proud enough to rock the module on a flat surface. Then B2 dry fit and B3 callipers.

**B3 callipers (2026-12-20).** Width 18.0 mm, length without the USB-C socket about 23.6 mm, length with the socket about 24.3 mm. That matches the land pattern's 18 × 23.5 mm outline within 0.1 mm. The socket overhangs by about 0.7 mm, against the 1.5 mm the footprint and the head CAD reserve, so the real module is smaller than its reservation.

**B4–B5 (2026-12-20).** On Mac USB, against left pad 2 (GND): left pad 1 read 5 V and pad 3 read 3.3 V, so the power pads sit where the land pattern expects. esptool 5 on `/dev/cu.usbmodem101` reported ESP32-S3 (QFN56) rev v0.2, embedded flash 4 MB (XMC), embedded PSRAM 2 MB (AP_3v3), USB-Serial/JTAG, 40 MHz crystal. Erased the factory demo (1.0 s), wrote `ESP32_GENERIC_S3-20260824-v1.29.0.bin` at 0 in 5.0 s, "Hash of data verified". MicroPython 1.29.0 runs: flash 4.0 MB, free RAM 1.97 MB, so the standard build uses the 2 MB PSRAM. The builder had not reported B2 (dry fit), the flat-sit check or the edge photo at this point.

**B6 (2026-12-20).** `zero_pads.py` running (CPU 160 MHz, flash 4.0 MB, free RAM 1.96 MB, LED green). Meter against GND on the pads labelled 1 to 9: the builder read them **rising in order, with pad 9 at 3.3 V**. So each silkscreen label and land-pattern position carries its own GPIO: left pads 4–9 are GPIO1–6, and right pads 1–3 from the bottom are GPIO7–9. The PCB-12 signals on GPIO1/2/4/5/6/7/8/9 land where the schematic puts them. **The Zero's power pads, labels and GPIO1–9 pass, and so do its outline (18.0 × 23.6 mm) and edge type.** Still open: B2 dry fit (castellation pitch along the edge), the flat-sit check on the USB-C legs, and the edge photo.

**B2 and flat-sit (2026-12-20).** The Zero drops onto two 9-pin header strips in breadboard columns b and f (2.54 mm pitch, rows 15.24 mm apart). It sits flat on a flat surface, so the USB-C shell legs on the back don't stand proud. **Part B done.** Lesson 6 closed both PCB-12 pre-order checks. PCB-12 is ready to quote, and R7 moves to bring-up ([D-147](../decisions.md#d-147)). The edge photo was skipped, because the flat-sit check answers what it was for. The Zero keeps MicroPython 1.29.0 until the robot firmware replaces it.

### Lesson 7: the two motor driver boards, and mounting them on the chassis (done 2026-12-23)

Guide: [visuals/lesson7-driver-boards.html](../visuals/lesson7-driver-boards.html). Program: `mpy/driver_spin.py`. A build lesson (builder, 2026-12-20: lessons must end with robot hardware built, not checks): both Adafruit #3297 boards (CH-017) leave it finished, with one spin each as the only check. The motion-sensor check proposed earlier is dropped; PCB-10 gets optional SDA/SCL pull-up footprints at the board order instead.

**Board facts from Adafruit's Eagle board** (Adafruit-DRV8833-Motor-Driver-Breakout-PCB @ dda79a8, the file `01-chassis/v1/cad/purchased/adafruit_3297_drv8833.py` was built from). 1×8 row, from the terminal end: VM, GND, FLT, BIN1, BIN2, SLP, AIN2, AIN1. Output row, from the far end: AOUT1, AOUT2, BOUT2, BOUT1 (silk "1 2 2 1"), then AS, BS. Holes 1.0 mm. FLT has no pull-up on the board. The Vmotor terminal feeds VM through Q1, a DMG3415U P-FET with its gate on GND (drain on the terminal, source on VM): body diode then channel on, so it conducts both ways once powered and blocks reversed power. Its V_GS sits at −8.4 V on a full pack, at the edge of the part's ±8 V rating; that is the same whether the supply goes to VM or to the terminal, and Adafruit rates the board to 10 V.

**Choices for the build (2026-12-20).**
- **Power (W06/W07) into the Vmotor screw terminal**, not soldered to VM as power-boards §2.3 had it: the AWG18/0.5 mm² conductor doesn't go through the 1.0 mm VM hole. Through Q1 it costs about 0.1 V at 2 A, keeps regeneration (channel on) and protects the board against a reversed lead. Bare twisted copper, not tinned. Cut lengths (cut list + 30 mm, +35 mm on board R because its terminal faces outboard while W07 rises at the inboard end): L red 90, black 150; R red 190, black 130 mm. 0.5 mm² is acceptable for these: at most 2.4 A per board (chop limit), as D-133 argued for the 5 V leads.
- **CH-104 as one block in VM/GND**: 100 µF can upright on its legs, SMBJ8.5A across the spread legs (band on the + leg), 0.1 µF across below it. The can stands about 15 mm over the board at the VM corner; on board L the fuse shelf starts at CAD Y 39, 1.3 mm past the GND pin, so the can leans toward the board's terminal end. Not in CAD: check body clearance at fitting, and bend it over flat if needed.
- **Inputs joined by short links** twisted into AIN1 (with the IN1 tail) and AIN2 (with the IN2 tail). Control tails are male halves of Elegoo jumpers (SLP, IN1, IN2, FLT, GND; GND shares the GND hole with the can's − leg). They serve the bench spin and the tethered first drive; the W32/W33 GH6 leads are joined onto them once PCB-10 exists. Everything on the 1×8 row lies flat: the fuse shelf is 3.4 mm above board L's FLT…SLP pins.
- **Outputs paralleled by two Y leads** (one wire per hole): red, 80 mm main + two 30 mm legs, to AOUT1 and BOUT1; black to AOUT2 and BOUT2. Red meets the motor's white (+), black its blue. The AOUT1 joint sits 0.3 mm from the edge of its Ø7 post (CAD), so it is cut flush and filed flat. The MF3 inline plug is fitted at phase 8.
- **Spin**: SLP GPIO21, board L IN1/IN2 GPIO40/39, board R GPIO42/41 (PCB-10 rev B pins), Korad 6.0 V / 0.50 A, half power 2 s each way with a brake between.

**Lead lengths and the main CAD ([D-148](../decisions.md#d-148), 2026-12-22).** The builder asked for the lengths from the CAD and for the CAD to carry the fix. The first table (L red 90 / black 150, R red 190 / black 130, motor main 80 + legs 30) was the old cut list's floors plus a guess. A chassis-only routing (L 50/130, R 190/110) and a second one along the front of board R both failed on the whole droid: past board R's end the body frame's lower bar fills Y −60…−66 at Z 61–69, PCB-10's J10-1 sits 5 mm over that board's terminal and VM corner, and the body's W11 drops to J10-1 in front of it. Now routed in `final/v1/cad/d148_driver_leads.py` and checked on the whole droid (check_d148_driver_leads 58/58, check_chassis_harness 120/120, check_d106_harness 142/142); cut list from `bench/lesson7_lead_lengths.py`:
- **Power, AWG16 (cut = centreline + 30):** L red 18.7 → **50**, L black 102.5 → **135**, R red 148.9 → **180**, R black 68.3 → **100**. Board R's leads run along −Y above the board's rear edge (over the motor legs) and loop in over the frame bar.
- **Motor legs (centreline + 3 through the board + 8 lap):** board L red 2 × **25**, black 2 × **30**; board R 4 × **25**. The motor cable's white/blue cut **110 mm from the motor-end plug** (needs L 94.9/90.1, R 89.7/88.5 with the lap). The cable has the same white 6-way plug at both ends (builder, 2026-12-22), so before cutting, plug one end into the motor and meter white–blue at the other (3.4 Ω) and flag that end: a cable crossed end for end would put red/black on the winding. White/blue are snipped off at the far plug too. The far plug stays on until the encoder wires are joined to the W30/W31 GH4 leads; it doesn't mate with GH4. The D-031 inline Micro-Fit pair is dropped; the motor unplugs at its own socket.
- **CH-104 can:** board L upright, legs jogged 1.5 mm toward the terminal end (0.67 mm from the fuse holder envelope); board R bent over flat toward the board's middle (under J10-1).
- **Control tails:** bench and tethered drive only; on the robot cut to about 15 mm and joined to the GH6 cables (W32/W33 now start over the boards). Links: IN1 20 mm, IN2 15 mm.

**Board R spun, 2026-12-23.** Motor R on its #3297 at 6.0 V / 0.50 A limit, 50 % power, 4 s each way, three rounds: turns both ways (builder), supply 0.073–0.074 A. The earlier runs gave no movement and 0 A: the breadboard did not connect the GND, SLP, IN1 and IN2 tails to the DevKitC pins (3.2 V on the ESP32 pins, nothing on the tails). GND was moved to the other G pin; IN1/IN2 now share the DevKitC pins' own holes. Measure SLP/AIN1/AIN2/BIN1/BIN2 to the board's GND at the board before any spin.

**As built, differs from D-148 (CAD not updated yet).** Board R's CH-104 block hangs under the board, because the 104 clashed with the screw terminal on top; it still has to be folded flat under the board's middle (droid-tree probe: free there, can axis Z about 60–62; the same space under board L is taken by W02B/W03a). Board L's block stands on two short blue wire extensions (upright still clear in CAD to 10 mm higher). Tail colours: board R AIN1 red, AIN2 red, SLP white, FLT black, GND red (at the can's − leg); board L AIN1 yellow, AIN2 yellow, SLP white, FLT black, GND red. The encoder wires on at least one motor cable were cut short with white/blue; the offcut is kept for splicing.

**Board L, 2026-12-23: spun, but only by hand contact.** Block turned round (builder: the can's − stripe leg now on GND) and BIN2 soldered. Both scripted runs gave no movement: IN1/IN2 were not reaching the board through the breadboard (3.2 V on pins 40/39, nothing on AIN1/AIN2). With both pins held high, touching the IN1 wire to its pin ran motor L at full speed, about 0.1 A. The builder stopped there. **Still to confirm at the first tethered drive: both directions on command** (IN2 and its BIN2 link are not proven). Bench trick if repeated: tails in the DevKitC pins' own holes at 42/41.

**Wire in hand (builder, 2026-12-21/22):** power leads in the AWG16 red/black PVC bought at Lamington Road on 2026-11-24 (2 m each; the robot's AWG16 runs need about 96 cm red and 76 cm black, so about 1 m of each is spare; this lesson uses about 28 cm per colour; fits the 3.5 mm terminal and the WAGO 221), with the 0.5 mm² from Lesson 3 as the fallback; and a thinner red/black for the motor Y leads (gauge not reported; 22 or 24 AWG is fine, and 20–24 AWG with insulation ≤ 1.85 mm also takes the MF3 crimp).

**Chassis phases 1–5 done (builder, 2026-12-20).** Phase 6 waits for the OnlyScrews order, placed and dispatched (builder, 2026-12-21); the chassis guide marks phases 1–5 done.

**Left motor has to come out to be plugged in (builder, 2026-12-23).** With the motor screwed in, its 6-way socket is too awkward to reach, so the cable (already soldered to board L) goes on with the motor loose, and the motor is refitted after. Do it **before the axle stub goes in**: with the bearings and stub fitted, the two face screws can't be reached. Order (the encoder splice is no longer first, see the length check below): take out the two M3×6 face screws, slide the motor inboard and lift it; push the plug fully home; one spin both ways and an encoder check; then refit with the boss seated in the plate hole, fresh Loctite 222 and both face screws snug (no alignment plug: its bore was too tight and it has been optional since 2026-12-18; the check is the wheel spinning freely at 0.19 A or less). Any later unplugging of this motor means the same job. CAD check (2026-12-23): with the plug on, the motor doesn't go straight down with the socket facing back; it goes in socket up, drops about 6 mm and rolls to the back, and only if plug and wires stay within 23 mm of the motor axis (25 mm jams). It needn't be lifted out: slid 10 mm inboard and rolled socket up, the plug goes in from above. Right motor: not reported as awkward.

**Encoder wires cut at 110 mm: length check (2026-12-23).** W30/W31 routes in `chassis_harness.py`, plug to plug: left 122.6 mm, right 111.5 mm. So 110 mm alone is 12.6 / 1.5 mm short before any slack, but the GH4 plug comes on its own pre-crimped lead and needs a joint anyway: 110 + 150 mm = 260 mm against 153 / 141 mm (30 mm ends included), or 193 / 181 mm with 40 mm body-lift slack. **Decision: no splice now.** One joint per wire when PCB-10 exists; the ends stay reachable above the deck without touching the motor. For the count test the DevKitC's breadboard sits on the rear deck: about 89 mm of wire is above the deck and the furthest J1 pin is about 45 mm away (estimate). No pin-ended jumpers, and the cable offcuts are spares.

**Driver boards mounted (builder, 2026-12-23).** Both #3297 boards are on the front deck, both motors plugged in, wires tied and ends taped (builder's report; one photo seen before the wires were tidied, none after). The left motor was refitted without the alignment plug. No spin from the chassis: board L's two directions on command and both encoder counts are checked together with `mpy/drive_check.py` when the axle stubs arrive, before the axles go in.

**Motion sensor board identified (photos, 2026-12-23).** GY-521 (printed on the back), chip marked INVENSENSE MPU-6050. Holes on one long edge: VCC, GND, SCL, SDA, XDA, XCL, AD0, INT (the back swaps the XDA/XCL names). Two resistors marked 222 beside GND/SCL, probably the bus pull-ups; onboard regulator beside VCC. Printed axes: X points away from the hole row, Y toward the VCC end. Mounted with the holes to the front, X then points to the robot's back and Y to its right, so nose down should raise X and left side up should lower Y. To confirm on the robot when PCB-10 arrives: the leads are 15 cm halves of the pre-crimped GH wire soldered straight to the sensor (W29, 5 conductors, no splice), so only the no-solder bench test happens before that.

**Motion sensor bench test (2026-12-23).** No solder: 4 jumpers through the holes into the breadboard. Test pins were **SCL 10, SDA 11**, because the wires never made contact at 8/9 (one had been in 10 by mistake); the robot still uses 8/9, and those two pins were not proven with this sensor. Address 0x68, WHO_AM_I 0x68, 584 good reads and 0 failed in 45 s. Flat and still: X +0.02 g, Y 0.00 g, **Z +1.31 g** (steady 1.30 to 1.32; should be 1.00, the ±0.1 g pass limit is missed on Z), gyro about -2/+2/-1 deg/s. Not known yet whether Z is a constant offset or a scale error: the two-edge test failed because a wire slipped (SDA stuck low, all-zero reads). Accepted for soldering, since a steady error can be corrected; repeat the edge and upside-down test once the wires are soldered. The ESP32 enumerated as `/dev/cu.usbmodem101` (its own USB port, not the CH340) and froze once; RST brought it back.

**Floor sensor bench test, on its module (2026-12-24).** VCC 3V3, GND G, AO 5, no solder, `mpy/floor_check.py` `module()`. AO swung over its full range while the builder moved it: lowest 0.11 V, highest 3.16 V, repeatedly, so LED, phototransistor and wiring work. The builder reported all surfaces done but the readings were not matched to surfaces, and a steady 2.7 V at the end was not identified. **Not shown yet:** the dark-floor margin (darkest floor at least 3x the no-floor signal); do it in step C4, with the sensor at its real height.

### Desk test 1: neck, tilt and roll servo on one line, from the Mac (passed 2027-01-02)

Guide: [Three servos, one wire](https://claude.ai/artifact/6ybzm6wnNyj5yQjEVvxyXQ), source `../visuals/three-servos/`. Program: `three_servos.py`. First time the neck servo shared a line with the others, and first time the two head servos ran on a 3.3 V signal.

Mac USB → servo adapter (switch on 3V3, supply on V1/G) → neck servo → small 3-socket board → tilt and roll. Supply 7.00 V, 1.000 A limit; 0.061 A at rest with all three (builder).

- **find:** 1, 2 and 3 answer, nobody else. 7.0 / 6.9 / 7.1 V, 30 / 30 / 32 °C, no error flags.
- **read:** 10,000 reads from each in 12.0 s, 0 failed.
- **move**, one at a time, 18° each way, 30 % torque: 15,247 reads from each, 0 failed. Tilt and roll reached every goal exactly; the neck stopped 7 to 10 counts (under 1°) short, much as it did alone on 20 December. Movement seen by the builder on all three; the neck needed a second run to be seen (six swings each way, 17,752 reads from each, 0 failed).
- **together**, all three in one message, both ways twice: 7,648 reads from each while they ran, 0 failed. 30 / 30 / 33 °C after.

Highest supply current while all three moved: not reported yet.

### Desk test 2: the same three servos from the ESP32, without the adapter (passed 2027-01-02)

Guide: [Servo line on the ESP32](https://claude.ai/artifact/EjWogJ8ofTZxeMg1FFe73k), source `../visuals/servo-line-esp32/`. Programs: `servos.sh`, `mpy/servo_line.py`.

ESP32 on its breadboard, USB from the Mac. 1 kΩ from the data row to 3V3, 100 Ω in the ground wire from the ESP32 to the supply's black clip. Supply 7.00 V, 1.000 A limit, straight into the neck servo's plug.

**One pin is enough.** The wire on pin 11 kept losing contact in the breadboard, so the program sends and hears on **pin 12 alone** (open drain). With the servos off, 5,000 of 5,000 own messages came back right at 1 Mbps; with them on, 300 of 300 at each speed from 1 to 5 Mbps (measured during the fault below).

- **find:** 1, 2 and 3 answer, nobody else. 7.0 / 6.9 / 7.1 V, 26 / 26 / 28 °C, no error flags.
- **read:** 10,000 reads from each in 12.4 s, 0 failed.
- **move**, one at a time, 18° each way, 30 % torque: 12,809 reads from each, 0 failed. Tilt and roll exact, neck 6 to 7 counts short. All three seen moving by the builder.
- **together**, both ways twice: 6,184 reads from each while they ran, 0 failed. 28 / 29 / 31 °C after.

**Fault on the way: about 7 V on the ESP32's data pin.** The servos' black wire went to row D (the 100 Ω) instead of straight to the supply's black clip. Nobody answered, and the pin at its weakest setting could not pull the row under 3.1 V (normal: 0.4 V). The servos' supply came out through their data wire, limited by roughly 200 Ω (estimated from four pull strengths). After the fix the pin measured normal again and all runs above passed on it. The program now checks for this before every run. In the robot a lost servo ground would do the same, at 11.1 V for the neck servo; accepted without extra parts ([04-hand-wired §9](../04-hand-wired/README.md#9-limits-accepted)).

Breadboard: resistor legs are too thin to hold; pressing the ESP32 down and pushing the wires in again brought the contacts back.

Highest supply current while all three moved: not reported yet.

### Head expressions on the loose servos (started 2027-01-02)

Programs: `head.sh`, `mpy/expressions.py`. Wiring and supply of desk test 2 (7.00 V, 1.000 A limit); nothing on the shafts but at most a paper pointer. Pass: each servo reaches at least 80 % of every move, or comes within 1.5°; no lost answer, no servo error. The 80 % is a starting value, not a project limit.

**`show1`, small size, 80 % torque limit: PASS.** 2,298 reads from each servo, 0 failed; no goal late or unsent. Lowest supply 6.7 V (read by the servos). 27 / 27 / 29 °C after.

| Move | Servo | Asked | Reached | Most behind | Hardest push |
|---|---|---|---|---|---|
| sleep | tilt | 0 to +28° | 0.0 to +28.0° | 1° | 6 % |
| wake | tilt | 0 to +28° | 0.0 to +28.0° | 2° | 13 % |
| search | neck | -35 to +35° | -34.6 to +34.6° | 10° | 48 % |
| yes | tilt | -6 to +14° | -6.0 to +14.1° | 4° | 26 % |
| no | neck | -16 to +16° | -15.3 to +15.1° | 14° | 60 % |
| laugh | tilt | -1 to +4° | -1.1 to +4.0° | 2° | 13 % |
| wobble | roll | -8 to +8° | -8.1 to +8.1° | 3° | 18 % |
| stop, half way through a search | neck | -35 to +25° | -34.6 to +24.0° | 10° | 48 % |

**`show2`, small size, 80 % torque limit: PASS.** 2,286 reads from each servo, 0 failed; no goal late or unsent. Lowest supply 6.6 V. 29 / 30 / 32 °C after. First moves with two and three servos at once.

| Move | Servo | Asked | Reached | Most behind | Hardest push |
|---|---|---|---|---|---|
| curious | tilt, roll | -2°, +8° | -2.0°, +8.1° | 0°, 1° | 4 %, 8 % |
| curious yes | tilt | -5 to +10° | -5.0 to +10.0° | 3° | 18 % |
| curious no | neck | -13 to +13° | -12.5 to +12.5° | 9° | 44 % |
| happy | tilt, roll | -6°, +4° | -6.0°, +4.0° | 1°, 0° | 6 %, 7 % |
| angry | tilt | +7° | +7.0° | 1° | 7 % |
| sad | tilt, roll | +16°, +3° | +16.0°, +3.0° | 0°, 0° | 5 %, 4 % |
| startle | tilt, neck, roll | -10°, +5°, +4° | -10.0°, +4.5°, +4.0° | 1°, 2°, 0° | 10 %, 12 %, 7 % |
| confused | tilt, roll | +2°, -5 to +6° | +2.0°, -5.0 to +6.0° | 0°, 1° | 4 %, 14 % |
| love | tilt, roll | -2°, +5° | -2.0°, +5.0° | 0°, 0° | 4 %, 6 % |

**`show1 full`, big versions, 100 % torque limit: PASS.** 1,894 reads from each servo, 0 failed; no goal late or unsent. Lowest supply 6.6 V. 29 / 30 / 32 °C after.

| Move | Servo | Asked | Reached | Most behind | Hardest push |
|---|---|---|---|---|---|
| sleep | tilt, roll | +35°, +4° | +35.0°, +4.0° | 1°, 0° | 8 %, 5 % |
| wake | tilt, roll | +35 to -3°, +4 to 0° | +35.0 to -3.1°, +4.0 to 0.0° | 4°, 0° | 22 %, 6 % |
| search | neck | -50 to +50° | -49.6 to +49.5° | 11° | 52 % |
| yes | tilt | -8 to +18° | -8.1 to +18.0° | 6° | 42 % |
| no | neck | -22 to +22° | -21.2 to +21.1° | 23° | 86 % |
| laugh | tilt | -2 to +6° | -2.1 to +6.1° | 2° | 16 % |
| wobble | roll | -12 to +12° | -12.1 to +12.1° | 4° | 27 % |
| stop, half way through a search | neck | -50 to +5° | -49.6 to +4.0° | 10° | 46 % |

**`show2 full`, big versions, 100 % torque limit: PASS.** 2,272 reads from each servo, 0 failed; 1 goal late, none unsent. Lowest supply 6.5 V. 29 / 30 / 32 °C after.

| Move | Servo | Asked | Reached | Most behind | Hardest push |
|---|---|---|---|---|---|
| curious | tilt, roll | -4°, +12° | -4.0°, +12.1° | 0°, 1° | 5 %, 14 % |
| curious yes | tilt | -7 to +12° | -7.0 to +12.1° | 5° | 29 % |
| curious no | neck | -18 to +18° | -17.2 to +17.1° | 16° | 66 % |
| happy | tilt, roll | -10°, -3 to +6° | -10.0°, -3.1 to +6.0° | 2°, 2° | 11 %, 16 % |
| angry | tilt, neck | +10°, +6° | +10.0°, +5.5° | 2°, 3° | 13 %, 17 % |
| sad | tilt, roll | +22°, +4° | +22.0°, +4.0° | 1°, 0° | 5 %, 4 % |
| startle | tilt, neck, roll | -15°, +8°, +6° | -15.1°, +7.3°, +6.1° | 3°, 3°, 1° | 19 %, 20 %, 10 % |
| confused | tilt, roll | +3°, -7 to +8° | +3.0°, -7.0 to +8.1° | 0°, 2° | 5 %, 13 % |
| love | tilt, roll | -3°, +8° | -3.0°, +8.0° | 0°, 1° | 4 %, 7 % |

- **Neck:** it stops about 0.5° short of wherever it is sent, in both directions. Small moves lose the most: 4 of 5° in the startle.
- **No load:** nothing was on the shafts. These are the numbers to compare with once the head is on (B1).
- **Delay (`E`, degrees behind divided by the move's top speed):** tilt and roll about 0.03 s, neck about 0.06 s. In moves with several servos the neck trails; corrections below.
- **Neck torque limit (`E`):** the limit also limits speed. The big "no" (354°/s) took 86 % at 7 V, so about 54 % at 11.1 V. Scaled from 106 rpm at 12 V, the small "no" (236°/s) needs about 40 % at 11.1 V and the small search (164°/s) about 28 %, without the head's weight. The 20 % of [FW-S7](../04-software/firmware-requirements.md#2-servos-c3-on-its-own-servo-line) allows about 118°/s.
- **Not shown by this test:** play in gears and joints (B4), the head's weight (B1, B2), which way each servo turns its axis.
- **Not reported yet:** whether the movement looked smooth, and the highest supply current.

**First correction of the neck's delay: FAIL.** Each goal was sent ahead by speed times delay, and the neck aimed 0.5° further the way it was going. `no startle softyes softno full`: 778 reads from each servo, 0 failed; lowest supply 6.6 V; 29 / 30 / 32 °C.

| Move | Servo | Asked | Reached | Most behind | Hardest push |
|---|---|---|---|---|---|
| no | neck | -22 to +22° | **-28.9 to +29.8°** | 37° | 100 % |
| soft no | neck | -15 to +12° | **-18.4 to +15.9°** | 4° | 66 % |
| startle | tilt, neck, roll | -15°, +8°, +6° | -15.4°, +9.0°, +6.2° | 1°, 1°, 0° | 32 %, 26 %, 13 % |
| soft yes | tilt | -5 to +12° | -5.5 to +12.4° | 1° | 32 % |

- **Why:** the servos repeat their goals late but at nearly full size (a plain delay). Aiming ahead by speed makes the goals themselves larger, and the neck followed them. The first runs already showed it: 23° behind, yet 21 of 22° reached. A simulated servo with a plain delay reproduces both the runs without correction and this one.

**Second correction: PASS.** Tilt and roll wait 30 ms, so all three play equally late (`WAIT` in `mpy/expressions.py`); the neck still aims 0.5° further (`STICK`). Same command, 778 reads from each servo, 0 failed; no goal late or unsent; lowest supply 6.6 V; 29 / 30 / 32 °C. The program now finds each servo's delay itself, in steps of 10 ms.

| Move | Servo | Asked | Reached | Delay | Largest error apart from the delay | Hardest push |
|---|---|---|---|---|---|---|
| no | neck | -22 to +22° | -21.7 to +21.5° | 80 ms | 4.4° | 87 % |
| startle | tilt | -15° | -15.1° | 60 ms | 0.5° | 18 % |
| startle | neck | +8° | +8.0° | 50 ms | 0.3° | 20 % |
| startle | roll | +6° | +6.1° | 50 ms | 0.2° | 9 % |
| soft yes | tilt | -5 to +12° | -5.1 to +12.0° | 60 ms | 0.7° | 24 % |
| soft no | neck | -15 to +12° | -14.9 to +11.8° | 60 ms | 1.5° | 52 % |

- In the startle all three are within 10 ms of each other, and the neck's half degree is gone.
- In the big "no" the neck is later still: at 7 V it runs close to its top speed there. To see at 11.1 V.
- `WAIT` and `STICK` hold for 7 V and bare shafts only. Measure both again with the head on.
