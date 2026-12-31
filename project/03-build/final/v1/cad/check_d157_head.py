"""D-157, head side: PCB-11's socket now takes a plain 3 mm LED and PCB-12 is gone. About 1 min (catalog off).

Run from this folder with the legacy runtime and the PYTHONPATH in ../README.md, MAKAD_RELIEF_SERIAL=1.
"""
import re

import numpy as np

import d157_no_custom_boards as D
import module_checks as C


def main():
    entry = C.load_entry()
    import layout_model as m
    parts = m.build_parts(catalog=False)
    C.log("head parts built")
    r = C.Report("check_d157_head")
    kept = {n: d for n, d in parts.items() if d["kind"] == "physical" and not any(re.fullmatch(p, n) for p in entry.DROID_REMOVES)}
    old = [n for n in kept if re.search(r"C2_|PCB\d\d|WS2812", n)]
    r.check("PCB-12 no head controller, tray or screws left", not old, left=old)
    edits = [p for p, _ in entry.DROID_CUTS + entry.DROID_ADDS if p == "connected_rolling_cradle_flange_ear_stalks"]
    r.check("PCB-12 rolling cradle has no board bosses or pockets", not edits, edits=len(edits))
    import head_harness as H
    import d107_umbilical as U
    path = H.lead_paths()["DISPLAY_DATA"]
    tube = U.tube(path, H.LEAD_RADIUS["DISPLAY_DATA"])
    pool = {n: d["shape"] for n, d in kept.items() if d["frame"] == "R" and "display" not in n and n != "main_octagonal_skin_lower"}
    hits = [(n, round(v, 2)) for n, s in pool.items() if C._hit(C._box(tube), C._box(s)) and (v := C.piece_common(tube, s)) > 0.05]
    r.check("PCB-12 display data wires reach the display's own socket", not hits, hits=hits, end=path[-1], note="ends 9 mm behind the -Y connector strip; the socket's exact place is to confirm on the display")

    bezel = kept["front_bezel_integral_camera_crown"]["shape"]
    sock = D.led_socket_local(entry)
    fused = bezel + sock
    r.check("PCB-11 LED block fuses into the crown as one solid", fused.is_valid and len(fused.solids()) == 1, solids=len(fused.solids()), added_mm3=C.volume(fused) - C.volume(bezel))
    ax = lambda k: D._x_axial(entry, *D.LED[k])
    led = [ax("body"), ax("flange")]
    over = [round(C.common(x, fused), 4) for x in led]
    r.check("PCB-11 amber 3 mm LED pushes in from behind and fills the window hole", max(over) < 1e-3 and C._box(led[0])[3] >= -2.2,
            overlaps_mm3=over, radial_clearance_mm=D.LED["bore"][0] - D.LED["body"][0], tip_x=C._box(led[0])[3])
    walls = [C.ray(fused, (-7.2, m.LED_Y, m.LED_Z), (0, float(np.cos(a)), float(np.sin(a)))) for a in np.linspace(0, 2 * np.pi, 12, endpoint=False)]
    wall = min(w[0][1] - w[0][0] for w in walls if w)
    r.check("PCB-11 LED block walls", wall >= 0.8, thinnest_mm=wall)
    near = [(n, round(C.distance(x, d["shape"]), 2)) for x in led for n, d in kept.items()
            if d["frame"] == "R" and n != "front_bezel_integral_camera_crown" and C._hit(C._box(x), C._box(d["shape"]), 1.0) and C.distance(x, d["shape"]) < 0.3]
    r.check("PCB-11 LED clear of the camera and skins", not near, near=near)
    r.finish()


if __name__ == "__main__":
    main()
