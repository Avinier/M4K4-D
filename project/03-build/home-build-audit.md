# Home-build audit: can each part be made or joined at home, with the tools in hand?

**2026-12-30 · every live row in [BOM.csv](BOM.csv): 197 of 241 after D-157 (206 of 235 at first; the rest are superseded or dropped) · proposals until the builder says yes; §2.1, 2.2, 2.7 and 2.8 were adopted on 2026-12-31 ([D-157](decisions.md#d-157))**

Asked for after the battery: the cells sat on HOLD from September because nobody asked who would weld them ([D-155](decisions.md#d-155)). The [assembly audit](final/v1/assembly-path-audit.md) covers whether parts go together in order. This one covers whether each part can be made and joined at all.

| Result | Rows |
|---|---:|
| Fine as planned | 177 |
| **Fails: simpler plan in §2** | **19** |
| Needs one small shop job | 1 (pinion shaft) |

None of the failures blocks the first drive on the bench supply.

## 1. Tools

From the builder's own messages and the bench log, not from the August shopping plan.

| In hand | Not in hand |
|---|---|
| Soldering station with a chisel tip, 60/40 solder 0.9–1.2 mm, flux paste | Drill or drill bits |
| Bench supply, multimeter, callipers, breadboards, Elegoo kit | File, hacksaw, vice, rotary tool |
| Flush cutter (copper only), stripper plier with 0.8–2.6 mm holes | Any crimper that fits our plugs |
| Heat-shrink kit, sandpaper 320 and 800, zip ties, helping hands | Hot air or hotplate |
| M-Seal putty, Fevikwik, Loctite 222 and 641 | Stripper for thin wire (AWG 26–28) |
| Araldite: one pack re-ordered today | |

Outside help that works: Gaurav (PETG, and ASA agreed), the print lab, Super Cut, OnlyScrews.

## 2. What fails, and the simpler plan

### 2.1 Circuit boards: cancelled

**Decided 2026-12-31 ([D-157](decisions.md#d-157)): no custom boards.** What does each one's job, the pin map, the plugs, the tests and the shopping list are in [04-hand-wired](04-hand-wired/README.md).

**Why they failed the audit:** soldered by hand, the four that were left came to about 500 joints, 44 of them on parts 1 × 0.5 mm, for ₹8,200 to 8,800.

**Three things this section had wrong on 30 Dec, now fixed there**
- The controller's two uprights **are** printed. The dot board is drawn to fit them.
- The servo adapter does **not** fit under the tray (two WAGO connectors are in the way). The ESP32 drives the servos directly.
- The chassis wires had no plugs, so the body could not have come off. Five plugs of five sizes now.

### 2.2 Small power plugs: use the battery leads you already have

**Adopted by [D-157](decisions.md#d-157).** The plan crimped Micro-Fit contacts at a shop. Two power plugs are left where the body lifts off, head and yaw. The neck and signal plugs are in [04-hand-wired](04-hand-wired/README.md).

- Cut two of the nine 2S balance leads (JST-XH) in half. The plugs come ready-made; solder the wires.
- Socket half on the regulator side, pin half on the body side.
- **Make them refuse to cross-connect:** ground on pin 1 of both; head + on pin **2**; yaw + on pin **3**; cut the unused wire off each. Swapped by mistake, neither passes power. This matters because 11.1 V would hit head servos rated to 7.4 V.
- JST rates XH at 3 A with thick wire; the peaks here are about 2.4 A. Check they stay cool.

### 2.3 Microphone plugs: ready-made jumper wires

**BO-006.** The plan has 24 more crimps (Molex C-Grid) and the mating part was never found. Use socket-to-socket jumper wires onto pin strips, five per mic, taped into one block per mic so they can't go on wrong.

### 2.4 Camera cable up the neck: a ribbon that comes apart

**HD-028, 021, 022, 024, 025.** The plan strips 12 cm of an HDMI cable down to its hair-thin foil-wrapped pairs, and the plug may still not pass the 18 mm hole.

- Use a **Waveshare DIY HDMI cable**: two small HDMI plugs and a loose ribbon, 500 × 10.7 × 0.5 mm. Only the ribbon goes through the hole. Nothing is stripped.
- Ribbon ₹66 at [Evelta](https://evelta.com/diy-hdmi-cable-0-5m-ffc/). Plugs at [Robu](https://robu.in/product/waveshare-diy-hdmi-cable-straight-hdmi-plug-adapter/), about ₹160–195 each, or as a kit at [ThinkRobotics](https://thinkrobotics.com/collections/waveshare/products/diy-hdmi-ffc-cable-online).
- The neck wires drop from twelve to **seven**: three for the servos, four for the display.
- **Not proven:** Arducam only promises normal HDMI cables, and a ribbon twists less freely than loose wires. Test the picture on the desk first, then twist it by hand ±60° while streaming.
- The body-end plug is 18 mm wide against 16 in the CAD, and touches its neighbour by up to 1 mm on one side. Try it, or use the right-angle plug.
- The bushing, clamp and liner in the neck get redrawn for this before they print. Nothing to scrap.

### 2.5 Rear power joints: lever connectors

**HN-006, HN-001, CH-040.** The plan has six soldered joints, some with four thick wires in one blob. Charging at the cells (D-155) and dropping the current sensor removes most of them.

- What's left is one + joint and one − joint of four or five wires each. That is exactly one 5-way WAGO lever connector each, the type already used at the front.
- Two fit in the rear bay, one either side of centre, in the space the current sensor and splices had (same voxel check, wires not included).
- Buy 2, plus 1 spare (₹85–106 each).

### 2.6 Rear charging sockets: leave them out

**CH-101, CH-102.** Glueing a live XT30 into the panel and running a long unfused balance lead only made sense for charging through the back. D-155 charges at the cells. Print the rear panel without the two holes.

### 2.7 Battery current sensor: measure voltage only (adopted, D-157)

**CH-099.** The plan unsolders the board's tiny resistor, fits a bigger one and sends up to 16 A through it. The robot only needs battery **voltage**, for the low-battery stop. Use four 10 kΩ resistors from the kit as a divider (three in a row, then one to ground) from the switched + to a free ESP32 analogue pin (GPIO 1–10): 8.4 V reads as 2.1 V.

### 2.8 Power button: straight onto the switch (adopted, D-157)

**BO-018.** The plan needs a small buffer circuit that was never designed. The Pololu switch has [two pins, A and B, for an outside button](https://www.pololu.com/product/2813): press for on, press for off. Two wires, no circuit.

- A press cuts power at once, which can corrupt the Pi's card if it is running. So the normal way off is a shutdown on the Pi, which then pulses the switch's OFF pin through a 1 kΩ resistor.
- The red button's order from Tanotis was still pending in November. Any 16 mm push button that springs back works.

### 2.9 Yaw voltage booster: rest it on the posts

**CH-116.** Its two holes are 36.3 × 10.9 mm apart; the printed posts are 38.9 × 16.6 mm. But the board is 40.6 × 15.2 mm, so its edges sit on all four posts. Two or three layers of foam tape fill the 2.5 mm gap under the middle and hold it, as with the motion sensor. Trim the soldered wire ends flush underneath: they pass within about 0.1 mm of the posts. No reprint. It is smaller every way than the board the space was drawn for.

### 2.10 Metal that needs cutting

**BO-072, 048; HD-003, 010, 014.** All of these assumed an abrasive disc or a file.

| Part | Planned | Instead |
|---|---|---|
| Yaw peg, Ø2 × 4 mm | Cut a hardened pin, press it in | **M2 × 4 grub screw**, already that size and headless ([OnlyScrews](https://onlyscrews.in/products/m2-x-4mm-grub-screw-ss304-dia-4mm-length-4mm), ₹5.80). Glue it into the aluminium gear with Araldite |
| Two head stop pins, Ø2 × 5 and Ø2 × 8 | Cut to length | Deepen the holes for the whole 10 mm pins in hand. The head isn't printed |
| Display screws, M2 × 20 → 18.5 | Cut and file four | Redraw the pocket for 20 mm |
| Pivot cover screws, M2 × 4 → 3 | Cut and file two | Redraw the pocket for 4 mm |
| Servo centre screws, M3 × 6 → 5 | File 1 mm off two | Turn one into the bare servo shaft by hand. **10 full turns or more: use M3 × 6 as bought.** Fewer: buy two black M3 × 5 |
| Yaw spring arms, 1 mm steel wire | Rotary tool | Ordinary steel pliers with a cutting edge. **Never the flush cutter.** Practise at the far end: the arms are 60 mm long |

### 2.11 Battery once the body is on

**CH-117 (open part).** The holder on top works for the chassis only. For the whole robot the cells need the tub: 70 mm long inside, cells 65 mm, so about 2.5 mm per end for contacts.

**Drawn 2026-12-31 ([D-156](decisions.md#d-156), CH-118):** a printed tray that uses the four contacts of the **same** holder, so no second one is needed. Putting the spring on only one end of each cell gives it 3.1 mm instead of 2.5. The builder measures the contacts when the holder arrives (battery guide, step A3). 3.1 mm or less: print it. Over: the cells need welded tabs, and we ask Gaurav or the print lab before the body goes on, not after.

### 2.12 Balance bar

**CH-013.** Already left until a tip test. If it is needed, don't machine copper: zip-tie about 90 g of steel (a stack of big washers) low at the front.

## 3. One shop job left

**Pinion shaft (BO-047):** one spare 60 mm shaft cut to 26.0–26.5 mm. Super Cut cut the last two at ₹210 each. It is hard steel, and nothing at home cuts it. Send it with a courier; no visit needed. It isn't needed until the yaw stage goes together.

## 4. Fine, but watch these

- **Nose touch chip (CH-019):** three wires on legs 1 mm apart, the finest joint left. Three chips were ordered. If all three fail, the distance sensor alone still stops the robot.
- **Thick wire into XT30 plugs:** practise one. Plug the two halves together while soldering so the plastic doesn't melt.
- **Pi power lead (HN-010):** cut and splice. Meter it for 5 V the right way round before it touches the Pi.
- **48 tiny inserts in the head:** the fit test print picks the hole size first.
- **Carbon-filled legs (HD-037):** needs a hardened nozzle. Ask Gaurav; the print lab has two such printers.
- **Glued trims and shaft:** wait for the Araldite. Fevikwik is fine for the wheel-arch trims.

## 5. Every live part

| Verdict | Rows | BOM codes |
|---|---:|---|
| Done, or made by a shop already | 9 | CH-012, 015, 017, 052, 098, 104; HD-004, 009, 034 |
| Bought: plugs in, screws on or just sits there | 64 | CH-016, 022, 028, 029, 030, 031, 032, 034, 035, 036, 037, 038, 039, 048, 053, 055, 056, 059, 060, 062, 066, 069, 070, 072, 076, 081, 082, 100, 110; BO-001, 010, 013, 016, 027, 029, 031, 034, 035, 036, 038, 040, 041, 043, 044, 061, 068, 075; HD-001, 002, 005, 006, 007, 008, 011, 012, 023, 026, 027, 029, 030, 032, 033, 035, 038 |
| Home job with skills already used: solder, melt in inserts, glue, cut foam | 50 | CH-014, 018, 019, 020, 021, 023, 027, 033, 045, 049, 054, 061, 063, 065, 067, 077, 080, 095, 096, 097, 105, 109, 117, 119, 120; BO-007, 011, 014, 018, 028, 030, 037, 039, 042, 051, 052, 060, 063, 066, 067; HN-002, 004, 007, 010, 011, 013; HD-013, 015, 016, 039 |
| Printed by a service | 42 | CH-001, 002, 003, 004, 005, 007, 008, 009, 010, 011, 051, 058, 068, 106, 107, 108, 114, 118; BO-008, 009, 019, 020, 021, 022, 023, 024, 025, 026, 032, 033, 045, 046, 049, 053, 054, 056, 057, 058, 069, 070, 073, 074 |
| **Fails: simpler plan in §2** | 19 | CH-013, 040, 087, 101, 102, 116; BO-006, 048, 072; HN-001, 006; HD-003, 010, 014, 021, 022, 024, 025, 028 |
| **Needs one small shop job** | 1 | BO-047 |
| Tools, filament, glue | 12 | CH-057, 088, 089, 090, 093, 094, 112, 113, 115; BO-071; HD-036, 037 |

A script checked that each live row appears exactly once.

**Limits of this audit.** It is a desk review: no joint was tried and nothing was measured. The tool list comes from past messages. Prices and stock were read on 30 Dec from shop pages or search listings. Several bought parts have no confirmed arrival (the Mouser and MISUMI parcels, microphones, amplifier, camera chain).

## 6. Rule from here on

No part goes on HOLD without three things written beside it: the next step, who does it, and how it is made or joined at home.
