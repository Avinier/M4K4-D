# Chassis v1 joint register

**Status:** working engineering register, not a fabrication release. It records the joint architecture in current CAD and source documents, including gaps between them. “Defined in CAD” means geometry and intended load path exist; it does not mean fit, strength, service access or physical tests have passed. Materials and orientations are defined by the completed 04-print reviews (D-070–D-081); printer-specific settings and per-part exports remain. The builder reports motors, bearings and 1.5 mm EVA foam received on 2026-11-01; motor/bearing measurements and first-part fits remain open. See the [hardware order reconciliation](../../../04-print/01-chassis/hardware-order.md).

**Coordinates:** chassis origin at axle line on floor; +X forward, +Y robot-left, +Z up. Counts are for one chassis unless noted. “Open” names detail or evidence still required before release.

## Summary

| ID | Interface | State | Main release gate |
|---|---|---|---|
| J01 L/R | Motor face to carrier | Provisional CAD | Motor pattern, screw engagement, clamp and alignment |
| J02 L/R | Bearings, housing, cap and stub | Designed; fits provisional | Supplier drawing/lot, first-housing fit, retention and endplay |
| J03 L/R | Motor shaft to stub to wheel | Designed; fit/torque provisional | Motor fit, shaft coupling, runout and reversals |
| J04 L/R | Carrier to front/rear rails | Defined in CAD | First-part fit, insert pull-out and loaded stiffness/clearance |
| J05 | Front crossmember to rails | Integrated by D-033: one front-module print, no hardware | Assembled junction and pod/crossmember load proof |
| J06 | Rear crossmember to rails | Integrated by D-033: one rear-module print, no hardware | Assembled junction and impact/torsion proof |
| J07A | Ball caster to pod | Defined in CAD (D-011) | Received-caster measurement, insert pull-out, load tests |
| J07B | Pod to front crossmember | Defined in CAD (D-011) | First-part insert fit, physical tool access and load test |
| J08A | Range sensor to pod | Defined in CAD (D-011) | Vibration retention and lens alignment |
| J08B | Nose cap/snap fingers/Hall sensing to pod | Defined in CAD (D-011, D-013) | Bench trip point, spring return, finger fatigue, removal cycles |
| J08C | Sensor lid to pod | Defined in CAD (D-011) | Dry-fit, removal cycles, screw strip torque |
| J09A | Rear keel to rear crossmember | CAD defined (D-014) | First-part insert fit; skid load and impact test |
| J09B | Rear TCRT cartridge to keel | CAD defined (D-014, D-016); soldered lead, no board | Optical height on real floors |
| J10A | Wear shoe to keel | CAD defined (D-014); PETG recommended (D-017) | Retention and abrasion test |
| J10B | TCRT guards to keel | CAD defined in the J09B bezel (D-014) | Floor-strike and sensor-protection test |
| J11A | Battery hatch to tub | CAD defined (D-028, D-030) | First-part boss insert fit; retention test with the strapped pack |
| J11B | Battery pack to tub | CAD defined: strapped to the hatch (D-030) | Shock/inversion test, hook-and-loop strap sourcing and received foam fit, safe removal |
| J12 | Balance weights to the tub's front wall | Stick-on wheel weights, no screws ([D-158](../../decisions.md#d-158)) | Only after a tip test; adhesion after bumps |
| J13 | Body frame to chassis deck | M4 × 12 into deck inserts at three bolts, cassette nut at the front-left (D-030, D-077) | Verify head seat, pin fits, insert fit and lift-off |
| J14 | TPU tyre to wheel rim | Designed in wheel CAD | Material/process fit, clamp, creep and runout |
| J15A | IMU board to deck | Modeled | Board-hole confirmation and screw fit |
| J15B | Driver boards and motor-lead restraint | CAD defined (D-030, D-031) | First-part insert fit, tug/vibration test, service dry run |
| J16 | Decks to rails | Integrated by D-033: deck and rails are one print per end | Deck coplanarity across the carriers; bending/racking proof |

## Detailed interfaces

### J01 L/R — motor face to carrier

