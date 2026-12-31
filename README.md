# Makad / M4K4-D

> **Overview**, brought up to date **31 December 2026**. How far the build is: [03-build](project/03-build/README.md). What to do next: [TODO](project/03-build/TODO.md).
>
> Foundation approved: **14 August 2026** · V1 was due **5 December 2026**; that date has passed and no new one is set.

**Makad**, technical designation **M4K4-D** and commonly shortened to **M4**, is a personal droid. M4 is intended to occupy the kind of companion role R2-D2 occupied for Luke Skywalker: recognizable, attentive, expressive, and full of character.

The central V1 priority is simple:

> **M4 should feel alive.**

Makad's defining advantage is expressiveness. That expression comes from what M4 understands, sees, and hears, and from how convincingly its display, status light, astromech audio, head, wheeled base, and timing communicate one intent.

## Authority

- [`project/00-foundation`](project/00-foundation/) is the product-intent authority.
- [`project/03-build`](project/03-build/README.md) governs every engineering decision, part selection, BOM change and CAD edit from 2026-09-28. Its ledger is [`decisions.md`](project/03-build/decisions.md) and its parts register is [`BOM.csv`](project/03-build/BOM.csv).
- [`project/01-system`](project/01-system/) and [`project/02-prototypes`](project/02-prototypes/) are read-only engineering reference. Where they disagree with `03-build`, `03-build` wins.

[`MEMORY.md`](MEMORY.md) is a short chronological log of the project's turning points.

## Current design

M4 is a battery-powered floor droid with a three-axis head, an animated face, body-mounted hearing and speech, and a two-wheel base. The head carries the display and the camera, and room for one small light beside it. The body carries the neck drive, four microphones, the speaker, the Pi, the ESP32 and the bought power modules; the chassis carries the battery, the drive and the floor and nose sensors. Floor mode is primary; tabletop mode inhibits locomotion by default.

Drive geometry is Ø84 mm wheels on a ~170 mm track with a front ball caster and a mandatory rear anti-tip keel ([dimensional baseline](project/01-system/dimensional-baseline.md) v1.15). The whole robot is modelled in [`project/03-build/final/v1`](project/03-build/final/v1/README.md); subsystem CAD lives in [01-chassis](project/03-build/01-chassis/), [02-body](project/03-build/02-body/) and [03-head](project/03-build/03-head/).

### Selected components

Whether a part is here yet: the `have` column of the [parts list](project/03-build/BOM.csv). What the short codes mean: [codes.md](project/03-build/codes.md).

