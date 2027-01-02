# Delivered parts record

What arrived, when, and what was wrong with it, newest first. **Whether we have a part today is the `have` column of [BOM.csv](BOM.csv),** not here.

"Arrived" means the builder said the parcel came. It doesn't mean the part was measured or tried. The entries are as they were written: circuit boards and their plugs in them are history ([D-157](decisions.md#d-157)).

**Not logged here:** the drilled stubs and collar (25 December, [04-cnc §8](../04-print/04-cnc/README.md#8-quotes-and-orders)), the display (30 December) and the battery parts (list of 30 December, `BOM.csv` rows CH-022 to CH-029, CH-100, HN-002).

## 2027-01-02: MISUMI order

Source: the builder's chat message of 2027-01-02 ("misumi order is here").

| Article | BOM row | Note |
|---|---|---|
| Neck gear spring C-UA90R6-4-1 × 1 | BO-048 | Here. Label, arm angle and coil height not checked |
| Nose springs C-UY3-15 × 2 | CH-066 | Rejected by the builder, not used: the nose touch sensor is dropped ([D-164](decisions.md#d-164)) |

## 2027-01-02: camera cable, and what the order emails show

Source: the builder's chat message of 2027-01-02, and the shops' order emails read the same day.

| Article | BOM row | Note |
|---|---|---|
| 15-pin, 1.0 mm pitch FFC cable, Lamington Road | HD-026 | Here. Length and contact side not checked. Not the 20-pin neck ribbon HD-028, which is still to buy |
| Silicone wire, fioparts FP-1226-0029: AWG22 1 m, AWG26 2 m (both red and black), AWG28 2 m (white and yellow) | HD-021, HN-007 | Delivered 21 December |
| AWG16 wire, 4 m, and right-angle USB cable, Lamington Road | HN-007, HN-010 | Already on record since 24 November |

**Probably here, not found yet:** the MAX98357A amplifier (BO-007), 10 × SS34 (CH-105), Camera Module 3 (HD-030) and a 9 × 15 cm dot board (CH-119) were in Robu order 3827078, sent 23 November. Its charger, 45 W supply and XT30 plugs are in hand.

**No delivery email:** the red button (Tanotis, sent again 30 November, BO-018) and the 3idea spools (HD-036 and BO-071).

## 2027-01-02: Pi cooler

Source: the builder's chat message of 2027-01-02 ("the cooler fan has come").

| Article | BOM row | Note |
|---|---|---|
| Raspberry Pi 5 Active Cooler × 1, Robu, ₹569 | BO-035 | Not checked. Should have a metal heatsink, two push pins and a 4-pin plug |

## 2026-12-14: yaw step-up regulator

Source: the builder's chat message of 2026-12-14 ("U3V70A came from Robu, it's here").

| Article | BOM row | Note |
|---|---|---|
| Pololu U3V70A × 1, Robu (same order as the FE-URT-1), ₹3,489 | CH-116 | Not measured. Check the bag label reads #2890 U3V70A. Not soldered until the AWG18 input (W05t) and thin AWG20 output (W17) wire is in hand; set 11.1 V on the pot before the yaw servo is connected ([D-132](decisions.md#d-132)) |

## 2026-12-13: yaw servo

Source: the builder's chat message of 2026-12-13 ("yaw servo has arrived").

| Article | BOM row | Note |
|---|---|---|
| Waveshare ST3215-HS × 1, ThinkRobotics, ₹2,749.99 | BO-043 | Not measured. First use is the PCB-08 J5 plug and wire-order check ([D-138](decisions.md#d-138)); the dimension, B1 and B4 checks stay in the BOM row |

## 2026-12-12: Super Cut machined parts

Source: the builder's chat message of 2026-12-12 ("yes i have all three of them"). Made by Super Cut Engineering Works from the builder's Robocraze Ø6 rod and one dc3d D-shaft; ₹905 for the job ([04-cnc §8](../04-print/04-cnc/README.md#8-quotes-and-orders)).

| Article | BOM row | Note |
|---|---|---|
| Roll spindle × 1 (cut + two ground flats), ₹275 | HD-034 | Not measured. Check per 04-cnc §5: length 44.3–44.5, flats 5.45–5.50 at 90°, slides through two 696 and the collar bore |
| Pinion shaft × 2 (1 + spare), ₹210 each | BO-047 | Not measured. Length 17.3–17.5; deburr the flat edges and scuff the ends at home |
| Pitch pivot pin × 1 (cut + ground flat), ₹210 | HD-009 | Not measured. Length 11.45–11.55, flat 5.45–5.50, slides through an MR106 |

The Robocraze rod reached the builder before the cut (date not reported); about 140 mm is left. Not yet here: the two bearing caps and the fixed pinion half (S.S. Wirecut, due Monday 2026-12-14) and the turned axle stubs and collar (holes drilled 2026-12-14).

## 2026-12-08: builder's receipt list, eight lines

Source: the builder's chat message of 2026-12-08, answering the chassis parts list. No invoices, sellers, quantities or prices were given. Each row below takes its article from the order already on the BOM row.

| Article | BOM row | Note |
|---|---|---|
| Loctite 222 + 641 (Amazon.in, ordered 2026-11-19) | CH-057 | The builder said "Loctite" without saying which packs. Check both are there: 641 for the axle stub bearing seats, 222 for screws |
| Hook-and-loop one-wrap straps (ordered 2026-11-21) | CH-078 | Count, length (≥ 150 mm) and thickness (≤ 1.5 mm) not checked |
| Araldite Standard (ordered 2026-11-21) | CH-112 | Pack count not reported |
| Espressif ESP32-S3-DevKitC-1-N8 (Sharvi Electronics, ordered 2026-11-19) | CH-045 | Check the module label says N8 with no R, and the board is v1.1 (RGB LED on GPIO38) |
| Motor-driver protection set (ordered 2026-11-08) | CH-104 | Article never reported. Check for 2 × SMBJ8.5A, 2 × 100 µF ≥ 16 V and 2 × 0.1 µF |
| 2S battery protection board | CH-023 | Two HW-391 REV2.1 boards in hand (builder's photo, 2026-12-20): the FlyRobo one (order 1126014, 2026-11-27, Rs 75) and a second identical board, likely the Robocraze TIFPS0629 order (2026-11-19). Bench Lesson 5 A1/A2 done 2026-12-20 (48.0 × 19.9 mm, 3.8 mm tall); the builder skipped the cut-off, release and standby tests (2026-12-20); at the pack build check P+ to P− reads the pack voltage, and the other board is the spare |
| WAGO 221-415 lever splices (ordered 2026-11-21) | HN-006 | Quantity not reported; 3 advised (2 fitted + 1 spare) |
| Micro-Fit 3.0 housings and terminals (ordered 2026-11-21) | HN-003 | Not yet counted against the order lines on the BOM row |

**Received earlier the same day, recorded on their BOM rows:** the JST GH pre-crimped lead pack (HN-004) and the NSK 6810ZZ yaw bearing (BO-044).

**Second message the same day:** "all screws have come, zip ties have come, fioparts will come, PCB order not yet done".

| Article | BOM rows | Note |
|---|---|---|
| Every screw and grub screw on order: OnlyScrews second order (2026-11-20) plus the screws bought elsewhere the same day | Chassis CH-034, CH-039, CH-055, CH-059, CH-062, CH-069, CH-109; head HD-003, HD-006, HD-010, HD-011, HD-012, HD-014, HD-032, HD-033; body BO-013 | Not counted or measured. Check the M2 pan heads are ≤ Ø4.0 × 1.6 (D-121) and the M3 × 3 grubs are cup point |
| M2.5 × 4 brass inserts (OnlyScrews, 2026-11-29) | CH-080, BO-037 | Named in the list the builder answered. Quantity and OD (about 3.9) not checked |
| 2.5 × 100 mm zip ties (2026-11-21) | CH-072, CH-082 | |

The first OnlyScrews order (ONLSCR63381ze, delivered 2026-11-12, above) is now also marked received on its own BOM rows: CH-030/031/032/035/037/038/048/053/056/060/065/076/081. Those rows still said "receipt not established". CH-070 (wear shoe screw, never ordered) takes a spare M2 × 6 pan head from the HD-006 lot.

**Not covered by "all screws", still open:**
- From the second OnlyScrews order: the M4 nut (CH-036), the M4 × 8 inserts (CH-095), the 30 M3 × 6 inserts and the M2.5 washers (HD-007/BO-068)
- The M2 × 6 hex standoffs (CH-110)
- The M2 × 3 inserts (HD-016)
- The PCB-09 nylon standoffs from Mouser (BO-065)

**Not arrived:** the fioparts parcel: XT30 port and adapters (CH-101), XH balance leads and clips (CH-102) and the silicone wire (HD-021, which includes the AWG22). The PCB batch (D-064) is still not ordered.

**Ordered the same day, not received:** JST GH housings from Mouser India (HN-004). Part numbers and quantities were not reported.

**Reported but not clear:** the builder thinks the AWG18 wire is "done", and says the AWG22 came from fioparts. The only fioparts AWG22 on record is the 2026-11-20 silicone order for the head umbilical (HD-021: 1 m red + 1 m black). Whether either wire is in hand is not stated (HN-007).

## 2026-12-14: Fab.to.Lab, second order (two lines)

Source: the builder reports the Fab.to.Lab parcel arrived and sent a photo of the regulator's sealed bag. The order was reported on 2026-12-08 at ₹4,691.98 including ₹236 shipping; no invoice or order number has been given.

| Article | Qty | Price (cart check 2026-12-08, incl. 18 % GST) | BOM row | Note |
|---|---:|---:|---|---|
| Pololu #2572 Adjustable 4-12V Step-Up/Step-Down Voltage Regulator S18V20ALV (bag label, code 0J7886) | 1 | ₹3,026.70 | CH-097 | **Right part, confirmed from the bag label** (not the AHV or a fixed version). Bag also holds two blue 2-way screw terminals and a header strip, not used. Set 6.3 V before any servo is connected |
| Pololu #2813 Big Pushbutton Power Switch with Reverse Voltage Protection, HP | 1 | ₹1,429.28 | CH-096 | Reported in the same parcel. Bag label not yet shown: it must read #2813 / HP (problem 6) |

## 2026-12-07: Fab.to.Lab, five lines

Source: the builder's paste of the Fab.to.Lab invoice table and their statement that the parcel arrived. No order number or date was given. Prices are before 18 % IGST. Sub-total ₹6,236.63, Blue Dart insured shipping ₹200.00 (215 g), IGST ₹1,158.59, total **₹7,595.22**.

| Article (invoice wording) | Qty | Price each | BOM row | Note |
|---|---:|---:|---|---|
| Pololu 2812 / 2813 Big Pushbutton Power Switch with Reverse Voltage Protection, MP/HP, option "Current: 8A" | 1 | ₹848.00 | CH-096 | **Most likely the wrong version.** See problem 6 |
| Adafruit 4438 LSM6DSOX 6 DoF Accelerometer and Gyroscope, STEMMA QT / Qwiic | 1 | ₹1,432.62 | CH-021 | **Not the MPU-6050 that D-126 assumes.** See problem 7 |
| Pololu 4082 5V Step-Up/Step-Down Voltage Regulator S13V30F5 | 2 | ₹1,142.74 | CH-098 | Both needed (Pi, shared 5 V); no spare |
| Arducam B0210 Pi Zero camera cable set, 1.5" / 2.87" / 5.9", pack of 3 | 1 | ₹405.26 | HD-027 | The 5.9" (150 mm) cable is the one used |
| Adafruit 3297 DRV8833 DC/Stepper Motor Driver Breakout | 2 | ₹632.63 | CH-017 | The re-order after the failed 2026-11-08 payment |

Not on this invoice: the two Pololu #2572 S18V20ALV adjustable regulators (CH-097). They were reported ordered on 2026-11-08, but no shop was ever recorded. Lesson 3's step 3 (setting 6.3 V and 11.1 V) waits for them. One was ordered from Fab.to.Lab on 2026-12-08 and received 2026-12-14 (above); the yaw rail moved to the U3V70A (D-132).

## 2026-11-17: speaker receipt

The builder reports **BO-001 Visaton K 50 WP 2915 speaker, quantity 1, received**. Supplier, order number, dimensions, impedance and acoustic checks were not supplied; the BO-001 release checks remain open. This supersedes the earlier cancelled element14 order as a statement of current stock, without assuming that order was reinstated.

## 2026-11-12: six orders, 26 lines

Source: the builder's summary of supplier emails and delivery confirmations, pasted 2026-11-12.

### ThinkRobotics: TR66306, TR66406

| Article | Qty | BOM row | Note |
|---|---:|---|---|
| 25 mm DC metal encoder gearmotor, 6 V, 230 RPM | 2 | CH-014 | Already recorded as received 2026-11-01 |
| Jetson Nano 4020 cooling fan, 5 V, 4-pin, reverse-proof | 1 | none (see [problem 1](#problems)) | Accidental purchase; not selected for Makad |
| Raspberry Pi 5, 2 GB | 1 | BO-034 | |

### OnlyScrews: ONLSCR63381ze

This is the order pasted on 2026-11-01 and reconciled in [04-print hardware-order.md](../../archive/build-records/printing/hardware-order.md).

| Article | Qty | BOM rows | Demand vs stock |
|---|---:|---|---|
| M2 × 4 Phillips pan head SS304 | 15 | CH-110 (4, S13V30F5 standoffs), CH-086 PCB-12 (2), CH-111 PCB-16 (2) | 8 used, 7 spare; see [problem 4](#problems) |
| M3 × 16 Phillips countersunk SS304 | 5 | none assigned | Spare |
| M2.5 × 6 Phillips round-head laptop screw | 15 | CH-081 (4), BO-036 (4) | 8 used, 7 spare |
| Brass threaded inserts, size garbled in the summary | 10 | possibly CH-080 + BO-037 (M2.5 × 4, 8) | **Size to confirm** |
| M3 × 8 Phillips pan head SS304 | 20 | none assigned | Spare |
| M3 × 16 Allen button head SS304 | 15 | CH-053 (8), CH-109 (2), BO-027 (2), BO-029 (4) | 16 needed: **1 short** |
| 8-grid screw storage box | 1 | none | Tooling |
| M4 × 12 Allen button head SS304 | 25 | CH-035 (4) | OK |
| M3 × 12 Phillips countersunk, black-oxide steel | 25 | CH-038 (2) | OK |
| Ø4 × 8 hardened dowel pin | 8 | CH-037 (2) | OK |
| M3 × 6 slant-knurled brass insert | 15 | CH-033/061/063/067/077 (21), BO-028/030/039/063 (17) | 38 needed: **23 short**, unless the earlier M3 × 6 plain stock covers it |
| M3 × 4 slant-knurled brass insert | 35 | CH-049 (12), CH-054 (8), BO-011 (6), BO-060 (3), HD-013 (1) | 30 needed: OK |
| M3 × 6 Allen button head SS304 | 15 | CH-030 (4), CH-056 (6), CH-076 (4), CH-109 (2), BO-060 (3), HD-005 (4) | 23 needed: **8 short** |
| M3 × 8 Allen button head SS304 | 40 | CH-031 (3), CH-032 (2), CH-048 (12), CH-060 (8), CH-109 (2), BO-010 (6), BO-038 (3), BO-031 (8 if button head) | 36–44 needed: **up to 4 short** |
| Ø3 × 1.5 mm N35 disc magnet | 1 | CH-065 | OK |
| 688 ZZ bearing, 8 × 16 × 5 mm | 25 | CH-015 (4) | OK; already recorded as received 2026-11-01 |

### Order 389404 (supplier not named in the summary)

| Article | Qty | BOM row | Note |
|---|---:|---|---|
| TCRT5000 IR sensor, pack of 5 | 5 | CH-020 (1) | 4 spare |
| Sharp GP2Y0A21YK0F | 1 | CH-018 | |

### Robu: 3787165

| Article | Qty | BOM row | Note |
|---|---:|---|---|
| Samsung INR18650-25R, 2500 mAh | 3 | CH-022 (2) | 1 spare |
| BF-013A fuse holder | 4 | not in the design (CH-028 is the 0FHA0001ZXJ) | See [problem 2](#problems) |
| Littelfuse 0287005.PXCN, 5 A, 32 V ATO fuse | 5 | CH-029, chassis-test alternative only | See [problem 2](#problems) |
| EVA foam tape, 50 mm × 5 m | 1 roll | CH-079 | Thickness not stated; the row needs 1.5 mm |

### MG Super Labs: 23718

| Article | Qty | BOM row | Note |
|---|---:|---|---|
| Pololu #2691 ball caster, 1-inch plastic ball | 1 | CH-016 | |

## Not delivered

| Supplier | Article | Qty | Status | BOM consequence |
|---|---|---:|---|---|
| Tanotis | 16 mm red metal mushroom-head pushbutton | 1 | Pending; sent again 2026-11-30, arrival not confirmed (2027-01-02) | BO-018 |
| Fab.to.Lab | Adafruit #3297 DRV8833 breakout | 2 | **Payment failed**; re-ordered 2026-11-20 (builder) | CH-017 received 2026-12-07 (Fab.to.Lab, above) |
| element14 | Infineon IM73D122V01XTMA1 PDM mic | 4 | Cancelled | Fine: BO-012 is `SUPERSEDED` (D-093) |
| element14 | ADAU7002ACBZ-R7 | 4 | Cancelled | Fine: BO-004 is `SUPERSEDED` (D-093) |
| element14 | Visaton K 50 WP 2915 speaker | 1 | Cancelled | **BO-001 is still needed** and now has no source |

These items were reported ordered on 2026-11-08 but are not in this delivery: Adafruit #4438 IMU (CH-021), MAX98357A breakouts (BO-007), INMP441 × 5 (BO-066), USB-C PD adapter (BO-016), Pololu #2813 (CH-096), #2572 × 2 (CH-097), #4082 × 2 (CH-098), INA226 (CH-099), ISDT PD60 (CH-100), VM protection set (CH-104) and the SS34 Schottky (CH-105).

## Problems

1. **The Jetson Nano 4020 fan was bought accidentally and is not a Makad part.** The builder will obtain the selected official Pi 5 Active Cooler (BO-035). The Jetson fan lacks the Pi-specific heatsink and mount, and its 40 × 40 × 20 mm envelope does not fit the current compute bay without redesign. It also does not replace the BO-040 3010 enclosure fan. Keep this line as a receipt record only; do not substitute it into BO-035 or the CAD.
2. **Correction, 2026-12-30: the BF-013A does not take blade fuses.** It is a 6 A holder for 5 × 20 mm glass fuses, so it cannot replace CH-028 as written below. **The fuse and holder are for testing only.** CH-029 lists the 0287005.PXCN 5 A fuse only as a "chassis-test evaluation alternative". It is fine for a chassis-only bench run (two gearmotors at about 1.8 A stall each). It is not the full-system fuse, because coincident demand is about 16 A, so a 15 A ATOF is still needed. D-018 records that "BF-013A compatibility is not established". The CAD fuse shelf (X 52–82, Y 39–49, Z 73–99) is sized for the 0FHA0001ZXJ (about 30 × 10 × 26 mm), so measure a BF-013A against that envelope. **Measured 2026-12-18 (builder): the BF-013A with its fuse is 25 mm long, 10 mm wide and 15 mm tall, inside the 30 × 10 × 26 mm envelope; it lies flat on the CH-114 shelf, long side along it, held by the column-tunnel tie.** If it fits, it can replace CH-028, which has no India source. Only one holder and one fuse are installed; the rest are spares. These ATO fuses are not the CH-103 cell-end balance-tap fuses, which need about 1 A very-fast fuses.
3. **Some OnlyScrews stock falls short.** The order is short of M3 × 6 slant inserts (23), M3 × 6 button head (8), M3 × 8 button head (up to 4) and M3 × 16 button head (1). See the table above.
4. **The M2 × 4 screws are machine screws.** They fit the joints that go into metal threads: the S13V30F5 standoffs and the PCB-12/PCB-16 inserts. PCB-12/16 were modelled with ISO 7380 button heads (Ø3.5 × 1.1). Check the pan head (about Ø3.8 × 1.3) against the PCB-16 clearance, which is 0.3 mm at the leg foot. The direct-to-PETG M2 × 4 joints still need thread-forming screws: BO-013 mics (8) and the CH-110 audio hub (2). BO-048 still needs one M2 × 4 countersunk screw.
5. **The supplier summary has gaps.** The insert line's size is garbled, and order 389404 has no supplier name. Confirm both from the order emails.
6. **The power switch is probably the MP, not the HP (2026-12-07).** The design needs the HP, Pololu #2813: about 16 A continuous at Pololu's 150 °C MOSFET limit, and bench N1 still asks for 10 A for 10 s and 16 A for 2 s in the closed body. The invoice line carries the option "Current: 8A" at ₹848, and that is Fab.to.Lab's MP base price (the HP option added ₹427). Pololu rates the MP #2812 at about 8 A continuous at 150 °C and 4.0 A at 55 °C. Size and mass are the same, and only the MOSFETs differ, so read the item number on the Pololu bag. If it says #2812, it must not go in the robot: exchange it with Fab.to.Lab or buy a #2813. It is fine as a bench switch for loads under 4 A.
7. **The base motion sensor is the Adafruit LSM6DSOX (2026-12-07).** D-126 replaced the D-094 LSM6DSOX with an MPU-6050 because on 2026-11-22 the builder identified the ordered article as an MPU-6050 breakout. This invoice shows the Adafruit 4438 instead. Unless an MPU-6050 was also bought, D-126's premise is wrong. The LSM6DSOX can talk I2C on the same J10-7 copper (SCL GPIO8, SDA GPIO9, INT GPIO12). Only the address and WHO_AM_I change in firmware. The CH-107 pedestal takes any board up to 18 × 26 mm, so measure this board against that. The builder has been asked; the decision update waits on the answer. **Answer, 2026-12-07 (builder): the IMU is the MPU-6050, which the builder has.** D-126 stands and CH-107 stays as printed. The Fab.to.Lab LSM6DSOX is not used.

## 2026-12-17: correction, the 2026-11-20 OnlyScrews cart was never ordered

The builder listed everything in hand on 2026-12-17. Only two fastener orders were ever placed, both OnlyScrews: ONLSCR63381 (29 Oct, delivered 12 Nov) and the 2026-11-29 order (12 × M2.5 × 4 inserts and 10 × M2 × 6 F-F standoffs). M2 × 4 pan 15, M2.5 × 6 round head 15, M3 × 6 button 15, M3 × 8 pan 20, M3 × 8 button 40, M3 × 12 countersunk 25, M3 × 16 countersunk 5, M3 × 16 button 15, M4 × 12 button 25; inserts M2.5 × 4 12, M3 × 4 slant 35, M3 × 6 plain 10, M3 × 6 slant 15; M2 × 6 F-F standoffs 10; 688ZZ 25; Ø4 × 8 dowel pins 8; one Ø3 × 1.5 magnet.

- The 2026-11-20 OnlyScrews cart (recorded above and in BOM.csv as the "second order") was never placed, and neither were the screws "bought elsewhere" the same day (M3 × 5 socket, M3 × 5 grub, M2 × 3 inserts, M2 × 10). "All screws have come" on 2026-12-08 meant the two orders above.
- The first order's "brass threaded inserts, size garbled" line (10) is the 10 plain M3 × 6 inserts. The 24 BOM rows that said ordered or received from that cart now say NOT IN HAND.
- The M4 × 8 inserts were never ordered. The "M4 × 8 alloy" parts noted earlier today are most likely the M4 × 8 hard dowel pins.
- Fitted so far: all 10 plain M3 × 6 inserts and 4 or 5 of the 15 slant ones.
- What to buy for the whole robot, with spares: [fastener-count.md](fastener-count.md).

## 2026-12-21: third OnlyScrews order placed and dispatched

The builder reports the OnlyScrews order for the [fastener-count.md](fastener-count.md) buy list as placed and dispatched. Order number, date placed, price and the exact item list are not reported, so the per-row BOM statuses wait for the invoice. Chassis phase 6 (body-bolt inserts, IMU pedestal, keel and wear shoe) and the phase 7 grub and hub-cap screws wait on it.

## 2026-12-21: third OnlyScrews order arrived

The builder reports the third OnlyScrews order (the [fastener-count.md](fastener-count.md) buy list) as delivered the same day. Counted the same day: everything came and all counts match (builder). The 23 fastener rows that said NOT IN HAND (CH-034/036/039/055/059/062/069/070/095/110, BO-013/049/068, HD-003/006/007/010/011/012/014/016/032/033) are now RECEIVED in BOM.csv; HD-007 and BO-068 came as the OnlyScrews M3 washer substitutes. Chassis phase 6 is unblocked; phase 7 now waits only on the drilled axle stubs.

