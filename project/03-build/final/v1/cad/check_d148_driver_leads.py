"""D-148: the #3297 driver boards' leads (bench Lesson 7) and the CH-104 protection blocks.

Run from this folder: PYTHONPATH=../../../01-chassis/v1/cad:. ../../../../../.venv/bin/python check_d148_driver_leads.py
(about 2 min, one droid-tree build).
Measures:
1. the D-031 inline-pair reserves are gone and the W06-W09 route chains end where the leads end;
2. each CH-104 envelope (legs/diode zone and the 100 uF can) is in the droid tree and clear of every other
   part, body included; the gap from board L's block to the main-fuse shelf and holder envelope;
3. W06/W07 end in the Vmotor terminal entries and W08/W09 legs start in the output pins (Eagle positions);
4. every D-148 lead clear of every part except its own board and motor, and its envelope not overlapping any
   signal cable (power jackets may touch, as in check_chassis_harness; the motor's own encoder wires share its cable);
5. smallest bend (circumradius of consecutive centreline points) at least the wire's OD;
then prints the cut list: power = centreline + 30 (2 x 15 terminations, 05-harness), legs = centreline + 3
(through the board) + 8 (lap joint), motor white/blue = plug to joint + 8.
"""

import math
import re

import chassis_harness as H
import d148_driver_leads as D
import module_checks as C

OWN = {"W06": r"DRV8833_LEFT\w*", "W07": r"DRV8833_RIGHT\w*",
       "W08": r"DRV8833_LEFT\w*|MOTOR_L_\w*", "W09": r"DRV8833_RIGHT\w*|MOTOR_R_\w*"}


def _circ(a, b, c):
    A, B, Cc = math.dist(b, c), math.dist(a, c), math.dist(a, b)
    s = (A + B + Cc) / 2
    area = max(s * (s - A) * (s - B) * (s - Cc), 0.0) ** .5
    return math.inf if area < 1e-9 else A * B * Cc / (4 * area)


