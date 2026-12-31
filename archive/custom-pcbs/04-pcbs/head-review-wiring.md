# Head wiring review — 2026-11-19

**Design candidates, not received-hardware acceptance.** PCB-12 and PCB-11 copper are unchanged. This resolves the conflicting driver descriptions at the design level; K2/K3 remain on HOLD for the checks below.

## K2 — status LED, D1-owned

The [official Waveshare schematic](https://files.waveshare.com/wiki/ESP32-S3-Touch-LCD-4.3/manual/ESP32-S3-Touch-LCD-4.3-Sch.pdf), sheet 1, identifies J6 Sensor AD as 1=3V3, 2=GND, 3=AD; its pin table maps AD to IO6. Use D1 firmware/RMT to drive the LED. Do not also connect C2 to DIN.

| D1 J6 | PCB-11 | Wire |
|---|---|---|
| 1, 3V3 | P1, +3V3 | AWG30 PTFE |
| 2, GND | P2, GND | AWG30 PTFE |
| 3, AD / GPIO6 | P3, DIN | AWG30 PTFE |

Dress the three wires wholly inside the head from D1 to the crown socket. Anchor them at the socket before the solder joints; preserve a service loop, with no tension on the 0.8 × 1.2 mm lands. Solder before seating the carrier. Use the generated two-face assembly drawing, not a left-to-right guess.

Acceptance: match the received D1 revision/header cavity numbers, verify GPIO6 is not claimed by deployed firmware, measure the loaded 3.3 V rail at PCB-11 during full-white output, and prove G03 brightness/colour/stray-light behaviour. Fit **WS2812B-2020-V6, C52917434** only; verify the reel/part record at PCBA. This document makes no current-stock claim.

## K3 — display power candidate

Sheet 1 connects Type_C1 VBUS to the display's 5V net and its ground contacts to GND. Select a power-only USB-C pigtail into that port: W47 +5V_DISPLAY → VBUS (A4/A9/B4/B9), GND_DISPLAY → GND (A1/A12/B1/B12). Meter the bought pigtail's actual conductors and contact continuity before connecting it. Do not infer wire polarity from colour. D+/D− are unused by this power-only lead.

**Do not connect the W47 5 V pair to J5:** J5 is the battery/VBAT connector in this schematic. Confirm the physical port/revision before soldering the harness. The pigtail selection, its gauge/strain relief, measured startup/steady/full-backlight current and minimum loaded voltage remain open. Avoid simultaneous external USB power during this measurement unless the resulting back-feed paths have been checked.

## R7 — return-current decision is still open

PCB-12 J2.1 bonds the servo ground branch to C2 ground through R7. R1/R10 also connect signal/display returns; the supply star closes the parallel paths. Do not release the saved 0 Ω population without the measurement below. A ferrite is not a DC current limiter.

The companion `tools/head_return_screen.py` is a transparent lumped-resistance sensitivity screen, not a harness certification. It includes the 350 mm main W47 wires, 50–150 mm assumed local reference branch and 5–10 mΩ assumed contacts. Actual branch lengths and contact resistance are unknown. Its JSON compares 0 Ω and 10 Ω R7. The simple model excludes W24/yaw parallel paths and connector heating; therefore it cannot close H3.3.

Bench record required: actual wire/branch lengths and contacts; load/duty and rail setting; J2.1 DC current at simultaneous servo load; C2-to-servo ground offset; bus high/low levels at both ends, including power sequencing; chosen R7 value and power rating. Repeat with the resistor candidate only after checking the measured ground offset against the bus margins. Retain R1/R10 in every calculation.
