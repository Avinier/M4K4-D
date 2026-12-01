#!/usr/bin/env python3
"""Bearing-housing seat and alignment-plug body grown for the 2026-12-01 reprint (builder).

The 688 seat (Ø16.000 in CAD) printed 0.3-0.4 mm small on the A1 and the Creality: the builder's
callipers read the bearing 15.9 and the seats 15.6-15.9, and slicer X-Y compensation did not
close the gap. So the seat itself is drawn bigger: GROW on diameter (default 0.3, builder's
choice of 0.2-0.3), Ø16.0 -> Ø16.3, and the alignment plug body by the same, Ø15.96 -> Ø16.26,
keeping its 0.04 sliding clearance (D-072). If the seat still prints tight, it is sanded.

Faceted cylinders are grown by moving their vertices radially. On the housing that is every
vertex on the R8.0 seat wall (z 2.51-12.35 in print orientation); on the plug every vertex on
the R7.98 body (z 0-9.8). Vertices on the plug's key-notch side walls (|dy| = 1.4) move along
x instead, so the walls stay flat. Nothing else in either part lies within 0.3 mm of those
radii (checked here), so no face folds. Inputs are the exported print STLs; outputs go next to
them with the seat size in the name, and the originals stay.

    python3 export_axle_fit_stl.py [--grow 0.3]
"""
from __future__ import annotations

import argparse
import struct
from pathlib import Path

import numpy as np

STL = Path(__file__).resolve().parents[4] / "04-print" / "01-chassis" / "stl"
NOTCH_HALF = 1.4  # AXLE_FIX plug_notch half-width (makad-v1.step.py)


def read(path: Path) -> np.ndarray:
    d = path.read_bytes()
    n = struct.unpack("<I", d[80:84])[0]
    rec = np.frombuffer(d[84:84 + n * 50], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]))
    return rec["v"].reshape(-1, 3, 3).astype(float)


def write(path: Path, tris: np.ndarray, name: str) -> None:
    e1, e2 = tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0]
    nrm = np.cross(e1, e2)
    nrm /= np.maximum(np.linalg.norm(nrm, axis=1, keepdims=True), 1e-12)
    rec = np.zeros(len(tris), dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]))
    rec["n"], rec["v"] = nrm, tris.reshape(-1, 9)
    path.write_bytes(name.encode()[:80].ljust(80, b" ") + struct.pack("<I", len(tris)) + rec.tobytes())


def grow(tris: np.ndarray, radius: float, dr: float, z_span, notch: bool) -> np.ndarray:
    v = tris.reshape(-1, 3).copy()
    lo, hi = v.min(0), v.max(0)
    c = (lo[:2] + hi[:2]) / 2.0
    dx, dy = v[:, 0] - c[0], v[:, 1] - c[1]
    r = np.hypot(dx, dy)
    on = (np.abs(r - radius) < 0.01) & (v[:, 2] >= z_span[0] - 1e-3) & (v[:, 2] <= z_span[1] + 1e-3)
    clash = (np.abs(r - radius) >= 0.01) & (np.abs(r - radius) < 0.3)
    assert on.sum() > 100 and not clash.any(), ("vertices near the grown radius", on.sum(), clash.sum())
    new_r = radius + dr
    wall = on & notch & (np.abs(np.abs(dy) - NOTCH_HALF) < 0.01) if notch else np.zeros_like(on)
    rad = on & ~wall
    v[rad, 0] = c[0] + dx[rad] * new_r / r[rad]
    v[rad, 1] = c[1] + dy[rad] * new_r / r[rad]
    v[wall, 0] = c[0] + np.sign(dx[wall]) * np.sqrt(new_r ** 2 - dy[wall] ** 2)
    out = v.reshape(-1, 3, 3)
    # the moved surface must now sit at the new radius
    m = v[on]
    assert np.allclose(np.hypot(m[:, 0] - c[0], m[:, 1] - c[1]), new_r, atol=1e-4)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grow", type=float, default=0.3, help="diameter growth, mm")
    a = ap.parse_args()
    dr = a.grow / 2.0
    seat, body = 16.0 + a.grow, 15.96 + a.grow
    jobs = [
        ("CH-051_AXLE_BEARING_HOUSING_L.stl", f"CH-051_AXLE_BEARING_HOUSING_L_SEAT{seat:.1f}.stl", 8.0, (2.51, 12.35), False),
        ("CH-051_AXLE_BEARING_HOUSING_R.stl", f"CH-051_AXLE_BEARING_HOUSING_R_SEAT{seat:.1f}.stl", 8.0, (2.51, 12.35), False),
        ("CH-089_AXLE_ALIGNMENT_PLUG.stl", f"CH-089_AXLE_ALIGNMENT_PLUG_BODY{body:.2f}.stl", 7.98, (0.0, 9.8), True),
    ]
    for src, dst, radius, z_span, notch in jobs:
        tris = read(STL / src)
        out = grow(tris, radius, dr, z_span, notch)
        write(STL / dst, out, f"{dst} grown {a.grow} mm on diameter from {src}")
        print(f"{dst}: Ø{2 * radius:.2f} -> Ø{2 * (radius + dr):.2f}")


if __name__ == "__main__":
    main()
