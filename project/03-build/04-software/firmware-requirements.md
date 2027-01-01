# Firmware requirements

| Field | Value |
|---|---|
| Status | **Requirements, 2026-12-31.** No firmware written. Rewritten for [D-157](../decisions.md#d-157): no custom boards, so **one ESP32 runs wheels, sensors and head servos** |
| Why | [D-093](../decisions.md#d-093) moved protection jobs from hardware into firmware; D-157 moved the watchdog there too |
| Controllers | **C0** Raspberry Pi 5 (body); **C3** ESP32-S3 DevKitC on the dot board. There is no C2 (head controller). Pin map: [04-hand-wired §2](../04-hand-wired/README.md#2-controller-dot-board-was-pcb-10) |
| Tests | N, B and C numbers: [bench/register.md](../bench/register.md). Other codes: [codes.md](../codes.md) |

## 1. Power and battery (C0)

| ID | Requirement | Source | Proved by |
|---|---|---|---|
| FW-P1 | **C3** reads battery voltage on GPIO10 (quarter divider: 8.4 V reads 2.1 V; calibrate against a meter) and sends it to C0. Use the voltage **under load**, averaged over about 1 s. Current is not measured | D-157 | N6 |
| FW-P2 | **Low-battery stop:** at 6.0 V under load (threshold to re-register after N6), C3 stops all motion and turns servo torque off by itself, and tells C0 | RP-02 §8.1 soft-critical, D-093, D-157 | N6 |
| FW-P3 | **Low-battery shutdown:** after FW-P2, shut the Pi down cleanly, then turn M1 off (FW-P5) before the TIFPS0629 under-voltage trip. Filter for load peaks: a coincident stall can pull each cell about 0.35 V below its resting voltage (cell resistance only), so no shutdown on a single sample | D-096 duration screen | N6 with a peak-load pulse at the 6.0 V point |
| FW-P4 | **Power button:** goes straight to the power switch. A press cuts power at once; the Pi cannot see it. The normal way off is a shutdown command on the Pi, followed by FW-P5 | D-157 | N1(a) |
| FW-P5 | **Power off:** at the end of shutdown, pulse M1's OFF input (> 1 V) from GPIO13 (pin 33) through 1 kΩ; never drive M1 ON. Candidate: `dtoverlay=gpio-poweroff,gpiopin=13,...`, which must assert only at the end of shutdown | D-094 M1, D-157 | N1(a) |
| FW-P6 | Leave the Pi in its non-PD 5 V / 3 A mode: do **not** set `PSU_MAX_CURRENT` or `usb_max_current_enable`. USB peripherals stay within 600 mA | D-094 M4, Raspberry Pi RP-009856 | N12 |
| FW-P7 | Log `vcgencmd get_throttled` at boot and during operation; report any under-voltage flag | D-094 M4 | N12(c) |
| FW-P8 | No sequencing logic: every rail comes up together. Each controller must tolerate the others starting in any order | D-093 | N7 |
| FW-P9 | Charging happens only in `OFF`. Firmware cannot see the charger; the operating rule is in the user notes | D-093 | N5 |

**To check on the real Pi image:** the `gpio-poweroff` overlay's name and parameters, and that GPIO13 stays low through cold boot, warm reboot and halt with M1 connected. Do not replace it with a pulse sent before the shutdown has finished.

## 2. Servos (C3, on its own servo line)

| ID | Requirement | Source | Proved by |
|---|---|---|---|
| FW-S0 | **Servo line on one wire:** UART at 1 Mbps, send on GPIO11 as an **open-drain** pin, hear on GPIO12, 1 kΩ to 3.3 V. C3 hears its own message first: check it and throw it away, then read the servo's answer. Fallback 250 kbps, or a 74HC125 with a direction pin | D-157 | 04-hand-wired test 2 |
| FW-S1 | **Current cap from the first instant:** set each Feetech servo's **max-torque (torque-limit) register**, which limits PWM duty and so caps stall current immediately. Candidates: about 1.0 A per head servo and about 1.5 A for yaw; final values from measured current waveforms | D-096 duration screen | N2(b), N3 with current waveforms |
| FW-S2 | Also set protection current and protection time as a backstop. Protection current alone trips only after its time, so it cannot cap the first pulse | D-096 review | N2(b) |
| FW-S3 | Confirm the yaw torque margin at the chosen torque limit with a measured torque-speed check before accepting it (the 1.6× figure is an estimate) | D-096 review | N3 |
| FW-S4 | Store angle limits and torque limits **in the servos**, so they hold through a C3 restart. No new goal until C3 has read the real position. If C0 goes quiet for 200 ms, hold position | D-093, D-157 | 04-hand-wired test 3 |
| FW-S5 | Read each servo's load, temperature and status regularly; stop and report a servo in overload | D-093 | N2(b) |
| FW-S6 | The yaw rail is 11.1 V: no firmware step may assume 12 V (speed and torque tables) | D-093 Q8 | N3 |
| FW-S7 | **Yaw torque with the pinion fitted:** start at a 20 % torque limit or less (the Lesson 6 setting) and don't raise it to FW-S1's 1.5 A candidate, about 1.2 N·m, until the gears are proven. The printed teeth and the aluminium half are sized for 0.30 N·m. The register limits PWM, so it also slows the servo: calibrate it. **Open conflict (2027-01-02, `E`):** 20 % allows about 118°/s at 11.1 V, but the small "no" needs 236 and the small search 164 ([log](../bench/README.md#head-expressions-on-the-loose-servos-started-2027-01-02)). Slow those moves, or prove the gears for more | D-048, D-152 | B4, N3 |
| FW-S8 | **Neck acceleration while tracking:** cap it near 1,000°/s² (servo register 41 at about 115). The spring that keeps the neck gears meshed is a light one, and harder starts would open the gap | D-127 | B4 |
| FW-S9 | **Head expressions:** C0 sends only the name and the size; C3 knows angles and times and plays them, a new goal for all three servos 100 times a second. The quicker servos wait for the slowest, so all move together; eyes and sound start that much later too. A stop glides to rest. Bench version: `bench/mpy/expressions.py` | [Storyboard](../../02-prototypes/RP-01-head/storyboard.md), D-157 | Without weight passed 2027-01-02 ([log](../bench/README.md#head-expressions-on-the-loose-servos-started-2027-01-02)); B1, B6 |

## 3. Base (C3)

| ID | Requirement | Source | Proved by |
|---|---|---|---|
| FW-B1 | **Watchdog:** the ESP32's own, set to 50 ms and to restart the chip, fed only by the wheel control loop. After any restart GPIO21 (motor sleep) stays low until the program has set all four IN pins low. If C0 goes quiet for 200 ms, stop the wheels | D-157 | 04-hand-wired test 3: freeze the program on purpose; both motors off within 0.1 s |
| FW-B2 | **Floor sensor light:** on when GPIO4 is **high** (the bench program `floor_check.bare()` is the other way round) | D-157 | Floor test on the robot |
| FW-B3 | Keep the D-038 speed clamp (`6.0 V / V_bus` duty limit) and the latching fault on `FLT`; `V_bus` comes from FW-P1 | power-boards §2.4 | N4 |
| FW-B4 | Read the MPU-6050 over I²C (GPIO8 SCL, GPIO9 SDA, 100 kHz, address 0x68); check WHO_AM_I. Correct its up/down reading (1.31 g measured) | D-126 | N10 |
| FW-B5 | **No balance weight fitted (CH-013: stick-on weights only after a failed tip test, D-158; builder 2026-12-28):** cap acceleration and braking at about 1.2 m/s² until the whole robot passes a tip test. Estimated tipping limit without weight 1.47 m/s² (`E`, D-158) | D-152, D-158, BOM CH-013 | Tip test |
| FW-B6 | **Reading the floor sensor:** read GPIO5 with the light off, switch it on, wait 300 µs, read again, switch it off. Signal = off minus on, 500 times a second or faster. **No floor** when the signal is under half of the darkest floor's signal three times running: stop. Also stop when the "off" reading is under 2.5 V (strong sunlight or a short), or when a known floor gives no signal at start-up. A pulled wire reads as no floor | D-016, D-150, D-157 | [Chassis task 4](../01-chassis/v1/chassis-todo.md#4-floor-sensor-tcrt5000) |
| FW-B7 | **Reading the nose** (starting values, as in `bench/mpy/nose.py`). The touch chip is left out for now (2026-12-31): use distance only, and don't treat pin 2 as a pulled wire. Once it's fitted: take the touch chip's rest value once, with nothing touching it, and store it. A press starts 0.18 V above rest and ends below 0.10 V above it; under 0.15 V in all means a pulled wire. Distance: stop under 20 cm, go again past 30, slow under 40 | D-013, D-154 | [Chassis tasks 5 and 7](../01-chassis/v1/chassis-todo.md#5-front-distance-sensor-sharp-gp2y0a21) |

## 3a. Display (C3 to display)

| ID | Requirement | Source | Proved by |
|---|---|---|---|
| FW-D1 | Send face and status messages one way at 115,200 baud from GPIO17 through the MAX485; the display never answers. Repeat the full state at least twice a second, so a lost message heals itself | D-157 | Desk test with the display |
| FW-D2 | Show low battery, a stopped robot and a lost Pi link on the screen; the crown LED is optional (display GPIO6) | D-157 | – |

## 3b. Link to the Pi (C3 and C0)

| ID | Requirement | Source | Proved by |
|---|---|---|---|
| FW-L1 | Plain 3.3 V serial at 921,600 baud, Pi GPIO4/5, C3 GPIO13/14. **Every message carries a length, a counter and a CRC; drop bad ones and count them** | D-157 | 04-hand-wired test 4 |

## 4. Audio (C0)

| ID | Requirement | Source | Proved by |
|---|---|---|---|
| FW-A1 | **Custom device-tree overlay:** an I²S0 pin group of GPIO 18–22 only (keep GPIO23 `AMP_SD` out of it), one clock, four capture channels on SDI0 (front pair) and SDI1 (rear pair), playback on SDO0. Start from the HiFiBerry DAC8x/ADC8x overlay and `rpi-simple-soundcard` path (Raspberry Pi RP-009699), which muxes GPIO 18–27 and so cannot be used as is | D-093 Q6, 04-hand-wired §4 | N9 |
| FW-A2 | Drive GPIO23 `AMP_SD` to mute the amp when no audio plays | D-067 CR-01 | N9 |
| FW-A3 | Prove four-channel capture on loose breakouts before the shell bosses are printed. Fallback: the front pair alone on SDI0 with a stock two-channel path | D-093 R8 | N9, N11 |

## 5. Not firmware's job any more

The permit chain, `SYSTEM_ARM`, `PERMIT_OK`, `ARM_REQ`, `ENERGY_OK`, `CHARGE_ABSENT`, `SEQ_EN`, the power-good lines (`PG_*`), `HEAD_OC` and `HEAD_PGOOD`, the charger's I²C (BQ25798) and the STUSB4500 NVM image. All of these were removed by D-093. The TPS3436 watchdog, `MCU_RDY`, `MOTOR_PRESENT`, the INA226, the fan switch and the button sense went with D-157.
