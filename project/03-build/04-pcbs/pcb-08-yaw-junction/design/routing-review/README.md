# PCB-08 rev B outer routing — 2026-11-21

Native KiCad copper exports from the final production-rule DRC-clean board. F_Cu and B_Cu use the same top-view coordinate projection; B_Cu is not mirrored for backside assembly. PNGs are Quick Look renders of their accompanying SVGs. Mechanical fit is checked separately.

- [Front copper](pcb-08-yaw-junction-F_Cu.svg)
- [Back copper](pcb-08-yaw-junction-B_Cu.svg)
- [Head supply fill](pcb-08-yaw-junction-In1_Cu.svg)
- [Head return fill](pcb-08-yaw-junction-In2_Cu.svg)

The power trunks are 1.5 mm, with four documented 1.0 mm connector-gap sections. No routed traces occupy the inner fills. These plots show topology; the [power audit](../power-copper-audit.json) records width exceptions, loop resistance assumptions and the hardware qualification limits.
