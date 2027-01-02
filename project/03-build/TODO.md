# To-do: what's left on the robot

**Updated 2026-12-31.** This is the only to-do list, with one exception: the chassis is being built now, so it has its own page, [chassis-todo.md](01-chassis/v1/chassis-todo.md).

- Finished things leave this list. They are in the [deliveries](BOM-deliveries.md), the [bench log](bench/README.md) and the [decisions](decisions.md). The old list with its history is in the [archive](../../archive/build-records/TODO-until-2026-12-31.md).
- Formal tests are in [bench/register.md](bench/register.md), not here.
- Whether we have a part: the `have` column of [BOM.csv](BOM.csv).

## Now: the chassis

Wheel and hold test on the right side, axle on the left side, then the first drive on the bench supply: [chassis-todo.md](01-chassis/v1/chassis-todo.md).

## To decide (you)

- [ ] **A new date for V1.** The old one, 5 December, has passed ([constraints](../00-foundation/constraints.md)).
- [ ] **The small light beside the camera.** Your V1 scope requires it ([SCOPE-17](../00-foundation/v1-scope.md)); [D-157](decisions.md#d-157) calls it optional. It's a ₹2 LED and one resistor, so I'd keep it. Say yes, or take it out of the scope.
- [ ] **Fuse and fuse holder for the finished robot**, after the first drives show the highest current. The small holders in hand stop at 6 A; the design asks for 15 A ([D-155](decisions.md#d-155), [D-156](decisions.md#d-156)).

## To buy

- [ ] **The hand-wired parts, about ₹675:** plugs with wires, one chip, 40 cm jumper wires, the flat 20-pin neck ribbon with 2 small HDMI plugs. List with links: [04-hand-wired §10](04-hand-wired/README.md#10-to-buy).
- [ ] **Wire:** soft silicone, red and black: AWG20, 2 m of each; AWG22, 3 m of each, less what you have ([05-harness §6.1](05-harness/README.md#61-thinner-fewer-wires-2026-12-23-d-149)). The two adjustable regulators wait for it.
- [ ] **microSD card** for the Pi, if you don't have a spare. Desk tests 4 and 5 need it.
- [ ] **Shop job:** one spare 60 mm D-shaft to Super Cut, cut to 26.0–26.5 mm. The message is in [D-158](decisions.md#d-158). The neck gear can't go together without it; the gear's spring is here.
- [ ] element14: cancel the leftover Micro-Fit+ parts (215759-1002, 206460-0041) if they haven't shipped. Nothing uses them.

## In the box?

Ordered, but nobody has said they arrived. Tick what you find; tell me what's missing.

| | Part | Ordered | For | Look at |
|---|---|---|---|---|
| ☐ | Battery holder, 5 A glass fuses | 30 Dec | Battery | Battery guide step A3: five measurements. They release the printed battery tray |
| ☐ | Araldite | 30 Dec | Neck hub | Both tubes in the pack |
| ☐ | Amplifier board MAX98357A (Robu 3827078) | 23 Nov | Sound | Size against its printed cradle |
| ☐ | 5 microphones INMP441 | 8 Nov | Sound | Size and which side the hole is on |
| ☐ | Sound hub bits: perfboard, 33–100 Ω, 100 kΩ | 8 Nov | Sound | – |
| ☐ | 3 A diodes SS34, 10 (Robu 3827078) | 23 Nov | ESP32's supply | – |
| ☐ | Pi 5 Active Cooler | 19 Nov | Pi | Two push pins, 4-pin plug |
| ☐ | Small case fan, 30 mm, with its 2 screws | 4 Oct | Body | Distance between its holes: 26 mm by the listing, 24 in the drawing |
| ☐ | Camera Module 3, Standard (Robu 3827078) | 23 Nov | Camera | Not the Wide or NoIR |
| ☐ | Camera adapter pair, Arducam B0091 | 20 Nov | Camera | – |
| ☐ | Metal servo horns, 25 teeth (Probots) | 19 Nov | Head | Four M3 holes; the hub at most 9.6 mm across. The servo box had one too |
| ☐ | Head bearings: 6 × 10 × 3 and 6 × 15 × 5 mm | 19, 21 Nov | Head | Spin smoothly |
| ☐ | Red push button, 16 mm (Tanotis) | 1 Nov, sent again 30 Nov | Power | Springs back. If it never came, any 16 mm one works |
| ☐ | Dot board, 9 × 15 cm (Robu 3827078) | 23 Nov | Controller | About 1.6 mm thick. Cut two 5 × 7 cm pieces. If it isn't there, buy two 5 × 7 cm boards |
| ☐ | Spools: white ASA, dark grey PLA | 21 Nov | Prints | The black PLA-CF is here |
| ☐ | Silicone sealant Anabond 666T | 21 Nov | Speaker | Doesn't smell of vinegar |
| ☐ | Cable clips, foam tape, 56 kΩ resistors | 21 Nov | Wiring | – |

The nose's small parts are on the [chassis page](01-chassis/v1/chassis-todo.md#parts-to-chase-or-check).

## Wiring and electronics

- [ ] **Expressions while looking somewhere**, on the loose servos: `bench/head.sh show3`, then `bench/head.sh follow yes curious wobble`.
- [ ] **Desk test 2 once more, with the drive motors running**, when the drive test goes on (`bench/servos.sh read`). It passed without them on 2 January.
- [ ] **Desk test 5:** the camera ribbon, once camera, adapters, ribbon and microSD card are here. **No neck part of the head prints before it passes.**
- [ ] **Camera cable, 15-way (here):** at least 136 mm long, contacts on the same side as the camera's own cable.
- [ ] **Power switch:** the bag of the 16 A one must read #2813 or HP. The 8 A one (#2812) stays on the bench.
- [ ] **Set the two adjustable regulators** before any servo goes on them: head 6.3 V; neck 11.1 V, with its input under 4 V while you turn the screw.
- [ ] **Plugs and dot board, when they come:** click and tug one of each kind. Send me their sizes; Claude checks them against the CAD.
- [ ] **Build** the dot board and the five plugs ([04-hand-wired §2, §3](04-hand-wired/README.md#2-controller-dot-board-was-pcb-10)), check that both motors' speed sensors count both ways (never tested yet, moved here on 1 January), then desk test 3 (freeze) and test 4 (Pi link and sound with the motors running).
- [ ] **Rear power:** each wire into its own hole on the power switch, on the desk ([04-hand-wired §5a](04-hand-wired/README.md#5a-rear-power-no-joints)). Practise one thick-wire XT30 joint first.

## Body

- [ ] **Claude first: redraw the 14 insert holes** in the shell and the wheel-arch pods, wider and deeper, and add a small test block with M3 holes ([D-161](decisions.md#d-161)). The battery hatch showed why: melted plastic filled the inserts.
- [ ] **Claude first: add the eight small wedge washers** that sit under the service panels' screws (BO-032). They are drawn, but in no print file.
- [ ] **Then send Gaurav the new `body_a1_asa.3mf`** (rebuilt 31 December), not an older copy, and ask his ASA price ([02-body prints](../04-print/02-body/README.md)). Before it prints, measure the speaker and the small fan.
- [ ] **Clean the PETG parts** ([receipt](../04-print/02-body/receipt-2026-12-14.md)): clear the neck shelf's slot and the camera ribbon's passage, sand the ring at the neck gear's roots flat.
- [ ] **Neck gear spring (here since 2 January):** don't cut its arms yet. Lay it flat on squared paper and photograph it straight from above; measure the height of the coil and the wire. Claude puts the real values into the 3D model, then the gear's printed half can print.
- [ ] **Three fits by hand** ([table](../04-print/03-head/README.md#before-it-prints-three-checks-with-parts-in-hand)): neck bearing in its housing, gear in the bearing, spring seat on the shaft. Stop if tight.
- [ ] **Neck servo in its frame cradle:** its walls are only 0.2 to 0.6 mm round the four screws. Pi, ESP32 and M4 nut fits at the same time.
- [ ] **Neck shelf pull test** before it carries wires ([register](bench/register.md#before-the-neck-and-body-are-loaded)).
- [ ] **Assemble in this order:** [assembly audit §2](final/v1/assembly-path-audit.md#2-build-order). The foot goes on before the frame, the neck servo before the body goes on the chassis.
- [ ] **On the first shell:** stick on the cable clips, run the microphone wires, then the four-microphone test (N9).

## Head

- [ ] **Head expressions again with the head on** (`bench/head.sh`, small ones first). First which way each servo turns its axis (`SIGN` in `mpy/expressions.py`), then the delays and the neck's half degree (`WAIT`, `STICK`). Without weight all passed on 2 January ([log](bench/README.md)).
- [ ] **Neck torque limit against neck speed**, once the neck is built: 20 % protects the printed gears but is too slow for "no" and the search ([FW-S7](04-software/firmware-requirements.md#2-servos-c3-on-its-own-servo-line)). Slow the moves or prove the gears.
- [ ] **Print the fit test** (`head-fit-test.3mf`, on your U1: 38 g in normal PLA, and the neck hub, 3 g in PETG; [D-163](decisions.md#d-163)) and send me the picks ([03-head prints](../04-print/03-head/README.md)). Nothing else of the head prints before that.
- [ ] **Try the metal parts now** ([assembly audit §3](final/v1/assembly-path-audit.md#3-metal-edges-check-before-assembly)): collar and bearings along the roll spindle, small bearing over the pivot pin, thin gear flat on glass and on the shaft. There are no spares.
- [ ] **Servo centre screws:** turn one M3 × 6 into a bare servo shaft by hand. Ten full turns or more: use them. Fewer: buy two black M3 × 5.
- [ ] Claude, after the picks: put the hole sizes into the head parts, choose print directions, export.
- [ ] Before the first full sweep: check by eye that the servo wires clear every screw, and look for rubbing after the first hour.

## Finished robot

- [ ] Weigh the robot and the wiring. Claude re-runs the balance sums with the real weights.
- [ ] Run [bench/register.md](bench/register.md), in its order, ending with the tip test.

## Claude's jobs

- [ ] Parts list: the head's printed parts and the display window have no rows yet. Until now only their weights were listed ([old head list](../../archive/build-records/head/BOM.md#not-yet-registered)).
- [ ] CAD: bring the model in line with the [list of differences](final/v1/README.md#where-the-model-differs-from-the-robot).
- [ ] CAD: the two wheel-arch pods come out of the exported STEP file as invalid solids (the source is fine). Fix before anyone else uses that file.
