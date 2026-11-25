# RFQ text — paste one block per part

Each block goes into the platform's notes box for that part, with the part's STEP and
drawing PDF from `upload/<part>/`. The drawing governs; this text says the same thing in a form an
estimator reads first. All dimensions in mm. General tolerance ISO 2768-m.

**Common note (route A orders):** *Drawings attached for every part: please quote to
the drawing, not the instant price. Parts have ISO 286 fits and tapped holes. As
machined, no plating, deburred; light oil on steel. Please confirm fits are accepted
and quote lead time to [city].*

---

## CH-012 — Axle stub (route A)

```
CH-012 AXLE STUB, rev A. Qty 3. EN8 (080M40) or C45 steel, as turned, no plating, light oil.
Fits: Ø8 k5 (8.001/8.007) bearing seats; Ø10 g6 (9.986/9.995) spigot; Ø4.05 H8 (4.050/4.068) bore 9 deep from the inboard end.
Turn Ø8, Ø10 and the Ø4.05 bore in one setup: concentric within 0.02. Shoulder face and both flange faces square to the axis within 0.02.
Shoulder corner sharp or undercut (no fillet over R0.15): bearings seat on it. Inboard end chamfer 0.3x45; break other edges 0.2.
Threads: 3x M3x0.5-6H through the Ø21 flange on Ø16 PCD; M3x0.5-6H axial in the spigot end, 8 deep (drill Ø2.5 x 9.5);
1x radial M3x0.5-6H through one wall into the bore (drill Ø2.5). Mass ~13 g each.
```

## HD-004 — Roll hub collar (route A)

```
HD-004 ROLL HUB COLLAR, rev A. Qty 2. 6061-T6 or 6082-T6 aluminium, deburred, no finish.
Ø20 x 4 flange, Ø12 shaft, overall 12.5. Bore Ø6 H7 (6.000/6.012) through, 0.3 chamfer both ends.
Turn Ø20, Ø12, the bore and the flange (horn) face in one setup; face square to the bore within 0.02.
Threads: 4x M2x0.4-6H through the flange on Ø14 PCD (must match a supplied 25T servo horn; drawing shows positions);
2x radial M3x0.5-6H into the bore at 5.8 and 9.7 from the flange face (drill Ø2.5). Break edges 0.2. Mass ~4.8 g each.
```

## CH-052 — Bearing retaining cap (route A, sheet)

```
CH-052 BEARING CAP, rev A. Qty 3. Aluminium 5052-H32 or 6061-T6 sheet, 1.0 mm (drawing nominal 1.2; 1.0-1.5 acceptable; ordered 1.0 on MechHub 2026-11-21).
Fibre laser or waterjet from the attached DXF (mm, layer CUT; circles only). Not CO2.
OD 32, ID 12.5, 4x Ø3.4 on R12 at 45°, 2x Ø2.6 at R8.5. Flat within 0.1; deburr both faces; no dross in the Ø12.5 bore. No finish.
```

## CH-013 — Ballast bar (route A with shop copper, or route B with the builder's offcut)

```
CH-013 BALLAST BAR, rev A. Qty 1. C110 / ETP copper (Cu >= 99.9 %). Do not substitute brass or steel: the part is ballast and its mass matters.
Mill all six faces to 60 x 9 x 19 (from ~10 x 20 flat). Top face (the 60 x 9 face with the holes) flat within 0.1. Break all edges 0.3.
2x M3x0.5-6H from the top face, 40 ±0.1 apart, centred on the 9 mm width, 10 from each end; thread 8 deep, drill Ø2.5 x 9, countersink 0.3.
Copper is gummy: sharp spiral-point or forming tap with cutting oil. Nominal mass 90.8 g: please weigh and report.
```

## BO-047 — Yaw pinion shaft (Super Cut cuts it with HD-009/HD-034, 2026-11-25)

```
BO-047 YAW PINION SHAFT, rev A. Qty 2. From the supplied 5 mm ground D-shaft (flat 4.45-4.55 across, used as is, full length).
Cut to 17.4 ±0.1, ends square within 0.05. Chamfer bottom end 0.3x45, top end 0.2x45; deburr the flat edges. No holes.
Keep both ends clean and oil-free (adhesive joints).
```

## BO-046 (fixed half) — Fixed pinion half (route A: wire EDM or fibre laser)

```
BO-046 FIXED PINION HALF, rev A. Qty 2. 7075-T6 aluminium plate 2.0 ±0.05 (6061-T6 acceptable), flat within 0.03. No finish.
Cut the profile from the attached DXF (mm, layer CUT) by wire EDM (preferred) or fibre laser, or generate the gear from:
spur gear m 1, z 37, 20° pressure angle, x 0, tip Ø39.0, root Ø34.5, teeth thinned for 0.15 backlash: span over 5 teeth 13.732 -0.03/+0.
Bore Ø5 H7 (5.000/5.012) with a flat 4.55 +0.03/0 across. Peg hole Ø2 H7 through at R10 on the flat's centre line, opposite the flat.
Break tooth edges 0.3 on the bottom face, 0.1 on the top; deburr the bore. Mass ~5.8 g each.
```

