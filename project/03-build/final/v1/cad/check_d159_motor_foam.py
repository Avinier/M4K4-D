"""D-159: the motor foam cushions on the droid tree: they touch the motor and the frame, and nothing else (about 1.5 min).

Run from this folder with the legacy runtime and PYTHONPATH=../../../02-body/v1/cad:. . Room only: foam stiffness,
how well it stays put and its height (E) are not checked."""
import module_checks as C
import d159_motor_foam as D


def main():
    entry, _, leaves = C.droid_tree()
    r = C.Report("check_d159_motor_foam")
    foam = {lf.label: lf for lf in leaves if "_FOAM_CUSHION_" in lf.label}
    r.check("four_cushions_each_one_solid", len(foam) == 4 and all(len(f.shape.solids()) == 1 and f.shape.is_valid for f in foam.values()),
            cm3={n: round(C.volume(f.shape) / 1000, 2) for n, f in foam.items()},
            total_g=round(sum(C.volume(f.shape) for f in foam.values()) / 1000 * D.DENSITY, 1))
    B = entry._body
    front, rear = C.find(leaves, "CHASSIS_FRAME_FRONT_MODULE").solid, C.find(leaves, "CHASSIS_FRAME_REAR_MODULE").solid
    for n, f in foam.items():
        side = n.split("_")[1]
        motor = C.find(leaves, f"MOTOR_{side}_MOT3001_6V230_GEARBOX").shape
        frame = front if n.endswith("FRONT") else rear
        gaps = dict(motor=round(C.distance(f.shape, motor), 3), frame=round(C.distance(f.shape, frame), 3))
        r.check(f"{n}_touches_motor_and_frame", max(gaps.values()) < .02, mm=gaps)
        hits = C.clashes(f.shape, leaves, skip=("_FOAM_CUSHION_",), min_vol=.05)
        r.check(f"{n}_clear_of_everything", not hits, hits=hits)
        turning = {p: round(C.distance(f.shape, C.find(leaves, f"MOTOR_{side}_{p}").shape), 2) for p in ("ENCODER_CAP", "ENCODER_6PIN_CONNECTOR")}
        r.check(f"{n}_off_the_speed_sensor", min(turning.values()) >= .9, mm=turning)
        # The hatch's lip runs 3 mm under the front cushions, so those go in with the battery hatch off.
        off = ("_FOAM_CUSHION_", "GEARBOX") + (("HATCH",) if n.endswith("FRONT") else ())
        down = {dz: C.clashes(C.moved(f.shape, (0, 0, -dz)), leaves, skip=off, min_vol=.5) for dz in (4, 10, 18, 28, 45)}
        r.check(f"{n}_goes_in_from_below", not any(down.values()), hits={k: v for k, v in down.items() if v})
    hatch = C.find(leaves, "BATTERY_TUB_BOTTOM_HATCH").shape
    lip = {n: round(C.distance(f.shape, hatch), 2) for n, f in foam.items() if n.endswith("FRONT")}
    r.check("battery_hatch_closes_under_the_front_foam", min(lip.values()) >= 2.0, mm=lip)
    r.finish()


if __name__ == "__main__":
    main()
