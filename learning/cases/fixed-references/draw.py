"""Render original teaching artwork from synthetic frames. Captions live in LaTeX."""

from pathlib import Path
import json
import shutil

import paper
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

cfg = paper.apply()
data = json.loads(Path("data.json").read_text())
H, W = data["H"], data["W"]
out = Path("options")
out.mkdir(exist_ok=True)


def label(x, y, text, size=7.5):
    ax.text(x, y, text, ha="center", va="center", fontsize=size)


def frame(n, x, y, w):
    h = w * H / W
    ax.imshow(data[f"I{n}"], extent=(x, x + w, y + h, y), alpha=1 if n == 1 else 0.38)
    return h


def pair(x, y, w, gap):
    h = frame(1, x, y, w)
    x2 = x + w + gap
    frame(2, x2, y, w)
    r, c = data["site"]
    u, v = x + w * (c + 0.5) / W, y + h * (r + 0.5) / H
    yy, xx = np.mgrid[:H, :W]
    ax.scatter(x2 + (xx + 0.5) * w / W, y + (yy + 0.5) * h / H, s=0.54, color="black", lw=0, alpha=0.76)
    # The rays sample directions. The full dot field represents all targets.
    for j in range(0, H, 2):
        dest = (x2 + w * (0.5 + min(j, H - 1 - j)) / W, y + h * (j + 0.5) / H)
        ax.add_patch(
            FancyArrowPatch(
                (u, v),
                dest,
                arrowstyle="-|>",
                mutation_scale=3.5,
                lw=0.4,
                shrinkA=0,
                shrinkB=0,
                color="black",
            )
        )
    ax.scatter([u], [v], color="black", s=3, lw=0.45, edgecolor="white", zorder=4)
    for i, a in enumerate((x, x2), 1):
        label(a + w / 2, y + h + 6, f"Image {i}", 7)


def lattice(x, y, w, s, color, means):
    h = w * H / W
    ax.add_patch(Rectangle((x, y), w, h, fc=color, alpha=0.21, ec="none"))
    for j in range(0, W + 1, s):
        ax.plot([x + j * w / W] * 2, [y, y + h], lw=0.28, color=color)
    for j in range(0, H + 1, s):
        ax.plot([x, x + w], [y + j * h / H] * 2, lw=0.28, color=color)
    step = s if means else 1
    yy, xx = np.mgrid[:H:step, :W:step]
    ax.scatter(
        x + (xx + step / 2) * w / W, y + (yy + step / 2) * h / H, color="black", s=0.68, lw=0, zorder=4
    )


def overview(means):
    pair(2, 16, 60, 4)
    for k, (x, s, col) in enumerate(zip([132, 197, 262], (1, 2, 4), ("#dcab1a", "#77ad4a", "#6c9cdc")), 1):
        lattice(x, 16, 60, s, col, means)
        target = "H,W" if s == 1 else rf"\frac{{H}}{{{s}}},\frac{{W}}{{{s}}}"
        label(x + 30, 64, rf"$C^{k}: (H,W,{target})$", 8)


def detail():
    pair(3, 14, 66, 4)
    for x, s in [(151, 1), (250, 4)]:
        z = np.array(data["response"][str(s)])
        ax.imshow(
            z, extent=(x, x + 69, 59, 13), interpolation="nearest", cmap="cividis", vmin=-0.15, vmax=1.14
        )
        ax.add_patch(Rectangle((x + 34.5, 24.5), 11.5, 11.5, fill=False, ec="white", lw=1.05))
        label(x + 34.5, 65, rf"$C_{{ij}}\ (s={s})$", 9)
    ax.add_patch(FancyArrowPatch((221, 36), (249, 36), **paper.arrow(cfg)))
    label(235, 26, r"$4\times4$", 8)
    label(235, 43, "mean")
    label(235, 77, r"One map for each $(i,j)$", 7.8)


for name in ("one", "two", "three"):
    fig = plt.figure(figsize=(324 / 72, 84 / 72))
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 324), ylim=(84, 0))
    ax.set_axis_off()
    detail() if name == "three" else overview(name == "two")
    for ext in (".png", ".pdf", ".svg"):
        fig.savefig(out / (name + ext), dpi=288)
    plt.close(fig)
for ext in (".png", ".pdf", ".svg"):
    shutil.copyfile(out / ("one" + ext), "figure" + ext)
