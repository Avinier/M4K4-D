"""Draw rev A beside rev B around the left motor lines (README, Rev B re-route).

    .venv/bin/python project/03-build/04-pcbs/pcb-10-c3-carrier/design/plot_revB_change.py

Rev A is read from git (the board as committed at b3216ed6, before D-142); rev B is
the working board file. Writes design/revB-change.png. Needs matplotlib.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import kfile as K
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

REV_A_COMMIT = "b3216ed6"
BOARD = HERE / "pcb-10-c3-carrier.kicad_pcb"
LAYER = {"F.Cu": "#c0392b", "B.Cu": "#2e6fd8", "In2.Cu": "#e5a00d"}
SHOWN = {"/IN1_L", "/IN2_L", "/IN1_L_MCU", "/IN2_L_MCU", "/MOTOR_PRESENT"}


def rev_a_board():
    rel = BOARD.relative_to(Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip()))
    text = subprocess.check_output(["git", "show", f"{REV_A_COMMIT}:{rel}"], cwd=HERE, text=True)
    tmp = Path(tempfile.mkdtemp()) / "revA.kicad_pcb"
    tmp.write_text(text)
    return K.Board(tmp)


def draw(ax, b, title):
    for f in b.footprints():
        for p in f["pads"]:
            x, y = p["at"]
            w, h = p["size"]
            if abs((p["rot"] % 180) - 90) < 1:
                w, h = h, w
            smd = p["kind"] == "smd"
            ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, color="#999" if smd else "#555",
                                   alpha=0.5 if smd else 0.35, lw=0))
            if f["ref"] == "U1" and p["num"] in ("33", "34", "36", "37"):
                gpio = {"33": "36", "34": "37", "36": "39", "37": "40"}[p["num"]]
                ax.text(x, y, f"GPIO{gpio}", fontsize=6, ha="center", va="center")
            elif f["ref"] in ("R11", "R13") and p["num"] == "1":
                ax.text(f["at"][0], f["at"][1] - 0.9, f["ref"], fontsize=6, ha="center")
    for raw in b.blocks("segment"):
        n = K.parse(raw)
        net, layer = K.find(n, "net")[1], K.find(n, "layer")[1]
        s = list(map(float, K.find(n, "start")[1:3]))
        e = list(map(float, K.find(n, "end")[1:3]))
        ax.plot([s[0], e[0]], [s[1], e[1]], color=LAYER.get(layer, "k"), lw=3.2 if net in SHOWN else 1.2,
                alpha=1 if net in SHOWN else 0.45, solid_capstyle="round")
    for raw in b.blocks("via"):
        n = K.parse(raw)
        x, y = map(float, K.find(n, "at")[1:3])
        ax.add_patch(Circle((x, y), 0.335, color="#2a9d8f" if K.find(n, "net")[1] in SHOWN else "#666", alpha=0.9))
    ax.set_xlim(120, 147)
    ax.set_ylim(149, 101)
    ax.set_aspect("equal")
    ax.set_title(title, fontsize=10)
    ax.set_xlabel("KiCad x (mm), seen from the DevKitC face")


def main():
    fig, axes = plt.subplots(1, 2, figsize=(14, 10))
    draw(axes[0], rev_a_board(), "Rev A: IN1_L/IN2_L on GPIO37/36")
    draw(axes[1], K.Board(BOARD), "Rev B: IN1_L/IN2_L on GPIO40/39, MOTOR_PRESENT hops to In2")
    fig.suptitle("PCB-10 around the left motor lines (thick). Red F.Cu, blue B.Cu, amber In2; teal: their vias", fontsize=11)
    plt.tight_layout()
    out = HERE / "revB-change.png"
    plt.savefig(out, dpi=100)
    print(out)


if __name__ == "__main__":
    main()
