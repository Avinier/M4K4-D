# 04-print — making Makad's printed parts

`03-build` designs Makad. `04-print` turns the designed parts into printed
parts. It holds only the raw STL files exported from the CAD, and the READMEs
and logs around them: part cards, print logs and measured results. It starts
where a `03-build` part is marked `DESIGN` and ends when the part is printed,
inspected and weighed.

| File | What it holds |
|---|---|
| [lab.md](lab.md) | The lab: rules, machines, rates, cost estimate and open permissions |
| [workflow.md](workflow.md) | The steps every part goes through, the part card, file names and what "print-ready" means |
| [01-chassis/](01-chassis/README.md) | Chassis v1 prints |
| [02-body/](02-body/README.md) | Body v1 prints: 22 STLs and two A1 projects (PETG structure + yaw stage, ASA skins), sliced 2026-12-04; PETG plates B1–B3 printed, received 2026-12-14 ([log](02-body/log.md)) |
| [04-cnc/](04-cnc/README.md) | Machined and cut parts (CH-012, CH-013, CH-052, BO-046 fixed half, BO-047, HD-004, HD-009, HD-034): order pack, quote text, upload files copied from `final/v1/fab/` |
| [03-head/](03-head/README.md) | Head v1 prints: the fit test comes first, `head-fit-test.3mf` (2026-12-28), with the redrawn yaw drive hub |
| [05-finish/](05-finish/README.md) | Primer, paint and weathering: which parts get painted, colours, masking, order of work (started 2026-12-19) |

## Rules

1. **No geometry is edited here.** This folder holds STL files exported from
   the CAD and the documents around them, nothing else. An STL is never edited,
   repaired into a different shape or modelled over; a copy of geometry kept
   here would drift from the CAD.
2. **Every geometry change is made in `03-build/final/v1` only.** When a print
   shows a problem (a tight fit, a thin wall, a missing chamfer), the fix is an
   entry in `DROID_CUTS`, `DROID_ADDS` or `DROID_MOVES` in
   [`final/v1/cad/makad-v1.step.py`](../03-build/final/v1/cad/makad-v1.step.py),
   with a decision in [decisions.md](../03-build/decisions.md) and a targeted
   check in `final/v1/cad`. The subsystem folders (`01-chassis/v1`,
   `02-body/v1`, `03-head/v1`) are **not** edited for print fixes. Then the part
   is exported again and its old STL replaced.
3. **STLs are exported from the final assembly, never from a subsystem model.**
   The droid edits in `final/v1` change printed parts that the subsystem models
   do not know about; for example, the D-095 amp bracket is fused to the front
   +Y post in the final assembly. An STL exported from a subsystem model alone would
   miss them. The export builds the subsystem tree and applies
   `_apply_droid_cuts(tree, strict=False)` from the final entry first.
4. **One decision ledger.** Material, process and fit decisions are recorded
   in [03-build/decisions.md](../03-build/decisions.md). This folder cites
   them. Print settings, results and measurements stay here.
5. **No separate test prints.** Small real parts go first and are the test:
   their holes, bearing seats and insert bosses show whether the fits are
   right before the big parts are printed. A wrong fit is corrected in the
   slicer (XY hole compensation) if it is a printer offset, or in the CAD
   under rule 2 if it is a design error. A part whose fit depends on a
   purchased part normally waits until that part is in hand and measured.
   **Chassis batch exception (builder, 2026-11-01):** use reviewed nominal CAD
   interfaces and batch all quantities, including both tyres, to minimise lab
   visits. Receiving measurements and first-part fits do not gate this batch;
   physical acceptance remains assembly work. See the chassis order and workflow.
6. **Measure and weigh every print.** A part's mass and key dimensions go in
   its subsystem log. The mass registers in `03-build` are hand-kept tables, so
   a measured mass reaches them only when someone updates them.
7. **Material and colour come from the [print guide](../03-build/final/v1/printguide.md).**
   A part's material is not chosen again here.

## Plan

Structure is printed before skins and cheap materials before expensive ones.
Each phase ends with a fit or bench test, so a design problem shows up before
the parts that depend on it are printed.

| Phase | What | Printers | Ends with | Status |
|---|---|---|---|---|
| 0. Access | Lab sign-off, faculty sponsor, spools bought and dried (choices in [filament-log.md](filament-log.md)); open questions in [lab.md](lab.md#still-open) answered | — | Permission for ASA on the X1E and approval of the 3Idea brand (white ASA, PLA-CF) | Open |
| 1. Chassis | [Frame, axle stack, wheels, nose and keel](01-chassis/README.md), about 20 parts, mostly PETG. Small parts and one tyre first | A1, Guider II; A1 for TPU | The rolling-chassis tests in [chassis testsystem.md](../03-build/01-chassis/v1/testsystem.md) | Not started |
| 2. Body structure | Body frame and foot cassette, compute tray, yaw stage and gears (PETG) | A1, Guider II | Frame on the chassis; the yaw stage bench test (D-044) | **Printed**: B1–B3 received 2026-12-14, all 14 parts ([receipt](02-body/receipt-2026-12-14.md)); cleanup, fits and the D-107 proofs open |
| 3. Body skins | Shell, service panels, wheel-arch pods, trims (ASA, ivory and taupe) | X1E (an outside A1 assumed 2026-12-04) | The shell lowered over the frame; panels and mics fitted | Sliced for an A1, [body_a1_asa](02-body/README.md#a1-project-files) (2026-12-04); shell on HOLD; not printed |
| 4. Head | PLA frames, CF yoke legs (3Idea PLA-CF proposed, after the stiffness test bar; D-049 still asks 4.5 GPa), ASA skins, two-tone ears | X1E, X-CF Pro, A1 | Head assembled on the yaw disc; the D-053 assembly paths tried | Not started |
| 5. Finish | Primer, paint, clear coat, weathering | — | The finished look in the print guide §3 | Not started |

Phases 2 and 4 can overlap with phase 1 once the chassis small parts have shown
the fits are right, but skins wait until the structure under them fits: a
structure change usually changes a skin.

**Budget:** about 1.5 kg of filament per complete set and 1.5–2 sets in all.
See [lab.md § Cost](lab.md#cost).

**Spools (2026-11-16):** five, chosen by the builder and logged in
[filament-log.md](filament-log.md): white ASA (ivory and taupe skins, painted),
Sunlu PETG Oak (all PETG structure; wheels, yaw disc and keel painted; was grey until 2026-11-21), eSUN ePLA-Matte dark
grey (head frames), 3Idea PLA-CF black (yoke legs, bar test first) and the lab's
black TPU 95A. Amber, taupe, slate blue and gunmetal are paint, not spools.

## D-107 source update

Head/body source CAD does not include the current cable edits. Export the updated lower/upper skins, solid yoke leg, body frame, split clamp, PCB08 keeper, bushing and liner from final/v1 only; omit the cassette, PCB14/16 mounts and D105 bracket. The pitch-frame saddle carries the D-131 servo-hub pocket (2026-12-06), so export it from final/v1 too. See the [print guide](../03-build/final/v1/printguide.md). This change does not authorize fabrication or replace physical fit acceptance.
