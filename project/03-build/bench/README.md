# Bench: one part at a time

Unit tests for single parts on the bench, run as lessons with the builder before any integration test (N1–N12, Feetech B1–B6). They are not prototype runs: none of these results scores a gate, so they carry no run ID (`01-system/run-record-convention.md`). Readings are logged here; facts the design needs go to the BOM row, the decision and the owning plan.

Tools in this folder:
- `feetech_check.py`: talks to one Feetech bus servo through the FE-URT-1 (scan, info, watch, move, setid). Set up once with `uv venv .venv && uv pip install --python .venv feetech-servo-sdk pyserial`.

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
