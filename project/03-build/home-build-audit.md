# Home-build audit: can each part be made or joined at home, with the tools in hand?

**2026-12-30, closed 2026-12-31 · every live row in [BOM.csv](BOM.csv): 194 of 242 (206 of 235 at first; the rest are superseded) · every simpler plan in §2 is adopted: the boards by [D-157](decisions.md#d-157), the rest by [D-158](decisions.md#d-158)**

Asked for after the battery: the cells sat on HOLD from September because nobody asked who would weld them ([D-155](decisions.md#d-155)). The [assembly audit](final/v1/assembly-path-audit.md) covers whether parts go together in order. This one covers whether each part can be made and joined at all.

| Result | Rows |
|---|---:|
| Can be made or joined at home, or comes ready | 193 |
| Fails | **0** |
| Needs one small shop job | 1 (pinion shaft) |

**Still to prove:** the camera ribbon (a desk test, §2.4), the servo line without a board ([04-hand-wired §7](04-hand-wired/README.md#7-tests-in-this-order)) and the battery tray's contacts (§2.11). None of them blocks the first drive on the bench supply.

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

### 2.3 Microphone plugs: ready-made jumper wires (adopted, D-158)

**BO-006.** The plan had 24 more crimps (Molex C-Grid) and the mating part was never found. Now: 40 cm socket-to-socket jumper wires, five per mic, taped 3 + 2 into one block that pushes onto a small pin block on the sound hub. Plugged in the wrong way round, a mic gets no supply and nothing is harmed. How: [04-hand-wired §4a](04-hand-wired/README.md#4a-microphones).

### 2.4 Camera cable up the neck: a ribbon that comes apart (adopted, D-158; desk test first)

**HD-028, 021, 022, 024, 025.** The plan stripped 12 cm of an HDMI cable down to its hair-thin foil-wrapped pairs, and the plug might still not have passed the 18 mm hole.

- **Now:** the Waveshare DIY HDMI parts: two small HDMI plugs and a loose ribbon, 500 × 10.7 × 0.5 mm. Only the ribbon goes through the hole. Nothing is stripped. About ₹460.
- **Drawn:** the head's camera board is turned round, so the ribbon rises straight up behind it without a fold. In the body it has two folds, and the spare length is folded away under the frame. Its tightest gap is 0.9 mm, to the edge of the opening under the head: sand that edge round.
- **The clamp is gone.** A small wall printed across the opening holds the ribbon and the seven wires with one cable tie: no jaw, no screws, no inserts. Bushing and liner stay as drawn, because no plug has to pass them.
- **Not proven:** Arducam only promises normal HDMI cables, and a ribbon twists less freely than loose wires. **Desk test first** ([04-hand-wired §7](04-hand-wired/README.md#7-tests-in-this-order), test 5). No neck part prints before it passes.

### 2.5 Rear power joints: none left (adopted, D-158, simpler than first proposed)

**HN-006, HN-001, CH-040.** The plan had six soldered joints, some with four thick wires in one blob. On 30 Dec this section proposed two lever connectors. They don't fit with their wires: my check then left the wires out.

- **Better:** the power switch board already is the joint. Pololu gives every terminal one large hole and two small ones ([product page](https://www.pololu.com/product/2813)). Every rear wire gets its own hole: battery in, chassis out, and both 5 V regulators.
- The three 5 V pairs (amplifier, display, dot board) solder into the shared regulator's own holes the same way.
- Nothing to buy. Wires are 5 to 7 cm long. Table: [04-hand-wired §5a](04-hand-wired/README.md#5a-rear-power-no-joints).

### 2.6 Rear charging sockets: left out (adopted, D-158)

**CH-101, CH-102.** Glueing a live XT30 into the panel and running a long unfused balance lead only made sense for charging through the back. D-155 charges at the cells. The rear panel is now plain; it wasn't printed yet.

### 2.7 Battery current sensor: measure voltage only (adopted, D-157)

**CH-099.** The plan unsolders the board's tiny resistor, fits a bigger one and sends up to 16 A through it. The robot only needs battery **voltage**, for the low-battery stop. Use four 10 kΩ resistors from the kit as a divider (three in a row, then one to ground) from the switched + to a free ESP32 analogue pin (GPIO 1–10): 8.4 V reads as 2.1 V.

### 2.8 Power button: straight onto the switch (adopted, D-157)

**BO-018.** The plan needs a small buffer circuit that was never designed. The Pololu switch has [two pins, A and B, for an outside button](https://www.pololu.com/product/2813): press for on, press for off. Two wires, no circuit.

- A press cuts power at once, which can corrupt the Pi's card if it is running. So the normal way off is a shutdown on the Pi, which then pulses the switch's OFF pin through a 1 kΩ resistor.
- The red button's order from Tanotis was still pending in November. Any 16 mm push button that springs back works.

### 2.9 Yaw voltage booster: rests on the posts (adopted, D-158)

**CH-116.** Its two holes don't match the printed posts, but its four corners sit on all four of them (4.7 mm² each). Two or three layers of foam tape fill the 2.5 mm gap under the middle and hold it, as with the motion sensor. Trim the soldered wire ends flush underneath and check they miss the posts. No reprint.

### 2.10 Metal that needed cutting (adopted, D-158)

**BO-072, 048; HD-003, 010, 014, 040.** All of these assumed an abrasive disc or a file.

| Part | Was | Now |
|---|---|---|
| Yaw peg, Ø2 × 4 mm | Cut a hardened pin, press it in | **M2 × 4 grub screw**, already that size and headless ([OnlyScrews](https://onlyscrews.in/products/m2-x-4mm-grub-screw-ss304-dia-4mm-length-4mm), ₹5.80), glued into the aluminium gear with Araldite |
| Two head stop pins | Cut to 5 and 8 mm | The whole 10 mm pins in hand; the head got a boss and a longer lug to hold them |
| Four display screws, M2 × 20 | Cut and file to 18.5 | As bought; the part behind them got four small reliefs |
| Two pivot cover screws, M2 × 4 | Cut and file to 3 | As bought; their holes now go through the last 0.3 mm of the leg |
| Servo centre screws, M3 × 6 | File 1 mm off two | Turn one into the bare servo shaft by hand. **10 full turns or more: use M3 × 6 as bought.** Fewer: buy two black M3 × 5 |
| Yaw spring arms, 1 mm steel wire | Rotary tool | Ordinary steel pliers with a cutting edge. **Never the flush cutter.** Practise at the far end: the arms are 60 mm long |

### 2.11 Battery once the body is on

**CH-117 (open part).** The holder on top works for the chassis only. For the whole robot the cells need the tub: 70 mm long inside, cells 65 mm, so about 2.5 mm per end for contacts.

**Drawn 2026-12-31 ([D-156](decisions.md#d-156), CH-118):** a printed tray that uses the four contacts of the **same** holder, so no second one is needed. Putting the spring on only one end of each cell gives it 3.1 mm instead of 2.5. The builder measures the contacts when the holder arrives (battery guide, step A3). 3.1 mm or less: print it. Over: the cells need welded tabs, and we ask Gaurav or the print lab before the body goes on, not after.

### 2.12 Balance weight: stick-on wheel weights (adopted, D-158)

**CH-013.** Still only if the tip test shows the front lifting. Then: **self-adhesive wheel weights from a tyre shop**, not a machined copper bar. They are 19 mm wide, exactly the slot's height. Two layers, 60 mm long, on the outside of the battery tub's front wall: about 68 g in steel. They go in **from below with only the hatch off**; the bar would have meant lifting the body and the regulator plate.

## 3. One shop job left

**Pinion shaft (BO-047):** one spare 60 mm shaft cut to 26.0–26.5 mm. Super Cut cut the last two at ₹210 each. It is hard steel, and nothing at home cuts it. Send it with a courier; no visit needed. It isn't needed until the yaw stage goes together. Message to send: [D-158](decisions.md#d-158).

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
| Bought: plugs in, screws on or just sits there | 69 | CH-013, 016, 022, 028, 029, 030, 031, 032, 034, 035, 036, 037, 039, 048, 053, 055, 056, 059, 060, 062, 066, 069, 070, 072, 076, 081, 082, 100, 110; BO-001, 010, 013, 016, 027, 029, 031, 034, 035, 036, 038, 040, 041, 043, 044, 061, 068, 075; HD-001, 002, 003, 005, 006, 007, 008, 010, 011, 012, 014, 023, 026, 027, 028, 029, 030, 032, 033, 035, 038, 040 |
| Home job with skills already used: solder, melt in inserts, glue, cut foam | 57 | CH-014, 018, 019, 020, 021, 023, 027, 033, 045, 049, 054, 061, 063, 065, 067, 077, 080, 095, 096, 097, 105, 109, 116, 117, 119, 120; BO-006, 007, 011, 014, 018, 028, 030, 037, 039, 042, 048, 051, 052, 060, 063, 066, 067, 072; HN-001, 002, 004, 006, 007, 010, 011, 013; HD-013, 015, 016, 021, 039 |
| Printed by a service | 45 | CH-001, 002, 003, 004, 005, 007, 008, 009, 010, 011, 051, 058, 068, 106, 107, 108, 114, 118; BO-008, 009, 019, 020, 021, 022, 023, 024, 025, 026, 032, 033, 045, 046, 049, 053, 054, 056, 057, 058, 069, 070, 073, 074; HD-022, 024, 025 |
| **Needs one small shop job** | 1 | BO-047 |
| Tools, filament, glue | 13 | CH-057, 087, 088, 089, 090, 093, 094, 112, 113, 115; BO-071; HD-036, 037 |

A script checked that each live row appears exactly once.

**Limits of this audit.** It is a desk review: no joint was tried and nothing was measured. The lever connectors of the first version show the risk: they fitted only until the wires were drawn. The tool list comes from past messages. Prices and stock were read on 30 Dec from shop pages or search listings. Several bought parts have no confirmed arrival (the Mouser and MISUMI parcels, microphones, amplifier, camera chain).

## 6. Rule from here on

No part goes on HOLD without three things written beside it: the next step, who does it, and how it is made or joined at home.
