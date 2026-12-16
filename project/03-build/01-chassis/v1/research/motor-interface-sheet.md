# Drive gearmotor interface sheet (CH-014)

**Status (2026-12-16):** both 6V230RPM motors received 2026-11-01; [bench Lesson 4](../../../bench/README.md) is filling this sheet (motor L = #1, motor R = #2). *Earlier status:* parked reference sheet; no motor was on hand and no measurement task was active. The chassis design may proceed using the clearly labeled CAD/supplier assumptions in this sheet and a replaceable motor interface. If the selected **6V230RPM** units become available, record actual values here rather than copying the CAD assumptions. The [axle stack proposal](axle-stack.md) identifies the fit-critical rows with ★.

Tools: digital caliper (0.01 mm), M3 screw or tap to check thread, small hex key or pin gauge to test hole depth, scale (0.1 g), phone photo of each face with a ruler in shot.

## Datum

Take the **output faceplate** as Y = 0, with + toward the shaft tip. The **flat** on the shaft marks the angular datum: 0° is the direction the flat faces. Measure hole angles from there when looking at the face.

## Face and pilot

| # | Feature | CAD assumption | 230RPM #1 | 230RPM #2 | Notes |
|---|---|---|---|---|---|
| ★F1 | Number of tapped face holes | 2 | | | Photo of face |
| ★F2 | Hole thread (M3? M2.5?) | M3 | | | Try an M3 screw by hand |
| ★F3 | Hole spacing, centre to centre (measure outside-to-outside and subtract one hole Ø) | 17.0 (R 8.5) | | | If there are more than 2 holes, give the pattern |
| ★F4 | Hole angle from the flat datum | 90° / 270° (holes on the axle-height line) | | | |
| ★F5 | Usable thread depth (bottom a screw gently; measure how far it went in) | 5.0 | | | The limiting value for screw length |
| ★F6 | Pilot (bushing boss) diameter | 7.0 | | | |
| ★F7 | Pilot height above faceplate | 2.5 | | | |
| F8 | Faceplate diameter / square size | Ø25 | | | |
| F9 | Face flatness: any raised rim, rivet heads or screw heads proud of the face? | none | flush (2026-11-28) | | Anything proud stops the face bearing flat on the plate. **2026-11-25:** the builder's vendor drawing shows two cross-head gearbox screws on the face, above and below the shaft (90° from the M3 holes). The motor carrier's plate is solid and flat there, with no relief. If they stand proud, add two ~Ø6 × 1 mm pockets in the plate's motor face (droid edit in final/v1) and re-export both carriers. **2026-11-28: builder checked, the heads are flush (face flat). No pockets needed** |

## Output shaft

| # | Feature | CAD assumption | 230RPM #1 | 230RPM #2 | Notes |
|---|---|---|---|---|---|
| ★S1 | Shaft diameter (round part) | 4.00 | | | Measure in two directions |
| ★S2 | Across the flat (flat to opposite round) | 3.50 | | | |
| ★S3 | Shaft length, faceplate to tip | 12.0 | | | Some JGA25 listings say 11.5 |
| ★S4 | Flat start and end, from the faceplate | 4.0 to 12.0 | | | |
| S5 | Shaft end play (push/pull by hand, dial or caliper depth) | — | | | |
| S6 | Shaft radial play at the tip (wiggle, dial if available) | — | | | Informs how much the motor bushing can locate |

## Body and connector

| # | Feature | CAD assumption | 230RPM #1 | 230RPM #2 | Notes |
|---|---|---|---|---|---|
| ★B1 | Gearbox diameter | 25.0 | | | |
| ★B2 | Gearbox length, faceplate to can joint | 21.0 | | | Varies with ratio |
| B3 | Can diameter | 24.4 | | | |
| B4 | Faceplate to encoder board rear face | 61.0 | | | |
| B5 | Faceplate to rear of mated plug / cable exit | ~65 | | | Include the plug in the mated state |
| B6 | Connector position, pin count: angle from the flat datum, and radial reach | rearward, 6-pin (the 2026-11-25 vendor drawing numbers the pins 1–5: count them) | 6-pin white header on the edge of the encoder board (marked `A370`), plug in from the rear; angle from the face holes not yet recorded (photos 2026-12-16) | | Photo. Also its angle from the face holes: it sets how the motor is clocked ([axle-stack.md §7](axle-stack.md#7-motor-assumptions-and-where-they-live), D-072) |
| B7 | Lead length and wire gauge | — | Separate 6-wire cable with a white plug at the motor end; length and far end not yet recorded | | |
| B9 | Header pin labels and cable colours | — | Board prints **+, −, VCC, GND, OUT1, OUT2**; red sits at OUT2 (builder; first reported as +, corrected the same day), so white motor +, blue motor −, green VCC, yellow GND, black OUT1 (A), red OUT2 (B) (2026-12-16; 05-harness §5) | | Not the common JGA25-370 order; red and black are encoder signals, not power. Check #2 the same way |
| B8 | Mass with the supplied lead | 110 g | | | Scale reading |

## Performance (230RPM units only; bench test from [D-003](../../../decisions.md#d-003))

| # | Test | 230RPM #1 | 230RPM #2 |
|---|---|---|---|
| P1 | No-load rpm and current at 6.0 V | Current **0.14 A** both directions (motor L, 2026-12-16; motor R the same per builder). rpm not measured: encoder speed moved to robot bring-up | |
| P2 | No-load rpm and current at 5.3 V | Current about **0.14 A** (motor L, 2026-12-16, "same result" per builder). rpm at bring-up | |
| P3 | Encoder counts per output revolution | Moved to robot bring-up (breadboard contact too patchy on the bench). Nominal 11 × 4 × about 26 ≈ 1,144. Outputs are open-collector and switch on 3.3 V (bench Lesson 4 C2) | |
| P4 | Speed at 0.063 N·m and 0.110 N·m | | |
| P5 | Current-limited brief stall: current and torque | Not run. Winding 3.4 Ω (white–blue, 2026-12-16), so about 1.8 A at 6.0 V by Ohm's law, as D-003 estimated | |

If physical-fit work later fills the ★ rows, update `MOTOR_*` in [`cad/body_chassis_model.py`](../cad/body_chassis_model.py) and log the change in the [build ledger](../../../decisions.md). This is a future verification record, not an active checklist item.
