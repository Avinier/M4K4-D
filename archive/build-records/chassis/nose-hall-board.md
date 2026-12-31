# Nose Hall board PCB-15 (CH-064) and contact trip point

> **Archived 2026-12-31.** The nose touch sensor on its own circuit board, with the trip-point sums: the chip goes on bare wires (D-154). Now: [tasks 5 and 7](../../../project/03-build/01-chassis/v1/chassis-todo.md#7-nose-touch-sensor), [software rule FW-B7](../../../project/03-build/04-software/firmware-requirements.md#3-base-c3).

> **Since 2026-12-31 there are no custom circuit boards ([D-157](../../../project/03-build/decisions.md#d-157)).** Where this record speaks of PCB-08, 09, 10, 11, 12 or 15, or their J8, J9 and J10 plugs, read [04-hand-wired](../../../project/03-build/04-hand-wired/README.md) for what is built now.

**Status:** design, not ordered or built. Decision [D-013](../../../project/03-build/decisions.md#d-013). CAD: `NOSE_HALL_*` and `NOSE_MAGNET` in [`body_chassis_model.py`](../../../project/03-build/01-chassis/v1/cad/body_chassis_model.py).

The touch cap carries a magnet. A linear Hall sensor on a small board in the pod seat reads it, and the C3 firmware decides when the cap counts as pressed. Nothing mechanical is struck, so the cap uses its full 3 mm stroke to the pod-face stop. The ESE22MV21 detector switch chosen in D-011 is dropped: it bottoms out at 2.05 mm.

## Parts

| Ref | Part | Notes |
|---|---|---|
| U1 | TI **DRV5055Z3QDBZR**, SOT-23 (designed for DRV5055A3QDBZR; substitution below) | Ratiometric linear Hall sensor. At 3.3 V: 15 mV/mT (14.3–15.8), 1.65 V output at zero field, ±88 mT linear range, 20 kHz bandwidth, 10 µs delay, 2 mA. It senses the field perpendicular to the package top. [Datasheet](https://www.ti.com/lit/ds/symlink/drv5055.pdf) |
| C1 | 100 nF X7R 0402, 10 V | Supply decoupling between U1 VCC and GND (the datasheet asks for ≥ 10 nF) |
| R1, C2 | 1 kΩ 0402 and 100 nF 0402 | 1.6 kHz RC low-pass on OUT at the board. It filters cable pickup and adds about 0.1 ms of delay, far below the cap's contact time |
| Magnet (CH-065) | NdFeB N35, Ø3 × 1.5 mm, magnetised through the thickness | Builder-selected; cap pocket updated to Ø3.06 × 1.5 mm. Pole must be measured before finalizing signal polarity. |
| Springs (CH-066) | 2 × MISUMI C-UY3-15 stainless compression spring (D-134; RS PRO 821245 was never bought): OD 3.0 mm, wire 0.23 mm, free length 15 ± 1.5 mm, rate 0.098 N/mm | Fits the nominal Ø3.3 × 6 mm seat pockets with 0.15 mm radial clearance. The 9 mm rest / 6 mm stop spacing predicts 1.18 N pair preload and 1.76 N at the stop (0.79–1.62 N and 1.32–2.27 N over the tolerance band; `check_ch066_nose_springs.py`); spring guidance, push force, and cap-hook strength must be proven on the received lot. |


**U1 substitution (2026-11-19).** The builder ordered **DRV5055Z3QDBZR** from Mouser India because the A3QDBZR is on a 26-week backorder (expected 2027-01-21). Z3 is the same die, SOT-23 package and pinout (VCC 1, OUT 2, GND 3) with the same 15 mV/mT at 3.3 V and ±88 mT range; the only difference is that it has no magnet temperature compensation. That compensation offsets NdFeB's −0.12 %/°C, so with Z3 the reading at a given gap falls about 1.2 % per 10 °C rise: negligible for an indoor nose, and the boot-time rest baseline absorbs it. Board, land pattern, circuit and the +12 mT bench starting threshold are unchanged. The schematic, fab BOM and placement files still carry the A3 value; replace U1's MPN with DRV5055Z3QDBZR on the assembly order (or consign the parts).

## Board

- **Outline and stack:** 6.0 (Y) × 4.6 (Z) × 0.8 mm FR4, two layers, 1 oz copper, HASL or ENIG.
- **Mounting:** the board stands vertically in a 6.2 × 1.0 mm slot in the pod seat, which is open at the top. Its world span is X 126.2–127.0, Y 7.0–13.0, Z 30.4–35.0. [D-063](../../../project/03-build/decisions.md#d-063) moved the board and its slot 0.4 mm back from D-013's X 126.6–127.4, so U1 clears the magnet at the cap stop. The slot is now X 126.1–127.1.
- **Front face (+X):** U1 is centred at board-local (Y 3.0, Z 2.2), which is world (Y 10.0, Z 32.6). The package's long axis runs along Y, and U1 sits in a notch through the seat's front face. Nothing else fits on the front face ([D-059](../../../project/03-build/decisions.md#d-059)).
- **U1 land pattern:** IPC-7351 SOT-23-3.
- **Back face:** C1, R1 and C2 go here, in a relief pocket in the seat behind the board ([D-059](../../../project/03-build/decisions.md#d-059); 1.3 mm deep since [D-063](../../../project/03-build/decisions.md#d-063)): local Y 0.8–5.2, Z 0–4.6, parts at most 0.9 mm tall. C1 sits behind U1 and connects to it through vias. Three wire pads, 0.8 × 1.2 mm, sit at local Y 2.9 / 4.0 / 5.1 and Z 3.4–4.6: +3V3, GND, OUT, in that order. They lie in line with the pod's lead groove (world Y 9.5–12.5, Z 33.5–35).
- **Vias:** 0.3 mm drill, connecting the front and back.
- **Retention:** the slot holds the board with 0.1 mm per side of clearance. Fix it with a drop of CA or hot glue at the slot top. No force acts on it: the magnet never touches the package. At the stop, [D-063](../../../project/03-build/decisions.md#d-063) leaves 0.435 mm of air for a nominal part and 0.195 mm in the worst case (1.12 mm part, 0.88 mm board against the front wall). D-013's 0.1 mm assumed a 1.0 mm block; the real stack-up could have hit the magnet by 0.205 mm.

| Net | U1 pin | Goes to |
|---|---|---|
| +3V3 | 1 VCC | C1, wire pad 1 |
| GND | 3 GND | C1, C2, wire pad 2 |
| HALL_OUT | 2 OUT | through R1 to wire pad 3, with C2 from pad 3 to GND |

## J10-8 cable (PCB-10 carrier, GH 5-circuit)

| Pin | Signal | Load |
|---:|---|---|
| 1 | +5V | GP2Y0A41SK0F Vcc |
| 2 | GND | GP2Y and Hall board |
| 3 | GP2Y_VO | GP2Y analog output |
| 4 | +3V3 | Hall board VCC |
| 5 | HALL_OUT | C3 ADC input, 0–3.3 V |

This reassigns pins 4 and 5, which were the switch pair. The PCB-10 carrier must route +3V3 and an ADC-capable GPIO to J10-8 instead of a switch input. The Hall output is ratiometric to its supply, but the ESP32-S3 ADC uses an internal reference. Shared 3.3 V power does not make the ADC reading ratiometric: configure attenuation and calibration, and control or measure supply variation.

## Trip point

The Hall plate sits 0.65 ± 0.08 mm under the package top (datasheet SBAS640C, Figure 6-5). With the D-063 board position and a nominal 1.0 mm part on 35 µm copper and solder, it is 4.09 mm from the magnet face at rest and 1.09 mm at the 3 mm stop (D-013's figures were 3.75 and 0.75 mm). The table below is D-013's original calculation for the Ø2 × 1 mm magnet. The Ø3 × 1.5 mm magnet at the D-063 gaps gives 16.1 mT at rest, 30.4 mT at 1 mm, 65.9 mT at 2 mm and 166 mT at the stop. The field was computed from the on-axis field of a cylindrical magnet with Br = 1.19 T.

| Cap travel (mm) | 0 | 0.5 | 0.75 | 1.0 | 1.5 | 2.0 | 3.0 |
|---|---|---|---|---|---|---|---|
| Field (mT) | 7.3 | 10.5 | 12.8 | 15.7 | 25.0 | 42.6 | 160 (saturated) |
| Output change (mV, at 15 mV/mT) | 0 | +48 | +82 | +126 | +265 | +529 | clipped at 3.1 V |

**Proposed firmware — requires bench validation:**

1. At boot, with the cap untouched, take the rest reading as the median of 64 samples.
2. Establish released-cap baseline and polarity on the actual assembly. The larger selected magnet changes the predicted baseline; the previous 1.68–1.88 V diagnostic window is no longer applicable. Define startup, missing-magnet and open/short wire behavior from measured data.
3. Use **+12 mT (+180 mV nominal)** as a bench starting trip threshold for the selected Ø3 × 1.5 mm magnet, with a lower release threshold chosen after hysteresis/noise measurements. This is not a released firmware threshold.
4. Sample at ≥ 1 kHz and average 4 samples.
5. Treat a reading pinned near 0 V or 3.3 V at rest as a fault (board unplugged or shorted).

**Predicted trip:** with the selected Ø3 × 1.5 mm magnet, a +12 mT threshold is estimated near 0.9 mm travel (0.89 mm at the D-063 board position; 0.73 mm before it) under the magnet model's stated assumptions. This is a calculation, not a measurement. A constant background field may be absorbed into a verified released-cap baseline; changing fields cannot. Boot calibration must first establish that the cap is released. Confirm polarity, wall thickness, full-stroke air gap and trip/release points with the assembled part and a displacement gauge.

**Bench check (item 19):** mount the pod and cap and log HALL_OUT against a dial indicator on the cap from 0 to 3 mm. Pass if the trip falls within 0.4–1.2 mm and the release is below the trip. For MISUMI C-UY3-15 at the current installed gaps (D-134), expected spring-only pair force is 1.32 N near the 0.71 mm trip and 1.76 N at the stop (RS PRO 821245 would have been 2.67 / 3.49 N). Measure actual push force, spring movement/buckling, return at intermediate positions, and snap-hook retention. The springs are slightly magnetic (SUS304-WPB), 4 mm from the sensor; record HALL_OUT at rest with and without them fitted.

## Review gates added 2026-09-30

The numeric field and voltage table is an ideal magnet model, not measured sensor behaviour. TI permits zero-field output variation large enough that the absolute 1.68–1.88 V window alone cannot reliably diagnose a missing magnet. An unplugged analog output also needs a defined bias and fault policy; the existing circuit does not establish that detection. Bench item 19 must include startup with the cap pressed, release and repeatability, missing/reversed magnet, disconnected OUT, shorted signals, and supply/ADC variation. No contact-sensing pass is claimed until these cases have explicit limits and evidence.

An available Ø3 × 1.5 mm N35 magnet is a conditional alternative, requiring a larger/deeper cap pocket and new measured thresholds. It is not a drop-in replacement for CH-065. The current CAD and Ø2 × 1 mm specification remain the baseline.
