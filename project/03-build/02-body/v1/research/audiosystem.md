# Sound: speaker, microphones, finding a voice

What is still true and needed from the October audio study. That study's first half designed two circuit boards that were never built; it is in the [archive](../../../../../archive/build-records/body/audiosystem.md).

**As built since [D-093](../../../decisions.md#d-093):** bought parts. Wiring and pins: [04-hand-wired §4 and §4a](../../../04-hand-wired/README.md#4-pi-pins-was-pcb-09), [05-harness §4.2](../../../05-harness/README.md#42-signals-and-audio). Tests N9 and N11: [bench/register.md](../../../bench/register.md#sound-sensors-camera).

| Part | What | Row |
|---|---|---|
| Speaker | Visaton K 50 WP, 8 Ω: Ø50 × 18 mm, 48 g, 2 W, 84 dB, 180 Hz to 17 kHz | BO-001 |
| Amplifier | MAX98357A breakout, about 1.75 W into 8 Ω at 5 V | BO-007 |
| Microphones | 4 × INMP441, two on each data line | BO-066 |
| Sound hub | Dot-board piece that fans the Pi's nine wires out | BO-067 |

If the speaker can't be had: Visaton K 50 (2901, metal). If the space behind it must shrink: PUI AS05008MR-4-R, 7.5 mm thick.

## Where they sit

Body coordinates in mm, from the CAD: X forward, Y to the robot's left, Z up.

| Item | Place |
|---|---|
| Speaker | Centre (90.5, 0, 99), facing forward, face at X 100. It sits in a ring on the front panel, 2.6 mm behind the lip, bonded and sealed there |
| Space behind it | Ø54, 15.5 mm deep. How well it seals is not known |
| Mic openings | Ø2 through the shell. Front pair (54, ±70, 118), rear pair (−22, ±70, 108): a rectangle of 140 × 76 mm |

**Recording:** 48 kHz, brought down to 16 kHz in software where needed. All four mics share one clock, and so does the speaker.

**Still to find out** on the real robot:
1. How much bass the shallow space behind the speaker leaves.
2. How loud the speaker is at the mics. Estimated 110 dB at 5 cm on full volume.
3. Noise from the Pi cooler, the motors and the servos at the mics.
4. Whether the speaker's bond, the front panel and the mic gaskets seal: tap test.

## Finding where a voice comes from

A later software feature, not needed for V1. The hardware already allows it.

- **Timing is the main clue.** Sound reaches the nearer mic a fraction of a millisecond earlier: up to 408 µs left to right (about 20 samples at 48 kHz), 222 µs front to back (about 11).
- **Loudness only backs it up.** With the mics 140 mm apart the difference is about 1 dB at 1 m, less than the mics' own spread.
- **It works all round the robot, not up and down.** Four mics in a rectangle tell front from back; the pairs differ by only 10 mm in height.
- **Expect 10–20° indoors,** because of echoes. Don't trust it while driving.
- **The robot can ignore its own voice,** because the speaker runs on the same clock.
- **Method:** GCC-PHAT on each pair of mics, or SRP-PHAT over all four; `pyroomacoustics` and ODAS have both. Result: an angle and how sure it is. The camera then finds the face.
- **Test:** speech from a phone at 1 m and 2 m, every 30° round the robot, in a quiet and a normal room; then again with the cooler running and the robot talking.
