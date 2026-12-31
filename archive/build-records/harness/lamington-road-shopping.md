# Lamington Road shopping list: harness

> **Archived 2026-12-31.** Shopping list for a trip to Lamington Road: the trip is done; most of the rest is not needed any more. Now: [what is left to buy](../../../project/03-build/TODO.md#to-buy).

> **2026-12-31 ([D-157](../../../project/03-build/decisions.md#d-157)): nothing on the robot is crimped any more.** Ignore every line about Micro-Fit, Micro-Fit+ or GH contacts and their insulation limits; the power wires are soldered. New small parts to look for here: [04-hand-wired §10](../../../project/03-build/04-hand-wired/README.md#10-to-buy).

| Field | Value |
|---|---|
| Purpose | Harness items still open on 2026-11-21 that are easier to buy in person, plus small parts stuck elsewhere |
| Sources | `BOM.csv` procurement column, [TODO.md](../../../project/03-build/TODO.md) part B, `final/v1/cad/harness-cut-list.csv` |
| Already ordered (not on this list) | Micro-Fit+ / 3.0 housings and contacts, PH / XH / XT30 (D-123); GH leads and housings (HN-004); WAGO 221-415 (HN-006); zip ties, straps, 15 A fuses, 56 kΩ resistors, cable clips, VHB tape; W47 silicone wire |
| Take with you | **Digital calipers**, this list |

Checks for every wire at the counter: **copper all the way through** (cut a strand; not silver-grey aluminium/CCA), **stranded** (never solid), and the **overall diameter (OD)** within the limit given.

## 1. Must buy

### 1.1 AWG16 thin-wall wire (replaces UL1061, HN-007)

UL1061 is not sold in India in small lengths. The crimped runs go into the Micro-Fit+ 16 AWG contacts (206460-0041 / 215953-0041), which take **insulation OD ≤ 2.0 mm** (rule H-05).

Ask for: **"16 gauge teflon wire"** (PTFE, stranded, 1.3 mm²). If they don't have it: "1.3 sq mm thin-wall / aircraft / MIL wire".

| Runs | Red need (mm) | Black need (mm) |
|---|---:|---:|
| Crimped into Micro-Fit+: W01, W03a, W03a−, W03b, W03r, W05c | 650 | 529 |
| Solder only: W04 (XT30), W05 (M1, M6, stars, − splice) | 308 | 228 |
| **Total need** | **958** | **757** |
| **Buy** | **2 m** | **2 m** |

| Accept | Reject |
|---|---|
| OD 1.8–2.0 mm, 19+ strands, copper (tinned or silver-plated) | OD > 2.0 mm (UL1007 / UL1015 16 AWG are ~2.3 mm), solid core, aluminium, "1.5 sq mm" (usually too thick) |

If only thicker 16 AWG exists, buy **0.5 m red + 0.5 m black** of it for the solder-only runs and keep looking for thin wall for the crimped runs. Do not drop to 18 AWG: the contacts you bought are 16 AWG only.

### 1.2 Pi 5 power lead (HN-010, revised by the other session)

| Item | Need | Buy | Check |
|---|---:|---:|---|
| **Right-angle (up/down-angle) USB-C to USB-A cable, 3 A rated** | 1 | **2** | Angle plug turns the cable **down** when the Pi's USB-C faces sideways; plug body ≤ 13 mm beyond the socket face. It gets cut 40–60 mm behind the C plug; its C-to-A wiring already carries the 56 kΩ CC resistor |

## 2. Wire: must buy (the 2026-11-21 HN-007 order was never placed)

The builder confirmed on 2026-12-07 that the 2026-11-21 wire, heat-shrink and sleeve order is not in any of their orders. Buy all of it locally. AWG18 and 2:1 heat-shrink may already come from an electrical shop (2026-12-07); the rest needs an electronics shop:

| Gauge | Buy | OD limit | Ask for |
|---|---|---|---|
| AWG18 | 1.5 m red + 1.5 m black | none (solder/WAGO only) | any flexible copper, silicone or PVC |
| AWG20 | 1.5 m red + 1.5 m black | ≤ 1.85 mm (Micro-Fit 3.0) | UL1007 20 AWG (~1.6 mm) or 20 AWG teflon |
| AWG22 | 2 m red + 2 m black | ≤ 1.85 mm | UL1007 22 AWG (~1.6 mm) |
| AWG24 | 1 m × 3 colours | none | any |
| AWG28 | 2 m of 10-way | ≤ 1.22 mm (C-Grid) / 1.27 mm | **rainbow ribbon cable, 28 AWG stranded, 1.27 mm pitch** (peel 6-way strips for the four mic leads) |
| Heat-shrink 2:1 | covered by the builder's 164-piece kit (2026-12-08); no 3:1 adhesive (D-124 amended) | n/a | — |
| Braided sleeve | 2 m of 4 mm | n/a | PET expandable braided sleeving |

Need totals from the CAD cut list: AWG18 0.69 m per colour, AWG20 0.57 m, AWG22 0.89 m, AWG24 0.3 m (W40), AWG28 7.3 m of conductor (W27 6.9 m + W44/W40 0.4 m).

## 3. While you're there (non-harness parts stuck online)

| Item | BOM | Need | Buy | Check |
|---|---|---:|---:|---|
| M2.5 × 4 brass heat-set insert | CH-080, BO-037 | 8 | **12** | **Must buy**: out of stock online. **OD 3.9 mm** (holes are Ø3.5 pilot). If only another OD exists, note it: the pilots get re-sized |
| M2 × 5 female-female round standoff | CH-110 | 4 | **6** | **Must buy**: out of stock online (builder, 2026-11-21). Round, M2 thread both ends, 5 mm body |

(BO-065 standoffs were ordered from Mouser on 2026-11-20. No punch set: the builder cuts the BO-014 / HD-015 foam discs by hand. No CA gel: BO-052 trims use the CH-112 Araldite.)

## 3a. ~~Yaw preload torsion spring (BO-048): buy a stock one~~

**Skip this section:** the spring was ordered from MISUMI India on 2026-12-09. Keep it only as a fallback if that order falls through.

No spring maker is needed any more: [D-127](../../../project/03-build/decisions.md#d-127) is built around an ordinary stock torsion spring with straight sideways legs. MISUMI won't ship a single one (2026-11-30), so try the shops. Look in the **Lohar Chawl** hardware market (behind Crawford Market, about 2 km from Lamington Road). One lead there: **AK Motiwala, 145 Lohar Chawl** (carbon brushes, brush springs, industrial springs; 022 2209 8394 / 98197 75761 per an online directory, so phone first). Ask any hardware shop for small "torsion springs" or "clip springs".

| Check | Accept |
|---|---|
| Type | Torsion spring: a coil with **two straight legs sticking out sideways** (like a clothes-peg spring) |
| Outside diameter | **7.4–8.0 mm**. Never over 8.0: the coil must stay clear of the bearing |
| Inside diameter | **5.6 mm or more**: slides onto a 5 mm rod with a visible gap |
| Wire | **0.9–1.2 mm** (1.0 is best). With 1.2 mm wire, take 3 coils only |
| Coils | 3–5 (coil length about 4–6 mm) |
| Legs | Each **at least 6 mm** long; any angle between them |
| Winding | Right-hand best (coils slope like a normal screw thread); left-hand also works |
| Material | Stainless or black spring steel |

**Buy 3–5 pieces**, two nearby sizes if you can; they cost a few rupees each. Bring calipers and a 5 mm rod (the D-shaft offcut or a 5 mm drill bit).

At the shop: OD with calipers, ID by sliding it over the rod, wire with calipers, count the coils.

After: send the wire, ID, OD, coil count, coil length, winding hand and the angle between the legs. The CAD adjusts the seat height and the catch angle to the spring you bought before anything is printed.

## 4. Totals

| Line | Buy |
|---|---|
| AWG16 teflon, OD 1.8–2.0 mm | 2 m red + 2 m black = **4 m** |
| Right-angle USB-C to USB-A cable, 3 A | **2** |
| ~~M2.5 × 4 inserts OD 3.9 / M2 × 5 F-F standoffs~~ | none: both ordered from OnlyScrews 2026-11-29 (standoffs as M2 × 6 F-F hex) |
| ~~BO-048 stock torsion spring (section 3a)~~ | none: ordered from MISUMI India 2026-12-09 |
| Backup wire (section 2) | only for lines the online order misses |

## 5. After the trip

Report back so `BOM.csv` and TODO can be updated (HN-007, HN-010, CH-080, BO-037, CH-110):

- ~~Spring: shop, price, quantity; wire, ID, OD, coil count, coil length, winding hand, angle between the legs~~ (ordered from MISUMI 2026-12-09)

- [ ] AWG16: measured OD, strand count, plating, price
- [ ] USB-C cable: measured plug body length beyond the socket face and the angle direction
- [ ] What wasn't found
