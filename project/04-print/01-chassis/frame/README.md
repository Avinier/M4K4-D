# Primary frame — parts, joints and the review layout

**State (2026-12-31): printed and on the robot.** Read this page to take it apart or to print a part again. The notes below are from the time it was designed.

> **D-158 (2026-12-31).** No ballast bar any more: skip every J12 step below (bar, two M3 × 12 screws, torque). Its two deck holes stay empty; the printed frame is unchanged. If the finished robot tips, stick-on wheel weights go in from below with the hatch off. See [D-158](../../../03-build/decisions.md#d-158).
>
> **D-128 (2026-12-03).** The +Y inner driver post snapped off the P-F print at the deck. Both inner posts now stand on a 45° corbel under the deck edge (X 36–46, from the deck's edge face at Z 53.4 to the deck top at |Y| 31.4), so they no longer hang half over the battery opening and print without support. The backing dowel in §5 and §6 is no longer needed. The front-module STL is re-exported; reprint from `chassis-frame-reprint`. See [D-128](../../../03-build/decisions.md#d-128).
>
> **D-106 (2026-11-13).** The harness features below marked D-106 (nose tunnel, W03a slot, column tie tunnel, two tie lugs) are in the re-exported front-module STL; orientation unchanged, supports 1109 mm². See [D-106](../../../03-build/decisions.md#d-106).
>
> **D-093/D-095 print note (2026-11-07).** This review predates the front-deck balance hole and the S18 tub plate. The front-module STL was re-exported with both sets of features ([D-099](../../../03-build/decisions.md#d-099), 13/13 checks): the Ø5 balance hole at (52, 47.4) through the deck, two M3 × 4 insert pilots through the deck strip at (21, ±24.5) and two M3 × 6 pilots in the front crossmember at (83, ±20). All four are vertical, so orientation and supports below are unchanged.

The frame of [chassis v1](../README.md): the front module, the rear module and the battery
hatch, and every joint they carry. This page starts the frame review (2026-10-30). §1–§4 lay
out the parts and joints. Printing, assembly order, the gap table and the check come next and
follow the [wheels](../wheels/README.md) and [axle](../axle/README.md) pages.

- **Geometry:** chassis v1, [`body_chassis_model.py`](../../../03-build/01-chassis/v1/cad/body_chassis_model.py)
  (`frame_module()`, `frame_deck()`, `frame_rail()`, `frame_crossmember()`, `battery_tub()`). The
  module split is [D-033](../../../03-build/decisions.md#d-033). Fixes from this review go in as
  droid edits in [`makad-v1.step.py`](../../../03-build/final/v1/cad/makad-v1.step.py).
- **Joints:** the [joint register](../../../03-build/01-chassis/v1/joint-register.md) (J04, J11A,
  J11B, J12, J13, J15A, J15B).
- **View:** [`chassis-frame.step.py`](http://127.0.0.1:3245/Users/avinier/robotics/makad/project/03-build/final/v1/cad?file=chassis-frame.step.py).
  Two copies: **1 assembled** and **2 exploded** (260 mm to −Y), with every part pulled out along
  the direction it is fitted. Each joint is its own group in the tree, so it can be hidden or
  isolated. The three frame prints are solid colours: front module blue-grey, rear module tan,
  hatch dark grey. Bought parts and the axle carriers (already reviewed) are pale.

Coordinates are the chassis frame: origin on the floor under the axle line, +X forward, +Y
robot-left, +Z up. The deck top is Z 56.

## 1. Print units

| Print | BOM | Size (X × Y × Z) | Volume | Material, colour | Joins to |
|---|---|---|---|---|---|
| **Front module** `CHASSIS_FRAME_FRONT_MODULE` | CH-001 | 75 × 128 × 41 mm (X 17–92, Z 32–73) | 84.0 cm³ (75.8 before D-076 and D-077) | PETG, deep slate | Carriers (J04), hatch (J11A), ballast (J12), body (J13), IMU (J15A), drivers (J15B), nose pod (J07B) |
| **Rear module** `CHASSIS_FRAME_REAR_MODULE` | CH-001 | 34 × 132 × 22 mm (X −51 to −17, Z 34–56) | 59.2 cm³ (50.4 before D-076 and D-077) | PETG, deep slate | Carriers (J04), body (J13), keel (J09A) |
| **Battery hatch** `BATTERY_TUB_BOTTOM_HATCH` | CH-011 | 54 × 93 × 1.5 mm (X 21–75, Z 30.5–32) | 7.4 cm³ | PETG, deep slate | Tub bosses (J11A), pack straps (J11B) |

The modules touch nothing but the two J04 carriers. Between them, X −17 to +17, is the open
motor bay: the motors sit in it, and the deck has no plate there.

### 1.1 Front module, feature by feature

| Feature | Where | What it is for |
|---|---|---|
| Deck plate, 4 mm | X 17–92, Y ±56, Z 52–56 | Body feet sit on it (J13); IMU and driver posts stand on it |
| Battery aperture | 39.5 × 68 mm over the pack | The pack sits flush with the deck top; the BMS is in the opening |
| Battery tub, 1.5 mm walls | X 24–68.5, Y ±36.5, Z 32–52, open at the bottom | Holds the pack sideways (J11B foam); the hatch closes the floor |
| Tub service window | +Y wall, X 26.9–49.5, Z 40–50 | The pack disconnect (CN-05) passes through it |
| 4 hatch bosses, 7 × 7 mm | (28, ±39.5) and (71.5, ±34.35), Z 32–39.5; Ø4.0 insert pilots from below (D-075; were Ø4.3) | J11A inserts |
| Front rails, 8 mm wide | X 17–80, Y ±50 to ±58, Z 32–52 (Z 35 before D-076) | Carry the deck into the carriers and the crossmember |
| J04 rail ends | X 17 face: two Ø4.0 × 7 axial pilots at Y ±54, Z 38/48 (D-075); key pocket 3.2 × 2.4 × 3.4 at Y ±51.5 | Carrier screws and key |
| J13 rib, insert and socket | X 57.5–70.5, out to Y ±64. At (64, −48): an M4 × 8 insert pilot Ø5.5 × 9 from the deck top, walled below the deck by a 45° boss ([D-077](../../../03-build/decisions.md#d-077)). At (64, +48): the Ø10.4 socket, open, for the bolt driven from below | Body bolts |
| J13 deck holes | Ø4.5 at (64, +48); pin hole Ø4.1 at (59, 42), through | Front-left bolt and the front locating pin |
| Front crossmember | X 80–92, Y ±62, Z 35–52; Z 32 up to X 90.5 (D-076) | Nose pod seat (J07B); takes caster loads into the rails |
| Pod insert pilots | Ø4.0 axial, X 85–93, at (Y ±10, Z 42) | J07B inserts (nose review) |
| Nose wire bore | Ø5 vertical at (86, −31), through crossmember and deck | Nose sensor cable riser |
| Nose wire tunnel (D-106) | 4.5 × 3 mm along Y under the crossmember, X 85–89.5, Y −33 to 3, Z 33–36 (1 mm floor on the bed, roof bridged); a notch at X 89.5–92, Y ±3.5 joins the pod channel mouth | Nose cable from the pod channel to the bore (the D-076 fill had closed it) |
| W03a deck slot (D-106) | 4.5 × 4.5 mm through the deck at X 49.5–54, Y 37.5–42, past J-PK's +X end | J-PK body half's +/− leads up to the fuse and J-BAT |
| Harness tie lugs (D-106), 2 | X 64–69, Y 33.5–37.5 and X 24–29, Y 29–33; Z 56–59, tie tunnel 3 × 1.5 along Y | W03b run; +Y power trunk (CH-082) |
| Ballast screw holes | Ø3.4 with a 90° countersink Ø6.5 at (74, ±20) | J12 |
| Driver posts, 4 × Ø7 | Z 56–66 at (41.05, ±34.04) and (41.05, ±54.36); Ø3.5 × 4.1 insert pilot (D-075; was Ø3.9) | J15B |
| Motor-lead tie bridges, 2 | X 19–24, \|Y\| 37–43, Z 56–59 | One zip tie each (CH-082) |
| Fuse bracket (D-032) | Column X 75–81, Y 40–48, up to Z 71, with a 4 × 6 × 2 mm key on top since D-130; the shelf (X 52–82, Y 39–49, Z 71–73) is the separate CH-114 print, socketed over the key; D-106 tie tunnel 3 × 1.6 along Y through the column at Z 66.5–68.1 | Main-fuse holder (ATOF) on the +Y side, one tie round column, shelf and holder |
| IMU seat | Flat deck at X 13–29, Y ±10; Ø1.6 pilots through the deck at (22, ±7.5) (D-075) | J15A |

### 1.2 Rear module, feature by feature

| Feature | Where | What it is for |
|---|---|---|
| Deck plate, 4 mm | X −41 to −17, Y ±56, Z 52–56 | Body feet (J13) |
| J13 deck holes | Pin hole Ø4.1 at (−27, −42), through the deck and boss | Rear locating pin |
| Rear rails | X −32 to −17, Y ±50 to ±58, Z 35–52; gusset X −32 to −23 out to Y ±66 | Into the carriers and the crossmember |
| J04 rail ends | X −17 face: two Ø4.0 × 7 pilots at Y ±58.5, Z 38/48 (D-075); key pocket at Y ±51.5 | Carrier screws and key |
| J13 inserts | M4 × 8 insert pilots Ø5.5 × 9 at (−22, ±48), from the deck top, walled by 45° bosses; the old sockets filled, so the J04 keys are walled again ([D-077](../../../03-build/decisions.md#d-077)) | Body bolts |
| Skid crossmember | X −48 to −32, Y ±66, Z 34–48, rising to the deck (Z 52) at X −41 to −32; the strip X −48 to −41 up to the deck top, Z 56 (D-076) | Keel seat (J09A) |
| Keel insert pilots, 4 | Ø4.0 from below at (−36.5, ±5.5) and (−44, ±5.5) | J09A inserts (keel review) |
| Cable-tie lug | X −51 to −48, Y −33 to −27, Z 36–44 | Holds the floor-sensor wires |

### 1.3 Hatch

A flat 1.5 mm PETG plate, X 21–75, Y ±46.5. Four Ø3.4 screw holes under the bosses, and four
10.4 × 11 mm strap slots beside the pack's X faces at Y ±29. It hangs in an opening in the
body shell's floor with 0.5 mm all round.

## 2. Joints

| Joint | What holds what | Hardware | Driven from | Register |
|---|---|---|---|---|
| **J04** (rail side) | Each carrier's two cheeks to the front and rear rail ends; the key locates Y/Z, the screws clamp the faces at X ±17 | 8 × ISO 7380 M3 × 8 (CH-060) into 8 × M3 × 6 inserts (CH-061) | Inside the motor bay, motor and housing off | [J04](../../../03-build/01-chassis/v1/joint-register.md#j04-lr--carrier-to-frontrear-rail-ends) |
| **J11A** | Hatch to the 4 tub bosses | 4 × ISO 7380 M3 × 6 (CH-076) into 4 × M3 × 6 inserts (CH-077) | Below, robot on its back or raised | [J11A](../../../03-build/01-chassis/v1/joint-register.md#j11a--battery-hatch-to-tub) |
| **J11B** | Pack strapped to the hatch; both drop out together | 2 hook-and-loop straps (CH-078), 2 foam pads (CH-079) | Below | [J11B](../../../03-build/01-chassis/v1/joint-register.md#j11b--battery-pack-to-tub) |
| **J12** | **Not fitted since [D-158](../../../03-build/decisions.md#d-158).** Was: steel ballast bar (9 × 60 × 19, about 80 g) to the deck underside, between the tub's front wall and the crossmember | 2 × M3 × 12 CSK (CH-038) from the deck top into tapped holes in the bar | Above | [J12](../../../03-build/01-chassis/v1/joint-register.md#j12--balance-weight) |
| **J13** | Body frame feet to both decks; 2 diagonal pins locate, 4 bolts clamp | 4 × M4 × 12 button (CH-035): three into M4 × 8 deck inserts (CH-095), one into the cassette nut (CH-036); 2 × Ø4 × 8 pins (CH-037); Loctite 222 | Three bolts from above into the deck inserts ([D-077](../../../03-build/decisions.md#d-077)). The front-left one (64, 48) is reversed: head in the rail socket, nut in the body cassette (body v1) | [J13](../../../03-build/01-chassis/v1/joint-register.md#j13--body-frame-to-chassis-deck) |
| **J15A** | M7 LSM6DSOX IMU on the CH-107 printed adapter, using the existing deck holes (D-093 Q9, D-095) | 2 × M2 × 5 thread-forming (CH-039), adapter fit to verify on receipt | Above | [J15A](../../../03-build/01-chassis/v1/joint-register.md#j15a--imu-board-to-deck) |
| **J15B** | Two Adafruit #3297 driver boards on 4 posts; motor leads tied to the deck | 4 × M2.5 × 6 (CH-081) into 4 × M2.5 × 4 inserts (CH-080); 2 zip ties (CH-082) | Above | [J15B](../../../03-build/01-chassis/v1/joint-register.md#j15b--driver-boards-and-motor-lead-restraint) |

The front module also receives the nose pod (J07B) and the rear module the keel (J09A). Their
pilots are cut into these prints, so they are listed in §1, but their joints are reviewed with
the nose and the keel.

## 3. Hardware going into the frame prints

| Item | BOM | Qty | Hole in the print | State |
|---|---|---|---|---|
| M3 × 6 slant-knurled insert, OD 4.4 (OnlyScrews) | CH-061 (J04), CH-077 (J11A) | 8 + 4 | Ø4.0 (D-075) | In hand |
| M3 × 6 insert, used for the CNC Kitchen M3 × 5.7 positions | CH-033 (front), CH-067 (rear) | 2 front + 4 rear here | Ø4.0 | In hand (nose and keel reviews) |
| M2.5 × 4 insert, OD 3.9 | CH-080 | 4 | Ø3.5 (D-075) | **Not bought** |
| ISO 7380 M3 × 8 | CH-060 | 8 | Ø3.4 in the carrier cheeks | |
| ISO 7380 M3 × 6 | CH-076 | 4 | Ø3.4 in the hatch | |
| M3 × 12 CSK, black oxide | CH-038 | 2 | Ø3.4 + 90° × Ø6.5 | |
| M4 × 12 button, M4 nut (cassette only), Ø4 × 8 pin | CH-035/036/037 | 4, 1, 2 | Ø4.5 deck at (64, 48), Ø4.1 pins | |
| M4 × 8 brass insert, OD 5.9 (OnlyScrews) | CH-095 | 3 | Ø5.5 × 9 from the deck top (D-077) | **Not bought** |
| M2 × 5 thread-forming | CH-039 | 2 | Ø1.6 through the deck (D-075) | |
| M2.5 × 6 Phillips round head (ordered candidate) | CH-081 | 4 | — | 15 ordered, shared stock; head/driver envelope pending |

## 4. Issues going in and what was done ([D-075](../../../03-build/decisions.md#d-075))

Carried over from the [chassis print list](../../../../archive/build-records/printing/chassis-prints-plan.md#before-the-first-export), plus what the
layout above turned up. Fixes are droid edits in `final/v1`, checked by
[`check_frame_print.py`](../../../03-build/final/v1/cad/check_frame_print.py): **29/29** on
2026-10-30.

| # | Issue | Outcome |
|---|---|---|
| 1 | M3 × 6 insert pilots Ø4.3 for an OD 4.4 insert (8 J04 rail ends, 4 hatch bosses): 0.05 mm of bite a side. The J04 pilots were also only 0.1 mm deeper than the insert | **Fixed.** Ø4.0, as everywhere else in the chassis. J04 pilots 7 mm deep (insert plus 1 mm); boss walls 1.35 → 1.5 mm |
| 2 | Module print orientation, on hold since D-033 | **Settled ([D-076](../../../03-build/decisions.md#d-076), §5):** front tub bottom down, rear deck down, hatch outer face down; two fills give both modules a flat bed face |
| 3 | D-033's coupon requirement against the no-test-print rule | **Settled: no coupons.** The pod seat (plate P02) tries the same M3 × 6 in the same Ø4.0 pilot before the modules print. The junctions are proved on the assembled frame by the test system |
| 4 | J13 pins and deck flatness across the two modules (≤ 0.20 mm) | **Tracked** to the J04 dry fit (measure on the real parts) |
| 5 | M2.5 × 4 inserts (CH-080) not bought; pilot Ø3.9 equals their listed OD | **Fixed in CAD** (Ø3.5, OD − 0.4). Still to buy; measure the OD on arrival and correct the pilot before export if it isn't 3.9 |
| 6 | No IMU pilots; the BOM spoke of a Ø1.6 pilot the CAD didn't have. The board's rear 4 mm (X 13–17) overhangs the motor bay | **Fixed:** Ø1.6 through the deck. The overhang is the connector end; the plug is pushed in along X, so the two screws take it. Kept |
| 7 | The 1.5 mm hatch carries the about 110 g pack | **Closed by calculation:** about 3 N per screw at 10 g; head pull-through about 400 N. The J11B inversion and shock test stays |
| 8 | Fuse shelf, a 30 mm cantilever on one 6 × 8 mm column | Was printed on support (§5): a gusset under it would fill the body's front-left foot cassette. On the 2026-12-01 print it tore off with its support, so since [D-130](../../../03-build/decisions.md#d-130) it is its own flat print (CH-114) on a key on the column |

Not ours but found here: the body's service-panel inserts (BO-063) are the same OD 4.4 insert in
Ø4.3 pilots. They go to the body print review.

## 5. Printing ([D-076](../../../03-build/decisions.md#d-076))

Every face pointing at the bed was measured for all six orientations of each print. The
check repeats the measurement for the chosen ones: a face counts as bridged when material lies
within 15 mm on both sides, or as a ledge when within 2 mm on one side; everything else needs
support. Both modules print with their layers in the XY plane, so the rails bend along the
filaments, the J04 inserts pull along the layers and the J13 bolts clamp across them.

| Print | Face on the bed | Bed | Support (tree, PETG) | Faces that must come out clean |
|---|---|---|---|---|
| Front module | **Tub bottom** (Z 32), as it sits in the robot | 2894 mm² (D-106) | 1109 mm² (D-106; the nose tunnel roof is a 9 mm² bridge): deck underside at X 17–24 (7 mm ledge on the motor bay), the two corner pockets beside the tub's front corners and round the front-left J13 socket, the tub window head (the fuse shelf was here until D-130, now CH-114). The D-077 J13 bosses print without support | J04 rail-end faces, keys and pilots; deck top (J13 feet, posts); the four hatch bosses (on the bed); J13 sockets; pod pilots and the crossmember front face |
| Rear module | **Deck top** (Z 56) | 3551 mm² | 194 mm²: the four crossmember ends beyond the deck (\|Y\| 56–66) and the tie lug | Deck top (on the bed: J13 seat); J04 rail-end faces, keys and pilots; keel pilots and the crossmember underside |
| Hatch | **Outer face** (Z 30.5) | 4915 mm² | None | Flat both sides; four screw holes; strap slots |

- **The two fills (D-076).** The front rails, J13 ribs and crossmember ran down only to Z 35,
  3 mm above the tub, so the module stood on the 1.5 mm tub walls (469 mm²) with 2588 mm²
  floating. They now run down to Z 32. The rear crossmember strip behind the deck stopped 8 mm
  short of the deck top and now reaches it. Every fill keeps 1.5 mm from the shell, the
  ballast, the pod seat and the body frame; the J13 sockets and the nose wire bore stay open.
  The old PCB-02 exclusion is retired. CH-108 is the D-095 rear-bay plate;
  [`check_bay_rear.py`](../../../03-build/final/v1/cad/check_bay_rear.py) passes
  non-interference and its 0.2 mm minimum check. A direct final-tree CAD distance
  check on 2026-11-07 measured **4.3 mm** from the rear frame module to CH-108
  (and 53.17 mm from the front module), so the stated 1.5 mm exclusion holds
  for the frame modules and rear-bay plate as modeled.
  Together they add 14.6 cm³, about 8 g, low in the frame.
- **Why not other faces.** Front deck-down: the posts and fuse bracket stand on the deck top.
  Front on an end or a side: the tub walls become 20 mm ledges (1400–2000 mm² each). Rear
  bottom-down: the deck is a 15 mm ledge over the motor bay (1499 mm²).
- **Why the supports stay.** A 45° wedge under the front X 17–24 ledge would meet the encoder
  plug if the motor arrives with its header turned +X (D-072). Filling the rear crossmember
  ends would touch the carriers and the body frame. A gusset under the fuse shelf would fill
  the body's front-left foot cassette, so D-130 made the shelf its own flat print instead.
- **Bed-face holes.** The rear J13 holes (Ø4.5) and rear pin hole (Ø4.1) open on the bed, so
  elephant's foot narrows them. Use the slicer's elephant-foot compensation. When the body goes
  on, push a Ø4 pin (CH-037) into the pin hole from the deck top. If the lip stops it, shave the
  lip with a craft knife; a Ø4.1 drill turned by hand is only needed if the pin still won't go.
- **Inner driver posts.** The two posts at Y ±34.04 stand half over the battery aperture
  (edge \|Y\| 34.0). Since [D-128](../../../03-build/decisions.md#d-128) each stands on a 45° corbel under the deck edge, so
  it prints without support and needs no backing when its insert goes in. (Before D-128 they printed
  on a little support, and the +Y one snapped off the first print.)
- **Printer.** Both modules fit the A1 (256 mm); the front is 75 × 128 × 41 mm as it lies.
  Settings (walls, infill, hole compensation) go in with the settings column for the whole
  chassis list.

## 6. Assembly and service

Every step's tool path is modelled across the key's corners and checked against the CAD in the
state the step is done in, by [`check_frame_assembly.py`](../../../03-build/final/v1/cad/check_frame_assembly.py)
(50/50 on 2026-10-31). That check found that the rear J13 nuts couldn't be held once the carriers
were on, and that their sockets had cut away the rear J04 key seats: the three top-driven J13
bolts now go into M4 inserts in the deck ([D-077](../../../03-build/decisions.md#d-077)).

**Tools:**
- 2 mm hex key, straight and L (16 mm short leg): J04 and J11A (ISO 7380 M3).
- 2.5 mm hex key: J13 (ISO 7380 M4).
- Phillips driver to suit the ordered CH-081 M2.5 × 6 round heads: J15B. The CAD check used the modelled low-head screw/key; confirm the received head and actual driver envelope before assembly.
- PH1 screwdriver: J12 (M3 countersunk). PH0 or T6, to suit the screws received: J15A.
- Soldering iron with M2.5, M3 and M4 insert tips.
- Craft knife for the rear pin hole's bed-face lip (a Ø4.1 drill by hand only if the pin still won't go, §5).
- Torque screwdriver covering 0.15–0.6 N·m with 1.5, 2 and 2.5 mm hex and PH1 bits.

**Torques** ([D-078](../../../03-build/decisions.md#d-078); J04 from [D-072](../../../03-build/decisions.md#d-072)). Most of these screws clamp printed PETG or an insert in it, so they are low and set, not "as tight as it goes":

| Screw | Into | Torque |
|---|---|---|
| J04 carrier, M3 × 8 | Rail insert | 0.3 N·m |
| J11A hatch, M3 × 6 | Boss insert, through the 1.5 mm hatch | 0.2 N·m |
| J12 ballast, M3 × 12 countersunk | Tapped bar, head in the deck seat | 0.3 N·m |
| J13 body, M4 × 12 | Deck insert, or the cassette nut | 0.6 N·m, Loctite 222 |
| J15B driver board, M2.5 × 6 | Post insert, through the board | 0.15 N·m |
| J15A IMU, M2 × 5 thread-forming | The deck, Ø1.6 pilot | Snug: stop when the head seats |

**Consumables:** Loctite 222 (J13 bolts).

### A. The modules on the bench

1. **Clean up the prints:** remove the supports (§5). The rear pin hole waits for the body: try
   the pin then (§5, bed-face holes).
2. **Inserts, each flush:**
   - J04, 8 × M3 × 6: from the rail-end faces (X ±17), along X, before the carriers.
   - J11A, 4 × M3 × 6: into the tub bosses from below.
   - J13, 3 × M4 × 8: from the deck top at (−22, ±48) and (64, −48).
   - J15B, 4 × M2.5 × 4: from above into the post tops. The two inner posts stand on their
     D-128 corbels, so nothing is needed behind them.
   - The pod (2) and keel (4) inserts: see the nose and keel pages.

### B. Before the modules are joined

3. **Ballast (J12): skip, no bar since [D-158](../../../03-build/decisions.md#d-158).** As it was: push the bar up from below into the pocket between the tub's front wall
   and the crossmember, its flat face against the deck underside. Drive the two M3 × 12
   countersunk screws from the deck top with the PH1. The hatch must be off: the bar drops
   past its front edge.
4. **IMU (J15A).** Seat M7 on the CH-107 printed adapter and fasten the adapter to the
   existing deck holes with two M2 × 5 thread-forming screws into the Ø1.6 pilots.
   Check connector direction and received-board fit before tightening.

### C. Join the modules (J04)

5. **Carriers.** As in the [axle page §4B](../axle/README.md#b-carrier-and-motor), step 4:
   keys into the rail-end pockets, then the four M3 × 8 per carrier from the motor bay with the
   L-key, short leg in the screw, long leg up through the open bay, at 0.3 N·m. Do it before the
   motors: a motor body blocks every one of these keys.
6. **Check the deck tops across the bay.** A straightedge across both decks at each side and
   along the centre: no gap over 0.20 mm (issue 4, the J13 seat).

### D. Axle, drivers, nose and keel

7. **Motors and axle stacks:** the [axle page](../axle/README.md) §4B–§4E.
8. **Driver boards (J15B).** Each board on its two posts, terminal block as drawn, two
   M2.5 × 6 with the 1.5 mm key. Tie the motor leads through the deck bridge behind each board.
9. **Nose pod and keel:** the [nose](../nose/README.md) and [keel](../keel/README.md) pages.

### E. Body frame (J13)

10. **Body assembly step 1** ([body CAD README](../../../03-build/02-body/v1/cad/README.md)):
    lower the main body frame onto the rear pin and its three feet, and drive the three M4 × 12
    into the deck inserts from above with the 2.5 mm key, a drop of Loctite 222 on each. This
    comes before the body electronics and the shell: they cover these keys.
11. Slide in the front-left foot cassette, fit its pin from below, and drive its M4 × 12 up
    from below into the cassette's nut. A notch in the hatch edge ([D-078](../../../03-build/decisions.md#d-078)) lets the bolt and
    its key pass with the hatch on.

### F. Pack and hatch (J11B, J11A), last

12. Strap the pack to the hatch (J11B), plug the CN-05 disconnect through the tub's +Y window,
    lift the hatch into the tub and drive its four M3 × 6 from below with the 2 mm key. The
    keys reach them with the body on.

### Service

| To do | Steps | Body |
|---|---|---|
| **Pack** | Robot on its back. Four hatch screws out from below; lower the hatch with the pack strapped on; unplug CN-05 through the +Y window | On |
| **Ballast** | Body off; pack and hatch out; two screws out from above; drop the bar | Off |
| **IMU, driver boards** | Body off; unplug; screws out from above | Off |
| **Body** | Reverse §E and the body steps after it: shell and electronics first, then the front-left bolt from below (hatch on, through its notch) and the cassette, then the three bolts from above; lift off the pins. The pack stays in | — |
| **Carrier or modules apart** | Motor out (axle page §5), then the four J04 screws from the bay | Off |

- **Inserts are reusable;** a stripped one is reheated and replaced with the iron.
- **Loctite 222** on the J13 bolts breaks loose with a hand key; clean and re-apply when refitting.

## 7. Gaps found on 2026-10-30/31 and their fixes

All fixes are droid edits in [`makad-v1.step.py`](../../../03-build/final/v1/cad/makad-v1.step.py);
the chassis source is unchanged. Checks: [`check_frame_print.py`](../../../03-build/final/v1/cad/check_frame_print.py)
(pilots and printing) and [`check_frame_assembly.py`](../../../03-build/final/v1/cad/check_frame_assembly.py)
(J13 and tool access).

| # | Gap | Fix | Decision | Checked by |
|---|---|---|---|---|
| A | M3 × 6 insert pilots Ø4.3 for OD 4.4 (J04 ×8, J11A ×4); J04 pilots 0.1 mm deeper than the insert | Ø4.0; J04 7 mm deep | [D-075](../../../03-build/decisions.md#d-075) | print §1–2 |
| B | M2.5 × 4 pilots Ø3.9 = the insert's OD | Ø3.5 | [D-075](../../../03-build/decisions.md#d-075) | print §3 |
| C | No IMU pilots (the BOM spoke of Ø1.6) | Ø1.6 through the deck | [D-075](../../../03-build/decisions.md#d-075) | print §4 |
| D | D-033 asked for coupons, against 04-print rule 5 | No coupons; the pod seat tries the M3 × 6 first | [D-075](../../../03-build/decisions.md#d-075) | — |
| E | 1.5 mm hatch carrying the pack | Closed by calculation: about 3 N per screw, about 400 N pull-through | [D-075](../../../03-build/decisions.md#d-075) | — |
| F | Module orientation on hold since D-033 | Front tub bottom down, rear deck down, hatch outer face down | [D-076](../../../03-build/decisions.md#d-076) | print §7 |
| G | The front module stood on its tub walls (469 mm² of bed) | Rails, ribs and crossmember down to Z 32: 2901 mm² | [D-076](../../../03-build/decisions.md#d-076) | print §7–8 |
| H | Rear crossmember strip an 8 mm ledge off the bed | Up to the deck top | [D-076](../../../03-build/decisions.md#d-076) | print §7–8 |
| I | Fuse shelf, a 30 mm cantilever | Printed on support; a gusset would fill the body's foot cassette. Superseded by D-130: separate flat print CH-114 | [D-076](../../../03-build/decisions.md#d-076), [D-130](../../../03-build/decisions.md#d-130) | print §7 |
| J | Inner driver posts half over the battery opening | Kept; back with a Ø3 dowel while pressing the insert | [D-076](../../../03-build/decisions.md#d-076) | assembly §8 |
| J2 | The +Y inner post snapped off the first print (2026-12-02) | 45° corbel under each inner post; dowel retired | [D-128](../../../03-build/decisions.md#d-128) | check_d128 11/11; assembly §8 |
| K | Rear J13 nuts can't be held with the carriers on; their sockets had cut away the rear J04 key seats (6 % inner wall) | M4 × 8 inserts in the deck at the three top-driven bolts; sockets filled; key pockets re-cut | [D-077](../../../03-build/decisions.md#d-077) | assembly §1–2, §6 |
| L | Half of each new insert pilot stood in air below the deck | 45° cone bosses; pin holes kept through | [D-077](../../../03-build/decisions.md#d-077) | assembly §1 |
| M | Front-right J13 nut reachable only with the hatch off | Same inserts as K | [D-077](../../../03-build/decisions.md#d-077) | assembly §6 |
| N | Front-left J13 bolt can't come out with the hatch on | Ø9.2 hatch-edge notch | [D-078](../../../03-build/decisions.md#d-078) | assembly §6 |
| O | No torques except J04 | Set for J11A, J12, J13, J15A, J15B (§6) | [D-078](../../../03-build/decisions.md#d-078) | — |

**Not fixed here:**
- **Mass register:** the fills, bosses and inserts add about 17 cm³ of PETG (about 10 g at the
  register's 0.571 g/cm³), low in the frame. `CHASSIS_PRIMARY_FRAME` (219.1 g) lives in the
  chassis source; update it from the scale when the modules are weighed.
- **Body side:** the body's `check_body_frame_fit.py` still models the J13 nuts (it reads the
  chassis source), and the body's service-panel inserts (BO-063) sit in Ø4.3 pilots. Both go to
  the body print review.

## 8. Still open (physical)

| What | How | Where |
|---|---|---|
| M3 × 6 in Ø4.0 | First on the pod seat (plate P02): flush, square, no spin at the screw's torque. If loose or tight, slicer hole compensation, then the modules | Rule 5 |
| M2.5 × 4 (CH-080) and M4 × 8 (CH-095) inserts | Buy; measure the OD. If it isn't 3.9 / 5.9, correct the pilot (OD − 0.4) before export | D-075, D-077 |
| J04 key fit and deck flatness | Keys seat by hand; deck tops coplanar to 0.20 mm across the bay (§6 step 6) | J04, issue 4 |
| J13 | Pins go into their Ø4.1 holes (the rear one's bed-face lip shaved if needed); body lifts off cleanly; inserts hold 0.6 N·m without turning | J13 |
| J11B | Inversion and shock with the strapped pack; strap and foam sourcing (CH-078, CH-079) | J11B |
| J12 | Received countersunk head against the 90° seat | J12 |
| J15A | M2 × 5 thread-forming sample (CH-039, still a candidate) in the Ø1.6 pilot | J15A |
| J15B | 20 N tug on a motor lead goes into the tie, not the terminal block | J15B |
| Junctions | Rail-to-crossmember and deck loads, on the assembled frame | [Test system](../../../../archive/build-records/chassis/testsystem.md) |
| Mass | Weigh both modules and the hatch (rule 6); update the register | Rule 6 |

The frame review is complete in CAD. The combined [nose](../nose/README.md) and
[keel](../keel/README.md) review also completed J07–J10 (D-079–D-081). See the
[hardware order reconciliation](../../../../archive/build-records/printing/hardware-order.md) for current ordered quantities and remaining hardware.
