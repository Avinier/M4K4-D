"""Simple 2D AutoCAD drawings (DXF -> DWG) of the roll spindle (HD-034) and the
pitch pivot pin (HD-009), for shops that want a DWG instead of the PDF.

Dimensions come from 03-build/final/v1/fab/cnc-facts.json (same constants as the
droid geometry); the PDFs in upload/ stay the reference drawings.
Run: python3 make_dwg.py   (needs ezdxf; dxf2dwg from libredwg for the .dwg)
"""
import json
import math
import pathlib
import subprocess

import ezdxf

HERE = pathlib.Path(__file__).resolve().parent
FACTS = json.loads((HERE / "../../../03-build/final/v1/fab/cnc-facts.json").read_text())


def new_doc():
    doc = ezdxf.new("R2000", setup=True)
    doc.header["$INSUNITS"] = 4  # mm
    doc.header["$MEASUREMENT"] = 1
    for name, col, lt in (("OUTLINE", 7, "CONTINUOUS"), ("CENTRE", 1, "CENTER"),
                          ("HIDDEN", 8, "DASHED"), ("DIMS", 3, "CONTINUOUS"),
                          ("NOTES", 7, "CONTINUOUS")):
        doc.layers.add(name, color=col, linetype=lt)
    st = doc.dimstyles.get("EZDXF")
    st.dxf.dimtxt = 0.8
    st.dxf.dimasz = 0.6
    st.dxf.dimexe = 0.4
    st.dxf.dimexo = 0.3
    st.dxf.dimdec = 2
    doc.header["$LTSCALE"] = 0.2
    return doc


def line(msp, a, b, layer="OUTLINE"):
    msp.add_line(a, b, dxfattribs={"layer": layer})


def poly(msp, pts, layer="OUTLINE", closed=True):
    msp.add_lwpolyline(pts, close=closed, dxfattribs={"layer": layer})


def text(msp, s, at, h=0.9, layer="NOTES"):
    msp.add_text(s, height=h, dxfattribs={"layer": layer}).set_placement(at)


def hdim(msp, x1, x2, y, base_y, txt):
    msp.add_linear_dim(base=(x1, base_y), p1=(x1, y), p2=(x2, y), text=txt,
                       dxfattribs={"layer": "DIMS"}).render()


def vdim(msp, y1, y2, x, base_x, txt):
    msp.add_linear_dim(base=(base_x, y1), p1=(x, y1), p2=(x, y2), angle=90, text=txt,
                       dxfattribs={"layer": "DIMS"}).render()


def end_view(msp, cx, cy, r, chords, label):
    """Circle with flats. chords: list of angle (deg, 0 = 3 o'clock) of each flat normal."""
    d = r - 0.5
    half = math.degrees(math.acos(d / r))
    if not chords:
        msp.add_circle((cx, cy), r, dxfattribs={"layer": "OUTLINE"})
    else:
        # draw arcs between flats, then the chords
        angs = sorted(chords)
        for i, a in enumerate(angs):
            nxt = angs[(i + 1) % len(angs)] + (360 if i == len(angs) - 1 else 0)
            msp.add_arc((cx, cy), r, a + half, nxt - half, dxfattribs={"layer": "OUTLINE"})
            p1 = (cx + r * math.cos(math.radians(a - half)), cy + r * math.sin(math.radians(a - half)))
            p2 = (cx + r * math.cos(math.radians(a + half)), cy + r * math.sin(math.radians(a + half)))
            line(msp, p1, p2)
    line(msp, (cx - r - 1, cy), (cx + r + 1, cy), "CENTRE")
    line(msp, (cx, cy - r - 1), (cx, cy + r + 1), "CENTRE")
    text(msp, label, (cx - r, cy - r - 2.5), 0.9)


def title(msp, x, y, name, code, notes):
    text(msp, name, (x, y), 2.0)
    text(msp, code, (x, y - 2.5), 0.9)
    for i, n in enumerate(notes):
        text(msp, n, (x, y - 5 - i * 1.4), 0.8)


