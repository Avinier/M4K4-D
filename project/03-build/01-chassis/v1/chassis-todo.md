# Chassis: what's left

**Updated:** 2026-12-31 · The rest of the robot: [TODO.md](../../TODO.md) · **Done:** assembly phases 1–6 (frame, motors, caster, wheels, body-bolt inserts, motion sensor mount, keel) · **Guide:** [chassis build phases](https://claude.ai/artifact/ACB8WQ5LGTYzqgCPDshD99)

**End goal:** the chassis drives on the floor, on command, from the bench supply and the Mac, with every sensor reading. No battery or body needed.

Limits marked **(p)** are proposed today; the rest come from the design files.

| # | Task | Status | Waiting for |
|---|---|---|---|
| 1 | Driver boards mounted | **Done 23 Dec** | – |
| 2 | Motor speed sensors (encoders) | **Moved to final integration (builder, 1 Jan)**: soldered once, not tested on the breadboard | The 6-way plug and the dot board |
| 3 | Motion sensor | Ready | – |
| 4 | Floor sensor | Ready | – |
| 5 | Front distance sensor | **Paused 31 Dec (builder)**: no good signal on the breadboard yet | Beep test of its three wires (section 5) |
| 6 | Axles and wheels | **Right axle on and turning (31 Dec)**; wheels not on yet | Hold test; left axle |
| 7 | Nose touch sensor | **Left out (31 Dec, builder):** the chip's legs are too small to solder by hand | – |
| 8 | First drive | **Paused 1 Jan (builder)**: the driver boards' wires don't hold in the breadboard, second breadboard tried | A new breadboard, or the 40-pack of socket-to-socket jumper wires already on the list (BO-006), which needs no breadboard |
| 9 | Battery | Parts of it can start now (guide A2, B4, D1) | Holder and fuses, ordered 30 Dec |

**Order:** the stubs are done (25 Dec), so 6, then 8. Task 2 waits for final integration. Tasks 3 → 4 → 5 carry on alongside; the first drive needs them too. Task 7 fits in whenever its parts arrive.

## Rules for every sensor
- **Test first without solder:** whole jumper wires pushed through the sensor's holes, or the sensor's own legs in the breadboard. Never solder jumper wires on just for a test.
- **Solder only the final wires.** There is no controller board any more ([D-157](../../decisions.md#d-157)): each sensor ends in its own ready-wired plug, five plugs of five sizes ([04-hand-wired §3](../../04-hand-wired/README.md#3-five-signal-plugs-were-pcb-10s)). Use the thin wires as the guides say; when the plug arrives, cut the metal contact off and join each wire to it. For the first drive, wires go to the breadboard; plugs come when they arrive.
- ESP32 runs on USB only. All grounds joined. Signals never above 3.3 V.
- **Keep wires short:** path on the robot + 3 cm for the ends, + 4 cm only where a plug opens when the body lifts off. Slide heat-shrink on before soldering.
- The breadboard has been unreliable: put wires in the ESP32 pins' own holes and check the voltage at the far end first.

## 1. Driver boards
**Guide:** [3D steps](https://claude.ai/artifact/PdwByGbc3GTQENaW3ADNGC). **Need:** both boards, 4 × M2.5×6 screws, tape, 2 zip ties, meter, Loctite 222.

**The left motor comes loose first:** its socket hides under the rear deck. Do it before the axles; after that its two screws can't be reached.
- [x] A1–A3. Fold board R's can flat along the pin row, tape all bare joints, flag every loose wire, beep test VM–GND: no steady beep (done 23 Dec, builder)
- [x] B1–B2. Fuse shelf off, left motor's 2 screws out, slide it 10 mm inward, socket up, plug pushed fully in, meter across the motor joints reads low (about 3–20 Ω)
- [x] B3–B4. Motor back in, round boss seated in the plate hole, two screws snug with Loctite 222. No alignment plug (optional since 18 Dec); task 6's 0.19 A wheel check is the real test
- [x] C1–C2. Boards onto the posts. Control holes face front. L's screw terminal faces the middle, R's faces outward. Right motor plugged in before board R goes down
- [x] C3. Tape the 8 thin sensor wire ends one by one (11 cm is long enough for now). Zip-tie the white and blue motor wires to the deck bridges; tape the bare power ends
- [x] Tidy (23 Dec): keep the thick power wires, turn all four toward the middle, tape each end. Not shorter than L red 5 cm, L black 13.5, R red 18, R black 10. Cut both FLT wires to 2 cm and tape them

**Pass:** boards sit flat, nothing touches the deck, and a tug on the motor wires doesn't move a solder joint. No spin test here (dropped 23 Dec: breadboard trouble, and both motors have already spun on their own).

## 2. Motor speed sensors (encoders)
**When:** now that the stubs are done (25 Dec), just before the axles, so everything is wired to the ESP32 once and stays for the first drive. (The breadboard already made this test impractical on 16 Dec.)

**Moved to final integration (builder, 1 January 2027):** loose wire ends don't hold in the breadboard, so these eight wires get soldered once, to the 6-way plug. Until then their ends stay taped. First check there: both sensors count, both ways, **before the body goes on**. The left motor's plug is hard to reach once its axle is on, so a fault on that side is easier fixed by splicing the wires above the deck.

**Need:** ESP32 in its breadboard, laid on the rear deck. **No joints now:** the wires are 110 mm from the plug, about 89 mm of it above the deck, and the furthest pin is about 45 mm away.

| Motor wire | Goes to | Left pin | Right pin |
|---|---|---|---|
| Green | 3V3 | 3V3 | 3V3 |
| Yellow | GND | G | G |
| Black (A) | Signal | 15 | 6 |
| Red (B) | Signal | 16 | 7 |

- [ ] Strip and tin the thin wire ends, then push them into the ESP32 pins' own holes, one motor at a time
- [ ] When the plugs arrive: join both motors' wires to the 6-way plug: both greens to 3.3 V, both yellows to ground, then black left, red left, black right, red right. The one permanent joint (110 mm alone is just short)
- [ ] Spin each motor both ways and read the counts, **before the axles go in** (task 6): after that the left plug is hard to reach. Board L hasn't run from the program yet, so this is its first time

**Pass:** A and B both count, steadily. The count goes up one way and down the other. Write down the counts per wheel turn (about 1,144 expected).

## 3. Motion sensor (MPU-6050)
**Guide:** [3D steps](https://claude.ai/artifact/Jo7kscLAqafbnTqdgYwuxW). **Need:** MPU-6050 board (not the Adafruit LSM6DSOX), 4 whole jumpers (borrowed), 5 thin wires, foam tape. Program ready: `bench/mpy/mpu6050.py`.

**Wires:** VCC → 3V3, GND → G, SCL → 8, SDA → 9, INT → 12.
- [x] A1. Board identified from photos (23 Dec): GY-521, holes VCC GND SCL SDA XDA XCL AD0 INT. Its loose pin strips stay off
- [x] A2–A3. Pinned to the breadboard, tested over USB without solder (23 Dec): found at 0x68, 584 reads in a row, turning speed near 0. **Up/down reads 1.31 g instead of 1.00**, steady: correct it in the program
- [ ] Later, once the wires are soldered: hold it on two edges and upside down, to get the up/down correction (constant error or scale)
- [x] B1–B2. Five 15 cm wires soldered on (23 Dec): VCC red, GND black, SCL yellow, SDA blue, INT green
- [x] B3. Beep test all fine (23 Dec)
- [x] C1–C3. On its mount (photo 23 Dec): holes to the front, wires to the right and held by a zip tie on the rear deck. Clear double-sided gel tape used instead of foam. Don't unscrew the mount, its screws were melted in
- [ ] When the plugs arrive: join red, black, yellow and blue to the 4-way plug (3.3 V, ground, SCL, SDA); sleeve the green end, it isn't used. Test again, note which arrow points forward. The first drive doesn't need this sensor

**Pass:** it's found at address 0x68. Lying still it reads about 1 g in total (±0.1, after the up/down correction) and turning speed near 0 (within ±5°/s) **(p)**. Tilting the nose down changes the correct axis.

## 4. Floor sensor (TCRT5000)
**Guide:** [3D steps](https://claude.ai/artifact/QUNVWxKohpDhg2cTwrZVvw). **Need:** the blue sensor board (in hand, photo 23 Dec), 3 socket-to-pin jumpers (borrowed), 4 whole thin wires, heat-shrink, holder, 2 spacers, 1 × M2×10 screw, zip tie; for the last test 100 Ω and 3 cut-off resistor legs. Program: `bench/mpy/floor_check.py` (`module()` works, 24 Dec; `bare()` not run yet).

**Test on its board:** VCC → 3V3, GND → G, AO → 5, DO empty. **Bare sensor:** A red → 100 Ω → 3V3, K yellow → 4, C blue → 5, E black → G (the ESP32's own pull-up replaces the 10 kΩ for this test).
- [x] A1–A3. Tested on its own board, no solder: swings from 0.11 V (surface seen) to 3.16 V (nothing seen) (24 Dec). Which reading was the dark floor wasn't noted: check that in C4
- [x] B1–B2. Unsolder the sensor (four joints), find the legs A K C E, dot at A
- [x] B3–B4. Four thin wires cut to **23 cm** (path 19 + 1 to solder + 3 spare; rechecked 24 Dec), soldered and sleeved; don't trim the legs
- [x] B5. Meter: about 1 V red to yellow one way only, no beeps between wires
- [x] New keel designed (D-150, 25 Dec): the sensor, spacers and holder are one puttied piece, 15 mm tall, so the keel gets a socket for all of it. Builder: meter checks pass, the piece is inside the limits; photos show both eyes clear
- [ ] While it prints: sensor test in the hand with the ESP32 (`floor_check.bare()`), holder 7 mm above white, dark and nothing. The eyes sit deep in the holder, so this is the real proof
- [ ] Print `04-print/01-chassis/slicer/keel-sensor-socket.3mf` (1 h 10 min, 13 g PETG). Swap the keel: 4 × M3×30 screws, move the wear shoe over
- [ ] C1–C3. Piece in from below, **blob to the back**, up to the stop; putty through both side windows; wires forward and up; 3 cm loop and zip tie at the rear bridge. No M2×10 screw
- [ ] C4. Test on the robot, over a real table edge, while holding the robot. First try a resistor leg in a leftover contact; never force it

- [ ] When the plugs arrive: 3-way plug. Red alone (GPIO4 through 100 Ω), **yellow and black together to ground**, blue alone. The light is then on when GPIO4 is high; in the bench test it is on when low

**Pass:** the darkest floor gives at least 3× the signal of no floor. Pulling a wire out reads as "no floor", so the robot would stop.

## 5. Front distance sensor (Sharp GP2Y0A21)
**Guide:** [Get the nose working, 13 3D steps](https://claude.ai/artifact/LvWTTJKiNTb5XEYacRU8Ke), distance sensor only. Program: `bench/mpy/nose.py` (the ESP32 still has the older copy from before the touch chip was dropped: copy it again).

**Paused 31 Dec. Start here next time:**
- The sensor answered in step 3 (about 0.6 to 2 V as things moved in front, with some jumps to the maximum). On its final three wires it has not given a trustworthy distance yet.
- **Wrong resistors, fixed:** the first ones were 100 Ω (brown, black, black, **black**, brown). 10 kΩ is brown, black, black, **red**, brown. Measure each one before it goes in.
- **Now wired with two resistors, not three:** yellow → 10 kΩ → blue (pin 1) → 10 kΩ → G. Pin 1 sees half, so set `GAIN = 2` in `nose.py`; the guide still shows three.
- **Last reading:** pin 1 jumps between 0 V and 2.66 V, so yellow carries about 5 V and a contact drops out. Not proven why: black not reaching the sensor, or red and yellow swapped at the sensor.
- **First thing to do, USB out, meter on beep:** ESP32 5V to the socket's left pin, G to the middle, resistor 1's yellow side to the right (sensor's back to you, socket up). Wiggle each wire while it beeps. If red and yellow are swapped, swap their plugs on the breadboard.
- Pin 1 saw too much voltage for a while; it still worked in a check afterwards.

**Need:** sensor, wires, 3 × 10 kΩ resistors, 3-pin white plug (test only), nose lid, 1 × M2×8 countersunk screw.

**Wires:** Vcc → **5V**, GND → G, Vo → 10 kΩ → pin 1, with 2 × 10 kΩ in a row from pin 1 to G. Don't skip these resistors: they protect the ESP32. Three wires, **21 cm** each (path 17 + 1 + 3), soldered on the sensor's back, behind the socket.
- [ ] Test on the desk first, before soldering anything
- [ ] **Leave both mounting ears on** (31 Dec: the printed nose has a pocket for each, and they fit); solder the wires to its pins
- [ ] Run the three wires out through the nose channel, the small hole under the crossmember and up onto the front deck
- [ ] Set the sensor on the nose floor, lenses forward; fit the lid
- [ ] Test again

**Pass:** sensor output falls smoothly from about 2.3 V at 10 cm to about 0.4 V at 80 cm, with no jumps when the cable moves. Closer than 10 cm it reads wrong; that's normal.

## 6. Axles and wheels (guide phase 7)
**Need:** 2 stubs, 4 bearings, 2 caps, 8 × M3×16, 6 × M3×6, 2 × M3×10, 2 × M3×3 grub screws (as bought, no filing: D-153), Loctite 641 and 222.
- [ ] **Check the stubs first** (drilled and tapped 25 Dec, seen only in a photo): remove burrs, also inside the bore; motor shaft slides in; bearings go on with a light push (one stub has streaks on its bearing seat); a screw runs into every threaded hole by hand. There are no spares. Full list: [04-cnc README](../../../04-print/04-cnc/README.md) §8
- [x] Bearings on both stubs (builder, 27 Dec): they wouldn't start because drilling the set-screw hole raised a lip right at the stub end; the lip was shaved and the seats sanded by hand (320 then 800 grit; guide: [stub-fit page](https://claude.ai/artifact/E1XshQziV6miQ7GsQFf6XZ)). Pressed on dry and now too tight to pull off, so **no Loctite 641**. Spin test passed on all four. Stub 1 showed a small gap at the step; the set-screw hole is still clear. If the set screw catches the end of the housing's set-screw slot, file the slot end ~0.5 mm toward the flange
- [ ] Cut both caps in two through the middle (D-151: the cap can't get past the flange or the bearings now they're on). Hacksaw, rub the edges flat on sandpaper laid on a tile, deburr
- [ ] **Screws first:** two M3×16 through each cap half, halves closed round the stub (between bearing and flange), then stub, halves and screws into the housing together. With the stub already in, the screw heads can't pass its flange ([audit](../../final/v1/assembly-path-audit.md)). Housing onto the shaft, four screws finger-tight. Start the four screws a little at a time while pressing the housing on (their tips stick out about 1 mm). Set screw (D-153): started in the bare stub before the halves go on (222, tip just into the bore, back half a turn), finished down the groove, **snug only**: about 1½ turns, top 0.5 mm proud (tight in under half a turn, 1 mm proud = on the round: back out, pulse the motor, redo). Paint a line across it
- [ ] Settle the housing by turning the stub, then tighten to 0.4 N·m with the motor **stopped**
- [x] **Right side, as built (31 Dec, [D-159](../../decisions.md#d-159)):** the set screw wouldn't go in, so the stub is glued to the shaft. First run at half power, 6.0 V: smooth both ways, only the stub turns. The motor's rear end moved, so both motors got foam cushions in front and behind; second run "working well"
- [ ] Look at the right motor's **rear bracket** where it meets the frame: the photo shows a lump of melted plastic there. A crack must be fixed before driving
- [ ] Fit the battery hatch once: the front foam must not touch its edge. Hold it by hand: its four inserts are full of melted plastic and the screws don't go all the way in (builder, 1 Jan, [D-161](../../decisions.md#d-161)). The first drive works without the hatch; clear the threads before the finished robot's battery rests on it
- [ ] Right side, full power for a few seconds at 6.0 V: 0.19 A or less, foam in. Then the wheel, then the hold test
- [x] **Left motor, first run from the program (31 Dec), axle not on:** 0.07–0.08 A at half power, 6.0 V, the same as the right one (0.07 A); motor screws checked (builder). It first looked slower and less smooth than the right; the builder now calls it fine. Wired with yellow AIN1 on 42, yellow AIN2 on 41, white SLP on 21, red GND on G. Speed not counted (task 2)
- [ ] Left side: motor screws checked (31 Dec, builder). Axle on with glue, 24 h, then the same as the right side
- [ ] Wheel 0.3 N·m with 222, hub cap 0.2 N·m. Repeat on the other side

**Pass:** turns freely, no play you can feel, no rubbing. Tyre wobble 0.3 mm or less. Each motor draws **0.19 A or less** at 6.0 V, wheels off the ground.

## 7. Nose touch sensor
**Left out (31 Dec, builder):** the chip's legs are too small to solder by hand. Task 5 goes on without it, on three wires (red, black, yellow), and the guide no longer has the touch steps; the version that does is in Git at `5a086a07`. The first drive doesn't need it, but the robot won't feel a bump: drive slowly, hand on the supply switch. To add it later, take out the lid screw, the lid and the distance sensor, then set `TOUCH_FITTED = True` in `nose.py`. Ways: a phone repair shop solders the three wires, or the DRV5055 with long legs (TO-92). On paper that one fits the printed slot (4.0 × 1.5 mm body, 4.4 × 1.8 mm free) but sits about 1 mm deeper; check it in the CAD before buying.

**Need:** 2 springs, magnet, touch cap, DRV5055 chip, 1 × 100 nF (marked 104), epoxy.

**Decided 30 Dec (D-154): no circuit board**, the wires go straight on the chip.

**Wires:** power → 3V3, GND → G, signal → pin 2.
- [ ] Solder the thin wires, then test with the magnet (the chip is too small for the breadboard). Mark the magnet side that makes the reading go up: it faces the chip
- [ ] Glue the chip in its slot, before the distance sensor goes in
- [ ] Fit the magnet, springs and cap

**Pass:** steady near 1.65 V when the chip has no magnet near it. With the cap on, it triggers after 0.4–1.2 mm of push and releases before it is fully back. The cap springs back 20 times out of 20 **(p)**.

## 8. First drive
**Guide:** [3D steps](https://claude.ai/artifact/U4FQGP2rr7xpYbbuH4Y2db), 16 of them (1 Jan 2027); the speed sensors stay unconnected. Programs: `bench/mpy/drive.py` for steps C2 to C4, `bench/drive.sh` to drive by keys. Tested on the Mac with a simulated board, not on the ESP32 yet.

**Pins for this drive only:** the ESP32 rides on its breadboard and the 10 cm wires don't reach across it. Left IN1, IN2, SLP → 8, 15, 10; right IN1, IN2, SLP → 40, 45, 42 (as plugged in on 1 Jan; `bench/wires.sh` shows live which wires make contact). The robot's own pins ([04-hand-wired §2](../../04-hand-wired/README.md#2-controller-dot-board-was-pcb-10)) don't change.

**Need:** tasks 1–6 passed, long supply cable and USB cable, WAGO connectors, clear floor, a second person at the supply switch.
- [ ] Join both boards' power leads in the WAGOs: all reds in one, all blacks in the other, plus a male XT30 on red 9 cm and black 15 cm. The bench supply gets a lead with a female XT30, so the battery fits the same plug later ([Battery guide](https://claude.ai/artifact/S5SxjYwu9TENKFtit7YoHK#d1), step D1). Check polarity with the meter
- [ ] Tie both cables to the chassis so a pull can't reach a joint
- [ ] Wheels off the ground, 6.0 V, 2 A limit **(p)**: each wheel both ways, then a stop command
- [ ] On the floor, slow: forward, back, turn left, turn right, stop
- [ ] 30 minutes of gentle driving in total, with rests. Write down the highest amps the supply shows: it decides the battery's fuse
- [ ] Take the wheels and housings off once; recheck the motor face screws at 0.3 N·m. On a glued side the housing can't come off: push the motor's rear end instead, it must not move, and check the foam hasn't shifted

**Don't:** stall both motors, slam into reverse or start at full power. The bench supply can't handle it.

## 9. Battery
**Guide:** [3D steps](https://claude.ai/artifact/S5SxjYwu9TENKFtit7YoHK), 18 of them ([D-156](../../decisions.md#d-156)). **Need:** holder and 5 A glass fuses (ordered 30 Dec); everything else is in hand.
- [ ] A. Two cells within 0.05 V; holder steady when wiggled; five measurements for the later tray
- [ ] B. Slots joined and metered before the board goes on; board, charge lead, fuse, plug, all with the cells out
- [ ] C. Beep test, cells in, wake the board if it reads 0 V, first charge at 1 A on bare tile, contact test under 0.10 V per slot **(p)**
- [ ] D. After the first drive on the bench supply: strap it on, wheels up, floor, five small bumps, ten minutes

**Pass:** no reset in the five bumps; cells, fuse and plug at most hand-warm; pulling the plug stops everything.

## Chassis complete when
- [ ] Both wheels obey forward, back and stop, every time
- [ ] It drives 2 m forward and back, and turns on the spot both ways, without rubbing or snagging **(p)**. Write down the sideways drift; software corrects it later
- [ ] Floor and distance sensors still read correctly with the motors running (motion sensor: once its plug is on)
- [ ] After 30 minutes: painted lines on the set screws haven't moved, no cracks, nothing loose or too hot to touch
- [ ] Results logged in [bench/README.md](../../bench/README.md)

**May finish later:** the nose touch sensor (task 7), if only its parts are late; the speed sensors (task 2), at final integration.
**Not part of this:** the battery (task 9, its own pass list), the five signal plugs, balance weight, painting.

## Parts to chase or check
- [x] Umesh CNC: 2 stubs and the roll collar drilled and tapped (25 Dec, builder)
- [ ] MISUMI: the 2 nose springs, ordered 9 Dec
- [ ] In the box? DRV5055 chips, 3-pin white plug with wires, 3 × 10 kΩ, a capacitor marked 104, foam tape, 100 Ω

## Claude's jobs
- [x] Drive program: `bench/mpy/drive.py`, 1 Jan 2027, simulated board only; first real run is step C2 of the guide
- [ ] Battery and breadboard want the same place on top: work out where both go before task 9 step D
- [ ] Test programs. Nose: `bench/mpy/nose.py` written 30 Dec, logic checked on the Mac with a fake sensor, not run on the ESP32 yet. Motor + encoder: `bench/mpy/drive_check.py` written 23 Dec, not run on the ESP32 yet (first use: task 2)
- [ ] Bring the 3D model in line with the real chassis: [list of differences](../../final/v1/README.md#where-the-model-differs-from-the-robot)
- [ ] Mark phase 6 done in the chassis guide
