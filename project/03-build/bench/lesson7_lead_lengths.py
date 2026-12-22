"""Bench Lesson 7 cut list, from the D-148 paths in final/v1/cad/d148_driver_leads.py.

The paths are checked on the whole droid by final/v1/cad/check_d148_driver_leads.py (58/58, 2026-12-22).
Power leads: centreline + 30 (05-harness: 2 x 15 terminations; 11 mm into the WAGO, 6 into the terminal),
rounded up to 5 mm. Motor legs: centreline + 3 (through the board) + 8 (lap joint). The motor cable's
white/blue: plug to joint + 8 (lap). Run: python3 bench/lesson7_lead_lengths.py (no CAD runtime needed).
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "final/v1/cad"))
try:
    import d148_driver_leads as D
except ImportError:   # build123d missing: the paths only need the constants
    raise SystemExit("needs build123d importable (use the repo .venv)")


def length(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


print("Power leads (AWG16)")
for stem, pts in D.POWER.items():
    c = length(pts)
    print(f"  {stem:26s} centreline {c:6.1f}  cut {math.ceil((c + 30) / 5) * 5:4d} mm")
for side in "LR":
    legs, white, blue, red, blk = D.motor(side)
    print(f"Board {side} motor legs (AWG22) and motor cable")
    for n, pts in legs.items():
        print(f"  leg {n:5s} centreline {length(pts):5.1f}  -> {length(pts) + 11:5.1f} mm")
    print(f"  motor white: plug to joint {length(white):5.1f} + 8 = {length(white) + 8:5.1f}; blue {length(blue):5.1f} + 8 = {length(blue) + 8:5.1f}")
