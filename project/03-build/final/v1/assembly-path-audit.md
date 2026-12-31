# Assembly audit: can it be built, in order, with the parts and tools in hand?

**2026-12-27 · after [D-151](../../decisions.md#d-151) (axle bearings and cap) · covers everything after the wheels, plus the open axle steps**

Method:
- **Order:** each part, with only what is already fitted at that step, is searched for any straight or dog-leg way out ([check_assembly_paths.py](cad/check_assembly_paths.py), **44/44**). It flags the D-151 cap as a control. The new traps below were repeated with exact solids. Every modelled screw was also tested for backing out with the rest of its assembly on.
- **Strength:** finite-element runs on the pinion shaft in its printed hub and on the roll collar; hand calculations elsewhere. The FE set-up matches beam theory within 5 % on a test bar. All loads and plastic strengths are estimates (`E`).
- **Not covered:** tilting a part in, hand room, loose wires, real print sizes. Nothing here is measured.

## 1. Traps found

| # | Step | What the guide said | What the CAD shows | Do this |
|---|---|---|---|---|
| T1 | **Axle, next step** | Stub in the housing, halves in, then four M3 × 16 | The screw heads overlap the Ø21 flange by 1.2–1.3 mm. No screw can go in or come out once the stub is in the housing | Put 2 screws through each half, close the halves round the stub, then push stub, halves and screws into the housing together |
| T2 | Body front-left foot | Body frame on, then slide the foot outward under the fuse shelf | A cable-tie lug on the front deck (X 64–69, Y 33.5–37.5) stops it after 1.2 mm; the regulator plate is behind that | Foot first, slid in from the left side. Then lower the body frame over it |
| T3 | Roll collar | Bearing block, then roll servo and coupler | With the servo bolted in, the horn and collar can move 2.5 mm; the spline needs 3.3 mm. They can't ride in on the servo either (Ø20 through a 15.6 mm window) | Collar + horn into the gap first, then the servo from behind into it |
| T4 | Yaw servo | "From below" | Straight up it hits the frame 20 mm early. With the body on the chassis there is no way in at all | On the bench: start about 7 mm forward, raise, slide back for the last 20 mm. Finish it before the body goes on the chassis |
| T5 | Pinion glued with 641 | Loctite 641 on the aluminium half | The shell, the bearing cartridge and the servo are all locked in while the pinion is on. 641 holds that half with about 150–270 N (`E`), and Henkel advises against it on thermoplastics (stress cracking); PETG is all round it | No glue until the yaw tests pass. The head disc sits 0.4 mm above the peg, so it can't come off |
| T6 | Collar set screws | Two M3 × 3 from +Y | Fine at D-120; since D-131 the servo-bus plugs sit in the key's path | Tighten them before the servo hub board is plugged in |
| T7 | Balance bar "later" | Fit only if the robot tips | Its screws would go in from above, under the regulator plate, the tray and the Pi | **Solved ([D-158](../../decisions.md#d-158)):** stick-on wheel weights go in from below, hatch off, body on |

Confirmed fine: battery pack, four M4 body bolts, bearing cartridge, neck gear, skins, display frame, head into the yoke, pivot pin, horn screws, leg screws, disc screws.

## 2. Build order

**Axle (each side).** 2 × M3 × 16 through each cap half → halves round the stub, between bearing and flange, shanks pointing inward → all of it into the housing → housing onto the shaft and plate → set screw → settle → tighten → wheel → hub cap.

**Body frame.** Fan → tray and Pi → yaw servo (with drive hub and shaft) and its four screws → foot onto the chassis from the left → body frame down over it → side screws, three M4 from above, pin and M4 from below.

**Yaw stage.** Bearing into housing → clamp ring → neck gear from above → rotor from below → cartridge down over the shaft → three flange screws → **shell on** → pre-wound pinion → neck liner → head disc and legs. To take the shell off later: head, disc and pinion first.

**Head, on the bench.**
1. Bearings and end plates into the block (the rear plate can't be reached later); block onto the pitch frame.
2. Horn to collar, four M2 × 6 from the horn side.
3. Collar into the gap, held on the leftover Ø6 rod through the bearings. Roll servo from behind onto the spline; four ear screws. Rod out.
4. M3 × 5 centre screw through the bearings, on a 2.5 mm key at least 50 mm long.
5. Pitch servo, sideways into its open bracket from the front and below (it can't pass straight through: the cable nozzle catches).
6. Spindle from the front, two collar set screws, then the cradle and its set screw.
7. Servo hub board and plugs. Lower skin → display frame → upper skin → cover.
8. Head into the yoke with the ears off → horn screws → pivot pin → retainer → ears.

## 3. Metal edges: check before assembly

No spares for the collar, spindle, pin or aluminium pinion half.

| Part | Where the lip or burr will be | Test now |
|---|---|---|
| Roll collar | Two M3 holes break into the Ø6 bore (the same fault as the stub); four M2 holes on the horn face | Slide the spindle right through from both ends. Tight: scrape the hole mouths inside the bore, don't sand the bore. Horn sits flat, no rock |
| Roll spindle | Along the edges of both ground flats | Both 696 bearings slide the whole length, from each end. Stone the flat's edges if not |
| Pivot pin | Along its full-length flat | MR106 slides over it |
| Aluminium pinion half | Bright ring at the peg hole; it runs 0.2 mm above the printed half | Lower face flat on glass. Slides on the D-shaft |
| Pinion shaft | Cut, chrome-plated ends | Half and bearing-side parts slide on from both ends |
| Ø2 pins (4, 5, 8 mm) | Cut end | Factory end goes in first |

## 4. Printed holes round metal parts

The Ø16.0 bearing seats on the axle printed at 15.6–15.9, and were redrawn at 16.3. The later parts are drawn the old way:

| Joint | Metal | Hole in CAD | State |
|---|---|---|---|
| Yaw bearing in housing | 65 | 65.1 | Printed: try it now |
| Neck gear in yaw bearing | 50 | 50.0 (spigot) | Printed: try it now |
| Pinion shaft in drive hub | 5 | 5.0 | Printed: too tight for glue; reprint due |
| Roll bearings in block | 15 | 15.1 | Not printed |
| Pivot bearing in leg | 10 | 10.1 | Not printed |
| Spindle and pin D-holes | 6 | 6.1 | Not printed |
| Stop pins | 2 | 2.0 | Not printed: size from the fit test; whole 10 mm pins, pushed in flush (D-158) |

Never press a bearing on dry to "see if it fits". Slip it on by hand or stop.

## 5. Strength

| Joint | Load | Result (`E`) | Verdict |
|---|---|---|---|
| Pinion shaft in drive hub, as drawn (3 mm in solid plastic + 2 mm in a 0.5 mm-wall collar) | 0.30 N·m, the planned limit | Plastic 10 MPa | Holds, if the bond holds |
| Same | 1.96 N·m, servo stall | 64 MPa | **Breaks** (printed PETG about 25 across layers) |
| **Redrawn hub ([D-152](../../decisions.md#d-152)), 14 mm D-socket** | 0.30 / 1.96 N·m | 4 / 27 MPa | Holds; about 20 across the layers |
| Old hub's grip against turning | any | Round bore: only the epoxy (CH-112) stops it | Fixed by D-152 |
| Roll collar, 0.59 N·m roll stall | set screws just touching | 33 MPa | Fine |
| Roll collar, set screws cranked to about 0.5 N·m (800 N each) | clamp | 180–230 MPa | At 6061-T6's limit, and our grade is unknown: **snug only, about 0.2 N·m** |
| Spindle in the printed cradle | 0.20 / 0.59 N·m | 22 / 66 MPa on the flat | Fine in use, marginal at stall |
| Aluminium pinion half on its flat | 0.30 N·m | up to 164 MPa ([D-136](../../decisions.md#d-136)) | Fine at the limit, not at stall |

The metal is not the weak point; the plastic holding it is. The 0.30 N·m yaw limit is a CAD assumption. **Corrected 2026-12-28:** firmware rule FW-S1 already asks for a torque limit, but its 1.5 A candidate allows about 1.2 N·m, four times what the gears are sized for. FW-S7 now says to start at 20 % or less with the pinion on. Don't turn the head by hand with the yaw servo on.

Tools: no metal-to-metal press is left. The yaw peg is an M2 × 4 grub screw glued into the aluminium half ([D-158](../../decisions.md#d-158)).

## 6. Builder's answers (2026-12-28)

1. **Drive hub:** redrawn, [D-152](../../decisions.md#d-152).
2. **Head prints:** fit test first, [04-print/03-head](../../../04-print/03-head/README.md).
3. **Balance weight:** nothing until the robot is tip-tested. If it tips, stick-on wheel weights from below ([D-158](../../decisions.md#d-158)); the body stays on. Firmware caps the acceleration until then (FW-B5).
4. **3D page:** phase 7 corrected. Its own motion was replayed on the CAD at 401 moments with no overlap. That also showed the set screw catching the plate's groove by 0.2 mm, so the housing stays 0.3 mm loose until the set screw is in.
