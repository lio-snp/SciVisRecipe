"""Render the synthetic comparison from the accompanying packet."""
import csv
from pathlib import Path

import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent
SCALES = ("0.25", "0.50", "1.00")
INK, MUTED, GRID = "#182F3E", "#425460", "#DCE2E5"
BEST, FIXED, BONUS = "#006B79", "#A83714", "#BEE1E1"
mpl.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.4,
                     "pdf.fonttype": 42, "axes.linewidth": 0.5})


def read():
    data = {}
    with (ROOT.parent / "packet" / "synthetic.csv").open() as file:
        for row in csv.DictReader(file):
            assert row["total"] == "500" and row["evidence"] == "synthetic"
            key = row["method"], row["scale"], row["configuration"]
            index = round(100 * float(row["radius"]))
            assert index not in data.setdefault(key, {})
            data[key][index] = int(row["certified_correct"])

    def stack(method, config):
        return np.array([[data[method, scale, config][i] for i in range(401)]
                         for scale in SCALES])
    fixed, other, b = stack("A", "fixed"), stack("A", "alt"), stack("B", "fixed")
    assert len(data) == 9 and all(len(series) == 401 for series in data.values())
    return np.maximum(fixed, other), fixed, b


def draw():
    a, fixed, b = read()
    x = np.arange(401) / 100
    width, height = 390, 146
    left, right = 60, 384
    fig = plt.figure(figsize=(width / 72, height / 72), dpi=144)

    def label(xpos, ypos, text, color=INK, size=7.4, weight="normal", ha="left"):
        fig.text(xpos / width, ypos / height, text, va="center", ha=ha,
                 fontsize=size, color=color, fontweight=weight)

    def axes(bottom, h):
        ax = fig.add_axes([left/width, bottom/height, (right-left)/width, h/height])
        ax.set_xlim(0, 4)
        ax.axis("off")
        return ax

    label(2, 139, "Certified accuracy gap (A − B, pp)", weight="bold", size=8)
    legend = fig.add_axes([0, 0, 1, 1])
    legend.axis("off")
    legend.set(xlim=(0, width), ylim=(0, height))
    for pos, name, color, style in [(172, "Best A", BEST, "-"),
                                    (226, "Designated A", FIXED, (0, (3, 1.7)))]:
        legend.plot([pos, pos+13], [139]*2, lw=1.3, color=color, ls=style)
        label(pos+17, 139, name)
    legend.add_patch(Rectangle((310, 136.5), 12, 5, color=BONUS, lw=0))
    label(326, 139, "Gain in A")

    # A tie goes to the larger scale. No winner is marked when all counts are zero.
    for scores, name, base in [(a, "A", 122), (b, "B", 111)]:
        label(2, base+4.9, "Best scale " + name, size=7.2)
        ax = axes(base, 9.6)
        ax.set_ylim(0, 1)
        winner = 2 - np.argmax(scores[::-1], axis=0)
        winner[scores.max(axis=0) == 0] = -1
        bounds = np.r_[0, np.flatnonzero(np.diff(winner))+1, len(x)]
        for i, j in zip(bounds, bounds[1:]):
            start, end = x[i], min(4, j/100)
            s = winner[i]
            color = ["#E5EBF1", "#A9BACC", "#4B637D", "#F1F3F5"][s]
            ax.axvspan(start, end, color=color, lw=0)
            ax.text((start+end)/2, 0.49, SCALES[s] if s >= 0 else "–",
                    ha="center", va="center", size=7, color="white" if s==2 else INK)

    def include_best(arr):
        return np.vstack([arr.max(0), arr])

    a_best = include_best(a)
    best_gap = (a_best - include_best(b)) / 5
    fixed_gap = (include_best(fixed) - include_best(b)) / 5
    for row, title in enumerate(("Any scale",) + SCALES):
        base = 86 - 24 * row
        ax = axes(base, 22.5)
        ax.set_ylim(-7, 18)
        for rad in np.arange(0, 4.01, .5):
            ax.axvline(rad, lw=.4, color=GRID, zorder=0)
        ax.axhline(15, lw=.4, color=GRID, zorder=0)
        ax.axhline(0, lw=.6, color="#8797A1", zorder=0)
        for y in [15, 0]:
            label(left-4, base+(y+7)*.9, str(y), color=MUTED, size=6.8, ha="right")
        label(2, base+12.5, title, weight="bold" if row==0 else "normal")
        upper, lower = best_gap[row], fixed_gap[row]
        # At exact equality, draw both strokes in place. Never displace the data.
        ax.fill_between(x, lower, upper, step="post", color=BONUS, lw=0)
        # Preserve observed zeros without repeating a two-colour stripe on every baseline.
        cut = np.flatnonzero(a_best[row] == 0)[0]
        assert np.all((upper[cut:] == 0) & (lower[cut:] == 0))
        segment = slice(0, cut+1)
        ax.step(x[segment], upper[segment], where="post", color=BEST,
                lw=1.1, solid_capstyle="butt")
        ax.step(x[segment], lower[segment], where="post", color=FIXED,
                lw=.9, ls=(0, (3, 2)))
        ax.plot([x[cut], 4], [0, 0], color=MUTED, lw=1.05, solid_capstyle="butt")
        if x[cut] < 3:
            ax.text(x[cut] + .11, 7.3, f"Both at 0% from {x[cut]:.2f}",
                    color=MUTED, va="center", fontsize=7)
    label(2, 6, "ℓ₂ radius", size=7.6)
    for rad in np.arange(0, 4.01, .5):
        label(left + (right-left)*rad/4, 6, f"{rad:g}", ha="center")

    for fmt in ["png", "pdf"]:
        fig.savefig(ROOT / ("figure." + fmt), dpi=360, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw()