| Item | Selection | Record |
|---|---|---|
| Face display | Waveshare ESP32-S3-LCD-4.3, **no-touch, SKU 30493**: 800×480 IPS with on-board ESP32-S3/LVGL renderer | [display study](project/01-system/display-candidate-study.md) |
| Head camera | Raspberry Pi Camera Module 3 **Standard**, **SC0872**; a flat ribbon up through the neck, on trial until its desk test | [D-118](project/03-build/decisions.md#d-118), [D-158](project/03-build/decisions.md#d-158) |
| Main compute (C0) | **Raspberry Pi 5, 2 GB** with the official Active Cooler; jumper wires on its pins | [D-048](project/03-build/decisions.md#d-048), [D-157](project/03-build/decisions.md#d-157) |
| Head motion controller | None: the base controller drives the head servos too | [D-157](project/03-build/decisions.md#d-157) |
| Controller (C3) | Espressif **ESP32-S3-DevKitC-1 v1.1** on a plain dot board: wheels, sensors and head servos | [04-hand-wired](project/03-build/04-hand-wired/README.md) |
| Head actuators | Yaw: **Waveshare ST3215-HS** at 11.1 V. Pitch and roll: **Feetech STS3045M** at 6.3 V. All three have run on the bench | [D-046](project/03-build/decisions.md#d-046)–[D-049](project/03-build/decisions.md#d-049) |
| Drive | **ThinkRobotics MOT3001-6V230RPM** encoder gearmotors, two DRV8833 boards, printed PETG/TPU wheels, Pololu #2691 ball caster. On the robot | [D-003](project/03-build/decisions.md#d-003) |
| Battery | **Two Samsung INR18650-25R cells** (7.2 V, 18 Wh), unwelded in a bought holder, with a bought protection board; charged outside the robot (ISDT PD60). Balance weight only if the tip test asks for it | [D-155](project/03-build/decisions.md#d-155), [D-156](project/03-build/decisions.md#d-156), [D-158](project/03-build/decisions.md#d-158) |
| Power | Pololu #2813 power switch; S18V20ALV at 6.3 V for the head servos, U3V70A at 11.1 V for the neck servo; two S13V30F5 for 5 V | [D-094](project/03-build/decisions.md#d-094), [D-132](project/03-build/decisions.md#d-132) |
| Sound and motion sensor | Visaton K 50 WP speaker, MAX98357A amplifier, 4 × INMP441 microphones; MPU-6050 motion sensor | [D-094](project/03-build/decisions.md#d-094), [D-126](project/03-build/decisions.md#d-126) |
| Control split | C0 owns semantic behaviour; D1 renders eyes; C3 owns wheels, head servos and local hazards (no C2 since [D-157](project/03-build/decisions.md#d-157)). The Pi link is plain serial with a CRC on every message; the display gets RS-485 from C3 | [control topology](project/01-system/control-topology-options.md) |

`visuals/` are provisional references; several show superseded details (mouths, ear microphones, yoke-mounted ears).

## Documents

### Product intent: authoritative

- [Vision](project/00-foundation/vision.md)
- [V1 scope](project/00-foundation/v1-scope.md)
- [Constraints](project/00-foundation/constraints.md)
- [Success criteria](project/00-foundation/success-criteria.md)
- [Core interaction scenarios](project/00-foundation/core-interaction-scenarios.md)

### Build: governing

- [03-build](project/03-build/README.md): where the robot stands, and which file answers which question
- [To-do](project/03-build/TODO.md), [chassis to-do](project/03-build/01-chassis/v1/chassis-todo.md), [tests left](project/03-build/bench/register.md)
- [Decisions](project/03-build/decisions.md), [parts list](project/03-build/BOM.csv), [what the codes mean](project/03-build/codes.md)
- [Wiring by hand](project/03-build/04-hand-wired/README.md), [every wire](project/03-build/05-harness/README.md)
- [The whole robot in 3D](project/03-build/final/v1/README.md) and its [print guide](project/03-build/final/v1/printguide.md)
- [Printing and machining](project/04-print/README.md)

### Engineering reference (read-only)

- [Dimensional and packaging baseline](project/01-system/dimensional-baseline.md)
- Ledgers: [mass/envelope](project/01-system/mass-envelope-ledger.md), [power/energy/thermal](project/01-system/power-energy-ledger.md), [candidate sourcing](project/01-system/candidate-sourcing-matrix.md)
- Studies: [control topology](project/01-system/control-topology-options.md), [display](project/01-system/display-candidate-study.md), [camera](project/01-system/camera-candidate-study.md), [head harness](project/01-system/head-harness-routing-study.md), [timebase](project/01-system/timebase.md)
- [System design brief](project/01-system/system-design-brief.md), [risk-prototype plan](project/01-system/risk-prototype-plan.md), [workbench](project/01-system/workbench.md), [run-record convention](project/01-system/run-record-convention.md)
- Risk prototypes: [head](project/02-prototypes/RP-01-head/), [electrical](project/02-prototypes/RP-02-electrical/README.md), [locomotion](project/02-prototypes/RP-03-locomotion/README.md), [coordination](project/02-prototypes/RP-04-coordination/README.md), [interaction](project/02-prototypes/RP-05-interaction/README.md), [CAD layouts](project/02-prototypes/RP-06-cad/README.md), [following](project/02-prototypes/RP-07-following/README.md)
- [Archive](archive/): finished [build plans and reviews](archive/build-records/README.md), the cancelled [circuit boards](archive/custom-pcbs/README.md), earlier memory logs

## Repository

```
project/00-foundation/   product intent and constraints      authoritative
project/01-system/       system studies and ledgers          reference
project/02-prototypes/   risk prototypes and early CAD       reference
project/03-build/        decisions, BOM, CAD, wiring         governs
project/04-print/        printing, machining, paint
visuals/                 provisional renders
archive/                 finished plans, cancelled boards, old logs
MEMORY.md                chronological log of turning points
README.md                this orientation
```

## Identity and design direction

M4 is a droid, not a desktop assistant, smart speaker, or generic social robot. The approved direction is:

- strongly inspired by Star Wars droids;
- cyberpunk, rugged, scrappy, and characterful;
- mechanical rather than glossy or appliance-like;
- modular and screw-together, with visible fasteners, panels, seams, and service access as part of the personality;
- eyes only on the face, no mouth;
- approachable without optimizing for minimum size;
- open to substantial redesign from the current renders.

## V1 Core

V1 is not complete unless the following outcomes work together as one droid. Exact wording lives in [`v1-scope.md`](project/00-foundation/v1-scope.md) (SCOPE-01…21).

**Expression and character** — animated face on the onboard display; powered roll, pitch and yaw head motion; at least one controllable LED beside the camera; a builder-authored non-English astromech language; idle aliveness without manual control; display, LED, audio, head, base and timing express one intent; at least one bounded excited spin.

**Understanding and perception** — natural spoken interaction within the approved scenarios; invocation forms **"M4," "M4K4," and "Makad"**; visual acquisition of a nearby person or face; tracking maintained or reacquired through later-defined test cases.

**Mobility and following** — battery-powered wheeled floor droid; "come here" finds, approaches and stops at a bounded distance; "follow me" tracks the selected person through an approved indoor route; obstacles, stopping, target loss and unsafe conditions are handled without continuing blindly.

**Utility and entertainment** — display the time; create and signal timers and alarms; start Spotify playback through an approved integration; eyes "vibe" to music.

**Operation and construction** — untethered on onboard battery for at least 20 minutes; floor mode primary; tabletop mode inhibits locomotion by default and protects edges; accessible stop or cutoff with bounded failure; assembled, started, demonstrated, inspected and serviced from documentation.

**Candidate:** spatial/directional hearing, included only if it materially improves an approved interaction. Everything else is uncommitted; there is no permanent "never" list.

## Approved Core scenarios

Source: [`core-interaction-scenarios.md`](project/00-foundation/core-interaction-scenarios.md).

**1. Wake, socialize, assist.** M4 idles head-down. A person calls its name. M4 wakes as one coordinated performance: three-axis head rise, eyes, camera-side LED, astromech acknowledgement, face acquisition and gaze. A greeting produces an in-character response. The person can request the time, a timer, an alarm, or Spotify playback; M4 confirms visibly, performs it, and vibes during music.

**2. Come here and follow me.** On an approved floor, the person invokes M4 and says "come here." M4 acknowledges, searches, acquires, turns, approaches safely and stops approximately 0.6–0.9 m away. "Follow me" makes M4 follow through an approved route of up to about 3 m at no more than about 0.5 m/s while handling obstacles and target loss. When continuing is unsafe, M4 stops and says so. M4 performs an excited spin and settles.

## Success definition

V1 succeeds when M4 delivers these interactions as a convincing, repeatable droid encounter on battery power, not as a sequence of manually rescued subsystem demos. The validation categories and open thresholds are in [`success-criteria.md`](project/00-foundation/success-criteria.md) (SC-01…25).
