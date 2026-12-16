# Bench: one part at a time

Unit tests for single parts on the bench, run as lessons with the builder before any integration test (N1–N12, Feetech B1–B6). They are not prototype runs: none of these results scores a gate, so they carry no run ID (`01-system/run-record-convention.md`). Readings are logged here; facts the design needs go to the BOM row, the decision and the owning plan.

Tools in this folder:
- `feetech_check.py`: talks to one Feetech bus servo through the FE-URT-1 (scan, info, watch, move, setid). Set up once with `uv venv .venv && uv pip install --python .venv feetech-servo-sdk pyserial`.
- `mpy/`: MicroPython test programs for the ESP32-S3 DevKitC (Lesson 4). `board_check.py` prints the chip, flash and RAM and cycles the RGB LED; `encoder.py` runs the Lesson 4 encoder tests on GPIO15/16 (`handturn`, `turns`, `run`); `mpu6050.py` reads the base IMU on the D-126 pins (SCL GPIO8, SDA GPIO9, 100 kHz). Tools: `uv pip install --python .venv esptool mpremote`. Firmware: MicroPython 1.29.0 `ESP32_GENERIC_S3-SPIRAM_OCT-20260824-v1.29.0.bin` from micropython.org/download/ESP32_GENERIC_S3 (SHA-256 ab24eadf…1bd176), saved in `firmware/` (gitignored) and flashed at offset 0. It is a test firmware only; the robot's own firmware replaces it.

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

**Motor photos (step B1, 2026-12-16).** Label "GA25…, DC: 6V 2…" (the 6 V 230 rpm variant). At the rear, a round blue encoder board marked `A370`: one Hall sensor visible (H1; a second may sit under the magnet disc), R1, C1–C3, the motor's own terminals soldered to pads marked + and −, and a white 6-pin header on the board's edge. The cable is separate: a white 6-way plug with the wires in pin order red, black, yellow, green, blue, white. A second photo shows the board's own labels beside the header, in pin order: **+, −, VCC, GND, OUT1, OUT2**. So the motor is on the two pins at one end and the encoder's outputs on the two at the other end. This is not the common JGA25-370 order (motor, GND, A, B, VCC, motor) that the guide's 3D pictures drew. With the cable plugged into motor L, the red wire sits at **OUT2** (builder; first reported as "+", corrected the same day), so: **white motor +, blue motor −, green encoder VCC, yellow GND, black OUT1 (A), red OUT2 (B)**. Red and black are encoder signals on this motor, not power. The meter test (B2) is to confirm white–blue as the motor pair. The guide's pictures and step text (B2, B3, C1, D1) follow this order. Still to report: the far end of the cable, its length, and which way the plug points relative to the gearbox face holes (motor sheet row B6).

**Motor L winding (step B2, 2026-12-16).** Meter on Ω at the cable's far end: white to blue **3.4 Ω**; every other pair OL. So white–blue is the motor pair, confirming the order read from the board labels. Stall estimate from the winding alone: 6.0 V / 3.4 Ω ≈ **1.8 A** (1.6 A at 5.3 V), the 1.8 A that D-003 estimated from the family data. The probe leads add a little to the reading, so the true stall current is, if anything, slightly higher; the brief current-limited stall stays deferred with the brake rig.

**Encoder on 3.3 V (step C2, 2026-12-16).** Wired green → 3V3, yellow → G, black → GPIO15, red → GPIO16. The output shaft is too stiff to turn through the ~26:1 gearbox, so the test spins the magnet disc at the back of the motor by fingertip instead (`encoder.handturn()` now waits on a live LED and swaps the inputs between pulled up and pulled down every 0.5 s). The DevKitC only made contact while pressed into the breadboard. Run 3: pulled up, A and B switched 300–1,200 times per half-second window for about 3.5 s; every pulled-down window read 0 edges, including the two with switching on both sides. So the encoder pulls its outputs low at 3.3 V but was never seen driving them high: open-collector, so R24–R27 (10 k) would be needed. Not yet decided: A and B counts were uneven (767/295, 428/76), which clean quadrature would not give, so the contact was still chattering. Builder stopped the encoder tests here (the breadboard contact made them impractical). **Decision: fit R24–R27** (PCB-10 README, bench step 10): the evidence says open-collector, and 10 k pull-ups to 3V3 are harmless if it is not. Counts per output turn (C3) and encoder speed (D) move to robot bring-up, with the DevKitC socketed on PCB-10; the 5 V encoder-supply fallback is noted there. The motor runs continue on current only.

**No-load runs (part D, 2026-12-16).** Korad at a 0.50 A limit, clips on white and blue only, ESP32 unplugged. Motor L at 6.0 V: **0.14 A** (0.139–0.14), shaft spinning freely; clips swapped: turns the other way, **0.14 A**. At 5.3 V: about 0.14 A ("same result"). Motor R: builder reports the same results (winding white–blue and the 6.0 V current, about 3.4 Ω and 0.14 A). Equal current both ways means the gearboxes run evenly. Which shaft direction white-positive gives was not written down; firmware sets each side's sign at bring-up anyway. No-load rpm and counts per turn wait for bring-up on PCB-10.
