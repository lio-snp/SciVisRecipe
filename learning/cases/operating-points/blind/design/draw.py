"""Render the synthetic data at final manuscript size. Run with Python and Matplotlib."""
from pathlib import Path
import csv

import matplotlib as mpl
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "packet" / "synthetic.csv"
WIDTH, HEIGHT = 390, 140  # points, manuscript size
INK = "#1d2a35"
MUTED = "#405260"
GRID = "#dce2e6"
BASE = "#92a2ac"
BLUE, ORANGE = "#006893", "#b84207"
GAP = "#587582"

mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 7.5, "pdf.fonttype": 42,
    "axes.spines.top": False, "axes.spines.left": False, "axes.spines.right": False,
    "axes.edgecolor": BASE, "axes.linewidth": .55,
    "ytick.color": MUTED, "xtick.color": MUTED, "text.color": INK,
    "xtick.major.size": 0, "ytick.major.size": 0, "axes.axisbelow": True,
    "lines.solid_capstyle": "round", "savefig.facecolor": "white",
})


def read_data():
    groups = {}
    with DATA.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            assert r["source"] == "synthetic"
            groups.setdefault(r["population"], []).append(
                (100 * float(r["coverage"]), float(r["Joint"]), float(r["Score"])))
    assert list(groups) == ["A", "B"]
    for rows in groups.values():
        rows.sort()
        assert rows[-1][0] == 100 and rows[-1][1] == rows[-1][2]
        assert all(j <= s and 0 <= s-j <= .5 for _, j, s in rows)
        assert all(abs(b[0] - a[0] - 5) < 1e-8 for a, b in zip(rows, rows[1:]))
    return groups


def render():
    groups = read_data()
    fig = plt.figure(figsize=(WIDTH / 72, HEIGHT / 72))

    def text(x, y, s, size=7.5, weight="regular", color=INK, align="left"):
        fig.text(x/WIDTH, y/HEIGHT, s, ha=align, va="center", fontsize=size,
                 fontweight=weight, color=color, linespacing=1.22)

    def panel(left, bottom, width, height, top, ticks, ticklabels):
        ax = fig.add_axes([left/WIDTH, bottom/HEIGHT, width/WIDTH, height/HEIGHT])
        ax.set_ylim(0, top)
        ax.set_yticks(ticks, labels=ticklabels)
        ax.yaxis.grid(True, linewidth=.45, color=GRID)
        ax.tick_params(axis="y", pad=4, labelsize=7)
        return ax

    styles = {
        "Joint": dict(color=BLUE, lw=1, marker="o", ms=2.7, mew=.32, mec="white"),
        "Score": dict(color=ORANGE, lw=.97, ls=(0, (3, 1.6)), marker="^",
                      ms=3.3, mew=.28, mec="white"),
    }

    text(3, 84, "Selective\nrisk (%)", 8, "medium")
    text(3, 32.5, "Score−Joint\n(pp)", 7.25, "medium")
    text(3, 9.5, "Coverage (%)", 7.25, "medium")
    for (name, style), x in zip(styles.items(), (146, 191)):
        fig.add_artist(Line2D([x/WIDTH, (x+8)/WIDTH, (x+16)/WIDTH], [131/HEIGHT]*3,
                              transform=fig.transFigure, markevery=[1], **style))
        text(x+19, 131, name, color=style["color"], weight="medium")

    for (pop, rows), start in zip(groups.items(), (80, 274)):
        x, j, s = zip(*rows)
        step = 25.6
        pad = 9
        width = step * (len(rows)-1) + 2*pad
        left = start - pad
        edges = (x[0]-5*pad/step, x[-1]+5*pad/step)
        text(left, 131, f"Population {pop}", 8.1, "bold")
        risk = panel(left, 52, width, 68, 7.3, [0, 2, 4, 6], ["0", "2", "4", "6"])
        gap = panel(left, 22, width, 19, .5, [0, .5], ["0", "0.5"])
        for ax in (risk, gap):
            ax.set_xlim(*edges)
        risk.set_xticks([])
        for name, values in [("Score", s), ("Joint", j)]:
            risk.plot(x, values, markevery=list(range(len(x)-1)), **styles[name])
        risk.scatter([x[-1]], [j[-1]], marker="D", s=16, color=INK,
                     edgecolor="white", linewidth=.5, zorder=5)
        risk.annotate(f"Both {j[-1]:.2f}%", (x[-1], j[-1]), xytext=(-6, 0),
                      textcoords="offset points", ha="right", va="center",
                      fontsize=7.4, fontweight="medium", color=INK)
        diff = [round(sc-jo, 4) for jo, sc in zip(j, s)]
        gap.bar(x[:-1], diff[:-1], width=2.2, color=GAP, linewidth=0)
        gap.annotate("0", (x[-1], 0), xytext=(0, 2), textcoords="offset points",
                     ha="center", va="bottom", color=INK, fontsize=7.5)
        gap.set_xticks(x, labels=[f"{v:.0f}" for v in x])
        gap.tick_params(axis="x", pad=7.8)
    for ext in ("pdf", "png"):
        fig.savefig(HERE / f"figure.{ext}", dpi=360)
    plt.close(fig)


if __name__ == "__main__":
    render()
