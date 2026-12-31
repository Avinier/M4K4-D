"""PCB-10 rev B (D-142): the left motor lines leave GPIO37/36 for GPIO40/39.

The builder's DevKitC is an N8R8. Its octal PSRAM uses GPIO35-37, which rev A
used for IN1_L (GPIO37) and IN2_L (GPIO36). Rev B moves IN1_L to GPIO40 (J3-8,
U1 pad 37) and IN2_L to GPIO39 (J3-9, U1 pad 36), so any 3.3 V DevKitC-1 fits.
Everything else on the rev A board is kept as routed.

Copper changes, KiCad board mm (hand-placed, octolinear, D-060):
- R11/R13 move under J3-8/J3-9, beside R12/R14; vias at (130.2, 107) and
  (132.74, 107) take both lines onto B.Cu, straight down the J1-row gaps at
  x 130.2 and 132.74, then on two parallel 45-degree lines (0.88 mm apart) to
  the existing J10-5 vias at (141.035, 139) and (142.285, 139).
- R24/R25's +3V3 vias stood in those gaps at y 121.2: moved 0.75 mm up-left.
- MOTOR_PRESENT (J10-12 is DNP since D-093) crossed the new lines on B.Cu: it
  now runs on In2 from its via at (135.6, 128.6) to a new via at (135.6, 136.6),
  then on B.Cu as before.
- GPIO35-37 pads are left unconnected.

Idempotent: rev A items are deleted by geometry, then this script's own items
(uuids from kfile's generated namespace, names "revB/...") are replaced.
Run it, then review_corrections.py (labels, DNP, DRC with parity).
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import kfile as K

SCH = HERE / "pcb-10-c3-carrier.kicad_sch"
BOARD = HERE / "pcb-10-c3-carrier.kicad_pcb"
DATE = "2026-12-14"

U1_VALUE = "ESP32-S3-DevKitC-1-N8R8"

# ---------------------------------------------------------------- schematic

# (old, new) pairs, each old text must appear exactly once (or the new text once: already applied).
SCH_EDITS = [
    # U1 pin 33 (GPIO36) and 34 (GPIO37): wire + label become a no-connect flag.
    ('(wire (pts (xy 231.14 177.8) (xy 233.68 177.8)) (stroke (width 0) (type default)) (uuid "21b8c486-c79b-5e77-b269-d673834d6cce"))',
     '(no_connect (at 231.14 177.8) (uuid "21b8c486-c79b-5e77-b269-d673834d6cce"))'),
    ('(wire (pts (xy 231.14 180.34) (xy 233.68 180.34)) (stroke (width 0) (type default)) (uuid "bae2c90e-319a-5293-b16f-0107e6fe9bb5"))',
     '(no_connect (at 231.14 180.34) (uuid "bae2c90e-319a-5293-b16f-0107e6fe9bb5"))'),
    # U1 pin 36 (GPIO39) takes IN2_L_MCU, pin 37 (GPIO40) IN1_L_MCU: flags become wire + label,
    # drawn like IN1_R/IN2_R on pins 38/39 just below them.
    ('(no_connect (at 180.34 129.54) (uuid "0e9ad9d4-980c-5d7f-8f04-a430feffb6e0"))',
     '(wire (pts (xy 180.34 129.54) (xy 177.8 129.54)) (stroke (width 0) (type default)) (uuid "0e9ad9d4-980c-5d7f-8f04-a430feffb6e0"))'),
    ('(no_connect (at 180.34 132.08) (uuid "ee3d18b2-979a-51a2-8e1e-1462e7febb88"))',
     '(wire (pts (xy 180.34 132.08) (xy 177.8 132.08)) (stroke (width 0) (type default)) (uuid "ee3d18b2-979a-51a2-8e1e-1462e7febb88"))'),
    ('(label "IN2_L_MCU" (at 233.68 177.8 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "c7f0e166-d58a-5f6c-bba0-7c54cd651bed"))',
     '(label "IN2_L_MCU" (at 177.8 129.54 180) (effects (font (size 1.27 1.27)) (justify right bottom)) (uuid "c7f0e166-d58a-5f6c-bba0-7c54cd651bed"))'),
    ('(label "IN1_L_MCU" (at 233.68 180.34 0) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "3a9162da-b7d6-5a8c-9ecb-f0f52289dc0a"))',
     '(label "IN1_L_MCU" (at 177.8 132.08 180) (effects (font (size 1.27 1.27)) (justify right bottom)) (uuid "3a9162da-b7d6-5a8c-9ecb-f0f52289dc0a"))'),
    # Title block and U1 fields.
    ('(date "2026-10-28") (rev "A")', f'(date "{DATE}") (rev "B")'),
    ('(property "Value" "ESP32-S3-DevKitC-1-N8" (at 198.12 201.93 0)',
     f'(property "Value" "{U1_VALUE}" (at 198.12 201.93 0)'),
    ('(property "MPN" "ESP32-S3-DevKitC-1-N8 (board v1.1)"',
     '(property "MPN" "ESP32-S3-DevKitC-1-N8R8 (board v1.1); rev B fits any 3.3 V DevKitC-1 v1.1"'),
    ('(property "Supplier" "Tech Depot India / Sharvi (CH-045, D-068)"',
     '(property "Supplier" "Builder: received from Sharvi 2026-12-08 (CH-045, D-141, D-142)"'),
    # Notes column: rev B, and the pin numbers the notes still carried from map v0.2.
    ('"U1: genuine Espressif ESP32-S3-DevKitC-1-N8 v1.1 (D-068), soldered on through its own headers. GPIO map v0.2 (PCB-10 README)."',
     '"U1: genuine Espressif ESP32-S3-DevKitC-1 v1.1, any 3.3 V module; the builder\'s is N8R8 (D-068, D-142). Soldered on through its own headers. GPIO map v0.4 (PCB-10 README)."'),
    ('"GPIO map v0.3 (layout): pins chosen so each track runs to its connector without crossings. Unused: GPIO0/3/45/46 (strapping), 19/20/43/44 (USB), 35/39/40 (spares), 38 (v1.1 RGB LED)."',
     '"GPIO map v0.4 (rev B, D-142): v0.3 with IN1_L/IN2_L on GPIO40/39 (were 37/36). Unused: GPIO0/3/45/46 (strapping), 19/20/43/44 (USB), 35/36/37 (octal PSRAM on R8 modules), 38 (v1.1 RGB LED)."'),
    ('MCU_RDY (GPIO2) pulled down: unpowered or', 'MCU_RDY (GPIO47) pulled down: unpowered or'),
    ('"J10-5/6 (power-boards 2.4): SLP from U4 through 1k each; IN1/IN2 LEDC with 100R; FLT wired-OR, 10k pull-up, 1k to GPIO9."',
     '"J10-5/6 (power-boards 2.4): SLP from U4 through 1k each; IN1/IN2 LEDC with 100R (GPIO39 pulls up until set: U4 holds SLP low); FLT wired-OR, 10k pull-up, 1k to GPIO18."'),
    ('switched low side by Q1 (GPIO47, 100k pull-down: off at boot).', 'switched low side by Q1 (GPIO4, 100k pull-down: off at boot).'),
    ('1k into GPIO8 (ADC1_CH7).', '1k into GPIO5 (ADC1_CH4).'),
    ('1k + 1n into GPIO10 (ADC1_CH9).', '1k + 1n into GPIO2 (ADC1_CH1).'),
]


def edit_schematic():
    text = SCH.read_text()
    for old, new in SCH_EDITS:
        if text.count(old) == 1:
            text = text.replace(old, new)
        else:
            assert text.count(old) == 0 and text.count(new) >= 1, (old, text.count(old), text.count(new))
    SCH.write_text(text)


# ---------------------------------------------------------------- board

# Rev A items deleted: (kind, net, layer or None for vias, points).
DELETE = [
    ("segment", "/IN1_L_MCU", "F.Cu", ((136.55, 103.72), (136.55, 105.8))),
    ("segment", "/IN1_L", "F.Cu", ((137.57, 105.8), (137.57, 106.75))),
    ("segment", "/IN1_L", "F.Cu", ((137.57, 106.75), (137.82, 107.0))),
    ("via", "/IN1_L", None, ((137.82, 107.0),)),
    ("segment", "/IN1_L", "B.Cu", ((137.82, 107.0), (137.82, 135.785))),
    ("segment", "/IN1_L", "B.Cu", ((137.82, 135.785), (141.035, 139.0))),
    ("segment", "/IN2_L_MCU", "F.Cu", ((139.09, 103.72), (139.09, 105.8))),
    ("segment", "/IN2_L", "F.Cu", ((140.11, 105.8), (140.11, 106.75))),
    ("segment", "/IN2_L", "F.Cu", ((140.11, 106.75), (140.36, 107.0))),
    ("via", "/IN2_L", None, ((140.36, 107.0),)),
    ("segment", "/IN2_L", "B.Cu", ((140.36, 107.0), (140.36, 127.8))),
    ("segment", "/IN2_L", "B.Cu", ((140.36, 127.8), (141.0, 128.44))),
    ("segment", "/IN2_L", "B.Cu", ((141.0, 128.44), (141.0, 137.715))),
    ("segment", "/IN2_L", "B.Cu", ((141.0, 137.715), (142.285, 139.0))),
    # R24/R25 +3V3 stitching vias in the two J1-row gaps the new lines take.
    ("segment", "/+3V3", "F.Cu", ((129.95, 122.09), (129.95, 121.2))),
    ("via", "/+3V3", None, ((129.95, 121.2),)),
    ("segment", "/+3V3", "F.Cu", ((132.49, 122.09), (132.49, 121.2))),
    ("via", "/+3V3", None, ((132.49, 121.2),)),
    # MOTOR_PRESENT's B.Cu run down x 135.6, which the new lines cross.
    ("segment", "/MOTOR_PRESENT", "B.Cu", ((135.6, 128.6), (135.6, 140.725))),
]

W = 0.2


def new_items():
    t = K.track
    return [
        # IN1_L: U1 pad 37 (GPIO40) -> R11 -> via -> B.Cu -> J10-5 pin 2 via (kept).
        *t("revB/IN1_L_MCU", [(128.93, 103.72), (128.93, 105.8)], W, "F.Cu", "/IN1_L_MCU"),
        *t("revB/IN1_L/F", [(129.95, 105.8), (129.95, 106.75), (130.2, 107.0)], W, "F.Cu", "/IN1_L"),
        K.via("revB/IN1_L/via", (130.2, 107.0), "/IN1_L"),
        *t("revB/IN1_L/B", [(130.2, 107.0), (130.2, 128.165), (141.035, 139.0)], W, "B.Cu", "/IN1_L"),
        # IN2_L: U1 pad 36 (GPIO39) -> R13 -> via -> B.Cu -> J10-5 pin 3 via (kept).
        *t("revB/IN2_L_MCU", [(131.47, 103.72), (131.47, 105.8)], W, "F.Cu", "/IN2_L_MCU"),
        *t("revB/IN2_L/F", [(132.49, 105.8), (132.49, 106.75), (132.74, 107.0)], W, "F.Cu", "/IN2_L"),
        K.via("revB/IN2_L/via", (132.74, 107.0), "/IN2_L"),
        *t("revB/IN2_L/B", [(132.74, 107.0), (132.74, 129.455), (142.285, 139.0)], W, "B.Cu", "/IN2_L"),
        # R24/R25 +3V3 vias, 0.75 mm up-left of their old places, clear of both descents.
        *t("revB/R24_3V3", [(129.95, 122.09), (129.2, 121.34)], 0.25, "F.Cu", "/+3V3"),
        K.via("revB/R24_3V3/via", (129.2, 121.34), "/+3V3"),
        *t("revB/R25_3V3", [(132.49, 122.09), (131.74, 121.34)], 0.25, "F.Cu", "/+3V3"),
        K.via("revB/R25_3V3/via", (131.74, 121.34), "/+3V3"),
        # MOTOR_PRESENT under the crossing on In2 (slow, static: a +3V3-plane track like C3_READY), then B.Cu.
        *t("revB/MOTOR_PRESENT/In2", [(135.6, 128.6), (135.6, 136.6)], W, "In2.Cu", "/MOTOR_PRESENT"),
        K.via("revB/MOTOR_PRESENT/via", (135.6, 136.6), "/MOTOR_PRESENT"),
        *t("revB/MOTOR_PRESENT/B", [(135.6, 136.6), (135.6, 140.725)], W, "B.Cu", "/MOTOR_PRESENT"),
    ]


def _close(a, b):
    return abs(a[0] - b[0]) < 1e-3 and abs(a[1] - b[1]) < 1e-3


def _matches(kind, raw, spec):
    skind, net, layer, pts = spec
    if kind != skind:
        return False
    n = K.parse(raw)
    if K.find(n, "net")[1] != net:
        return False
    if kind == "via":
        return _close(tuple(map(float, K.find(n, "at")[1:3])), pts[0])
    if K.find(n, "layer")[1] != layer:
        return False
    s = tuple(map(float, K.find(n, "start")[1:3]))
    e = tuple(map(float, K.find(n, "end")[1:3]))
    return (_close(s, pts[0]) and _close(e, pts[1])) or (_close(s, pts[1]) and _close(e, pts[0]))


def edit_board():
    b = K.Board(BOARD)
    # U1 pads: GPIO36/37 open, GPIO39/40 carry the left motor lines.
    b.set_pad_nets("U1", {"33": "unconnected-(U1-GPIO36-Pad33)", "34": "unconnected-(U1-GPIO37-Pad34)",
                          "36": "/IN2_L_MCU", "37": "/IN1_L_MCU"})
    b.move("R11", 129.44, 105.8)
    b.move("R13", 131.98, 105.8)
    hits = {i: 0 for i in range(len(DELETE))}

    def doomed(kind, raw):
        for i, spec in enumerate(DELETE):
            if _matches(kind, raw, spec):
                hits[i] += 1
                return True
        return False
    b.drop(doomed)
    assert all(v <= 1 for v in hits.values()), hits
    assert len(set(hits.values())) == 1, ("partly applied board", hits)  # all rev A items, or none (rerun)
    items = new_items()
    ours = {re.search(r'\(uuid "([^"]+)"\)', r).group(1) for r in items}
    b.drop(lambda kind, raw: any(f'(uuid "{u}")' in raw for u in ours))
    b.add(*items)
    # Title block, U1 value.
    b.text = b.text.replace('(date "2026-10-28")\n\t\t(rev "A")', f'(date "{DATE}")\n\t\t(rev "B")')
    b.text = b.text.replace('(property "Value" "ESP32-S3-DevKitC-1-N8"\n', f'(property "Value" "{U1_VALUE}"\n')
    # The footprint keeps copies of the symbol's fields (parity compares them).
    for old, new in SCH_EDITS:
        if old.startswith(('(property "MPN"', '(property "Supplier"')):
            b.text = b.text.replace(old + "\n", new + "\n")
    b._index()
    assert '(rev "B")' in b.text and f'"Value" "{U1_VALUE}"' in b.text
    assert "Builder: received from Sharvi 2026-12-08" in b.text and "rev B fits any 3.3 V DevKitC-1 v1.1" in b.text
    b.save()
    print("rev A items removed:", sum(hits.values()), "of", len(DELETE), "; rev B items written:", len(items))


if __name__ == "__main__":
    edit_schematic()
    edit_board()
