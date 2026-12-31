# Finished plans and reviews of the build

Moved here on 2026-12-31 so that `project/03-build` and `project/04-print` hold only what is true now. Nothing was deleted: apart from link paths, each file is as it was, with one line at the top saying what replaced it. The reasons behind the design are still in the [decision ledger](../../project/03-build/decisions.md).

**Don't build or buy from these pages.** They describe plugs, boards and parts that are gone.

## General

| File | What it was | Now read |
|---|---|---|
| [simplification-plan.md](simplification-plan.md) | The plan for replacing the circuit boards with bought modules: carried out by 7 November; the last boards went on 31 December (D-157) | [tests still to run](../../project/03-build/bench/register.md), [decision D-093](../../project/03-build/decisions.md#d-093) |
| [module-selection.md](module-selection.md) | Why each bought module was chosen: every module is ordered and most have arrived | [parts list](../../project/03-build/BOM.csv), [tests still to run](../../project/03-build/bench/register.md) |
| [TODO-until-2026-12-31.md](TODO-until-2026-12-31.md) | The to-do list as it stood before the cleanup, with its finished items: rewritten | [to-do list](../../project/03-build/TODO.md) |
| [03-build-README-until-2026-12-31.md](03-build-README-until-2026-12-31.md) | The build folder's README before the cleanup, with its rules for versions and releases: rewritten | [README](../../project/03-build/README.md) |

## Chassis

| File | What it was | Now read |
|---|---|---|
| [BOM.md](chassis/BOM.md) | Chassis parts, copied from the parts list on 1 November: copies went out of date | [the one parts list](../../project/03-build/BOM.csv) |
| [testsystem.md](chassis/testsystem.md) | A formal test plan for the chassis: never run; each joint gets one quick check instead | [what the chassis must pass](../../project/03-build/01-chassis/v1/chassis-todo.md#chassis-complete-when) |
| [engineering-checklist.md](chassis/engineering-checklist.md) | Design checklist for the chassis: overtaken by the build itself; its open boxes were never ticked one by one | [what's left on the chassis](../../project/03-build/01-chassis/v1/chassis-todo.md) |
| [engineering-spec.md](chassis/engineering-spec.md) | The chassis brief from before the build: overtaken by the build | [joint register](../../project/03-build/01-chassis/v1/joint-register.md), [what's left](../../project/03-build/01-chassis/v1/chassis-todo.md) |
| [nose-hall-board.md](chassis/nose-hall-board.md) | The nose touch sensor on its own circuit board, with the trip-point sums: the chip goes on bare wires (D-154) | [tasks 5 and 7](../../project/03-build/01-chassis/v1/chassis-todo.md#7-nose-touch-sensor), [software rule FW-B7](../../project/03-build/04-software/firmware-requirements.md#3-base-c3) |
| [rear-tcrt-lead.md](chassis/rear-tcrt-lead.md) | The floor sensor's first lead and circuit: changed by D-150 and D-157 | [task 4](../../project/03-build/01-chassis/v1/chassis-todo.md#4-floor-sensor-tcrt5000), [software rule FW-B6](../../project/03-build/04-software/firmware-requirements.md#3-base-c3) |

## Body

| File | What it was | Now read |
|---|---|---|
| [BOM.md](body/BOM.md) | Body parts, copied from the parts list in October: copies went out of date | [the one parts list](../../project/03-build/BOM.csv) |
| [print-release-review.md](body/print-release-review.md) | The check before the body was printed: closed 5 December; the PETG parts arrived on 14 December | [body prints](../../project/04-print/02-body/README.md), [what's left](../../project/03-build/TODO.md) |
| [audiosystem.md](body/audiosystem.md) | The sound study with two circuit boards: the boards were never built | [the part that still holds](../../project/03-build/02-body/v1/research/audiosystem.md) |
| [feetech-yaw-fit.md](body/feetech-yaw-fit.md) | First try at fitting the neck servo: wrong axis; replaced by D-048 | [decision D-048](../../project/03-build/decisions.md#d-048) |

## Head and neck

| File | What it was | Now read |
|---|---|---|
| [head-umbilical-plan.md](head/head-umbilical-plan.md) | The plan for taking all head wires up through the neck: carried out (D-107), then changed by D-157 and D-158. The route still stands | [neck wiring](../../project/03-build/04-hand-wired/README.md#5-neck-was-pcb-08), [camera ribbon](../../project/03-build/04-hand-wired/README.md#5b-camera-ribbon) |
| [d107-execution.md](head/d107-execution.md) | Record of drawing D-107: closed | [decision D-107](../../project/03-build/decisions.md#d-107), [neck wiring](../../project/03-build/04-hand-wired/README.md#5-neck-was-pcb-08) |
| [d107-corrections.md](head/d107-corrections.md) | Corrections to D-107, with the neck shelf's strength sums: closed; the shelf's load test is still to do | [tests still to run](../../project/03-build/bench/register.md) |
| [d107-camera-verification.md](head/d107-camera-verification.md) | Check of the first camera cable: that cable was replaced by a flat ribbon (D-158) | [camera ribbon](../../project/03-build/04-hand-wired/README.md#5b-camera-ribbon) |
| [BOM.md](head/BOM.md) | Head parts, copied from the parts list in October: copies went out of date | [the one parts list](../../project/03-build/BOM.csv) |
| [fabrication-audit.md](head/fabrication-audit.md) | Printability check of the head's first design: written for servos and a controller tray that are gone (D-049, D-053, D-157) | [head prints](../../project/04-print/03-head/README.md), [putting the head together](../../project/03-build/final/v1/assembly-path-audit.md#2-build-order) |
| [feetech-actuator-screen.md](head/feetech-actuator-screen.md) | How the three servos were chosen: all three are bought and have run on the bench | [decisions D-046 to D-049](../../project/03-build/decisions.md#d-046), [bench log](../../project/03-build/bench/README.md) |
| [feetech-bench-protocol.md](head/feetech-bench-protocol.md) | Servo tests B1 to B6, first version: rewritten for the voltages and boards we have now | [tests still to run](../../project/03-build/bench/register.md#head-and-neck-servos) |
| [feetech-yaw-servo-integration-D-048.md](head/feetech-yaw-servo-integration-D-048.md) | Research for fitting the neck servo: done | [decision D-048](../../project/03-build/decisions.md#d-048), [drive hub D-152](../../project/03-build/decisions.md#d-152) |

## Wiring

| File | What it was | Now read |
|---|---|---|
| [body-harness-plan.md](harness/body-harness-plan.md) | The plan for drawing the body's wiring: carried out in November, then changed by D-157 and D-158 | [wiring](../../project/03-build/05-harness/README.md), [hand-wired electronics](../../project/03-build/04-hand-wired/README.md) |
| [body-design-review.md](harness/body-design-review.md) | Review of the body wiring in the CAD: closed; the wiring changed again with D-157 and D-158 | [wiring](../../project/03-build/05-harness/README.md) |
| [chassis-design-review.md](harness/chassis-design-review.md) | Review of the chassis wiring in the CAD: closed; the driver boards are wired and mounted | [wiring](../../project/03-build/05-harness/README.md) |
| [csi-chain-tests.md](harness/csi-chain-tests.md) | Tests for a camera ribbon that was dropped: replaced by D-107, then D-158 | [the camera ribbon's desk test](../../project/03-build/04-hand-wired/README.md#7-tests-in-this-order) |
| [lamington-road-shopping.md](harness/lamington-road-shopping.md) | Shopping list for a trip to Lamington Road: the trip is done; most of the rest is not needed any more | [what is left to buy](../../project/03-build/TODO.md#to-buy) |

## Printing and machining

| File | What it was | Now read |
|---|---|---|
| [hardware-order.md](printing/hardware-order.md) | First screw order against the chassis: replaced by a count for the whole robot | [fastener count](../../project/03-build/fastener-count.md) |
| [chassis-prints-plan.md](printing/chassis-prints-plan.md) | The chassis print plan: plates, order of work and dated notes: everything on it is printed | [chassis prints](../../project/04-print/01-chassis/README.md) |
| [visit-2026-11-26.md](printing/visit-2026-11-26.md) | First visit to the print lab: over; the results are in the log | [print log](../../project/04-print/01-chassis/log.md) |
| [visit-2026-11-30.md](printing/visit-2026-11-30.md) | Second visit to the print lab: over; the results are in the log | [print log](../../project/04-print/01-chassis/log.md) |
| [aluminium-call-list.md](printing/aluminium-call-list.md) | Where to buy aluminium for the cut parts: bought on 12 December | [machined parts](../../project/04-print/04-cnc/README.md) |
| [RFQ.md](printing/RFQ.md) | Quote texts for the machined parts: all made. One shaft cut is left; its message is in D-158 | [machined parts](../../project/04-print/04-cnc/README.md), [decision D-158](../../project/03-build/decisions.md#d-158) |

The cancelled circuit boards have their own folder: [custom-pcbs](../custom-pcbs/README.md).
