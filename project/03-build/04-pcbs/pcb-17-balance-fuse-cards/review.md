# PCB-17 review — 2026-11-21

**Result: electrical layout checks pass; release remains HOLD.** This review covers both cards, schematic and generator, current PCB, BOM/position exports, and the existing installed CAD envelopes. It does not certify battery fault protection or received hardware.

## Findings and disposition

| Priority | Finding | Disposition |
|---|---|---|
| High | D-116 N5 limits the source to 1 A but permits fuse opening as an adjacent-short pass. The selected 1 A fuse is specified to hold rated current for at least four hours. That setup cannot qualify fault clearing. | Corrected N5 interpretation below and in D-116. Charger response and fuse coordination are separate gates. |
| High | No documented prospective short-circuit current or clearing-energy comparison for the actual cells, tap stubs, AWG24 and received PH/XH contacts. The 50 A interrupt rating is a limit, not a current limiter. | OPEN: bound the fault current for each adjacent/full-pack short, including credible bypass paths. If above 50 A, select suitable protection before release. Verify clearing versus wire/contact withstand; nominal melting I²t alone is insufficient. No live-cell short tests. |
| Medium | The 2.0 mm installed envelope does not separately budget D-116's 0.25 mm fixing foam, solder, wire jacket and potting. At the documented nominal 0.55 mm fuse height, 0.8 + 0.55 + 0.6 + 0.25 = 2.20 mm before solder. | OPEN: measure the complete installed stack and compare against the actual BMS/plate, including tolerances. The current 0.5 mm nominal CAD pocket gap is not spare space that can be assumed available. |
| Medium | Both card STEP instances are now installed in the whole-robot CAD. Stub check remains straight-line pad-to-fuse distance, not routed conductor length. | CAD integration FIXED: two card cores and three fuses installed at the D-117 datums; existing translucent potted envelopes retained for clearance. Received BMS placement and routed, insulated stubs remain OPEN. Envelope screen: 12/12 pass. |
| Medium | Audit trusted saved placement-readback data and did not compare actual PCB pin nets or assembly CSVs. | FIXED: audit exports the current schematic netlist, reads actual PCB pads, checks exact pin contract, pad/paste exclusions, tracks, BOM and positions, and records board SHA-256. 19/19 pass. |
| Low | Generator contained an overwritten Hirose connector MPN map copied from PCB-16. | FIXED: removed dead map; active fuse MPN map unchanged. |
| Low | Fab notes said “2 spare panels’ worth” while quoting five fuses total. Two complete spare card sets need six spares, nine total. | FIXED: specifies three fitted plus two individual spare fuses, five total; destructive-test allocation must be planned separately. |

## Verified design

- Three independent paths: J1 → F1 → J2 (BM), J3 → F2 → J4 (B−), J5 → F3 → J6 (B+). Six distinct nets; no common plane or bypass between fuse lands.
- Card A 6 × 9 mm; card B 9.5 × 10 mm; 0.8 mm board. Six 0.8 mm F.Cu tracks, no routed bottom copper. Wire pads 2.5 × 1.5 mm, no paste apertures; exclude from BOM and positions. Visual front copper/silk review: [plot](design/review-front.svg).
- Pads are 0.40 mm from the nearest card edge, passing the current 0.30 mm fab rule. B−/B+ wire-pad columns have 1.50 mm copper separation. Solder bulges/stray strands must not consume that separation.
- Fabrication BOM: three Littelfuse 0466001.NRHF; positions match F1 (3,5.5,−90°), F2 (12.7,5,90°), F3 (16.7,5,90°) relative to the declared origin. Wire pads absent from assembly CSVs.
- Fresh ERC: zero violations. Fresh DRC: zero violations, unconnected items or schematic parity issues. Netlist/board/export audit: 19/19. Installed envelope/removal screen: 12/12, including 20 mm downward pack sweep, 0.5 mm nominal pocket gap and ≥1.75 mm roof.
- The PCB-17 source STEP, copper, placement, revision and component choice stayed unchanged; the whole-robot STEP now includes both cards. Fabrication outputs were inspected, not unnecessarily regenerated. Panel DFM remains open: these two disconnected outlines are not an order-ready production panel.

## Hardware acceptance — all NOT RUN

1. Receive HW-391 and verify pad identity with unpowered continuity checks. Confirm actual BMS dimensions, component heights and card seating; measure the assembled stack including insulating attachment, wire joints and cured potting. Never rely on bare board contact or solder mask alone for insulation to BMS parts.
2. Follow the pad map above. Card A's CELL end is the top in the front plot; card B's CELL end is the bottom. Label CELL/FUSED on the assembly record before potting; the fuses themselves are nonpolar. Use short, individually sleeved and restrained cell-side stubs; measure actual conductor length ≤15 mm. No exposed strand beyond the pad or electrical bridge around a fuse.
3. Inspect each solder joint, then verify continuity through each fuse and isolation between tap circuits before attachment to any cells. Record lead resistance separately or use a four-wire measurement for the nominal 0.075 Ω fuse resistance.
4. Use a two-cell simulator suitable for accepting charger current (a resistor string is not automatically a safe cell simulator). Run the existing 1 A-limited charger-response tests with each tap opened separately, both adjacent balance-port shorts, and main lead disconnected. Record alarm and charge current; continued charging is FAIL. An intact fuse at 1 A is expected and is not a protection-test failure or pass.
5. Separately resolve the fault-current/clearing coordination gate above. Any fuse-clearing experiment needs a reviewed, energy-limited fixture, sacrificial cards, recording of current/time and a defined wire/contact thermal limit. Do not increase the N5 supply limit or short a real pack to try to force a pass.
6. Run each potted fuse at 0.5 A for 30 minutes; record ambient, fuse/card/lead temperature, voltage drop and stability. Set acceptance limits from the actual fuse derating, wire, insulation, adhesive/potting and connector ratings before running. A test with no declared limits cannot release the assembly.
7. Check the PH break selected by D-123 and rear XH port pin order end-to-end; the older PA references are historical. Confirm there is no alternate path around any tap fuse via charger main leads or instruments.
8. Verify strap dressing (three tails side-by-side, protective strip, no crossings), continuity/isolation before and after strap flex, actual plate clearance, and pack withdrawal. Re-run geometry checks after any received-part correction.
9. Complete the production panel DFM and independently inspect Gerber preview and assembly orientation. Keep W02P unbuilt/unconnected to live cells until N5 and protection qualification pass.

## Source

[Littelfuse 466 series datasheet](https://www.littelfuse.com/assetdocs/fuse-466-datasheet?assetguid=dbe9bcd7-6072-4adf-bf5b-d33e52a6b90f), checked 2026-11-21: 100% rated current holds ≥4 h; 200% opens ≤5 s; 300% opens ≤0.2 s at 25 °C. For the 1 A part: 63 V, 50 A interruption, nominal cold resistance 0.075 Ω and nominal melting I²t 0.0423 A²s. These are component data, not proof of the assembled/potted pack protection.
