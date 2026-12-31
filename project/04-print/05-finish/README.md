# 05-finish: painting Makad's printed parts

Started 2026-12-19. This file lists every printed part that gets painted, with its colour and the
surfaces to mask, and the parts that stay bare. Colour and material decisions come from the
[filament log](../filament-log.md) and the [print guide §3–4](../../03-build/final/v1/printguide.md#3-finish-and-texture).
This file does not change them. It turns them into a job list.

**The rule:** anything visible is painted, and anything hidden stays bare. The structure filament
is Sunlu PETG Oak (a tan wood shade), which is outside the palette. Ivory, taupe, amber, signal amber,
slate blue and gunmetal have no spool of their own, so they only exist as paint.

## 1. Colours to buy

All the paints are matte. Match the colour under room light against the "neutral light" value. The
viewer colours read cooler than the real ones, so don't match against the screen
([print guide §4](../../03-build/final/v1/printguide.md#4-colour-scheme)).

| Colour | Match to | Goes on | Notes |
|---|---|---|---|
| Ivory | `#DAD5C3` (a cool cream) | Body shell, arch pods, nose cap, every head skin | Biggest area: the shell alone is ~143 cm³ of part |
| Taupe | `#9D9886` (warm khaki-grey) | Front and rear service panels, rear keel, rear sensor bezel | About two shades darker than the ivory, so the panels read as removable |
| Amber | `#B88636` (matte ochre or mustard) | Wheel-arch trim rings, ear inlays, yoke-leg spine inlays | Small parts. Thin accents wear first |
| Signal amber | `#D39F36` (lifted toward safety yellow) | Rear power-button bezel only | A safety cue for the red button. Use durable paint and check it doesn't fade |
| Slate blue | `#587A94` | Wheel rims and clamp rings | Lighter than deep slate, so the wheels read as a separate part |
| Gunmetal | `#3A464D`, metallic | Hub caps | Darker than the rim around it |
| Deep slate | `#34495C`, metallic | Yaw turntable disc, only if it ends up printed in Oak PETG (§4) | |

**Also buy:**

- **Primer.** PETG is satin and needs primer for the paint to hold. ASA takes primer well too. Use a
  filler primer on the metal-look parts (rims, clamp rings, hub caps), then sand lightly.
- **Matte clear coat**, for everything that gets handled: the panels, the amber accents and the button bezel.
- **Optional, last:** a dark grey panel wash and silver dry-brush paint for weathering (§6).
- Masking tape, and small foam or tape plugs for bores and insert holes.

The [lab cost estimate](../lab.md#cost) puts paint (primer, colours, clear coat, wash) at ₹2,000–3,000.
The lab has a spray area for primer and paint, though its use is still to be confirmed
([lab.md](../lab.md)).

## 2. Parts to paint

"Mask" means keep paint off that surface: a coat there changes a fit, blocks a sensor or ruins a
glue joint. None of the masking below has been tried yet. After painting, re-check each fit listed.

### Chassis

| Part | Code | Qty | Base | Colour | Mask | Status |
|---|---|---|---|---|---|---|
| Wheel rim | CH-004 | 2 | Oak PETG | slate blue | Ø74 tyre seat, clamp face, Ø10 bore, peg holes, insert holes | Printed and fitted (2026-12-05). Take the wheels apart to paint |
| Wheel clamp ring | CH-004 | 2 | Oak PETG | slate blue | Clamp face, Ø63.4 bore (sits on the rim spigot), screw holes | Printed and fitted |
| Hub cap | CH-058 | 2 | Oak PETG | gunmetal, metallic | Underside that sits on the hub, peg holes, centre screw counterbore | Printed and fitted |
| Nose touch cap | CH-007 | 1 | Oak PETG | ivory | Snap fingers and finger slits, slide faces, magnet pocket | Printed (2026-12-08). Not yet qualified in PETG: flex-test the fingers **before** painting. After painting, check the 0.5 mm running gap |
| Rear keel | CH-008 | 1 | Oak PETG | taupe | J09A and J09B mating faces, dovetail groove for the wear shoe, sensor window, insert and screw holes | Printed (2026-11-30). Sand the support scars and clear the lump in the sensor window first. Its fits wait for the shoe and bezel, so do them before painting |
| Rear sensor bezel (TCRT) | CH-010 | 1 | Oak PETG | taupe | **The 9 × 7.6 mm optical window and both sensor cradles**: the sensor reads reflected infrared through them. Slide and screw faces | Printed (2026-12-05). Slide and screw fits pending: do them before painting |

### Body

These print in white ASA on Gaurav Bohra Designs' enclosed Bambu P1S (agreed 2026-12-19) and aren't
printed yet (projects S1–S2, [body README](../02-body/README.md)). Do the fit checks in §5 step 1 before
they go to the painter: the shell is printed before the cable-clip mock-up and the four-mic overlay test,
and if either fails the shell is reprinted.

| Part | Code | Qty | Colour | Mask | Status |
|---|---|---|---|---|---|
| Body shell (with its internal panel frames) | BO-019 | 1 | ivory | Panel openings and the faces the panels seat on, mic bosses and ports, arch-pod seats, shell joints to the frame, insert holes | Sliced, not printed. Sand the support scars under the waist step and window frames before priming |
| Wheel-arch pod L, R | BO-008 | 2 | ivory | Top Ø4.10 pilot, insert holes, seat face on the shell. Check the tyre running gap after painting | Sliced |
| Wheel-arch upper trim ring L, R | BO-009 | 2 | amber | Glue land (paint stops the glue holding). Check the tyre radial gap after painting | Sliced |
| Front service panel (speaker) | BO-020 | 1 | taupe | Mating edges, screw seats, speaker cup and gasket land, the speaker opening | Sliced |
| Rear service panel | BO-021 | 1 | taupe | Mating edges, screw seats, the button well (no port openings since [D-158](../../03-build/decisions.md#d-158)) | Sliced |
| Rear power-button bezel | BO-024 | 1 | signal amber | The flat glue face on the back | Sliced. Paint it before gluing it to the panel |

**Panels:** paint thickness can stop a removable panel from seating, so mask every edge it seats on and
test-fit the panel after painting.

### Head

The head isn't printed yet (`03-head/`). The skins are planned in white ASA. The frames are dark-grey PLA
and stay bare (§3).

| Part | Colour | Mask | Notes |
|---|---|---|---|
| Bezel and camera crown | ivory | Camera window and lens opening, mating seams, insert bosses | |
| Octagonal skin halves | ivory | Seam faces between the halves, insert bosses, grille openings | |
| Rear cover | ivory | Mating edges, screw seats | |
| Ear caps | ivory | The seat on the ear mount | |
| Ear inlays | amber | Glue or seat face | Separate solids in the CAD |
| Yoke-leg spine inlays | amber | Everything except the 0.15 mm pocket | Painted into the pocket on the black CF leg. How the pocket is built in the CAD is still unchecked |

## 3. Parts left bare

These are hidden, so they get no finish work. Clean off supports and elephant's foot only.

- **Chassis:** front and rear frame modules, both motor carriers, both bearing housings, battery hatch,
  ball pod seat and lid, keel wear shoe, the two TCRT height shims, tub-bay module plate, IMU cradle,
  main fuse shelf. The axle alignment plug is a tool, not part of the robot.
- **Body:** the main frame, the foot cassette, both controller uprights, the neck shelf keeper, the rear-bay
  module plate, the compute tray, and the whole yaw stage (cartridge housing, bearing clamp ring,
  driven gear, rotor clamp drum, drive hub, sprung pinion half, spring seat).
- **Head:** cradle, pitch frame and saddle, bearing cartridge, display rear frame, ear inner mounts, CSI guide.
  The ear dark centres print in dark-grey PLA, which already gives their colour.
- **Never paint:**
  - **Tyres.** Paint on TPU cracks, loses grip and would void the D-005 grip test.
  - **Yoke legs.** They stay raw black CF, apart from the amber inlay pocket.
  - **Gear teeth, bearing seats and running faces anywhere.**

## 4. Open questions

1. **Yaw turntable disc (the neck).** The sources disagree. The print guide and filament log §3a list it as
   dark-grey PLA (a head frame, the FEA basis), which needs no paint. Filament log §3 lists it as Oak PETG
   painted deep slate. Settle the material when the head is exported. Paint it only if it's PETG.
2. ~~Skins in PETG instead of ASA.~~ **Closed 2026-12-19: the skins stay white ASA**, printed on Gaurav
   Bohra Designs' enclosed P1S. Only the nose cap is PETG (already printed), so it is the one ivory part
   whose primer has to grip PETG.
3. **Coupon test first.** Before painting the shell, print one flat coupon in the skin material and one in
   Oak PETG. Test primer adhesion, ivory and taupe against the hex values under room light, and the clear coat.
4. **Trim rings.** Confirm they print as separate solids from the pods (the STLs are separate, BO-009).

## 5. Order of work for each part

1. **Fit first.** Do the part's first-part checks and fit tests bare. A painted part that fails costs a reprint and a repaint.
2. **Clean.** Remove supports, sand the support scars, and take the elephant's foot off running edges
   without widening them. Wipe the part clean (isopropyl alcohol).
3. **Mask** the surfaces in §2. Plug bores and insert holes.
4. **Prime.** Use light coats. Use filler primer on the metal-look parts, then sand lightly.
5. **Colour.** Use thin coats. Thick coats close up fits and fill the fuzzy-skin grain.
6. **Clear coat**, matte, on handled parts and accents.
7. **Unmask and re-check** the fits in §2: panel seating, the nose-cap gap, the tyre gaps, the wheel stack.
8. Log the result on the part's row in the subsystem README.

Heat-set inserts go in **before** painting, so the iron doesn't scorch the paint. Mask the inserts.

## 6. Weathering (optional, last)

Do this only after v1 fits are proven ([print guide §3](../../03-build/final/v1/printguide.md#weathering-the-used-look)).

- A dark grey **panel wash** into the seams, screw recesses and grille slots.
- A silver **dry-brush** on the edges that hands and the floor would wear.
- Light **chipping** on the amber trims.

Keep wash and paint off mating faces, bearing seats and the mic ports. Exposed screws stay plain steel.
Don't acetone-smooth the ASA: it turns glossy.

## Log

| Date | Part | What was done | Result |
|---|---|---|---|
| | | | |
