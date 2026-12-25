"""D-150: the keel's socket for the builder's puttied floor sensor, measured on the droid tree (about 1 min).

PYTHONPATH as in ../README.md. The putty is an envelope read from photos, so a pass here shows the CAD
fits that envelope; the builder's three calliper numbers decide the print."""
import math

import module_checks as C
from build123d import Location
import d150_floor_sensor_socket as D


def tip_deg(x, z, r=42.0):
    """Tip-back angle at which a point behind the axle touches the floor."""
    a = 0.0
    while r - (r - z) * math.cos(math.radians(a)) + x * math.sin(math.radians(a)) > 0:
        a += 0.01
    return a


def main():
    entry, tree, leaves = C.droid_tree(with_modules=False)
    r = C.Report("check_d150_floor_sensor_socket")
    get = lambda n: C.find(leaves, n).shape
    keel, putty = get("REAR_KEEL_FACETED_BODY"), get("TCRT_REAR_BUILDER_PUTTY")
    names = ["REAR_TCRT_BEZEL_WITH_GUARDS", "REAR_TCRT_HEIGHT_SHIM_1", "REAR_TCRT_HEIGHT_SHIM_2", "TCRT5000_REAR_STEP"]
    stack = [get(n) for n in names] + [putty]
    r.check("keel_one_valid_solid", len(keel.solids()) == 1 and keel.is_valid, volume=round(C.volume(keel), 1))
    r.check("piece_clear_of_keel", all(C.common(keel, s) < 1e-3 for s in stack), mm3=[round(C.common(keel, s), 3) for s in stack])
    slides = {dz: sum(C.common(keel, s.moved(Location((0, 0, -dz)))) for s in stack) for dz in (0.5, 2, 4, 7, 11, 16, 24, 30)}
    r.check("piece_slides_in_from_below", max(slides.values()) < 1e-3, mm3=slides)
    up = C.common(keel, stack[2].moved(Location((0, 0, 0.3))))
    r.check("ledges_stop_the_piece", up > 0.5, overlap_if_0p3_higher=round(up, 2))
    bz, se = C._box(stack[0]), C._box(stack[3])
    r.check("heights_unchanged", abs(bz[2] - 7.0) < 0.01 and abs(se[2] - 9.9) < 0.02, lips_z=bz[2], sensor_z=se[2])
    kb = C._box(keel)
    tips = dict(shoe=tip_deg(-33, 3.5), lips=tip_deg(bz[0], 7.0), collar=tip_deg(kb[0], D.BELLY_Z))
    r.check("tip_order_shoe_lips_keel", tips["shoe"] < tips["lips"] < tips["collar"], deg=tips)
    own = set(names) | {"REAR_KEEL_FACETED_BODY", "TCRT_REAR_BUILDER_PUTTY", "TCRT_REAR_LEAD_JOINTS_HEATSHRINK", "TCRT_REAR_J10_10_PIGTAIL"}
    hits = {}
    for leaf in leaves:
        b = C._box(leaf.shape)
        if leaf.label in own or b[0] > -14 or b[3] < -70 or b[1] > 12 or b[4] < -12 or b[2] > 36 or b[5] < 5:
            continue
        for n, s in (("keel", keel), ("putty", putty)):
            v = C.common(s, leaf.shape)
            if v > 1e-2:
                hits[f"{n}/{leaf.label}"] = round(v, 3)
    r.check("clear_of_neighbours", not hits, hits=hits)
    shell = get("BODY_SHELL")
    gaps = dict(keel=round(keel.distance_to(shell), 2), putty=round(putty.distance_to(shell), 2))
    r.check("body_shell_gap", min(gaps.values()) >= 0.99, mm=gaps)
    walls = {}
    for y in (5.5, -5.5):     # socket front wall to the rear screw counterbores
        segs = C.ray(keel, (-60.0, y, 10.5), (1, 0, 0))
        # Positions along the ray, whatever its origin convention: the wall that starts at the socket front.
        at = [(a0, b0) for a0, b0 in segs]
        walls[f"front_y{y}"] = [round(b0 - a0, 2) for a0, b0 in at if min(abs(a0 + 48.6), abs(a0 - 60 + 48.6)) < 0.05]
    for x in (-61.0, -52.0):
        walls[f"side_x{x}"] = [round(b - a, 2) for a, b in C.ray(keel, (x, -20.0, 9.3), (0, 1, 0))]
    r.check("walls_at_least_1p2", all(min(v) >= 1.2 for v in walls.values() if v) and all(walls.values()), mm=walls)
    old = C._box(stack[1])
    r.check("shoe_and_screws_untouched", C.common(keel, get("REAR_KEEL_REPLACEABLE_WEAR_SHOE")) < 1e-3
            and all(C.common(keel, get(f"REAR_KEEL_M3X30_SCREW_{k}")) < 1e-3 for k in (1, 2, 3, 4)), shim_box=old)
    r.finish()


if __name__ == "__main__":
    main()
