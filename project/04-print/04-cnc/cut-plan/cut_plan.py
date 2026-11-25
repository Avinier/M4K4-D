"""Stock cut plan for the tool-room visit (Super Cut, 2026-11-25).

Shop document only: lengths and tolerances are copied from the part drawings in
../upload/ (HD-009, HD-034, BO-047). No geometry is defined here.
Run: python cut_plan.py  -> cut-plan.pdf next to this file.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve().parent
KERF = 1.5      # abrasive disc, assumed
ALLOW = 0.5     # left on each piece to square / file to length
FACE = 2.0      # trim the supplied end first (chamfered / not square)

BARS = [
    {
        "title": "BAR 1  -  Ø6 x 200 mm hardened rod (Robocraze, EN-31 assumed, ~60 HRC)",
        "length": 200.0,
        "dia": 6.0,
        "pieces": [
            ("A", "Roll spindle", 44.4, "±0.1", "HD-034"),
            ("B", "Roll spindle", 44.4, "±0.1", "HD-034"),
            ("C", "Pin", 11.5, "±0.05", "HD-009"),
            ("D", "Pin", 11.5, "±0.05", "HD-009"),
        ],
        "colour": "#8fb3d9",
    },
    {
        "title": "BAR 2  -  Ø5 x 60 mm ground D-shaft (dc3d; ONE of the four shafts)",
        "length": 60.0,
        "dia": 5.0,
        "pieces": [
            ("E", "Pinion shaft", 17.4, "±0.1", "BO-047"),
            ("F", "Pinion shaft", 17.4, "±0.1", "BO-047"),
        ],
        "colour": "#b9d98f",
    },
]


def draw_bar(ax, bar, y, scale):
    L = bar["length"]
    h = 7.0
    ax.add_patch(Rectangle((0, y), L * scale, h, fill=False, lw=1.2))
    x = 0.0
    # face cut
    ax.add_patch(Rectangle((x * scale, y), FACE * scale, h, color="#999999", lw=0))
    ax.text(x * scale + 0.4, y - 3.2, f"face\n{FACE:g}", fontsize=6, ha="left", va="top")
    x += FACE
    cut_no = 1
    for tag, part, length, tol, _ in bar["pieces"]:
        seg = length + ALLOW
        ax.add_patch(Rectangle((x * scale, y), seg * scale, h, color=bar["colour"], lw=0))
        ax.add_patch(Rectangle((x * scale, y), seg * scale, h, fill=False, lw=0.6))
        ax.text((x + seg / 2) * scale, y + h / 2, f"{tag}\n{part}", fontsize=7,
                ha="center", va="center", weight="bold")
        ax.text((x + seg / 2) * scale, y + h + 1.2, f"{length:g} {tol}", fontsize=7,
                ha="center", va="bottom")
        x += seg
        # kerf
        ax.add_patch(Rectangle((x * scale, y - 1.5), KERF * scale, h + 3, color="#d9534f", lw=0))
        ax.text((x + KERF / 2) * scale, y - 2.2, f"cut {cut_no}", fontsize=6,
                ha="center", va="top", color="#d9534f")
        cut_no += 1
        x += KERF
    rest = L - x
    ax.add_patch(Rectangle((x * scale, y), rest * scale, h, hatch="///", fill=False, lw=0.6))
    ax.text((x + rest / 2) * scale, y + h / 2, f"spare\n~{rest:.0f} mm", fontsize=7,
            ha="center", va="center")
    ax.text(0, y + h + 6.5, bar["title"], fontsize=9, weight="bold", ha="left")
    used = L - rest
    return used, rest


def main():
    fig = plt.figure(figsize=(11.69, 8.27))  # A4 landscape
    ax = fig.add_axes([0.04, 0.50, 0.92, 0.42])
    ax.set_xlim(-2, 222)
    ax.set_ylim(-10, 62)
    ax.axis("off")
    scale = 1.0
    draw_bar(ax, BARS[0], 36, scale)
    draw_bar(ax, BARS[1], 4, scale)

    fig.text(0.04, 0.955, "MAKAD  -  STOCK CUT PLAN: roll spindle, pitch pivot pin, pinion shaft", fontsize=15,
             weight="bold")
    fig.text(0.04, 0.93, "Builder-supplied stock. Not to scale vertically; lengths in mm. "
             f"Assumes {KERF:g} mm abrasive kerf, {ALLOW:g} mm left per piece to square to length, "
             f"{FACE:g} mm facing cut on the supplied end.", fontsize=8)

    rows = [
        ["Tag", "Part", "Qty", "Cut from", "Finished length", "After cutting", "Drawing"],
        ["A, B", "HD-034 roll spindle", "2", "Bar 1", "44.4 ±0.1",
         "Grind 2 flats 0.5 deep (5.5 +0/-0.05 across), 90° apart:\n"
         "front 9.8 long (+0.3/-0), rear 8.6 ±0.3. Chamfer both ends 0.3x45.\n"
         "Journals 11.5-16.5 and 29.1-34.1 from rear end: round, unmarked.",
         "HD-034_roll_spindle_drawing.pdf"],
        ["C, D", "HD-009 pitch pivot pin", "2", "Bar 1", "11.5 ±0.05",
         "Grind 1 flat full length, 0.5 deep (5.5 +0/-0.05 across), parallel 0.03.\n"
         "Chamfer one end 0.3x45, the other 0.1x45 max. No holes.",
         "HD-009_pivot_pin_drawing.pdf"],
        ["E, F", "BO-047 yaw pinion shaft", "2", "Bar 2", "17.4 ±0.1",
         "NO grinding: the D-flat is already on the stock.\n"
         "Chamfer bottom 0.3x45, top 0.2x45; deburr flat edges; keep ends oil-free.",
         "BO-047_pinion_shaft_drawing.pdf"],
    ]
    tab = fig.add_axes([0.04, 0.17, 0.92, 0.31])
    tab.axis("off")
    t = tab.table(cellText=rows[1:], colLabels=rows[0], loc="upper left", cellLoc="left",
                  colWidths=[0.045, 0.14, 0.035, 0.06, 0.09, 0.40, 0.21])
    t.auto_set_font_size(False)
    t.set_fontsize(7.5)
    for (r, c), cell in t.get_celld().items():
        cell.set_height(0.27 if r else 0.11)
        if r == 0:
            cell.set_text_props(weight="bold")
            cell.set_facecolor("#eeeeee")

    notes = (
        "NOTES  1. Bar 1 is hardened (~60 HRC): abrasive cut-off only, keep it cool (no blueing). Do not turn or polish the Ø6.\n"
        "2. Cut in order (cut 1, 2, 3 ...) so every piece is held on the long remaining bar. Mark each piece's tag before the next cut.\n"
        "3. Square each end to the axis within 0.05, then bring to the finished length. Check every length and flat with a micrometer.\n"
        "4. Bar 2: measure across the stock flat BEFORE cutting; it must be 4.45-4.55. If not, stop and call the builder.\n"
        "5. Keep the spare ends (Bar 1 ~78 mm, Bar 2 ~19 mm): enough for a remake of any piece.\n"
        "6. Hand-test check: if Bar 1 cuts easily with a hacksaw it is NOT hardened; tell the builder before grinding."
    )
    fig.text(0.04, 0.025, notes, fontsize=7.5, va="bottom", family="monospace")

    out = HERE / "cut-plan.pdf"
    fig.savefig(out)
    fig.savefig(HERE / "cut-plan.png", dpi=110)
    print(out)


if __name__ == "__main__":
    main()
