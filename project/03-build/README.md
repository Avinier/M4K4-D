# 03 — Build

Everything about building Makad: what it is made of, how it is wired, what is left to do. This folder governs; where another folder disagrees, this one is right.

## Where the robot stands (2026-12-31)

| Part | State |
|---|---|
| **Chassis** | Being built. Frame, motors, caster, keel, driver boards and motion sensor are on, and the wheels are assembled. Both motors run from the ESP32. Right axle glued on, left one next, then the first drive on the bench supply. The nose gets its distance sensor; no touch sensor ([D-164](decisions.md#d-164)) |
| **Battery** | Two cells, protection board and charger are here. Holder and fuses ordered. Not needed for the first drive |
| **Electronics** | No circuit boards of our own ([D-157](decisions.md#d-157)). Regulators, power switch, ESP32 and Pi are here. The dot board, its plugs and the wires are designed, not built |
| **Body** | All PETG parts printed. The white skins (ASA) go to Gaurav next |
| **Neck** | Servo tested, bearing and gears here. The drive hub has to be printed again, one shaft cut, a spring is on its way |
| **Head** | Servos tested, display here. Nothing printed: the fit test comes first, and no neck part prints before the camera ribbon's desk test |
| **Software** | Small test programs only |

Everything can be made at home except one shaft cut ([D-158](decisions.md#d-158)).

## Where to look

| Question | File |
|---|---|
| What do I do next? | [TODO.md](TODO.md); for the chassis [chassis-todo.md](01-chassis/v1/chassis-todo.md) |
| Do we have this part? | [BOM.csv](BOM.csv), column `have` |
| What does this code mean? | [codes.md](codes.md) |
| How is it wired? | [04-hand-wired](04-hand-wired/README.md): pins, plugs, neck, rear power. [05-harness](05-harness/README.md): every wire, its length and its current |
| In what order does it go together? | [assembly audit](final/v1/assembly-path-audit.md) |
| Which tests are left? | [bench/register.md](bench/register.md); results in the [bench log](bench/README.md) |
| What must the software do? | [firmware requirements](04-software/firmware-requirements.md) |
| Where is the 3D model, and where is it wrong? | [final/v1](final/v1/README.md) |
| How is it printed and machined? | [04-print](../04-print/README.md) |
| Can this be made at home? | [home-build audit](home-build-audit.md), with the list of tools |
| What arrived, and when? | [BOM-deliveries.md](BOM-deliveries.md); screws in [fastener-count.md](fastener-count.md) |
| Why is it like this? | [decisions.md](decisions.md). Its index says what holds today |
| Where are the step-by-step 3D guides? | [visuals](visuals/README.md) |
| Where did the old plans go? | [archive](../../archive/build-records/README.md) |

Design notes that still hold: [axle](01-chassis/v1/research/axle-stack.md), [chassis joints](01-chassis/v1/joint-register.md), [motor measurements](01-chassis/v1/research/motor-interface-sheet.md), [sound](02-body/v1/research/audiosystem.md), [head moves](03-head/v1/feetech-motion-storyboard.md).

## Rules

1. **Decisions, parts and drawings change here only.** [02-prototypes](../02-prototypes/) and [01-system](../01-system/) are read-only.
2. **A decision goes into [decisions.md](decisions.md), and in the same change** into its index, the parts list and the wiring page it touches ([D-160](decisions.md#d-160)).
3. **The whole robot is drawn in [final/v1](final/v1/README.md).** Changes for the robot are made there, with a check of just what changed. The `cad/` folders in 01-chassis, 02-body and 03-head are its raw material and still draw older parts.
4. **Every part must be makeable at home** with the tools in hand, or a simpler plan takes its place at once. No bare HOLD: next step, who, and how it is made ([audit §6](home-build-audit.md#6-rule-from-here-on)).
5. **A finished plan or closed review goes to the archive.** Pages here say what is true now: short, one home per fact, links for the rest.
6. **An estimate is not a measurement.** Mark which it is ([letters](codes.md#everything-else)). A check in the 3D model proves there is room, not that it works.

## Parts list

[BOM.csv](BOM.csv) is the only parts list. One row per part, 15 columns. Two of them say where a part stands:

| `have` | |
|---|---|
| `yes` | It's here: in the box, printed, or on the robot |
| `partly` | Some of it is here; `procurement` says what's missing |
| `ordered` | Ordered, arrival not confirmed |
| `to buy` / `to make` | Nothing stands in the way |
| `not yet` | Don't get it yet; `release_check` says what it waits for |
| `no` | Not used on the robot |

| `status` | |
|---|---|
| `SELECTED` | A bought part, chosen |
| `DESIGN` | Our own part: printed, cut or wired |
| `OPEN` | Something still has to be chosen |
| `HOLD` | Don't order or make it; `release_check` has the next step and who does it |
| `SUPERSEDED`, `DROPPED` | Kept as a record |

`procurement` starts with what is true now; what was true earlier follows after "Before:". A pasted shopping cart is not an order, and "it all came" needs a count.

## Build order

Chassis, then body, then head, then the whole robot (builder, 8 December). Each one is the stand for the next. Parts with long delivery are bought meanwhile. `v1` is this first robot; what we learn goes into `v2`.
