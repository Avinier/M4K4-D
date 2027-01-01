"""Mesh the two servo types for the three-servo guide. A few seconds.

Run with the legacy CAD runtime:
    ~/.codex/runtimes/text-to-cad/0.4.28/venv/bin/python project/03-build/visuals/three-servos/extract.py
Writes servos.json (gitignored): each CAD file's own frame, millimetres x 100 as int16, same layout as chassis.json."""
import base64
import json
from pathlib import Path

import numpy as np
from build123d import import_step

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
YAW = ROOT / "02-body/v1/cad/purchased/waveshare_feetech_st3215_hs_servo.step"   # Waveshare's own model
HEAD = ROOT / "03-head/v1/cad/purchased/sts3045m_reference.step"                 # ours, from Feetech's drawing
YAW_KEYS = ["y_case", "y_case", "y_case", None, "y_socket", None, "y_horn", "y_idler"]  # the motor and gear are hidden inside
HEAD_KEYS = ["h_case", "h_case", "h_shaft", "h_case", "h_exit"]
parts = []


def add(key, solid, tol):
    v, t = solid.tessellate(tol, 0.35)
    q = np.round(np.array([[p.X, p.Y, p.Z] for p in v]) * 100).astype(np.int16)
    parts.append(dict(k=key, i32=len(v) > 65535, p=base64.b64encode(q.tobytes()).decode(),
                      i=base64.b64encode(np.array(t, dtype=np.uint32 if len(v) > 65535 else np.uint16).ravel().tobytes()).decode()))
    return len(t)


for path, keys, tol in ((YAW, YAW_KEYS, 0.06), (HEAD, HEAD_KEYS, 0.03)):
    solids = import_step(str(path)).solids()
    assert len(solids) == len(keys), (path.name, len(solids))
    for key, solid in zip(keys, solids):
        if key:
            print(key, add(key, solid, tol), "triangles")
(HERE / "servos.json").write_text(json.dumps(dict(parts=parts)))
print(len(parts), "parts", round((HERE / "servos.json").stat().st_size / 1e6, 2), "MB")