def roll_spindle():
    f = FACTS["SPN"]
    L, r, c = f["l"], f["r"], f["cham"]
    rf0, rf1 = f["rear_flat"]
    ff0, ff1 = f["front_flat"]
    t = r - f["flat"]  # 2.5 from axis
    w = math.sqrt(r * r - t * t)  # half-width of the flat face
    doc = new_doc()
    msp = doc.modelspace()

    # FRONT view: front flat at the top edge (step), rear flat seen face-on.
    oy = 0
    top = [(0, oy + r - c), (c, oy + r), (ff0, oy + r), (ff0, oy + t), (L - c, oy + t), (L, oy + t - c)]
    bot = [(L, oy - r + c), (L - c, oy - r), (c, oy - r), (0, oy - r + c)]
    poly(msp, top + bot)
    line(msp, (c, oy - r), (c, oy + r))
    line(msp, (L - c, oy - r), (L - c, oy + t))
    # Third-angle: the viewer is on the 3 o'clock side, so the rear flat (9 o'clock) is hidden.
    poly(msp, [(rf0 + c, oy - w), (rf1, oy - w), (rf1, oy + w), (rf0 + c, oy + w)], "HIDDEN", closed=False)
    line(msp, (-1, oy), (L + 1, oy), "CENTRE")
    hdim(msp, 0, L, oy - r, oy - r - 3, "44.4 ±0.1")
    hdim(msp, ff0, ff1, oy + t, oy + r + 2.5, "9.8 +0.3/0")
    vdim(msp, oy - r, oy + t, L, L + 3, "5.5 +0/-0.05")
    text(msp, "FRONT (front flat on top; rear flat on the FAR side, dashed)", (0, oy - r - 6), 0.9)
    text(msp, "REAR END Z0", (-1, oy + r + 1), 0.7)
    text(msp, "FRONT END", (L - 4, oy - r - 1.5), 0.7)

    # TOP view: rotated 90 deg about the axis -> rear flat is the step, front flat face-on.
    oy = 20
    top = [(0, oy + t - c), (c, oy + t), (rf1, oy + t), (rf1, oy + r), (L - c, oy + r), (L, oy + r - c)]
    bot = [(L, oy - r + c), (L - c, oy - r), (c, oy - r), (0, oy - r + c)]
    poly(msp, top + bot)
    line(msp, (c, oy - r), (c, oy + t))
    line(msp, (L - c, oy - r), (L - c, oy + r))
    poly(msp, [(ff1 - c, oy - w), (ff0, oy - w), (ff0, oy + w), (ff1 - c, oy + w)], closed=False)
    line(msp, (-1, oy), (L + 1, oy), "CENTRE")
    hdim(msp, rf0, rf1, oy + t, oy + r + 2.5, "8.6 ±0.3")
    vdim(msp, oy - r, oy + t, 0, -3, "5.5 +0/-0.05")
    text(msp, "TOP (rear flat on top, front flat facing you)", (0, oy - r - 2.5), 0.9)

    # END view from the rear: front flat at 12 o'clock, rear flat at 9 o'clock.
    end_view(msp, L + 15, 0, r, [90, 180], "END VIEW FROM REAR END")
    text(msp, "DIA 6 h6", (L + 15 - 2, r + 1.5), 0.8)
    text(msp, "front flat 12 o'clock", (L + 15 - 4, r + 3), 0.6)
    text(msp, "rear flat 9 o'clock", (L + 15 - r - 7.5, 0.4), 0.6)

    title(msp, 0, -14, "ROLL SPINDLE", "HD-034  MAKAD  mm  1:1 model space  (PDF rev C governs)", [
        "1. EN-31 hardened DIA 6 h6 rod, supplied by customer. QTY 1.",
        "2. Cut to 44.4 +/-0.1, ends square 0.05, chamfer both ends 0.3 x 45.",
        "3. Two ground flats, each 5.5 +0/-0.05 across, parallel to axis 0.03.",
        "4. Front flat 9.8 (+0.3/0) from front end. Rear flat 8.6 +/-0.3 from rear end.",
        "5. Flats 90 +/-2 deg apart: from rear end, front flat 12 o'clock, rear flat 9 o'clock.",
        "6. Do not clamp/mark 11.5-16.5 and 29.1-34.1 from rear end (bearing seats).",
        "7. DIA 6 between the flats stays as supplied. Do not turn or polish.",
    ])
    return doc


def pivot_pin():
    f = FACTS["PIN6"]
    L, r = f["l"], f["r"]
    ci, co = f["cham_inner"], f["cham_outer"]
    t = r - f["flat"]
    doc = new_doc()
    msp = doc.modelspace()

    # FRONT view, axis horizontal, inner end Z0 on the left, flat at the top (step).
    pts = [(0, t - ci), (ci, t), (L - co, t), (L, t - co), (L, -r + co), (L - co, -r),
           (ci, -r), (0, -r + ci)]
    poly(msp, pts)
    line(msp, (ci, -r), (ci, t))
    line(msp, (L - co, -r), (L - co, t))
    line(msp, (-1, 0), (L + 1, 0), "CENTRE")
    hdim(msp, 0, L, -r, -r - 3, "11.5 ±0.05")
    vdim(msp, -r, t, L, L + 3, "5.5 +0/-0.05")
    text(msp, "FRONT (flat on top, full length)", (0, -r - 6), 0.9)
    text(msp, "INNER END Z0 (0.3 chamfer)", (-2, r + 1), 0.7)

    end_view(msp, L + 14, 0, r, [90], "END VIEW")
    text(msp, "DIA 6 h6", (L + 14 - 2, -r - 4), 0.8)

    title(msp, 0, -14, "PITCH PIVOT PIN", "HD-009  MAKAD  mm  1:1 model space  (PDF rev B governs)", [
        "1. EN-31 hardened DIA 6 h6 rod, supplied by customer. QTY 1.",
        "2. Abrasive cut, keep cool. Length 11.5 +/-0.05, ends square 0.05.",
        "3. Grind one flat full length, 5.5 +0/-0.05 across, parallel to axis 0.03.",
        "4. No burr on the flat edges. No holes (hardened).",
        "5. Chamfer inner end 0.3 x 45; outer end 0.1 x 45 max.",
        "6. Z 8.4-11.4 is the MR106 bearing seat: no marks. Do not turn or polish DIA 6.",
    ])
    return doc


if __name__ == "__main__":
    for name, fn in (("HD-034_roll_spindle", roll_spindle), ("HD-009_pitch_pivot_pin", pivot_pin)):
        dxf = HERE / f"{name}.dxf"
        fn().saveas(dxf)
        dwg = dxf.with_suffix(".dwg")
        dwg.unlink(missing_ok=True)
        subprocess.run(["dxf2dwg", "-y", "--as", "r2000", "-o", str(dwg), str(dxf)], check=False)
        print(name, "dxf", dxf.stat().st_size, "dwg", dwg.stat().st_size if dwg.exists() else "MISSING")