- **Parts/load path:** ThinkRobotics MOT3001-6V230RPM motor face to integrated printed carrier plate. Motor reaction torque passes through face screws into carrier; wheel radial load is carried by the separate bearing stack.
- **Location/joint:** assumed Ø7 pilot boss in Ø7.6 plate opening (0.3 mm nominal radial float); two assumed M3 face holes at ±8.5 mm on axle line. Motor floats until aligned: since [D-071](../../decisions.md#d-071) the printed alignment plug (CH-089) in the bearing seat holds the shaft on the housing axis while the face screws are tightened; the housing then comes off for the cartridge. [D-072](../../decisions.md#d-072): the plug is a close sliding fit (Ø15.96 in the tuned seat), so the motor ends up within 0.05 mm of the bearing axis; the housing screws are tightened only after the stub is on the shaft and the set screw is in, so the housing takes up its own refit error.
- **Hardware/clamp:** 2 × ISO 7380 M3 × 6 button heads per motor (CH-030, [D-030](../../decisions.md#d-030); was DIN 7984), through Ø3.6 holes with Ø6.5 × 2.2 counterbores, into assumed 5 mm-deep motor threads. The Ø5.7 × 1.65 head sits 0.55 mm below the plate face. Modeled stack gives ~3.2 mm thread engagement after 2.8 mm clamp. Loctite 222 proposed (CH-057). 0.3 N·m, checked once after the run-in with the housing off ([D-072](../../decisions.md#d-072)); on a side whose stub is glued to the shaft the housing can't come off, so that check isn't possible ([D-159](../../decisions.md#d-159)).
- **Rear end ([D-159](../../decisions.md#d-159)):** soft foam cushions (CH-121) between the motor can and the frame, 19.8 mm behind and 11.8 mm in front. They only stop the rear end moving; they carry no wheel load and are never a hard wedge.
- **Material/access/service:** PETG carrier; received motor threads unconfirmed. Reach the screws with a straight 2 mm key through the cap key holes, housing slots and plug notches (D-071; with the bearings and stub in, the keys are blocked). Remove axle cartridge/wheel-side stack as needed, then motor inward per J04. Tool access is not dry-run.
- **Proof/state:** CAD architecture present. Measure received motor face pattern, pilot, threads/depth and gearbox envelope; inspect counterbore walls and verify drag/current before and after final tightening. **Open until motor receipt and fit test.**

### J02 L/R — bearing pair, housing, cap and stub

- **Parts/load path:** two OnlyScrews-listing 688 ZZ bearings (CH-015; 8 × 16 × 5) per side, printed housing CH-051, aluminium cap CH-052, steel stub CH-012 and carrier. Radial load: stub → races → housing → cap screws/carrier. Axial loads: stub shoulder/compound and housing shoulder/cap.
- **Location/joint:** Ø8 k5 stub seats at |Y| 76.51–86.51; Ø9.5 shoulder locates inner rings. Housing outer seat Ø16 × 10 mm is tuned on the first housing with the real bearings (D-071, no coupons); housing screw holes Ø3.2 (D-071); outer rings captured between housing shoulder and cap. Cap Ø12.5 land must contact outer ring only. No preload intended. Set-screw station is |Y| 74.8 so its Ø2.5 tap drill clears the first bearing face by 0.46 mm; verify the actual turned hole edge and bearing-land transition before release. A shared 0.01 mm axial datum offset avoids a degenerate mirrored housing boolean and is far below process tolerance.
- **Hardware/clamp:** 4 × ISO 7380 M3 × 16 screws ([D-072](../../decisions.md#d-072); were M3 × 18) and four M3 × 4 heat-set inserts per side (CH-053/054; eight each total). Outward inner-ring retention is Ø8 k5 plus Loctite 641; no circlip modeled. Loctite 222 proposed on screws/set screw (CH-057). Housing screws 0.4 N·m (D-072).
- **Material/fit/access/service:** housing is PETG with printer-specific fit settings pending; cap 1.2 mm aluminium. Try the real bearings in the first housing and correct with XY hole compensation (D-071); housing printed inboard face down. Replace by removing wheel, set screw, four cap screws, then slide housing/cartridge outboard; press bearings off via inner rings.
- **Proof/state:** D-012 selects the OnlyScrews 688 ZZ listing, with stock observed on 2026-09-30 and recorded in the [project BOM](../../BOM.csv); the page still omits maker, drawing and load rating. Confirm the supplied lot; check fit, shield contact, race drag, runout, endplay ≤0.10 mm target and the 0.46 mm set-screw-hole edge margin. Pull inner-ring/stub joint to 100 N for 10 s with <0.10 mm relative motion. **Designed; bearings received per builder (four installed); measured lot, physical fit and retention open.**

### J03 L/R — motor shaft to stub to wheel

- **Parts/load path:** motor 4 mm D-shaft → EN8/C45 stub CH-012 → flange → wheel web CH-004. Torque passes through set screw on motor flat and three wheel screws into wheel.
- **Location/joint:** Ø4.05 H8 bore gives 8 mm shaft engagement; DIN 916 screw bears on flat at |Y| 74.8 (D-012, maintaining tap-drill edge clearance to the wider bearing). Ø10 g6 stub spigot locates wheel in Ø10 H7 hub bore; flange Ø21 since D-071 (Ø24 blocked the housing-screw key); stub shoulder/bearing stack establish axial datum.
- **Hardware/clamp:** 1 × ISO 4029 M3 × 3 cup-point set screw per side, faced to 2.5 mm so it sits flush with the Ø8 stub, with Loctite 222 (CH-055/057, [D-030](../../decisions.md#d-030)), 0.6 N·m and a painted witness mark ([D-072](../../decisions.md#d-072)). It sweeps 1.54 mm past the face-screw heads; an unmodified M3 × 3 would sweep only 1.07 mm; 3 × ISO 7380 M3 × 6 into flange per side (CH-056; six total), modeled 2 mm thread engagement. One central ISO 7380 M3 × 10 per side (CH-059, [D-033](../../decisions.md#d-033)) retains the hub cover, not the torque joint: it threads 6.9 mm into an M3 hole tapped 8 mm deep in the stub's spigot end, and two moulded pegs clock the cap. It replaced six M2 × 6 thread-forming screws.
- **Material/access/service:** turned steel stub; wheel/carrier candidate PETG, tyre TPU. Access set screw through housing slot with 1.5 mm key after wheel removal; a 0.5 mm notch in the carrier hub clears the key (D-071). Wheel removal: cap off (one screw), three M3 screws out, pull from spigot. Stub drawing/STEP ready in `final/v1/fab/` (D-071); quote/manufacture open.
- **Proof/state:** nominal CAD checks exist. Verify motor shaft fit, spigot, concentricity, runout ≤0.30 mm TIR and no set-screw mark shift after 200 reversals. **Design defined; coupling/torque proof open.**

### J04 L/R — carrier to front/rear rail ends

- **Parts/load path:** one integrated printed motor plate/front cheek/rear cheek carrier per side joins the rail ends of the front and rear frame modules (D-033); the carriers are the only parts joining the two modules. Load path: tyre/stub/bearings → housing/cap → carrier → keyed rail faces and screws/inserts → rails → crossmembers/deck/body.
- **Location/joint:** datum at X = ±17 mm. Each cheek has a 2 × 3 × 2.5 mm key; rail pocket 2.4 × 3.4 × 3.2 mm (0.2 mm nominal side clearance, 0.7 mm end allowance). Key locates Y/Z; screws clamp faces.
- **Hardware/clamp:** two ISO 7380 M3 × 8 button heads at Z = 38/48 at each of two interfaces ([D-030](../../decisions.md#d-030); was DIN 7984); 6 mm axial M3 rail inserts. Four screws/inserts per side, eight each total (CH-060/061). Cheek holes R1.7, recess R2.95 × 2.1 for the Ø5.7 head; insert pilot Ø4.0 × 7 mm in the final CAD ([D-075](../../decisions.md#d-075); the chassis source still draws Ø4.3 × 6.1 with a 1 mm tip relief).
- **Material/access/service:** one PETG carrier per side joining the front and rear PETG module prints; printer-specific settings pending. Screws are reached from motor-relief bay after removing motor and wheel-side stack; carrier withdraws toward chassis centre. Final tool access is CAD-checked (D-077/D-078); physical access and cheek strength remain to prove.
- **Proof/state:** nominal CAD architecture defined. First-part targets (no separate coupons, D-075): key seats by hand, face gap ≤0.10 mm, rails coplanar ≤0.20 mm, no bottoming/cracks/spin after three cycles. Insert pull-out ≥100 N. At service loads 31 N radial/8 N lateral: deflection ≤0.25 mm and wheel gap ≥1.5 mm; at 2× proof no crack/movement and residual set ≤0.10 mm. **Physical gates open.**

### J05 — front crossmember to front rails (integrated, D-033)

- **Now:** the front crossmember, both front rails and the front deck with its battery tub are one print, `CHASSIS_FRAME_FRONT_MODULE` ([D-033](../../decisions.md#d-033)). The crossmember rises from Z 51 to the deck underside at Z 52, so deck, rails and crossmember are continuous. Caster pod loads enter the crossmember and pass straight into rails and deck.
- **Removed:** the 3 × 8 × 10 mm rail tongues and crossmember pockets, the two ISO 7380 M3 × 16 screws (CH-073, retired) and their two M3 × 6 tongue inserts (CH-077). The tongue inserts had only 1.85 mm of wall.
- **Proof/state:** `cad/check_frame_fasteners.py` row `frame_modules_are_single_prints` checks that the module is one solid and that no J05 hardware remains. **Open:** printer-specific settings and the assembled pod/crossmember load test. Module orientation is closed by D-076; no separate junction coupon (D-075).

### J06 — rear crossmember to rear rails (integrated, D-033)

- **Now:** the rear skid crossmember, both rear rails and the rear deck are one print, `CHASSIS_FRAME_REAR_MODULE` ([D-033](../../decisions.md#d-033)). Under the deck (X −41 to −32) the crossmember rises from Z 48 to Z 52, so the module prints deck-down without a floating crossmember. The widened rail ends (X −32 to −23) stay as gussets into the crossmember.
- **Removed:** the rail tongues and pockets, the two ISO 7380 M3 × 20 screws (CH-074, retired) and their two tongue inserts (CH-077).
- **Proof/state:** as J05. **Open:** assembled rear-crossmember skid impact and twist test; no separate junction coupon (D-075).

### J07A — Pololu #2691 caster to printed pod

- **Parts/load path:** the vendor base's top face seats on the 6 mm pod seat (Z 29–35). Ball reaction goes into the pod through that face; the screws only clamp.
- **Location/joint:** three holes at 120° on the 14.08 mm bolt circle (0°, 120° and 240° about X 110). Pololu's drawing 2691 shows a 2.7 mm web with Ø6.3 counterbores from the ball side, and the model now includes them.
- **Hardware/clamp:** 3 × ISO 7380 M3 × 8 (CH-031), driven from below through the web into 3 × OnlyScrews M3 × 6 inserts, OD 4.4 (CH-063, D-079). The inserts are pressed from the seat face into Ø4.0 bores and sit flush with it. Thread engagement is 5.3 mm. Button heads sit 0.43 mm off the ball ([D-011](../../decisions.md#d-011)).
- **Access/service:** from below with the body on and nothing else removed.
  1. Unsnap the housing (ball and rollers come with it).
  2. Undo the three screws with a 2 mm hex key.
  3. Lower the base.

  `final/v1/cad/check_nose_keel_assembly.py` checks the final geometry, keys and removal paths (D-081).
- **Print:** pod seat face down, 1264 mm² bed, no support (D-080).
- **Proof/state:** CAD defined; `check_layout.py` → `ball_screws_thread_into_seat_inserts`. **Open:**
  - measure the received #2691 (web, counterbore, hole Ø);
  - first P02 seat insert fit and retention, no coupon (D-075, D-079);
  - static, drop and threshold tests at 2.55 kg with limits set first.

### J07B — pod to front crossmember

- **Parts/load path:** the pod's rear face bears on the crossmember front face at X 92. The caster and nose loads enter the crossmember.
- **Location/joint:** two horizontal M3 axes at Y ±10, Z 42, driven +X → −X from inside the sensor pocket.
- **Hardware/clamp:** 2 × ISO 7380 M3 × 8 (CH-032): 3 mm of pod wall plus 5 mm in 2 × OnlyScrews M3 × 6 inserts, OD 4.4 (CH-033, D-079). The inserts sit in Ø4.0 crossmember bores, 7 mm deep, giving 0.2 mm/side of knurl interference. This closes the old insert-location conflict: the inserts are in the crossmember.
- **Access/service:** sensor and lid out. Use a shortened 2 mm L-key: 8 mm from the head face to bend at X 104.65, long leg up. The −Y lid boss blocks a straight key. **Body off** for tool entry: the shell band blocks it even with the front panel removed. Both entry paths and a 60° inward swing (toward the pocket centre) are checked (D-081).
- **Proof/state:** CAD defined. **Open:** first-part insert retention, dry-run access and load test.

### J08A — front range sensor to pod

- **Parts/load path:** the GP2Y0A21YK0F (CH-018), modeled from its vendor STEP ([D-027](../../decisions.md#d-027)), sits directly on the pod floor (Z 35) with its lenses forward and its connector up. Both mounting ears stay on and sit in the pod's side slots (D-154, 2026-12-31; D-027 had them trimmed). The CAD still shows the sensor without them.
- **Location/joint:** the pocket walls locate the body in Y. It has 0.25 mm per side ahead of X 122.1 (±15.0) and 0.7 mm per side behind (±15.5). The lid underside (Z 49) is 1 mm over the body top (Z 48) and 0.5 mm over the connector, with its hump, so the lid retains the sensor as well. No separate clip. The nose wires are soldered to the sensor with no plug. They run rearward inside the lid hump, then down behind the sensor (X 109–114.5) to the floor channel.
- **Access/service:** J08B cap off, then J08C lid off. Lift the sensor straight up with its soldered lead. The Hall board (J08B) can only come out after the sensor, whose body stands over its slot. The lead and the Hall pair leave as one cable to the NOSE plug:
  - through a round-cornered slot in the pod's back wall (Z 32–35, 1 mm flared mouth);
  - under the crossmember;
  - up a Ø5 bore through the crossmember and deck at (86, −31);
  - into the sensor trunk, and on to the 5-way NOSE plug (D-157).
- **Proof/state:** CAD defined; the removal path is swept in `nose-service.md` (subset C, D-027). **Open:** lead strain relief; vibration retention; lens alignment on the print.

### J08B — nose touch cap and contact sensing to pod

- **Parts/load path:** the cap (CH-007) slides on the pod's constant-section nose (X 122.5–128.5) with a 0.5 mm running gap. A push travels 3.0 mm rearward until the cap's inner face stops on the pod face.
- **Retention and return:** two vertical snap fingers, 2.0 × 16.5 mm, hold the cap. Their 0.8 mm hooks ride in flank slots, at about 2.2 % strain for a 1 mm spread. Two selected RS PRO 821245 springs (CH-066: OD 2.75, wire 0.25, free length 15.7 mm) sit at Y ±3, with modeled installed gaps 9 mm at rest and 6 mm at the stop. Preload, stop force, unsupported-length behavior and return need physical checks; the old Ø3 × 10 / force estimate does not describe the selected spring.
- **Removal:** spread the finger tips and slide the cap forward.
- **Sensing ([D-013](../../decisions.md#d-013)):** contactless, so nothing bottoms out.
  - A selected Ø3 × 1.5 N35 magnet (CH-065) sits in the cap wall.
  - A DRV5055 linear Hall sensor (CH-019; Z3 fitted since 2026-11-19, designed for A3) is glued bare (D-154) in a slot in the seat's front face. The final slot/relief retain D-059 and D-063; `check_d157_no_boards.py` checks the chip and magnet clearances.
  - The current source treats +12 mT as a bench starting threshold only; measure the selected magnet/board/spring assembly before choosing the released trip point. See [nose-hall-board.md](research/nose-hall-board.md).
- **Print:** top down (+Z): 145 mm² bed and 33 mm² support at the visor underside; keep finger slits free. Nose face down leaves the fingers starting over their slits (D-080).
- **Proof/state:** CAD defined; `check_nose_joints.py` → `touch_cap_sweeps_3mm_rearward` (includes the magnet clearance at the stop), `touch_cap_running_clearance`. **Open:**
  - bench trip point 0.4–1.2 mm;
  - spring rate and return;
  - snap-finger fatigue;
  - removal cycles;

### J08C — sensor lid to pod

- **Parts/load path:** the lid (CH-003) carries only cover and contact loads.
- **Location/joint:**
  - a rear 12 × 1.5 × 2 mm tongue drops into a pod-wall groove that is open forward;
  - the shell band overhangs the lid top by 0.5 mm with the body on;
  - one M2 × 8 countersunk thread-forming screw (CH-062) goes into a pod boss at (111.8, −11.8), behind the sensor body (D-027; it was at X 124.6, inside the real sensor's footprint);
  - a hump over the sensor header (to Z 57.6, under the front panel's Z 58 lift-off path; 2 mm soldered-lead reserve, [D-029](../../decisions.md#d-029)), open 11.5 mm rearward so the lid can make its forward slide; the cap has a matching top notch that clears the hump through its 3 mm travel.
- **Access/service:** cap off, screw out, slide forward **12 mm**, then lift 40 mm (D-081). At 11 mm the lid hits the speaker panel on lifting; at 13 mm forward it hits the GP2Y. The body stays on. With the body off, the rear is held only by the tongue.
- **Print:** front end (+X) down, 67 mm² bed and 89 mm² support inside the hump (D-080).
- **Proof/state:** CAD defined. **Open:** candidate CH-062 head/PH0 and Ø1.6 PETG pilot qualification; dry-fit, removal cycles and strip resistance. Snug only (D-081).

### J09A — rear keel to rear crossmember

- **Parts/load path:** printed keel (CH-008) seats flat on the rear crossmember underside at Z 34; skid load goes through four screws into the crossmember and on to both rails.
- **Location/joint:** four vertical screws at X −36.5 / −44.0, Y ±5.5. The rear pair moved 1.5 mm forward of the old X −45.5 so the insert keeps a wall to the crossmember's rear face.
- **Hardware/clamp:** four ISO 4762 M3 × 30 (CH-034) into OnlyScrews M3 × 6 inserts, OD 4.4, in Ø4 × 7 mm pilots (CH-067, D-079) pressed from below; engagement 5.5 mm (front pair) and 6.0 mm (rear pair), limited by the insert length. Heads sit in Ø6.5 counterbores, recessed 0.5 and 1.5 mm. The old Ø6 cable bore through the crossmember is closed.
- **Material/access/service:** screws drive from below with the keel, shoe and bezel fitted (2.5 mm key across corners checked on final CAD, D-081; 0.3 N·m). Keel removal: pull the sensor and its lead out below (J09B), then undo four screws.
- **Proof/state:** CAD defined ([D-014](../../decisions.md#d-014)); `cad/check_rear_keel.py` passes. **Open:** first-part insert fit and assembled retention, no coupon (D-075), strip torque, skid impact and bending test.

### J09B — rear TCRT cartridge to keel

- **Parts/load path:** the TCRT5000 sits in a pocket open below the keel belly, face down in contoured end cradles of a printed bezel (D-079) (CH-010). A 4-wire GH lead is soldered to its legs under heat-shrink (CH-020, [spec](research/rear-tcrt-lead.md), D-016) and leaves straight up through the pocket, which runs out through the keel top.
- **Location/joint:** nominal sensor datum = recessed keel flat Z 12.4 minus 1.2 mm shims (CH-068, D-079): two retain Z 10; zero to four give Z 12.4 to 7.6. Keep two for normal use: three/four lower the guards enough to lose shoe-first tip contact. Z 10 is the existing lowest-STEP-feature datum; actual optical standoff needs a received-sensor check. The original flat ledges allowed about 4 mm of drop before supporting the rounded case; the cradles contact within 0.05 mm without moving the sensor. The shim windows are widened to 11.8 × 7.6 for the cradles; the bezel keeps its 9 × 7.6 optical window. The shims have a window, so nothing bears on the leads; the flexible lead and its slack loop take up the travel.
- **Hardware/access/service:** one candidate M2 × 10 thread-forming screw (CH-069), snug only, and a moulded Ø1.8 pin fix bezel and shims (D-081). The Ø1.6 pilot ends at Z 21.9 and the pin hole at Z 19.4 (D-079), 1 mm beyond their zero-shim tips. Sensor swap from below with the keel on: screw out, bezel and shims off, open the FLOOR plug, cut the zip tie, and pull the sensor and lead down through the pocket. The keel comes off only after that; there is no disconnect at the keel. The lead rises behind the crossmember, with a 30 mm slack loop, a zip tie (CH-072) at a lug on the crossmember's rear face, and a route beside PCB-02 and over PCB-04 to C3 J10-10.
- **Proof/state:** CAD defined (D-014). **Open:** optical height on real floors, joint sleeve and lead bend in hardware.

### J10A — wear shoe to keel

- **Parts/load path:** 12 × 10 × 2.5 mm shoe (CH-009) backed by the flat keel belly; a 3.5 mm tongue (D-079: the upper 1 mm is straight-sided above the original 2.5 mm dovetail) on its top runs in a groove open at the keel's front.
- **Location/joint:** the shoe slides in from the front and stops on the groove end. One M2 × 6 thread-forming screw (CH-070) crosses the tongue from the keel's +Y side, with clearance in the keel and threads in the shoe. D-079 retains the Ø1.6 pilot and screw axis, with a 1.45 mm roof. Candidate screw head/PH0 and PETG pilot still need qualification; snug only.
- **Material/access/proof:** PETG recommended ([D-017](../../decisions.md#d-017)). Swap: PH0 from +Y with wheels on; screw out, slide forward 15 mm (final CAD checked, D-081). **Open:** retention and abrasion test.

### J10B — TCRT guards to keel

- **Parts/load path:** both guard lips (Z 7.0–8.5) are part of the J09B bezel, so they are retained by its screw and pin and seat on the shim stack along their full length.
- **Location/joint:** lips at Y ±5.6, X −61.5 to −49. They move with the sensor across the J09 height range, so the lip-to-face offset is constant (3 mm below the face).
- **Hardware/access/proof:** as J09B; bezel in PETG (D-017). **Open:** floor-strike, snag and optical-field test.

### J11A — battery hatch to tub

- **Parts/load path:** removable bottom hatch (CH-011) closes the tub floor. Since [D-030](../../decisions.md#d-030) it also carries the strapped pack (J11B), so pack weight and inertia go hatch → four screws → tub bosses → front deck.
- **Location/joint:** four external bosses ([D-028](../../decisions.md#d-028)). The rear pair sits outside the side walls at (28, ±39.5), the front pair on the front wall's face at (71.5, ±34.35). All stop at Z 39.5. The hatch sits in a shell floor opening 0.5 mm larger all round.
- **Hardware/clamp ([D-030](../../decisions.md#d-030)):** 4 × ISO 7380 M3 × 6 button heads from below (CH-076) through the 1.5 mm hatch into M3 × 6 inserts (CH-077) pressed up into the boss pilots, Ø4.0 in the final CAD ([D-075](../../decisions.md#d-075); Ø4.3 in the chassis source); 4.5 mm of thread. The tip stays 2 mm under the pilot roof. No washer. The heads stand 1.65 mm below the shell floor.
- **Material/access/service:** candidate structural prints. Support the robot, open the pack disconnect (J11B), then reach all four screws from below. D-075 grows the bosses to leave 1.5 mm of wall round the insert in final CAD.
- **Proof/state:** CAD defined; `check_frame_fasteners.py` checks the hardware and the drop-out path. **Open:** first-part boss insert fit (no separate coupon, D-075), hatch cycles, inversion/shock retention with the pack strapped on.

### J11B — battery pack to tub

- **Parts/load path ([D-030](../../decisions.md#d-030)):** the pack is strapped to the hatch and comes out with it as one cartridge. Vertical and fore-aft loads go strap → hatch → J11A screws; lateral (Y) loads go through foam into the tub walls.
- **Restraint:**
  - two 10 mm hook-and-loop straps (CH-078) at Y ±29. Each loops under the hatch, up through a slot beside each X face of the pack, and over the cell tops. That keeps the straps off the BMS (|Y| ≤ 24) and only touching the cell-end straps;
  - two 1.5 mm closed-cell foam pads (CH-079) on the tub's Y-end walls. They fill the 1.5 mm gaps at the cell ends; the +Y pad stops at X 50.5, clear of the service window.
  - Fore-aft, the 1.2 mm strap risers sit in the 1.5–1.8 mm gaps between the pack and the tub walls.
- **Access/service:** support the robot. Remove the four J11A screws and lower the hatch with the pack strapped to it. With the hatch open and the pack lowered, unplug the CN-05 disconnect through the +Y window, as before. `check_frame_fasteners.py` sweeps hatch, straps and pack 60 mm down clear of everything else.
- **Proof/state:** CAD defined. **Open:** hook-and-loop strap sourcing; received 1.5 mm EVA sheet cut-pad/adhesive fit; strap thickness ≤ 1.5 mm; inversion and shock test with no load on the BMS or cell ends; slot-edge chafe; insulation of the strap-to-cell-end contact; lead slack for the lowered pack.

### J12 — balance weight

**Superseded by [D-158](../../decisions.md#d-158):** self-adhesive wheel weights on the tub's outer front wall (X 68.6–77, Y ±30, Z 32.7–51.7), about 68 g, from below with the hatch off, and only if the tip test asks for it. The two deck holes stay empty. The bar as it was:

- **Parts/load path:** 9 × 60 × 19 mm steel bar under deck; two screws transfer ballast inertia to front deck.
- **Location/joint:** flat face seats on deck underside; two axes at X = 74, Y = ±20. 90° countersinks, Ø6.5 at the deck top, modeled from above (D-026).
- **Hardware/clamp:** 2 × M3 × 12 Phillips countersunk screws (CH-038, modeled to ISO 7046-1: Ø6.3 theoretical head, k 1.65) into 9 mm-deep tapped holes in the bar. The head seats 0.1 mm below the deck top, giving 8.1 mm of engagement and 0.9 mm of tip clearance to the hole floor (`cad/check_battery_ballast.py`). Source: OnlyScrews M3 × 12 Phillips CSK, mild steel, black oxide ([D-030](../../decisions.md#d-030)), matching the builder's report.
- **Material/access/service:** steel bar, candidate printed deck. Access from deck top before packaging closes the area; check narrow gap to tub and front crossmember.
- **Proof/state:** hardware selected. **Open:** received head angle/diameter against the seat, torque and tool access; loosening and deck crushing/cracking under vibration/impact.

### J13 — body frame to chassis deck

- **Parts/load path:** body-frame feet/pads to the decks of the two frame modules. Four M4 bolts clamp; two diagonal pins carry repeatable lateral location/shear.
- **Location/joint:** four Ø4.5 clearance holes at modeled points; two Ø4 pins in Ø4.1 nominal holes; pins establish XY datum, bolts clamp pads to deck.
- **Hardware/clamp ([D-030](../../decisions.md#d-030), [D-077](../../decisions.md#d-077)):** 4 × M4 × 12 button-head bolts (CH-035) and 2 × Ø4 × 8 mm pins (CH-037). Three bolts, at (−22, ±48) and (64, −48), are driven from above into M4 × 8 heat-set inserts (CH-095, OD 5.9) pressed flush into Ø5.5 × 9 pilots in the deck top: 6 mm of thread, the tip 3 mm above the pilot floor. The front-left bolt (64, +48) is driven from below into a plain nut (CH-036, 1) in the body frame's foot cassette. No washers; Loctite 222 (CH-057) on the bolt threads. In the final CAD only (droid edits); the chassis source still draws the four nut sockets and nuts.
- **Material/access/service:** bolt heads from above with a 2.5 mm key once the body frame is down (body assembly step 1), before the body electronics and shell; the front-left bolt from below, through a notch in the hatch edge, with the hatch on ([D-078](../../decisions.md#d-078)). Remove the bolts and lift the body vertically off the pins. The rear nut sockets the inserts replace could not be reached with the J04 carriers on, and they had cut away the rear J04 key seats ([D-077](../../decisions.md#d-077)).
- **Proof/state:** check pin/hole fit and foot coplanarity; dry-run access/lift-off; test clamp retention, deck crushing and body shear under representative mass. **Candidate stack defined; fit/proof open.**

### J14 — TPU tyre to wheel rim

- **Parts/load path:** TPU 95A tyre on PETG rim, one print part fitted in the required tread direction on each side; torque/traction transferred through 12 keyed ribs and clamped sidewalls.
- **Location/joint:** twelve 0.8 mm ribs on Ø74 seat engage tyre slots; integral 2 mm inboard lip and 3 mm outboard clamp ring overlap tyre by 2 mm. Tyre printed with a Ø73.6 bore (0.54 % stretch) and 19.3 mm wide (0.3 mm clamp), modelled in final v1 ([D-070](../../decisions.md#d-070)); print fit unproven. Left and right tyres are one part.
- **Hardware/clamp:** 6 × ISO 7380 M3 × 8 screws into 6 M3 × 4 heat-set inserts per wheel, Ø68 BCD (CH-048/049; 12 each in all). Insert article/process fit open. Spin index removed; no separate index joint.
- **Material/access/service:** TPU is offered by the visited lab on direct-drive A1 printers; first-tyre fit/grip remains open (D-070). D-005 records an unmodeled three-O-ring fallback. Remove six ring screws to change tyre without wheel removal.
- **Proof/state:** first real tyre/rim and insert checks (no separate coupons); measure loaded radius, L/R diameter match (~0.3 mm target), runout, clamp retention, stall creep and grip. **Designed; material/physical proof open.**

### J15A — IMU board to deck

- **Parts/load path:** PCB-07 IMU to deck crossbar; board vibration/mass passes through two screws into deck.
- **Location/joint:** 16 × 20 × 1 mm board flat on deck; two holes modeled at X = 22, Y = ±7.5.
- **Hardware/clamp:** 2 × M2 × 5 thread-forming screws (CH-039) into Ø1.6 pilots through the 4 mm deck (final CAD, [D-075](../../decisions.md#d-075)); CAD assumes 4 mm thread engagement. Confirm PCB clearance and head/component stand-off.
- **Material/access/proof:** connector points −X; install before body/electronics closure. Verify tool access, board flatness/interference and vibration retention. **Modeled; fit unconfirmed.**

### J15B — driver boards and motor-lead restraint

- **Parts/load path:** two Adafruit #3297 boards (CH-017) to the front deck. Board mass and harness pull go through posts and screws into the deck. Motor-lead pull goes into a deck tie, not the terminal block.
- **Location/joint ([D-030](../../decisions.md#d-030), [D-031](../../decisions.md#d-031)):** each board's two plated Ø2.5 holes lie 2.54 mm in from one long edge, 20.32 mm apart. The boards lie with their long side along Y at X 38.5–56.3, |Y| 31.3–56.9: the 17.8 mm width fits between the PCB-03 edge plugs (X 37) and the body-mount doglegs (X 58). The hole edge faces rearward on both, so the terminal block is inboard on the left board and outboard on the right. Four Ø7 × 10 mm posts on the front deck at (41.05, ±34.04) and (41.05, ±54.36) carry the PCBs at Z 66, behind the body M4 feet (X 54). The motor-branch harness reserve runs across the deck at X 30–37, behind the posts.
- **Hardware/clamp:** 4 × M2.5 × 4 heat-set inserts (CH-080) in Ø3.5 pilots ([D-075](../../decisions.md#d-075); was Ø3.9), flush with the post tops; 4 × M2.5 × 6 Phillips round-head candidates (CH-081, ordered list 2026-11-01; modelled head Ø4.7 × 1.5) through the boards, 4 mm of thread. One 2.5 mm tie (CH-082) per side through a printed bridge at X 19–24, Y ±37–43 holds the motor leads where they drop to the motors.
- **Access/service:** fit before the body. Remove the two screws and lift the board after unplugging its PCB-03 connectors and the terminal-block leads.
- **Not covered:** the PCB-03/04 and C3 boards stay full-system proposals (CH-041–CH-047). Their mounts are not part of this chassis joint.
- **Proof/state:** CAD defined; `check_frame_fasteners.py` checks that the boards sit on the posts and nothing clashes. **Open:** confirm the received M2.5 head/Phillips-driver envelope, first-post insert fit, tug test (20 N on a motor lead), vibration retention.

### J16 — decks to rails (integrated, D-033)

- **Now:** each deck is one print with its two rails and crossmember. The deck transfers body, battery, ballast and crossmember loads into the rails through continuous material ([D-033](../../decisions.md#d-033)).
- **Removed:** six ISO 7380 M3 × 10 screws (CH-075, retired), six rail-top inserts (CH-077) and the 8 × 8 mm deck ears. The fastener review found that the two rear ears sat 1.00 mm off the rear deck plate. The rear J16 screws therefore clamped detached pads to the rails, not the deck; the module removes that defect.
- **Proof/state:** `check_frame_fasteners.py` checks that each module is one solid and that the rear deck plate sits on both rear rails. **Open:** deck-top coplanarity across the motor bay once the J04 carriers join the modules, and a bending/racking test.

## Release actions

1. CAD receiver gaps are closed: J07/J08 by D-011, J09A/B and J10A/B by D-014. Confirm the J07B and J09A crossmember insert fit and screw engagement with the real hardware.
2. Done by [D-030](../../decisions.md#d-030): J11A, J11B and J15B hardware is in CAD and the BOM, the J12 source is identified and the J13 stack is closed. Source the hook-and-loop straps; cut and check the received EVA foam. [D-033](../../decisions.md#d-033) then integrated J05, J06 and J16 into two frame-module prints, removing their hardware.
3. Use the completed material/orientation reviews and final droid geometry; choose printer-specific settings at export/slicing. No separate coupons: first real housing, carrier, pod seat and tyre establish the fits; the alignment plug follows the tuned housing. Record measured dimensions and retention results (D-071/D-075).
4. Update J01/J03 using measured motor/stub hardware when received. Build axle rig and record test results separately from CAD checks.
5. Physically dry-run each documented service state after printing, including wiring disconnects and battery removal. Keep the body on only where the final CAD review allows it: whole-pod access requires the body off and a short L-key (D-081). Per-part exports/slicer settings, filament discussion and ASA permission are deferred by the builder; fit, load and tyre tests follow printing.
