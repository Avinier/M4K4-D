"""Mesh the finished robot's battery tray (D-156) for the last step of the battery guide. A few seconds.

Run with the legacy CAD runtime:
    ~/.codex/runtimes/text-to-cad/0.4.28/venv/bin/python project/03-build/visuals/battery/extract.py
Writes battery.json (gitignored): CAD frame, millimetres x 100 as int16, same layout as chassis.json."""
import base64
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "final" / "v1" / "cad"))
import d156_battery_tray as D

KEYS = {"BATTERY_TRAY": "t_tray", "BATTERY_CELL_A": "t_cellA", "BATTERY_CELL_B": "t_cellB", "BATTERY_CONTACT": "t_contact", "BATTERY_BMS": "t_board"}
parts = []


def add(shape, label, color=None, alpha=1.0):
    key = next((k for p, k in KEYS.items() if label.startswith(p)), "t_wire")
    v, t = shape.tessellate(0.05, 0.3)
    q = np.round(np.array([[p.X, p.Y, p.Z] for p in v]) * 100).astype(np.int16)
    parts.append(dict(k=key, n=label, c=color, i32=False, p=base64.b64encode(q.tobytes()).decode(), i=base64.b64encode(np.array(t, dtype=np.uint16).ravel().tobytes()).decode()))
    return shape


D.pack_parts(add)
for label, points, radius, color in D.wires():
    add(D._tube(points, radius), label, color)
facts = dict(spring_room=round(D.SPRING_ROOM, 2), window_w=2 * D.HALF_W, window_h=round(D.TRAY_Z[1] - D.WINDOW_Z, 1), tray_g=round(D.tray().volume / 1000 * 1.27, 1), strap_mm=round(D.holder_block()["_strap_length"]))
(HERE / "battery.json").write_text(json.dumps(dict(facts=facts, parts=parts)))
print(len(parts), "parts", facts)