def _length(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


def main():
    entry, _, leaves = C.droid_tree()
    r = C.Report("check_d148_driver_leads")

    # 1. reserves and chains
    gone = [lf.label for lf in leaves if "INLINE_MF3_PAIR" in lf.label or "MICROFIT3_1X2_WIRE_TO_WIRE" in lf.label]
    r.check("no_d031_inline_pair_left", not gone, found=gone)
    last = {k: entry.D106_CHAINS[k][-1] for k in ("W06", "W07", "W08 left", "W09 right")}
    r.check("chains_end_at_the_leads", last == {"W06": "W06_WAGO_TO_TERMINAL_L", "W07": "W07_INTO_TERMINAL_R",
                                                 "W08 left": "MOTOR_L_TO_BOARD", "W09 right": "MOTOR_R_TO_BOARD"}, last=last)

    # 2. CH-104 blocks
    blocks = [lf for lf in leaves if lf.label.startswith("CH104_VM_PROTECTION_")]
    r.check("ch104_blocks_present", len(blocks) == 4 and all("ADAFRUIT_3297_DRV8833_" in "/".join(lf.path) for lf in blocks),
            labels=[lf.label for lf in blocks])
    for lf in blocks:
        side = lf.label[-3]
        hits = [h for h in C.clashes(lf.shape, leaves, min_vol=1e-3)
                if not h[0].startswith("CH104_") and not re.fullmatch(r"DRV8833_(LEFT|RIGHT)_PCB", h[0])]
        gap, near = C.min_gap(lf.shape, leaves, skip=(), reach=6.0)
        r.check(f"clear_{lf.label}", not hits, clashes=hits, nearest=near, gap_mm=round(gap, 2), side=side)
    fuse = [C.find(leaves, n) for n in ("MAIN_FUSE_SHELF", "PACK_ATOF_FUSE_HOLDER_ENVELOPE")]
    for lf in [b for b in blocks if b.label.endswith("_L_E")]:
        d = min(C.distance(lf.shape, f.shape) for f in fuse)
        r.check(f"{lf.label}_clear_of_main_fuse", d >= 0.3, gap_mm=round(d, 2), need=0.3)

    # 3. ends
    for stem, pts in D.POWER.items():
        side = "L" if "_L_" in stem else "R"
        end = (D.TB_X["+" if stem.endswith("POS") else "-"], D.TB_FACE[side], D.TB_Z)
        r.check(f"{stem}_ends_in_terminal", math.dist(pts[-1], end) < 0.01, end=[round(v, 2) for v in pts[-1]])
    for side in "LR":
        legs, *_ = D.motor(side)
        for n, pts in legs.items():
            ye = {"AOUT1": 5.08, "AOUT2": 7.62, "BOUT2": 10.16, "BOUT1": 12.70}[n]
            pin = (D.X_OUT, D.Y_OF[side](ye))
            r.check(f"leg_{side}_{n}_starts_in_pin", math.dist(pts[0][:2], pin) < 0.01, pin=[round(v, 2) for v in pin])

    # 4. leads vs parts and other wires
    harness = H.build_chassis_harness(entry)
    wires = [w for g in harness.children for w in g.children if not w.label.endswith("_INSULATED")]
    mine = [w for w in wires if re.match(r"W0[6-9]_", w.label)]
    others = [w for w in wires if w not in mine]
    r.check("d148_leads_built", len(mine) == 20, count=len(mine))
    obstacle = {lf.label for lf in leaves if C.is_part(lf.path) or lf.label.startswith("D109_")}
    for w in mine:
        stem = w.label.split("_", 1)[0]
        hits = [h for h in C.piece_clashes(w, leaves, min_vol=0.05, parts_only=False)
                if h[0] in obstacle and not re.fullmatch(OWN[stem], h[0])]
        over = [(o.label, round(C.piece_common(w, o), 2)) for o in others
                if C._hit(C._box(w), C._box(o)) and C.piece_common(w, o) > 0.05]
        # 05-harness rule (check_chassis_harness row 4): insulated power jackets may touch and are sleeved at
        # contacts; signal cables keep >= 0.5 mm, except the motor's own encoder wires, which share its cable.
        own_sig = {"W08": "W30", "W09": "W31"}.get(stem)
        sig = [(l, v) for l, v in over if re.match(r"W(29|3[0-6])_", l) and not l.startswith(str(own_sig))]
        r.check(f"{w.label}_clear", not hits and not sig, parts=hits[:4], signal_overlaps=sig[:4],
                power_jacket_contacts=[o for o in over if o not in sig][:4])

    # 5. bends
    paths = {k: (v, D.R16) for k, v in D.POWER.items()}
    for side in "LR":
        legs, white, blue, *_ = D.motor(side)
        paths.update({f"LEG_{side}_{n}": (p, D.R22) for n, p in legs.items()})
        paths.update({f"MOTOR_{side}_WHITE": (white, D.R_CABLE), f"MOTOR_{side}_BLUE": (blue, D.R_CABLE)})
    for k, (pts, rad) in paths.items():
        rmin = min(_circ(*pts[i:i + 3]) for i in range(len(pts) - 2))
        r.check(f"bend_{k}", rmin >= 2 * rad * 0.95, min_bend_mm=round(rmin, 1), od_mm=2 * rad)

    print("\nCut list (D-148)")
    for stem, pts in D.POWER.items():
        c = _length(pts)
        print(f"  {stem:26s} centreline {c:6.1f}  cut {math.ceil((c + 30) / 5) * 5:4d}")
    for side in "LR":
        legs, white, blue, *_ = D.motor(side)
        for n, pts in legs.items():
            print(f"  board {side} leg {n:5s}        centreline {_length(pts):5.1f}  -> {_length(pts) + 11:5.1f}")
        print(f"  motor {side} white plug-joint {_length(white):5.1f} + 8 = {_length(white) + 8:5.1f};"
              f" blue {_length(blue):5.1f} + 8 = {_length(blue) + 8:5.1f}")
    r.finish()


if __name__ == "__main__":
    main()