## HD-009 — Pitch pivot pin (route B, builder-supplied hardened rod)

```
HD-009 PITCH PIVOT PIN, rev A. Qty 2. From the supplied Ø6 h6 hardened EN-31 rod (~60 HRC). Do not turn or polish the Ø6.
Cut with an abrasive disc, keep it cool. Length 11.5 ±0.05, ends square within 0.05.
Grind one flat full length: 5.5 +0/-0.05 across (0.5 deep), parallel to the axis within 0.03, no burr on its edges.
Chamfer one end 0.3x45 (lead-in), the other 0.1x45 max. No holes.
```

## HD-034 — Roll spindle (route B, the same hardened rod)

```
HD-034 ROLL SPINDLE, rev A. Qty 2. From the supplied Ø6 h6 hardened EN-31 rod. Do not turn or polish the Ø6.
Cut to 44.4 ±0.1, ends square within 0.05, chamfer both ends 0.3x45.
Grind two flats, each 5.5 +0/-0.05 across (0.5 deep), parallel to the axis within 0.03:
  front flat 9.8 long from the front end (+0.3/-0; it must not be shorter);
  rear flat 8.6 ±0.3 long from the rear end, at 90° ±2° to the front flat:
  seen from the rear end with the front flat at 12 o'clock, the rear flat is at 9 o'clock.
Bearing journals 11.5-16.5 and 29.1-34.1 from the rear end must stay round and unmarked (they run in 696 bearings).
```

Route B is one visit: take the HD-009, HD-034 and BO-047 PDFs, the 200 mm Ø6 rod, one 60 mm D-shaft and the copper offcut (with the CH-013 PDF) together.

---

## MechHub engineer request — BO-046, BO-047, HD-009, HD-034 (sent 2026-11-21)

One email to outreach@mechhub.in with the STEP + PDF of each (and BO-046's DXF). It
carried the BO-046 block above as written, and the three shafts rewritten for the shop's
own material: **make from EN8/C45 bar, ignore "supplied rod / D-shaft"**, Ø5 h6
(5.000/4.992) or Ø6 h6 (6.000/5.992), flats milled or ground, all other sizes as above.
It asked: (a) can a partner wire-EDM BO-046 (say so rather than substitute laser),
(b) confirm h6/H7 in writing, (c) price, lead time and which shop, (d) ship with the
CH-012/HD-004/CH-013/CH-052 order. Check the reply against these blocks before paying.

---

## Mumbai local shops — WhatsApp briefs (2026-11-23)

For the local route in [README §4](README.md#4-platforms). Send the part's drawing PDF
with each message; the drawing governs.

**Turning shop (CH-012 + HD-004), e.g. OM Engineering Works:**

```
Hi, small prototype job, drawings attached. Can you quote and give lead time?
1) CH-012 axle stub, qty 3, EN8/C45. Ø8 k5 (8.001-8.007) bearing seats, Ø10 g6 (9.986-9.995),
   bore Ø4.05 H8 (4.050-4.068). Seats, spigot and bore turned in ONE setup, concentric within 0.02.
   5x M3 tapped (3 on flange, 1 axial, 1 radial).
2) HD-004 collar, qty 2, 6061-T6 aluminium. Bore Ø6 H7 (6.000-6.012), face square to bore 0.02.
   4x M2 on Ø14 PCD, 2x radial M3.
Can you hold k5 / H7 and check with a micrometer / plug gauge? As machined, no plating.
```

**Tool room (HD-009, HD-034, BO-047, CH-013), builder brings the stock.** Super Cut
(2026-11-25) takes items 1 and 2; item 3 only if they mill or refer a VMC shop.

```
Hi, small job with my own material, drawings attached. Can you do it and quote?
1) Ø6 hardened EN-31 rod (~60 HRC), 200 mm: abrasive-cut 2 pins at 11.5 ±0.05 and 2 shafts at 44.4 ±0.1.
   Grind flats 0.5 deep (5.5 +0/-0.05 across): one full-length flat per pin; two flats at 90° per shaft
   (lengths on drawing). Do not turn or polish the Ø6. Keep it cool.
2) 5 mm ground D-shaft, 60 mm: cut 2 pieces at 17.4 ±0.1, ends square, chamfer 0.3 one end, 0.2 the other.
   No grinding (the flat is already on the stock). Keep the ends oil-free.
3) Copper offcut ~10x20: mill to 60 x 9 x 19, tap 2x M3 8 deep, 40 ±0.1 apart. Please weigh it (target 90.8 g).
```

**Laser shop (CH-052):**

```
Hi, 3 pcs aluminium 1.0 mm (5052 or 6061; 1.0-1.5 ok), FIBRE laser from attached DXF (not CO2).
OD 32, ID 12.5, small holes. Flat, deburred, no dross in the bore. Price and when?
```
