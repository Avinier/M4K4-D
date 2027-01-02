# 04-print — making Makad's printed parts

`03-build` designs Makad. `04-print` turns the designed parts into printed
parts. It holds only the raw STL files exported from the CAD, and the READMEs
and logs around them: part cards, print logs and measured results. It starts
where a `03-build` part is marked `DESIGN` and ends when the part is printed,
inspected and weighed.

| File | What it holds |
|---|---|
| [lab.md](lab.md) | Where we print: the service we use now and its prices, and the university lab |
| [workflow.md](workflow.md) | The steps every part goes through, the part card, file names and what "print-ready" means |
| [01-chassis/](01-chassis/README.md) | Chassis: everything printed except the new keel |
| [02-body/](02-body/README.md) | Body: the PETG parts are here ([receipt](02-body/receipt-2026-12-14.md)); the white ASA skins print next |
| [04-cnc/](04-cnc/README.md) | Machined and cut metal parts: all made, one shaft cut left |
| [03-head/](03-head/README.md) | Head: the fit test comes first, `head-fit-test.3mf`, with the redrawn neck drive hub |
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
   physical acceptance remains assembly work. The body got the same exception on 2026-12-05 ([workflow](workflow.md)).
6. **Measure and weigh every print.** A part's mass and key dimensions go in
   its subsystem log. The mass registers in `03-build` are hand-kept tables, so
   a measured mass reaches them only when someone updates them.
7. **Holes for melted-in inserts** ([D-161](../03-build/decisions.md#d-161)):
   drawn 0.2 mm smaller than the insert and 2 mm deeper than it is long, so the
   melted plastic has somewhere to go. Before the real part prints, melt one
   insert into a small block from the same printer and plastic, and run a screw
   through it by hand. This is the one exception to rule 5. The battery hatch's
   holes were too small and too shallow, and the plastic blocked the threads.
8. **Material and colour come from the [print guide](../03-build/final/v1/printguide.md).**
   A part's material is not chosen again here.

## Plan

Structure is printed before skins and cheap materials before expensive ones.
Each phase ends with a fit or bench test, so a design problem shows up before
the parts that depend on it are printed.

| Phase | What | Printers | Ends with | Status |
|---|---|---|---|---|
| 0. Access | A printer that takes our files and materials | — | — | **Done:** outside print service since 7 December ([lab.md](lab.md)) |
| 1. Chassis | [Frame, axle, wheels, nose and keel](01-chassis/README.md), 20 kinds of part, mostly PETG | Lab, then the print service | [Chassis complete](../03-build/01-chassis/v1/chassis-todo.md#chassis-complete-when) | **Printed**, except the new keel; being put together |
| 2. Body structure | Body frame and foot, compute tray, neck stage and gears (PETG) | Print service | Frame on the chassis; the neck turns | **Printed**, received 14 December; clean-up and fits open |
| 3. Body skins | Shell, service panels, wheel-arch pods, trims (white ASA, painted) | Print service, enclosed P1S | Shell lowered over the frame; panels and microphones fitted | **Next.** File rebuilt 31 December ([D-158](../03-build/decisions.md#d-158)); eight small washers still have to be added |
| 4. Head | Frames and yoke legs (PLA; legs in PLA-CF if the test bar is too soft), skins (white ASA), ears | Own Snapmaker U1; white ASA at the print service | Head assembled on the neck disc | Fit test ready to print. No neck part before the camera ribbon's desk test |
| 5. Finish | Primer, paint, clear coat, weathering | — | The finished look in the print guide §3 | Not started |

Phases 2 and 4 can overlap with phase 1 once the chassis small parts have shown
the fits are right, but skins wait until the structure under them fits: a
structure change usually changes a skin.

**Budget:** about 1.5 kg of filament per complete set and 1.5–2 sets in all.
See [lab.md § Cost](lab.md#cost).

**Spools (2026-11-16):** five, chosen by the builder and logged in
[filament-log.md](filament-log.md): white ASA (ivory and taupe skins, painted),
Sunlu PETG Oak (all PETG structure; wheels, yaw disc and keel painted; was grey until 2026-11-21), eSUN ePLA-Matte dark
grey (head frames; any normal PLA does, [D-163](../03-build/decisions.md#d-163)), 3Idea PLA-CF black (fallback for the yoke legs) and the lab's
black TPU 95A. Amber, taupe, slate blue and gunmetal are paint, not spools.

## D-107 source update

Head/body source CAD does not include the current cable edits. Export the updated lower/upper skins, solid yoke leg, body frame, split clamp, bushing and liner from final/v1 only; omit the cassette, PCB14/16 mounts and D105 bracket. The pitch-frame saddle carries the D-131 servo-hub pocket (2026-12-06), so export it from final/v1 too. See the [print guide](../03-build/final/v1/printguide.md). This change does not authorize fabrication or replace physical fit acceptance.
