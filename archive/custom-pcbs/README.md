# Custom circuit boards — archived, don't order

**Cancelled 2026-12-31 ([D-157](../../project/03-build/decisions.md#d-157)).** Makad has no custom boards. What does each one's job now: [project/03-build/04-hand-wired](../../project/03-build/04-hand-wired/README.md).

| Folder | Holds |
|---|---|
| `04-pcbs/` | The former `project/03-build/04-pcbs`: 16 board folders (KiCad files, fabrication outputs, checks), design playbook, reviews, fab handoff |
| `final-cad/` | The scripts that placed the boards in the robot model, and their checks and reports. Also three checks of the dropped battery fuse cards and balance plug. They need `pcb_integration.py` beside them and the CAD as it was before D-157, so they no longer run |
| `visuals/` | The pages for PCB-08, 09, 10 and 12 |

**Still useful from here**
- [power-boards.md](04-pcbs/power-boards.md): facts about the DRV8833 driver boards, the surge parts on their supply (§2.2) and the battery protection board's acceptance test (§3).
- [feetech-link-contract.md](04-pcbs/feetech-link-contract.md): how to talk to the servos, and what the bench found.
- [kicad-notes.md](kicad-notes.md): how KiCad is set up on this Mac, its quirks, and the parts whose library drawings were wrong.
- [PCB-12](04-pcbs/pcb-12-c2-head-carrier/README.md): the only one to look at again, and only if the servo line fails on both hand-wired routes.

The cheaper two-layer versions (PCB-08 and 10 rev C, PCB-12 rev B) are on the branch `pcb-budget-mii`, not here. Links inside these files point to where things were.
