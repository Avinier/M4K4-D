# BO-025 — BODY_FRAME_MAIN_PRINT

- Source: `03-build/final/v1/cad/makad-v1.step.py`, exported by `export_body_prints_stl.py`.
- STL: [`../stl/BO-025_BODY_FRAME_MAIN_PRINT.stl`](../stl/BO-025_BODY_FRAME_MAIN_PRINT.stl); one piece.
- Material and finish: PETG, Sunlu Oak (structure spool, hidden: no paint).
- Bed face: Yaw plate (top, +Z) on the bed: printed upside down; mesh origin at bed corner, size [116.0, 142.0, 82.0] mm.
- Volume: 131150.0 mm³; watertight mesh and CAD-volume match checked.
- Solid-infill zones (D-107): D-107 hanger web and plate root, D-107 rear beam, D-107 front beam, D-107 upper tie and rear-crossrail root, D-107 saddle and gusset; applied as slicer modifiers.
- First-part checks: Frame feet, yaw plate, inserts and shell joints; D-107 cradle and saddle proof loads.
- Slicer settings and plate: [02-body README](../README.md#a1-project-files).
- Assembly gate: verify the received hardware and the actual printed fits; this STL is not a measured part.
