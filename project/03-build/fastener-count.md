# Fastener and insert count, whole robot

Counted 2026-12-17 against the builder's own list of what is in hand. Every screw, insert, standoff, washer, nut and pin in the robot, from the CAD where it is modelled (the final/v1 droid tree for the chassis and body, the head layout model plus the D-102/D-107/D-120/D-121 droid edits for the head), and from the BOM rows where it is not. Spares: 3 to 5 per article, more for the small, easy-to-lose or easy-to-ruin parts (M2 inserts, grub screws).

**In hand** is what came from the only two fastener orders ever placed, as the builder listed it on 2026-12-17: OnlyScrews ONLSCR63381 (29 Oct) and the 2026-11-29 OnlyScrews order (the 12 M2.5 × 4 inserts and 10 M2 × 6 standoffs). The 2026-11-20 OnlyScrews cart (M4 × 8 inserts, 30 M3 × 6 inserts, the M2 pan heads, M3 × 30, M3 × 10, grub screws, M4 nuts, M2.5 washers, M2 × 25 and more) was recorded in the BOM as an order but was never placed (builder, 2026-12-17), and the screws reported the same day as bought from another seller (M3 × 5 socket, M3 × 5 grub, M2 × 3 inserts, M2 × 10) were never ordered either. Both are counted here as not in hand.

**Already fitted** (builder, 2026-12-17): the 10 plain M3 × 6 inserts and 4 or 5 of the 15 slant-knurled M3 × 6. They are still counted in "have", against the positions they fill.

**RECEIVED (builder, 2026-12-21): everything on the "To buy" list below came and all counts match.** The whole robot's fasteners are now in hand, with the spares in the Buy column. (Before: the third OnlyScrews order was placed and dispatched the same day.) Order number, date placed, price and the item list were not reported; taken to be the "To buy" list below until the invoice says otherwise. On arrival, count it against this table.

## To buy

