# Tests still to run on the robot

The one list of formal tests. Results go in the [bench log](README.md), then the State column here.

- The pass limits are the original ones, from the [plan of November](../../../archive/build-records/simplification-plan.md#412-tests), the [servo protocol](../../../archive/build-records/head/feetech-bench-protocol.md) and the [head cable plan](../../../archive/build-records/head/head-umbilical-plan.md#35-camera-and-its-link). On 2026-12-31 only the part names, voltages and dropped parts were brought up to date (D-108, D-132, D-155 to D-158).
- **The chassis comes first** and has its own short pass list: [chassis-todo.md](../01-chassis/v1/chassis-todo.md#chassis-complete-when).
- **Desk tests of the wiring that replaced the boards** (servo line, freeze test, Pi link, camera ribbon) are in [04-hand-wired §7](../04-hand-wired/README.md#7-tests-in-this-order). They come before everything below.
- **There is no oscilloscope** on the [tool list](../home-build-audit.md#1-tools). Tests marked *scope* need one borrowed.

## Before the neck and body are loaded

| Test | Do | Pass | State |
|---|---|---|---|
| Neck shelf and cable saddle (D-107) | On the printed body frame, at its normal mounts: push and pull the shelf with 100 N (about 10 kg) in the plug directions, then pull a dummy bundle on the saddle with 100 N. 10 s each | No crack, no opening layers, no lasting bend | Not run |

## First power-up

| ID | Test | Pass | State |
|---|---|---|---|
| N1 | **Power switch.** On and off from the red button; off from the Pi's OFF pulse. Then 30 minutes of normal use with the body closed, and feel or measure the switch board | Switches every time; board under 70 °C. The 10 A and 16 A pulse tests are no longer required ([D-108](../decisions.md#d-108)) | Not run |
| N7 | **Start together.** On from off, 20 times | Pi, ESP32 and display start cleanly every time | Not run |
| N12 | **Voltage at the Pi**, battery at 6.0 V and at 8.4 V, through boot and a CPU stress run with camera and fan on | (a) 4.90 V or more at the regulator with no load. (b) 4.80 V or more at the Pi, no dip below. (c) `vcgencmd get_throttled` shows nothing. If it fails: a regulator of 3 A or more that can be set to 5.1–5.2 V | (a) passed 2026-12-15: 5.00–5.05 V. Rest not run |
| N2 | **Head and shared 5 V regulators**, battery at 6.0 V and 8.4 V, on their real wires | (b) Both head servos stalled at once with their torque limits set: 5.23 V or more at the servos, no thermal cut-out. (c) ESP32, amplifier and display started together, then full volume: 4.75 V or more at each. If (b) fails: a part rated 3 A or more at 6 V in, or one regulator per servo, by decision | Not run |
| N3 | **Yaw regulator**, battery at 6.0 V and 8.4 V | (a) Ten minutes of back-and-forth: 11.1 V ± 4 %, no thermal cut-out. (b) Stall and a hard stop at full speed: under 12.6 V at the servo at every instant (*scope*) | Not run |
| N8 | **ESP32 supply and back-feed** | (a) Battery at 6.0 V, everything running: 4.5 V or more on its 5 V pin. (b) Robot off, USB plugged into the ESP32: the switched supply and the shared 5 V stay at 0 V | Not run |
| N4 | **Motor supply spikes** (*scope*). Both motors let go at the current limit | Under 11.8 V at both driver boards | Not run |

## Sound, sensors, camera

| ID | Test | Pass | State |
|---|---|---|---|
| N9 | Speaker plays while all four microphones record | Tap each mic: it shows in its own channel | Not run |
| N11 | Clap from known directions, mics in the shell | The delays between the four channels agree with the direction | Not run |
| AR-61 to 63 | Noise at the mics with the Pi cooler, the head and neck servos, and the drive motors running | Measured, no set limit ([RP-05](../../02-prototypes/RP-05-interaction/gates.md)). Sound heard while driving is marked unreliable, not trusted | Not run |
| N10 | Motion sensor on its real pins (GPIO8, GPIO9) | Found at 0x68, live readings | Bench 2026-12-23: passed on pins 10 and 11; up/down reads 1.31 g, to be corrected in software |
| C1 | Camera on the robot | Found with no extra set-up; autofocus, lens lock and HDR respond | Not run (C0 is desk test 5) |
| C2 | Sharpness at 0.6, 0.9 and 1.2 m, also 0.3, 1, 2 and 3 m | No visible loss against the camera on its own short cable | Not run |
| C3 | Face found at 0.6, 0.9 and 1.2 m, also 1, 2 and 3 m | The pass rate set for following ([RP-07](../../02-prototypes/RP-07-following/README.md)) | Not run |
| C4 | Video while the head moves through its whole range | No more bad or lost frames than on the short cable | Not run |

If the camera link fails, only the link changes: the ways out are at the end of [04-hand-wired §7](../04-hand-wired/README.md#7-tests-in-this-order).

## Battery and balance

| ID | Test | Pass | State |
|---|---|---|---|
| N5 | Charging | Replaced by the [battery guide](https://claude.ai/artifact/S5SxjYwu9TENKFtit7YoHK), steps B and C ([D-156](../decisions.md#d-156)) | Waits for the holder |
| N6 | **Low battery.** Run the battery down in normal use | Motion stops at the set voltage under load, then the Pi shuts down, all before the protection board cuts. No blackout, no restart by itself. Repeat with the highest measured load near that voltage | Not run |
| Tip test | The finished robot, weighed, with the head in its worst position ([D-158](../decisions.md#d-158)) | The front stays down when it starts off at 1.58 m/s². If it lifts: stick-on wheel weights (CH-013), then again. Until it passes, firmware keeps to 1.2 m/s² (FW-B5) | Not run |

## Head and neck servos

Head servos on 6.3 V, neck servo on 11.1 V. Needs the head's final printed parts, except where noted.

| ID | Test | Pass | State |
|---|---|---|---|
| B1 | Loaded motion: every move of the [storyboard](../03-head/v1/feetech-motion-storyboard.md), at the lowest (5.23 V) and highest voltage measured at the servo | No skip, reset, hit stop or lost goal | Not run |
| B2 | Speed against load, warm and cold, at the torque limit really used | More than every move needs, with the project's margin | Not run |
| B3 | Heat: the busiest minute over and over, head closed, until the temperature levels off | No thermal cut-out, no lost position | Not run |
| B4 | Play: push both ways at the servo and at each head axis. The neck with its final gears and spring | Under 0.5° in all. Neck servo worse than that: the STS3250 is the fallback ([D-047](../decisions.md#d-047)) | Not run |
| B5 | Faults on the servo line (*scope*): one stalled, both head servos loaded, neck loaded, missing reply, doubled ID, stuck line, no commands, power cycled, neck braking from full speed | Servos hold or stop as [FW-S4](../04-software/firmware-requirements.md#2-servos-c3-on-its-own-servo-line) says; no 11.1 V on the data line; nothing powered backwards. The torque and current limits come from these traces | Signal levels passed 2026-12-20: 3.3 V, 11,000 reads, none failed. Rest not run |
| B6 | Every authored scene, and the startle on all three axes at once | No missed deadline. Log the battery use | Not run |
