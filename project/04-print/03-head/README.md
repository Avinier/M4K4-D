# Head prints

**No head part prints until the fit test below has been read.** The axle's bearing seats, drawn at Ø16.0, printed at 15.6–15.9 and had to be redrawn at 16.3. The head's bearing seats and shaft holes are drawn the same tight way.

| Folder | What it holds |
|---|---|
| `stl/` | The two fit blocks and the leg bar, from `03-build/final/v1/cad/export_head_fit_test.py` |
| `slicer/head-fit-test.3mf` | One Bambu A1 project, three plates, one filament each |

## Print 1: the fit test (2026-12-28)

| Plate | What | Filament | Time | Weight |
|---|---|---|---|---|
| **F1** | Redrawn yaw drive hub BO-056 ([D-152](../../03-build/decisions.md#d-152)), a real part | PETG, Sunlu Oak | 30 min | 2.6 g |
| **F2** | Fit block for the head frames | PLA, eSUN ePLA-Matte dark grey | 1 h 25 min | 24.1 g |
| **F3** | Fit block and stiffness bar for the yoke legs | PLA-CF, 3Idea black (hardened nozzle) | 58 min | 13.2 g |
| | **Total** | | **2 h 53 min** | **39.9 g** |

Times and weights are from the Bambu Studio 2.9.2 CLI. At the ₹6/g PETG rate it would be about ₹240; Gaurav's PLA and PLA-CF rates aren't known.

**Ask the printer:** use the same machine, filament and settings that will print the head (0.16 mm, 4 walls, 35 % gyroid, slow walls; no hole compensation). A different setup makes the test useless. F1 can go alone if PLA or PLA-CF isn't available yet.

## Before it prints: three checks with parts in hand

The body's PETG parts already answer the question for PETG. Hand pressure only; stop if tight.

| Try | Drawn | Result |
|---|---|---|
| Big yaw bearing (65 mm) into its housing | 65.1 | |
| Neck gear's 50 mm spigot into that bearing | 50.0 | |
| Small spring seat onto the D-shaft | 5.1 | |

## Reading the blocks

For each row, find the **smallest** hole the part enters by hand, without rattling. The numbers are engraved beside the holes.

| Try | Holes | Pick | Used for |
|---|---|---|---|
| **F2:** 15 mm roll bearing (696) | 15.1–15.4 | | Bearing block |
| F2: roll spindle, upright holes | 6.1–6.4 | | Cradle |
| F2: pivot pin, holes in the raised edge (from the back) | 6.1–6.4 | | Pitch frame |
| F2: Ø2 pin, both sets | 2.0–2.2 | | Roll and pitch stops |
| F2: melt an M2 × 3 insert into each; pick the one that doesn't bulge **and that a screw still runs through by hand** ([D-161](../../03-build/decisions.md#d-161)) | 3.2, 3.4 | | All head inserts |
| **F3:** 10 mm pivot bearing (MR106) | 10.1–10.4 | | −Y yoke leg |
| F3: servo's round metal horn in the round pad, four M3 screws from behind | one size | fits / doesn't | +Y yoke leg |
| F3: bar on two supports 100 mm apart, 1 kg in the middle | sag ≤ 1.20 mm | mm | Whether PLA-CF is stiff enough for the legs ([D-049](../../03-build/decisions.md#d-049)) |
| **F1:** hub on the servo horn, four M3 × 6 | – | fits / doesn't | Yaw drive |
| F1: D-shaft into the hub | one size | | If tight, scrape the flat side; if loose, the epoxy fills it |

## Then

1. Send me the picks. The sizes go into the head parts as droid edits in `03-build/final/v1/cad`, and the joints are re-checked.
2. Choose print orientations, export the head parts and slice them as their own project.
3. Order: bearing block, pitch frame and cradle first (they prove the roll joint on the bench), then the yoke legs and disc, then the ASA skins.

## Rebuild

`export_head_fit_test.py` (run line in [final/v1](../../03-build/final/v1/README.md)), then from `04-print/tools`: `python3 make_bambu_project.py --visit head-fit-test --check /tmp/head_fit`.