| Article | Need | Have | Buy |
|---|---:|---:|---:|
| M2×4 pan head | 27 | 15 | **17** |
| M2×5 pan head | 14 | 0 | **18** |
| M2×6 pan head | 29 | 0 | **34** |
| M2×8 pan head | 11 | 0 | **15** |
| M2×8 countersunk | 1 | 0 | **4** |
| M2×10 pan head | 1 | 0 | **4** |
| M2×20 pan head | 4 | 0 | **7** |
| M2×25 socket head | 4 | 0 | **7** |
| M2×16 socket head (check thread first) | 4 | 0 | **7** |
| M2.5×5 socket head | 2 | 0 | **5** |
| M2.5×8 pan head (only if the laptop screws don't fit, see below) | 3 | 0 | **6** |
| M3×3 grub, cup point | 4 | 0 | **9** |
| M3×5 grub, cup point | 1 | 0 | **4** |
| M3×6 socket head SS304, filed to 5 mm (no SS304 M3×5) | 2 | 0 | **5** |
| M3×6 button head | 26 | 15 | **16** |
| M3×10 button head | 2 | 0 | **5** |
| M3×16 button head | 16 | 15 | **5** |
| M3×30 socket head | 4 | 0 | **7** |
| M4 nut | 1 | 0 | **4** |
| M2×3 insert (OnlyScrews OD 3.8; pilot set by the coupon) | 48 | 0 | **55** |
| M2.5×4 insert (OD 3.9) | 10 | 12 | 0 (2 spare) |
| M3×4 insert (OD 4.4) | 35 | 35 | **5** |
| M3×6 insert (OD 4.4) | 42 | 25 | **22** |
| M4×8 insert (OD 5.9) | 3 | 0 | **6** |
| M3 washer, galvanised, 3.2 × 6.5 × 0.8 (servo ears) | 8 | 0 | **12** |
| M3 washer, SS304, 3.2 × 7 × 0.5 (mic boards) | 8 | 0 | **12** |
| Ø2 × 10 hard dowel, cut to 4, 5 and 8 mm | 3 | 0 | **6** |
| Ø3 × 1.5 N35 magnet | 1 | 1 | 0 (no spare) |

297 pieces in all (OnlyScrews substitutes of 17 Dec applied). Need and Have are whole-robot totals; Buy is the shortfall plus spares.

**Check before buying these:**

- **Yaw drive hub to the servo horn: M3 × 6, not M2 × 16 (D-152, 2026-12-28).** The horn is tapped M3. Use the four M3 × 6 from the servo's box, or the M3 × 6 button heads (31 in hand, 26 used elsewhere, so 1 spare left). Never longer than 6 mm. The seven M2 × 16 bought for this are spares.
- **M2 × 5 for the yaw 11.1 V board:** 4 are an allowance. Its U3V70A mount isn't designed yet (D-132).
- **M4 × 8 inserts:** must be about 5.9 mm across for the 5.5 mm deck holes.
- **M3 × 6 inserts:** slant-knurled (OnlyScrews SKU 3DPBIM3-6) hold better than the plain ones.
- **M2 × 4 pan heads for the 4 front bearing retainers:** the pockets were drawn for button heads (an open D-121 check); pan heads may sit 0.3 mm proud.

**OnlyScrews substitutes (17 Dec, after checking their range):**

- **M2 × 3 inserts:** theirs are 3.8 mm across, not 3.6. Before the head prints, melt a few into a test block with Ø3.2 and Ø3.4 holes. If Ø3.2 bulges, change `INSERT_R` in `03-head/v1/cad/details.py` and re-run `check_fasteners.py`.
- **Servo horn centre screws:** no SS304 M3 × 5 socket. File 1 mm off an M3 × 6 (nut on the thread first) so it still goes 3.8 mm into the servo shaft. Black alloy-steel M3 × 5 also works.
- **Yaw rotor screws:** the rotor is printed with Ø4.8 × 2.0 head pockets. Try the in-hand M2.5 × 6 laptop screws first; if the heads don't drop in, buy the pan heads and open each pocket by hand with a 5.5 mm drill bit. Not socket heads: 2.5 mm tall, they'd hit the cable cassette wall under the rotor.
- **Washers:** no M2.5 × Ø6 anywhere at OnlyScrews. Servo ears take the 6.5 × 0.8 galvanised M3 washer: 0.05 mm to the case wall, M2 grip 2.7 mm (2.4 minimum). Mics take the 7 × 0.5 SS304 M3 washer: `check_mic_bosses` re-run with it 64/64. The 6.5 × 0.8 failed there, putting 4 screw heads 0.2 mm from the frame. The 7 mm one would hit the servo case wall.
- **Ø2 pins:** shortest at OnlyScrews is 10 mm, and every pin sits in a blind hole sized to it. Cut with an abrasive disc or ask Munna Diemaker; the factory-chamfered end goes into the hole.

## Enough already

| Article | Need | Have | Spare |
|---|---:|---:|---:|
| M2.5×6 round head (laptop) | 8 | 15 | 7 |
| M3×8 button head | 36 | 40 | 4 |
| M3×8 pan head | 8 | 20 | 12 |
| M3×12 countersunk | 2 | 25 | 23 |
| M3×16 countersunk | 0 | 5 | 5 |
| M4×12 button head | 4 | 25 | 21 |
| M2×6 F-F hex standoff | 4 | 10 | 6 |
| Ø4 × 8 dowel pin | 2 | 8 | 6 |
| 688ZZ bearing | 4 | 25 | 21 |

The 8 service-panel screws are counted as M3 × 8 **pan** heads from the 20 in hand: they sit on printed wedge washers, and the CAD head (Ø5.6 × 1.8) is close to a pan head's (about Ø5.5 × 2.1). Check one on the printed panel. If it doesn't sit right, use button heads, which leaves 40 − 44 = 4 short, so buy 9 more M3 × 8 button heads.

## Where each one goes

### M2 screws

| Article | Part of robot | Where | Qty |
|---|---|---|---:|
| M2×4 pan head | head | cut to M2×3: pitch pivot retainer (HD-010) | 2 |
| M2×4 pan head | head | front bearing retainers | 4 |
| M2×4 pan head | head | ear hidden mounts | 4 |
| M2×4 pan head | head | PCB-12 head controller board | 2 |
| M2×4 pan head | body | mic boards (BO-013) | 8 |
| M2×4 pan head | body | 5 V boards on standoffs (CH-110) | 4 |
| M2×4 pan head | body | audio hub (CH-110) | 2 |
| M2×4 pan head | body | PCB-08 keeper (D-107) | 1 |
| M2×5 pan head | chassis | head 5.5 V board (S18V20ALV) | 4 |
| M2×5 pan head | chassis | yaw 11.1 V board (U3V70A; mount not designed, allowance) | 4 |
| M2×5 pan head | body | 5 V boards into the tray (CH-110) | 4 |
| M2×5 pan head | head | ear trim screws | 2 |
| M2×6 pan head | chassis | IMU pedestal | 2 |
| M2×6 pan head | chassis | wear shoe | 1 |
| M2×6 pan head | head | servo ears (HD-006) | 8 |
| M2×6 pan head | head | yoke legs to disc (HD-011) | 4 |
| M2×6 pan head | head | roll horn to hub (HD-032) | 4 |
| M2×6 pan head | head | rear cover | 4 |
| M2×6 pan head | head | ear screws | 4 |
| M2×6 pan head | head | camera bracket | 2 |
| M2×8 pan head | head | front skin (lower pair) | 2 |
| M2×8 pan head | head | cable clamp in the head (HD-024) | 2 |
| M2×8 pan head | body | yaw servo to frame (BO-061, low head) | 4 |
| M2×8 pan head | body | yaw bearing clamp ring (BO-049) | 3 |
| M2×8 countersunk | chassis | nose pod lid | 1 |
| M2×10 pan head | chassis | floor sensor bezel | 1 |
| M2×20 pan head | head | cut to 18.5: display frame (HD-014) | 4 |
| M2×25 socket head | head | roll bearing cartridge | 4 |
| M3×6 button head or the servo's own (D-152; was M2×16) | body | yaw drive hub to servo horn (BO-061) | 4 |

### M2.5 screws

| Article | Part of robot | Where | Qty |
|---|---|---|---:|
| M2.5×5 socket head | body | PCB-09 on its standoffs | 2 |
| M2.5×8 pan/socket head | body | yaw rotor to hub (BO-058) | 3 |
| M2.5×6 round head (laptop) | chassis | motor driver boards | 4 |
| M2.5×6 round head (laptop) | body | PCB-10 controller carrier | 2 |
| M2.5×6 round head (laptop) | body | Raspberry Pi 5 (2 holes; the other 2 take PCB-09 standoffs) | 2 |

### M3 screws

| Article | Part of robot | Where | Qty |
|---|---|---|---:|
| M3×3 grub, cup point | chassis | wheel stubs (CH-055) | 2 |
| M3×3 grub, cup point | head | roll hub collar (HD-033) | 2 |
| M3×5 grub, cup point | head | roll spindle (HD-012) | 1 |
| M3×5 socket head | head | servo horn centre screws (HD-003) | 2 |
| M3×6 button head | chassis | motor faces | 4 |
| M3×6 button head | chassis | battery hatch | 4 |
| M3×6 button head | chassis | wheels to stubs | 6 |
| M3×6 button head | chassis | regulator plate, rear pair | 2 |
| M3×6 button head | body | yaw cartridge flange (BO-060) | 3 |
| M3×6 button head | head | pitch horn to yoke leg (HD-005) | 4 |
| M3×6 button head | head | head disc to yaw hub | 3 |
| M3×8 button head | chassis | carriers to rails | 8 |
| M3×8 button head | chassis | caster base | 3 |
| M3×8 button head | chassis | nose pod to crossmember | 2 |
| M3×8 button head | chassis | tyre clamp rings | 12 |
| M3×8 button head | chassis | regulator plate, front pair | 2 |
| M3×8 button head | body | wheel-arch pods (BO-010) | 6 |
| M3×8 button head | body | electronics tray (BO-038) | 3 |
| M3×8 pan head | body | service panels (BO-031; head Ø5.6 × 1.8 on a printed wedge washer) | 8 |
| M3×10 button head | chassis | hub caps | 2 |
| M3×12 countersunk | chassis | ballast bar (deferred) | 2 |
| M3×16 button head | chassis | bearing housings and caps | 8 |
| M3×16 button head | body | rear-bay plate | 2 |
| M3×16 button head | body | feet cassette | 2 |
| M3×16 button head | body | shell to frame | 4 |
| M3×30 socket head | chassis | keel | 4 |

### M4

| Article | Part of robot | Where | Qty |
|---|---|---|---:|
| M4×12 button head | chassis | body to chassis | 4 |
| M4 nut | chassis | body to chassis, front-left foot | 1 |

### Heat-set inserts

| Article | Part of robot | Where | Qty |
|---|---|---|---:|
| M2×3 insert (OD 3.6) | head | head: servo ears 8, rear 4, ears 4 + hidden 4 + trim 2, front 4 + 2, bearing retainers 4, cartridge 4, yoke legs 4, pivot retainer 2, camera 2, PCB-12 2, cable clamp 2 | 48 |
| M2.5×4 insert (OD 3.9) | chassis | driver posts | 4 |
| M2.5×4 insert (OD 3.9) | body | Pi tray (BO-037) | 4 |
| M2.5×4 insert (OD 3.9) | body | PCB-10 carrier uprights | 2 |
| M3×4 insert (OD 4.4) | chassis | motor carrier plates | 8 |
| M3×4 insert (OD 4.4) | chassis | wheel rims | 12 |
| M3×4 insert (OD 4.4) | chassis | regulator plate, rear pair | 2 |
| M3×4 insert (OD 4.4) | body | wheel-arch pods (BO-011) | 6 |
| M3×4 insert (OD 4.4) | body | yaw frame plate (BO-060) | 3 |
| M3×4 insert (OD 4.4) | body | yaw hub, for the head disc (BO-060) | 3 |
| M3×4 insert (OD 4.4) | head | roll spindle boss (HD-013) | 1 |
| M3×6 insert (OD 4.4) | chassis | chassis frame (phase 1 rows 2, 4 front, 6, 7, 8, 9) | 23 |
| M3×6 insert (OD 4.4) | body | rear-bay rail | 2 |
| M3×6 insert (OD 4.4) | body | feet cassette (BO-028) | 2 |
| M3×6 insert (OD 4.4) | body | shell posts (BO-030) | 4 |
| M3×6 insert (OD 4.4) | body | tray lugs (BO-039) | 3 |
| M3×6 insert (OD 4.4) | body | service panels (BO-063) | 8 |
| M4×8 insert (OD 5.9) | chassis | deck, body bolts (CH-095) | 3 |

### Washers, standoffs, pins, bearings, magnets

| Article | Part of robot | Where | Qty |
|---|---|---|---:|
| M2.5 washer, Ø6 × 0.5 | head | servo ears (HD-007) | 8 |
| M2.5 washer, Ø6 × 0.5 | body | mic boards (BO-068) | 8 |
| M2×6 F-F hex standoff | body | 5 V boards (CH-110) | 4 |
| Ø2 × 4 steel dowel | body | yaw pinion pre-wind peg (BO-072) | 1 |
| Ø2 × 5 steel pin | head | roll hard stop (no BOM row yet) | 1 |
| Ø2 × 8 steel pin | head | pitch hard stop (no BOM row yet) | 1 |
| Ø4 × 8 dowel pin | chassis | body locating pins | 2 |
| 688ZZ bearing | chassis | wheel axles | 4 |
| Ø3 × 1.5 N35 magnet | chassis | nose touch sensor | 1 |

## Method

- Chassis and body: every leaf of `module_checks.droid_tree(with_modules=True)` whose label is a screw, insert, standoff, washer, nut or pin (692 leaves surveyed). The page check in `visuals/chassis-assembly` confirms the chassis insert lengths from the CAD (M3 × 4 = 4 mm, M3 × 6 = 6 mm).
- Head: `layout_model.build_parts(catalog=False)` (127 parts) less the C2 tray screws removed by D-102, plus the droid head edits: PCB-12's 2 × M2 × 4 (D-102), the head cable clamp's 2 × M2 × 8 and 2 inserts (D-107), the roll horn's 4 × M2 × 6 and 2 × M3 × 3 (D-120), the M2 × 3 pivot retainers (D-121). Every head M2 screw ends in an M2 × 3 insert (head fastener audit, `03-head/v1/cad/generated/fastener-stack.json`).
- From BOM rows where the CAD has no part: the audio hub's 2 × M2 × 4 (CH-110), the yaw rotor screws (BO-058), the pre-wind peg (BO-072). The enclosure fan's 2 self-tapping screws come with the fan (BO-041) and are not counted.
- Not counted: the mass-trim washers and tungsten ear slugs (bought when the head is weighed), screws that come with bought parts (power switch nut, terminal screws).
