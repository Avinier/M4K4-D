# 04-cnc — Makad's machined and cut parts

**State (2026-12-31): all made and here, except one cut.** One spare 60 mm D-shaft has to be cut to 26.0–26.5 mm for the neck's pinion ([D-152](../../03-build/decisions.md#d-152)). The message for Super Cut is ready in [D-158](../../03-build/decisions.md#d-158). The balance bar isn't made at all.

There are no spares of the stub, collar, spindle, pivot pin or aluminium gear half. Before they are used: [what to check on each](../../03-build/final/v1/assembly-path-audit.md#3-metal-edges-check-before-assembly).

This page keeps the parts, the shops and what was paid, for the day one has to be made again. **No geometry is edited here.** Every file in `upload/` is a copy of `03-build/final/v1/fab/`, which is generated from the final robot model.

| Path | What it holds |
|---|---|
| [Quote texts](../../../archive/build-records/printing/RFQ.md) | In the archive: one text per part to paste into a quote form |
| `upload/<part>/` | STEP + drawing PDF per part (and the DXF for CH-052 and BO-046), copied from `fab/` |
| `upload/makad-cnc-pack-revA.zip` | All eight parts in one zip, for platforms that take a single upload |
| `cut-plan/` | Stock cut plan for the tool room (HD-009, HD-034 from the Ø6 rod; BO-047 from one D-shaft): `cut-plan.pdf`/`.png`, made by `cut_plan.py`. **Used once, in December; its pinion shaft length (17.4 mm) is out of date: 26.0–26.5 now** |
| `upload/manifest.json` | SHA-256 of every file; `package_cnc.py --check` compares it with `fab/` |

## 1. The parts

| Part | What it does | Process | Material | Qty | Stock | Critical features | Mass |
|---|---|---|---|---|---|---|---|
| **CH-012** axle stub | Drive axle: carries two 688 bearings, takes the motor D-shaft, centres the wheel | CNC turning + CNC mill for the off-axis holes (D-135) | **6061-T6 / 6082-T6** (D-135, 2026-12-11; was EN8 / C45) | 3 (2 + spare) | Shop; **2 turned 2026-12-12** (no spare), holes drilled and tapped by Umesh CNC, **done 2026-12-25** (§8) | Ø8 **k5** seats, Ø10 **g6** spigot, Ø4.05 **H8** bore, one-setup concentricity 0.02, 5 × M3 | ~13 g |
| **HD-004** roll hub collar | Couples the Probots 25T roll horn to the roll spindle (D-120) | CNC turning | 6061-T6 / 6082-T6 | 2 (1 + spare) | Shop; **1 turned 2026-12-12** (no spare), holes drilled and tapped by Umesh CNC, **done 2026-12-25** (§8) | Ø6 **H7** bore, face square 0.02, 4 × M2 on Ø14 PCD, 2 × radial M3; **rev B** hub Ø11.4 (2026-11-25) | 4.5 g |
| **CH-052** bearing cap | Holds the 688 outer rings in the housing | Fibre laser or waterjet | 1.2 mm 5052-H32 / 6061-T6 (1.0–1.5 mm acceptable) | 3 (2 + spare) | Builder's 1.5 mm sheet (Rajasthan Metals); S.S. Wirecut: **2 cut, received 2026-12-16** | DXF profile; flat 0.1; deburred bore | ~2 g |
| ~~**CH-013** ballast bar~~ | **Don't make it ([D-158](../../03-build/decisions.md#d-158), 2026-12-31).** If the robot tips, stick-on wheel weights go in the same slot from below. The copper mentions further down are history | – | – | 0 | The copper offcut is a spare | – | – |
| **BO-047** yaw pinion shaft | Carries the scissor pinion on the yaw servo hub (D-044) | Cut to length (**Super Cut, with HD-009/HD-034**, 2026-11-25) | 5 mm ground D-shaft | 2 (1 + spare) | **Received 2026-12-05** (dc3d 4 × 60 mm; 4.50 across the flat); 2 cut at 17.4 by Super Cut, received 2026-12-12: **too short since [D-152](../../03-build/decisions.md#d-152)**; cut one new at a shop, 26.0–26.5 mm (hard steel, nothing at home cuts it); message in [D-158](../../03-build/decisions.md#d-158) | Ø5 h6 and flat as stock, **26.0–26.5**, no holes | 3.9 g |
| **BO-046 fixed half** | Upper scissor-pinion half, keyed on BO-047's flat, carries the preload (D-125) | Wire EDM (or fibre laser) | **1.5 mm aluminium sheet** ([D-136](../../03-build/decisions.md#d-136), 2026-12-12; was 2 mm 7075-T6) | 2 (1 + spare) | S.S. Wirecut: **1 cut from the builder's 1.5 mm sheet, received 2026-12-16** | DXF profile (unchanged), m1 z37, span over 5 teeth 13.732 −0.03; Ø5 H7 bore with 4.55 +0.03 flat; Ø2 H7 peg hole at R10; peg pressed 0.5 proud | 4.4 g |
| **HD-009** pitch pivot pin | Passive pitch pivot through the MR106 bearing (D-051) | Cut + surface grind | Ø6 h6 hardened EN-31 rod | 2 (1 + spare) | Robocraze 200 mm rod; **1 made by Super Cut, received 2026-12-12** | 11.5 ± 0.05, flat 5.5 +0/−0.05 full length | 2.4 g |
| **HD-034** roll spindle | Roll axis shaft in two 696 bearings (M016; D-053, D-120) | Cut + surface grind | Ø6 h6 hardened EN-31 rod | 2 (1 + spare) | Same rod as HD-009; **1 made by Super Cut, received 2026-12-12** | 44.4 ± 0.1, two flats 5.5 +0/−0.05 at 90° ± 2°, journals unmarked | 9.7 g |

One 200 mm Ø6 rod covers both HD-034 (2 × 44.4) and both HD-009 (2 × 11.5): 112 mm
plus four cuts. One 60 mm D-shaft gives both BO-047.

## 2. Two routes

The parts split by who supplies the material.

**A. Online CNC platform, the shop supplies the material.** CH-012, HD-004, CH-052 and
the BO-046 fixed half (ask for wire EDM; fibre laser if not) can go on one order, and CH-013 too if the platform stocks C110 copper (the
[platform survey](#4-platforms) has Xometry and BRHTC listing copper). Upload the STEP
and the PDF for each part. The PDF is not optional: CH-012 and HD-004 have ISO 286 fits
(k5, g6, H8, H7) and tapped holes that the instant price does not include. Without the
drawing the shop works to ISO 2768-m (about ±0.1 mm) and the bearings will not fit. With
a drawing, the order goes to an engineer for a manual quote, usually within hours to a day.

**B. Local machinist or tool room, the builder supplies the stock.** BO-047, HD-009 and
HD-034 are cut from the rod and D-shaft already ordered, and CH-013 from the copper
offcut. Online platforms do not take customer-supplied material. Take the PDFs and
the stock to a tool room with an abrasive cut-off saw, a surface grinder with a V-block
(for the 0.5 mm flats) and a drill press. This is small work: about six cuts, three
ground flats, and milling plus two tapped holes on the copper bar.

- **HD-009 and HD-034 are hardened EN-31 (~60 HRC).** They are cut with an abrasive
  disc and the flats are ground, not milled. They cannot be drilled or tapped, so HD-009
  has **no M2 extraction hole** (the BOM listed it as optional). The Ø6 is used as
  supplied (h6/g6); nobody turns or polishes it.
- **BO-047 is only cut to length** since D-125 (no tap): the stock's own flat is the
  part's flat, full length. **Super Cut Engineering Works cuts it on the same visit as
  HD-009/HD-034 (builder, 2026-11-25; was a home cut)**: abrasive cut, **26.0–26.5 mm since [D-152](../../03-build/decisions.md#d-152)** (was 17.4), ends
  square, chamfers per the drawing. Bring one 60 mm D-shaft and the BO-047 drawing. Across-flat
  measured 4.50 on receipt (builder, 2026-12-05; the dc3d listing does not state it, and
  BO-046's bore assumes 4.45–4.55). Afterwards, deburr the flat edges and scuff both ends at home (adhesive joints).
  Fallback home cut: 32 TPI hacksaw or rotary cut-off disc, file to length, square on
  sandpaper on glass.
- If route B is not available, a platform can make BO-047, HD-009 and HD-034 from its
  own EN8/C45 ground to h6. The drawings allow it ("OR EN8/C45 GROUND h6"); the cost
  goes up because each part then needs grinding.

## 3. How to order (route A)

1. Upload `upload/<part>/<part>.step` per part (or the zip). For CH-052 the DXF is the
   cut file; add the STEP for the thickness.
2. Material, quantity and finish from §1. Finish: as machined, no plating, light oil on
   the steel.
3. Attach `<part>_drawing.pdf` to every part, and paste that part's block from
   [RFQ.md](../../../archive/build-records/printing/RFQ.md) into the notes box.
4. Ask for a manual quote. Confirm before paying: k5/g6/H8/H7 accepted, 1.2 mm
   aluminium in stock for CH-052 (1.0–1.5 acceptable), copper grade if CH-013 is
   included.
5. Pay (prices in ₹ + 18 % GST). Lead time is typically 3–10 days.
6. On receipt, measure as in §5 before assembly.

Send the same pack to two or three platforms and compare quotes.

## 4. Platforms

From the 2026-11-21 survey (Mumbai local shops below):

| Platform | CNC turning | Laser Al | Copper | Notes |
|---|---|---|---|---|
| Xometry India | ✓ | ✓ | ✓ | Global; ISO 286 grade 6/7 fits offered; 7–10 days |
| Partwork | ✓ | ✓ | ✓ | Pune/Bengaluru/Chennai/Delhi hubs; ±0.01 possible; QC report; 3–15 days |
| BRHTC | ✓ | — | ✓ C110 | Hosur; student/Robocon-friendly; quote in ~6 h |
| MakeItNow / TruSkew | ✓ | ✓ | — | Newer sites; 4–7 days |

**Design2Order (design2order.in), tried 2026-11-21 for BO-046.** Primeform Labs LLP
(LLPIN ACU-2690, Jan 2026), own factory at IDA Bollaram, Hyderabad; lists wire EDM, turning
and surface grinding. Its automatic planner picked Ø45 bar → turn → mill the teeth and
blocked; it wanted 0.5 mm radii at the 74 tooth roots (don't accept: the design root
fillet is about 0.38). Review could not be submitted. Not used. Support WhatsApp
+91 97042 16514.

**Wire-EDM job shops** (for BO-046; **S.S. Wirecut Job Work & EDM Drill Work agreed
2026-11-25 to cut BO-046 and CH-052, see §8**; fallbacks below; send
the DXF + drawing on WhatsApp): WeMachine (Goa, Mumbai office in Goregaon,
+91 88305 09328); Accurate Industries (MIDC Bhosari, Pune, GSTIN 27BEUPS8531P1Z9,
+91 77091 51510; ask whether it cuts aluminium); Unimakeworks (Hyderabad, online RFQ lists
wire EDM and 7075); Crenodez (Chennai). Expect a few hundred to about ₹1,500 for two.

**Mumbai local shops (route B and a local route A), web survey 2026-11-23.** None of
these is verified; they come from shop sites and IndiaMART listings. Call or WhatsApp
before going.

| Work | Shop / where | Listing says | Ask |
|---|---|---|---|
| Turning: CH-012, HD-004 | [OM Engineering Works](https://www.omeprecisions.com/rapid-prototyping-small-batch-manufacturing.html), Mumbai | Turned parts to drawing, no minimum, 1–5 piece prototypes, 3–7 days | **Try first.** Can they hold Ø8 k5 (8.001–8.007) and turn the bore + seats in one setup, concentric within 0.02? |
| Turning | [Precision Metal Works](https://www.precimetal.co.in/cnc-turning-job-works.html) (precimetal.co.in), Mumbai | Minimum order 1 piece, prototype turned parts | Same fit question |
| Turning and milling | [Supertech Engineers](https://www.supertechengineers.net/machining-job-work.html), Mumbai | Turn-mill job work, prototype batches | Same fit question |
| Milling: CH-013 copper | [Precicam](https://www.precicam.in/), Mumbai / Navi Mumbai | 3-axis milling, one-off jobs | Mill the builder's copper offcut, tap 2 × M3 in copper |
| Grinding: HD-009, HD-034 | [Super Cut Engineering Works](https://m.indiamart.com/supercutengineering-works), Goregaon and Vasai | Re-sharpens HSS/carbide tools, so it grinds hardened steel. Card (2026-12-04): "Tools & Cutter Grinding Specialists", proprietor Deepak Patel; Goregaon: 5 Sai Industrial Estate, JP Road No. 2, Goregaon (E) 400063, 022-2686 0868, 95949 96446/47/50; Vasai: Gala 101, Geeta Udyog Nagar No. 3, Waliv Road, Vasai (E) 401208, 95949 96458/59/60; supercutengg@yahoo.com; GSTIN 27ADSPP6964F1ZT. Turning (axle stubs, roll hub collar) not on the card: ask | 0.5 mm flat on a Ø6 EN-31 pin in a V-block; abrasive cut-off |
| Tool room | [Tool EX Engineering](https://m.indiamart.com/ms-tool-ex-engineering/products-and-services.html), Vasai | CNC job work | Copper bar + rod cuts |
| Surface grinding | [Universal Engineering Works](https://m.indiamart.com/universal-enginnering-work/surface-grinding-machine.html), TTC MIDC Khairane, Navi Mumbai | Surface grinding | Same as Super Cut |
| Laser: CH-052 | IndiaMART [Navi Mumbai](https://dir.indiamart.com/navi-mumbai/aluminum-laser-cutting-service.html) / [Thane](https://dir.indiamart.com/thane/aluminum-laser-cutting-service.html) lists; or WeMachine (Goregaon) | Many run CO2 | **Fibre** only (RFQ says not CO2); expect a few-hundred-rupee job minimum |

More leads: IndiaMART [Navi Mumbai turning](https://dir.indiamart.com/navi-mumbai/cnc-turning-job-works.html),
[Mumbai precision job work](https://dir.indiamart.com/mumbai/cnc-precision-components-job-work.html),
[Thane surface grinding](https://dir.indiamart.com/thane/surface-grinding-service.html),
[Navi Mumbai surface grinding](https://dir.indiamart.com/navi-mumbai/surface-grinding-service.html).
Many Saki Naka tool rooms moved to Vasai, so Vasai is the best area for a one-trip tool-room
visit. Robocon CNC advertises "Mumbai" but works from Pune.

**CNC milling / VMC shops for the off-axis holes (D-135), Exa search 2026-12-11.** For the
stub's 3 flange M3 + 1 radial M3 and the collar's 4 × M2 + 2 radial M3 (and the stub's axial M3
if the lathe will not). A shop that both turns and mills can take the whole of CH-012 and HD-004,
which avoids a second clamping and a second trip. None verified; from shop sites, IndiaMART and maps listings.

| # | Shop / where | Listing says | Contact |
|---|---|---|---|
| M1 | [PlastFab Works](https://www.plastfabworks.com/cnc-machining-services), H-234 Ansa Industrial Estate, Saki Vihar Rd, Saki Naka | In-house milling + turning, 6061/7075; **"drilling, tapping & reaming … standalone on customer-supplied blanks"**; no minimum; written DFM with every quote; 3–10 days. **Call first** | +91 98332 30161, 022 4971 7131, marketing@plastfabworks.com |
| M2 | [CAD CAM Galaxy](https://cadcamgalaxy.com/services/vmc-job-work/), A-53 St. 1, Marol MIDC (next to AIPMA House); also Goregaon W and Saki Naka | VMC milling, drilling, tapping ±0.01; single-piece prototypes | Andheri E +91 98921 51657; Goregaon +91 96194 92407; Saki Naka +91 91607 77485; service@cadcamgalaxy.com; Mon–Sat 10–7 |
| M3 | [Precision Metal Works](https://www.precimetal.co.in/cnc-precision-components-job-work.html), 7 Darshan Ind. Estate, Kurla Rd, Saki Naka | CNC turning + VMC + tapping, MOQ 1 piece, 6061 aluminium; 30 years; maps 4.1 (102). Could do both parts complete | 080 4387 6727 (IndiaMART line); Ulhas Shah |
| M4 | [Vishal Engineering Works](https://www.vishalengworks.com/), Maniya D'Souza Compound, Shri Nagar, Saki Vihar Rd | Turned + milled parts to drawing (shafts, sprockets, aluminium pulleys); small business, posts one-offs | Call/WhatsApp 93238 73568, 99871 83887 |
| M5 | [Hiral Engineering Works](https://www.hiralengineeringworks.com/service/manufacturing-capabilities), Unit 15 Bhola Bhagwan Ind. Estate, Goregaon E | 3- and 4-axis CNC milling + turning, ±0.01, 1 to 10,000 parts, aluminium | +91 96198 18821, +91 98203 72954, hiralenggworks@gmail.com |
| M6 | [Athania Industries](https://athaniaindustries.com/products/cnc-machining-product/), Gala 1, Athania Ind. Bldg, 74 P.B. Kherani Rd, Saki Naka | VMC, HMC, turning, milling, wire EDM; 6061 | +91 98199 10980, info@athaniaindustries.com |
| M7 | R.K. Engineering Works, Salim Compound, A.K. Road, Chimatpada, Marol | CNC + VMC job work; maps 5.0 (11), "genuine and affordable" | no number in the listing; walk-in |

Backups: Mitro Industries, Kondivita MIDC, Marol (+91 74004 22366, new 2025); Supreme Metal Works,
Udyog Bhavan, Goregaon E (+91 98200 33944, aerospace-style, likely dearer); Trident Technologies,
Malad W (VMC, 1–50 batch). Online fallback for a whole-part quote: Robocon CNC (Pune, courier 1–2 days).

**What to send / ask (WhatsApp):** the two PDF drawings (CH-012 rev C, HD-004 rev B) and the STEPs, and:
"Two small aluminium turned parts. Please drill and tap only: stub 3 × M3 thru on Ø16 PCD, 1 × M3 radial
1.8 from the end into the Ø4.05 bore; collar 4 × M2 thru on Ø14 PCD (drill 1.6), 2 × M3 radial at 5.8 and 9.7.
Can you hold the PCD positions and tap M2 in aluminium? Price and time? (Or quote the parts complete,
turning included.)" Do not clamp the stub on the Ø8 seats or the Ø10 spigot.

Plan if the local route is taken: one tool-room trip with the HD-009, HD-034 and BO-047
PDFs, the Ø6 rod and one D-shaft; CH-012 and HD-004 to OM Engineering on WhatsApp with
the fit question (they are the only parts where a weak shop costs you bearings); CH-052
fibre-laser cut locally. The copper ballast bar is not made (§1). No refund guarantee
locally: measure everything per §5.

## 5. Receiving checks

| Part | Measure | Accept |
|---|---|---|
| CH-012 | Ø8 seats, Ø10 spigot (micrometer); Ø4.05 bore on the motor shaft; a 688 on the seat (dry trial) | 8.001–8.007; 9.986–9.995; slides onto the Ø4 shaft; the 688 needs a light push (assembly uses Loctite 641, axle page §9) |
| HD-004 | Bore on the spindle; M2 holes against the received horn | Slides on with no rock; four M2 × 6 start by hand through the horn |
| CH-052 | Thickness; holes on the housing | 1.0–1.5 mm; four M3 × 16 pass |
| CH-013 | **Weigh**; M3 × 12 CSK through the deck holes into both taps | Within ±2 g of 90.8 g; record the mass in the chassis log |
| BO-047 | Length; across the flat | 26.0–26.5 ([D-152](../../03-build/decisions.md#d-152); the two 17.4 mm ones are too short); 4.45–4.55 |
| BO-046 fixed half | Thickness; span over 5 teeth (disc micrometer); bore on BO-047; peg hole on a Ø2 dowel | 1.45–1.55 (D-136); 13.70–13.73; slides on with no rock, flat keys it; dowel presses in |
| HD-009 | Length; across the flat; slide through an MR106 | 11.45–11.55; 5.45–5.50; through by hand or a light push |
| HD-034 | Length; both flats and their angle; through two 696 and the HD-004 bore | 44.3–44.5; 5.45–5.50; front flat 9.8–10.1, rear 8.3–8.9; rear flat at 9 o'clock seen from the rear |

## 6. Where the files come from

All in [`03-build/final/v1/cad/`](../../03-build/final/v1/cad/); run with the legacy CAD
runtime (see [final/v1 README](../../03-build/final/v1/README.md)).

| Script | Writes |
|---|---|
| `export_axle_fab.py` | CH-012 STEP, CH-052 STEP + DXF (D-071) |
| `stub_drawing.py` | CH-012 drawing |
| `export_d120_fab.py`, `d120_collar_drawing.py` | HD-004 STEP and drawing (D-120) |
| `export_cnc_fab.py` | CH-013, BO-046 fixed half (+ DXF), BO-047, HD-009, HD-034 STEPs and `fab/cnc-facts.json`, from the same constants as the droid geometry |
| `cnc_drawings.py` | CH-013, BO-046, BO-047, HD-009, HD-034 and CH-052 drawings (cadgen 0.6.6 drawing module) |
| `check_cnc_fab.py` | Compares every part with the droid geometry (symmetric difference < 0.01 mm³), checks the STEPs are current and the pack complete, and checks the spindle flats, journals and screw positions: **14/14 on 2026-11-21; again 14/14 on 2026-12-12 with the 1.5 mm fixed half (D-136)**. `check_d125_pinion_dbore.py` checks the BO-046 half and peg in the droid: **12/12** (2026-12-12, D-136) |
| `package_cnc.py` | This folder's `upload/`, zip and manifest; `--check` finds stale copies |

After any change to one of these parts: re-run its exporter and drawing,
`check_cnc_fab.py`, then `package_cnc.py`.

## 7. Points found while making the pack ([D-125](../../03-build/decisions.md#d-125))

1. **BO-047 / BO-046 key: closed.** A 2 mm PETG fixed half would see 49–73 MPa on its
   D-key under the preload alone (`E`), so (builder, 2026-11-21) the fixed half is
   aluminium, on BO-047's full-length flat with Loctite 641. The D-044 M2 screw never
   held the half (its head sat on the shaft end), so it and BO-047's tap are dropped.
   The pre-wind peg (BO-072, a Ø2 × 4 dowel) and the sprung half's arc slot are now in
   the droid. Copper tipping margin 4.35 → 4.27 %. [D-127](../../03-build/decisions.md#d-127)
   (catalogue right-hand spring, 2026-11-29) mirrors only the printed sprung half's slot:
   BO-046's fixed half, its peg hole and BO-047 are unchanged (`check_cnc_fab.py` 14/14),
   and the DXF sent to S.S. Wirecut is still current.
   [D-136](../../03-build/decisions.md#d-136) (2026-12-12): only 1.5 mm sheet could be bought, so the fixed
   half is 1.5 mm. Same DXF (byte-identical); drawing rev C; the Ø2 × 4 peg is pressed 0.5 mm proud
   of the top face so it still runs 1.8 mm into the slot; half 4.4 g.
2. **Spindle flat lengths — closed.** BOM.csv HD-034 and the head BOM now state
   9.8 (+0.3/−0) and 8.6 (±0.3), as modelled and drawn.
3. **HD-009 has no extraction thread — closed.** BOM.csv HD-009 says so. To remove the
   pin, push it out from the boss side, or pull it with a magnet once the retainer is off.
4. **CH-013 mass.** Copper at 8.94 g/cm³ gives 90.8 g (the droid's Ø3 holes give
   90.6 g). Brass or steel would cut the tipping margin (D-109: steel 2.79 %, copper
   4.36 %), so the drawing forbids substitution. Weigh it on receipt.

## 8. Quotes and orders

| Date | Platform / shop | Parts | Quote (₹ incl. GST) | Lead time | Status |
|---|---|---|---|---|---|
| 2026-11-25 | Super Cut Engineering Works (Goregaon / Vasai) | Roll spindle × 2 (HD-034), pitch pivot pin × 2 (HD-009): cut + grind flats; pinion shaft × 2 (BO-047): cut only. **Builder supplies the material** (the Robocraze Ø6 × 200 rod and one dc3d D-shaft); drawings + `cut-plan/cut-plan.pdf` | Roll spindle ₹275, pitch pin ₹210, pinion shaft ₹210, 1 of each, no spares (builder, 2026-12-04): ₹695. **Final ₹905 (builder, 2026-12-12): a second pinion shaft was added (₹210)**; the second spindle and pin are not cut | done by 2026-12-12 | **Done and received (builder, 2026-12-12): roll spindle × 1, pinion shaft × 2, pitch pin × 1, ₹905.** Next: measure each per §5. **Ordered (builder, 2026-12-04) at the per-piece prices.** Earlier: shop chosen. Asked whether builder or shop supplies stock: builder supplies (already bought; Ø6 h6 ground size needed for the bearings; D-shaft not locally stocked). Fallback: ask Super Cut's price for Ø6 h6 ground hardened rod if the rod is late or fails checks. D-shaft received 2026-12-05, 4.50 across the flat (in range); the rod reached the shop before the cut (receipt date and stock checks not reported). |
| 2026-11-25 | S.S. Wirecut Job Work & EDM Drill Work | Fixed pinion half × 2 (BO-046): wire EDM, 2 mm 7075-T6 (6061-T6 ok); bearing cap × 3 (CH-052): wire EDM, 1.0 mm aluminium (1.0–1.5 ok), caps stacked in one cut. DXF + drawing PDF of each | ₹6,000: ₹2,000 each × 3 (2 caps, 1 fixed half; no spares), negotiated down from ₹2,500 per cap and ₹2,000 for the gear (builder, 2026-12-09). GST not stated. **₹6,000 total confirmed (builder, 2026-12-12)** | cut by 2026-12-12; **received (reported 2026-12-16)** | **Received (builder, reported 2026-12-16, photo): 2 caps + 1 fixed half.** Photo shows the right pattern on both caps (4 large + 2 small holes, small ones midway; the pattern is symmetric, so a cap cannot go on upside down) and a complete-looking half with its bore and peg hole (teeth not counted from the photo; the shop's cut sheet had 37). Open from the photo: one cap is darker than the other (other face or another metal: magnet test), one cap hole is ringed in red marker (whose mark, and why), and a bright ring round the half's Ø2 peg hole (raised burr or a chamfer). Next: §5 checks. **Cut (builder, 2026-12-12): 2 caps + 1 fixed half; arriving Monday 2026-12-14.** **Aluminium: the builder bought 1.5 mm sheet from Rajasthan Metals, 500 g for ₹250, grade not reported, and no 2 mm (builder, 2026-12-12).** The caps are drawn 1.0–1.5 mm, so they are fine. The fixed half was cut from the same sheet, and **[D-136](../../03-build/decisions.md#d-136) (2026-12-12; builder: no 2 mm to be had) makes 1.5 mm the design**: it sits on the same land with its top 0.5 mm lower, the peg is pressed 0.5 mm proud so it reaches the slot as before, and the printed gear's tooth stress stays under what D-044 accepted. Measure it 1.45–1.55 on receipt. **Ordered (builder, 2026-12-04): 2 caps + 1 fixed half at ₹2,000 each.** **Fixed half released 2026-12-05:** the dc3d D-shaft measures 4.50 across the flat (builder callipers; accept 4.45–4.55), so the DXF is cut as drawn. It was held from 2026-12-04 until that measurement. **Builder supplies the aluminium** (2026-12-04, not yet bought): 2 mm 7075-T6 or 6061-T6 plate for the fixed half (part Ø39) and 1.0–1.5 mm 5052-H32 or 6061-T6 sheet for the caps (Ø32 each); size of the pieces per the shop's clamping margin. Decision (2026-12-09): 6061-T6 (or 6082-T6) 2.0 mm for the fixed half and 1.5 mm for the caps, about 150 × 150 mm of each, bought in one order; caps at 2 mm rejected (M3 × 16 thread 1.14 mm at the short limit; M3 × 18 leaves 0.1 mm over the D-072 tip stack); shops and what to ask in [aluminium-call-list.md](../../../archive/build-records/printing/aluminium-call-list.md). Earlier: shop agreed to do both. 2026-11-27: builder sent both STEP files on WhatsApp; DXFs + drawing PDFs not yet sent. Quote, lead time and who supplies the aluminium still to confirm; send both DXFs + PDFs and the RFQ.md blocks on WhatsApp. Confirm H7 on the Ø5 and Ø2 holes, −0.03 on span over 5 teeth, gear cut straight from the DXF (no rounded roots, no redraw). Replaces laser for CH-052 and the WeMachine fallback for BO-046 |
| 2026-12-09 | S.S. Wirecut (check of the shop's cut sheet) | Fixed pinion half × 1, bearing caps × 2 | — | — | **Shop drawing checked against CAD (2026-12-09):** caps Ø32 / Ø12.5 / 4 × Ø3.4 / 2 × Ø2.6, pinion Ø38.99 tips, Ø5 D-bore (flat opposite the peg), Ø2 peg at R10, 37 teeth: all match; the DXFs the shop holds are byte-identical to `fab/`. Wire leaving R0.25 inside corners: mating teeth clear the root fillets by 0.10 mm and the D-bore still takes the 4.50 shaft (R0.5 would leave 0.013 mm: tell the shop the roots stay as drawn). Tell the shop H7 on Ø5 and Ø2, 4.55 +0.03 across the flat, span over 5 teeth 13.70–13.73. DWG copies for the shop in `dwg/` |
| 2026-12-11 | Munna Diemaker (turning; name from builder, 2026-12-15) | Axle stub (CH-012) × 2, roll hub collar (HD-004) × 1, no spares (builder, 2026-12-12) | ₹1,500 for the turning of both parts, **aluminium supplied by Munna** (builder, 2026-12-12 / 2026-12-15; grade not reported) | turned by 2026-12-12 | **Turned (builder, 2026-12-12), ₹1,500. The off-axis holes go to Umesh CNC (next row).** For Monday: take the roll horn if it has arrived and check the collar's four M2 holes against it before drilling (D-135); the stub must not be clamped on its Ø8 bearing seats or Ø10 spigot. **Turning only.** The shop says its drill cannot place the M2/M3 holes accurately, so every off-axis hole (stub: 3 flange M3 on Ø16 PCD, 1 radial M3; collar: 4 × M2 on Ø14 PCD, 2 radial M3) goes to a CNC milling shop ([D-135](../../03-build/decisions.md#d-135)). Ask whether the lathe still drills the stub's axial Ø2.5 × 9.5 in the spigot end (on axis). Stub is now 6061-T6/6082-T6 (D-135). Tapping by the mill or by the builder (taps M3, M2) |
| 2026-12-15 | Umesh CNC, Saki Naka | Off-axis holes on the two turned stubs and the collar: stub 3 × M3 on Ø16 PCD + 1 radial M3 each; collar 4 × M2 on Ø14 PCD + 2 radial M3 (14 tapped holes, 6 clampings); plus the stub's axial M3 if Munna did not drill it | **₹3,000 drill + tap, shop brings the M2/M3 taps** (builder, 2026-12-15; GST not stated) | done by 2026-12-25 | **Done (builder, reported 2026-12-25, photo): both stubs and the collar drilled and tapped.** Photo matches the drawings: one stub shows 3 flange holes evenly spaced at about Ø16 PCD, the other its radial hole near the inboard end; the collar shows 4 small holes at 90° with two scribed layout lines midway between them (the M3 line at 45° to the M2s, as drawn). Open from the photo: (1) the collar's horn face carries the scribed lines and a ring round the bore (step or facing mark): check flat with a rule, sand on glass if it rocks, then the horn must sit without rocking and its 4 holes line up; (2) collar hub height (12.5 overall) and its 2 radial M3 not visible; (3) the other stub's flange holes can't be counted at that angle: check against the first stub or a wheel rim; (4) burrs on every hole, and inside the bores where the radial holes break through: deburr, then the motor shaft and roll spindle must slide in; (5) streaks on one stub's Ø8 seat (possible clamp marks): a 688 must go on with a light push; (6) threads unverified: every M3 (incl. the axial M3 in each spigot end, not visible) takes an M3 × 6 button head by hand; M2 when screws are bought. Payment not reported. **Agreed (builder, 2026-12-15).** Priced about 2.5× a setup-time estimate (₹800–1,200, 2026-12-15), accepted because the shop supplies the taps and carries the M2 tap-breakage risk on parts with no spares. Before drilling: test the 688 on each stub seat, each stub on the motor shaft and the collar on the roll spindle (§5); bring the roll horn and check the collar's M2 positions against it; do not clamp the stub on its Ø8 seats or Ø10 spigot. On receipt: M3/M2 screws start by hand; horn screws (M2 × 6) pass the horn into the collar |

**Spend to 2026-12-12: ₹8,655** (Super Cut ₹905, S.S. Wirecut ₹6,000, Munna Diemaker turning ₹1,500, aluminium sheet ₹250). **Committed 2026-12-15: Umesh CNC ₹3,000 (drilling and tapping), so ₹11,655 in all once paid.** The copper ballast bar (CH-013) is deferred.

**Stock checks before handing it to Super Cut (2026-11-25).** The rod and the D-shaft are only
for the roll spindle, pitch pivot pin and pinion shaft (BOM: no other use). On receipt: rod
Ø5.99–6.00, rolls straight, a hacksaw barely bites (hardened; the listing says only "rustproof
steel smooth rod", EN-31 is assumed); D-shaft Ø4.99–5.00 and **4.45–4.55 across the flat** (some
Voron sets are 4.3). **D-shaft received and measured 2026-12-05: 4.50 across the flat, pass.** Any failure: stop and re-decide before cutting. Leftover after the 2026-12-12 cuts (one spindle, one pin, two pinion shafts):
about 140 mm of rod (enough for a second spindle and pin), ~19 mm of the cut D-shaft and three whole D-shafts (spares).

