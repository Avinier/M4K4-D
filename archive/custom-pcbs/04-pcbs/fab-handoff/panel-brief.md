# Shared small-board panel — supplier engineering brief

Three sets of PCB-11, PCB-15 and the two PCB-17 cards. All are two layers, 0.8 mm FR-4 ±10%, 1 oz copper, black mask, ENIG. Quote double-sided assembly, followed by separation and inspection. Use the exact individual outlines; do not scale or enlarge finished boards.

`panel-reference.svg` and `panel-layout.csv` provide a **100 × 50 mm reference arrangement**, seen from the top, with a 5 mm handling-rail reserve on all sides. CSV coordinates are the bottom-left of each finished outline, in mm from panel bottom-left. All instances have zero rotation relative to their individual-board top view. Three rows contain one each of PCB-11, PCB-15, PCB-17 A and PCB-17 B. There is at least 3 mm between neighboring finished outlines. The lab may compact or enlarge the reference panel to suit its equipment and economics while preserving quantities and individual-board geometry.

## Routing and separation

- Prefer routed streets with retained support webs and removable tabs, **not unreviewed V-scoring**. Existing edge copper clearances do not establish a safe score depth/web, and these thin small boards sit in close-fitting pockets.
- The drawing intentionally does not assign unverified tab or mouse-bite positions. The supplier must choose them using both copper layers, both component faces, wire pads and solder-mask openings. No tab drill may cut a net or component pad. No tab may obstruct the wire attachment area or damage the Hall sensor, LED or fuse during separation.
- Return a CAM drawing showing route cutter diameter, tab widths/locations, any perforation geometry and support strategy for both reflows. Do not add copper or change finished outlines to solve panel support without a reviewed proposal.
- Tooling holes, asymmetric fiducials and order markings belong on removable rails. Supply global fiducials usable for both faces; the top/bottom assembly fixtures must clear the mounted components.
- Use controlled depaneling; do not twist the populated 0.8 mm cards by hand. Dress all residual tabs flush to the specified finished outline. PCB-11/15 edges locate in printed sockets, and PCB-17 edges must not damage insulation. Quote finished-outline tolerance, with ±0.10 mm requested, and reject delamination or exposed damaged traces.

## Coordinate transforms

`source-origin-x-mm` and `source-origin-y-mm` in the CSV refer to the **existing Gerber/placement frame** (X right, Y up). Translate every layer, drill and placement by:

```
panel_x = source_x - source_origin_x + panel_bottom_left_x
panel_y = source_y - source_origin_y + panel_bottom_left_y
```

PCB-11 origin is (0, 0). PCB-15's absolute-origin export has its finished bottom-left at (100, -104.6). PCB-17's group origin is (0, 0): card A's bottom-left is (0, 1) and card B's is (10, 0). **Split PCB-17 by its two outline regions before applying those two transforms**; preserve F1 on A and F2/F3 on B. Do not duplicate all three fuses on each card.

Reannotate each repeated component with board and set identity (for example `S1_P11_LED1`, `S1_P17A_F1`, `S1_P17B_F2`). Reflect the same identity in the panel BOM/CPL and previews. Bottom-side coordinates/rotations must follow the selected assembler's convention; do not apply an additional mirror to KiCad's position coordinates without checking its preview.

This brief and the individual Gerbers are ready for a lab to review. **Supplier panel CAM/DFM has not been performed or accepted.** Production panel files can be frozen after the lab returns its tooling proposal.
