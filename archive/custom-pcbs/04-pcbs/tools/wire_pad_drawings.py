"""Two-face wire-pad assembly drawings read from the saved KiCad boards."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import kfile as K

ROOT = Path(__file__).resolve().parent.parent


def drawing(name):
    board = K.Board(ROOT / name / "design" / f"{name}.kicad_pcb")
    edges = [K.parse(r) for r in board.blocks("gr_line") if '(layer "Edge.Cuts")' in r]
    for raw in board.blocks("gr_rect"):
        n = K.parse(raw)
        if K.find(n, "layer") != ["layer", "Edge.Cuts"]:
            continue
        x0, y0 = map(float, K.find(n, "start")[1:])
        x1, y1 = map(float, K.find(n, "end")[1:])
        corners = [(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
        edges.extend(["gr_line", ["start",*a], ["end",*b]] for a,b in zip(corners,corners[1:]))
    points = [tuple(map(float, K.find(n, k)[1:])) for n in edges for k in ("start", "end")]
    xmin, xmax = min(p[0] for p in points), max(p[0] for p in points)
    ymin, ymax = min(p[1] for p in points), max(p[1] for p in points)
    fig, axes = plt.subplots(1, 2, figsize=(11, 6))
    colours = {"P1": "#bd4029", "P2": "#34434c", "P3": "#23789a"}
    for side, ax in zip(("F", "B"), axes):
        tx = lambda x: x - xmin if side == "F" else xmax - x
        for n in edges:
            a, b = (tuple(map(float, K.find(n, k)[1:])) for k in ("start", "end"))
            ax.plot([tx(a[0]), tx(b[0])], [a[1]-ymin, b[1]-ymin], color="#34434c", lw=2)
        for fp in board.footprints():
            if fp["layer"] != side + ".Cu":
                continue
            for pad in fp["pads"]:
                x, y = tx(pad["at"][0]), pad["at"][1]-ymin
                w, h = pad["size"]
                if round(pad["rot"]) % 180 == 90:
                    w, h = h, w
                ax.add_patch(Rectangle((x-w/2, y-h/2), w, h,
                                      fc=colours.get(fp["ref"], "#e3bd71"), ec="white", lw=0.6))
                if fp["ref"].startswith("P"):
                    net = pad["net"].lstrip("/")
                    nose = name.startswith("pcb-15")
                    offset = ({"P1": (12,60), "P2": (0,60), "P3": (-12,60)}[fp["ref"]]
                              if nose else (-110,0))
                    label = f"{fp['ref']}\n{net}" if nose else f"{fp['ref']}  {net}"
                    ax.annotate(label, (x, y), xytext=offset,
                                textcoords="offset points", ha="center", va="center",
                                fontsize=10, fontweight="bold", color=colours[fp["ref"]],
                                arrowprops=dict(arrowstyle="->", color=colours[fp["ref"]]))
            if not fp["ref"].startswith("P"):
                x, y = tx(fp["at"][0]), fp["at"][1]-ymin
                ax.text(x, y, fp["ref"], ha="center", va="center", fontsize=9,
                        bbox=dict(facecolor="white", alpha=.85, edgecolor="none", pad=1))
        ax.set_title("Front / component face" if side == "F" else "Back / solder face — horizontally mirrored")
        ax.set_aspect("equal")
        ax.set_xlim(-1.5, xmax-xmin+1)
        ax.set_ylim(ymax-ymin+0.7, -1.6)
        ax.axis("off")
    title = "PCB-11 status LED" if name.startswith("pcb-11") else "PCB-15 nose Hall"
    fig.suptitle(title + " — wire-pad assembly key", fontsize=17, fontweight="bold")
    fig.text(.5, .035, "Match component references and both faces before soldering. Never infer polarity from wire colour.\n"
             "Solder and continuity-check before seating; anchor the leads so pulls cannot peel the pads.",
             ha="center", fontsize=10)
    fig.tight_layout(rect=(0, .10, 1, .94))
    out = ROOT / name / "wire-pad-assembly.png"
    fig.savefig(out, dpi=180, facecolor="white")
    plt.close(fig)
    print(out)


if __name__ == "__main__":
    for name in ("pcb-11-status-led", "pcb-15-nose-hall"):
        drawing(name)
