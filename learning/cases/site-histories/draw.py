"""Synthetic signals on a supplied directed graph. Run beside paper.py and data.json."""

import json
from pathlib import Path
import paper

paper.apply()
Path("options").mkdir(exist_ok=True)
from matplotlib.figure import Figure
from matplotlib.patches import Circle, FancyArrowPatch
import numpy as np

d = json.load(open("data.json"))
layout = [
    (12.8, 44, 11.6),
    (33.8, 72, 8.6),
    (50, 14.6, 13.2),
    (50, 56, 8.6),
    (65, 81, 8.7),
    (83.5, 41, 10.3),
    (105, 65, 8.5),
    (135.8, 47, 11.5),
    (113, 21, 12.6),
]
palette = ["#fff1ca", "#e2efda", "#efefef", "#dce4f3"]
for n, name in enumerate(("one", "two", "three")):
    fig = Figure(figsize=(151.2 / 72, 91.3 / 72), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 151.2), ylim=(0, 91.3))
    ax.axis("off")
    nodes = {}
    for i, (x, y, r) in enumerate(layout, 1):
        if n:
            r = 10
        if not n:
            for j in range(4):
                ax.add_patch(
                    Circle(
                        (x + 1, y + 0.35),
                        r + j * 0.45,
                        ec="none",
                        fc="black",
                        alpha=0.07,
                    )
                )
        a = Circle(
            (x, y),
            r,
            ec="#214983" if n == 0 else "black",
            lw=0.42 if not n else 0.6,
            fc=palette[[0, 1, 2, 3, 0, 0, 1, 3, 2][i - 1]] if not n else "white",
        )
        ax.add_patch(a)
        nodes[i] = a
        xx = np.linspace(x - r * 0.78, x + r * 0.78, 13)
        yy = y + r * 0.59 * np.array(d["signals"][str(i)])
        if n == 2:
            ax.plot([x, x], [y - 7, y + 7], lw=0.45, color=".72")
        ax.plot(
            xx,
            yy,
            color="black" if n != 2 or i not in (4, 8) else "#1B76D2",
            lw=0.46 if n == 0 else 0.65,
            solid_capstyle="round",
        )
    for j, (u, v) in enumerate(d["edges"]):
        rad = [0.32, -0.33, 0.31, -0.46, -0.23, -0.34, -0.30, -0.36][j] if not n else 0
        ax.add_patch(
            FancyArrowPatch(
                nodes[u].center,
                nodes[v].center,
                patchA=nodes[u],
                patchB=nodes[v],
                shrinkA=0.15,
                shrinkB=0.2,
                arrowstyle="-|>",
                mutation_scale=3.7,
                lw=0.43 if not n else 0.6,
                color="black",
                connectionstyle=f"arc3,rad={rad}",
            )
        )
    for ext in ["png", "pdf", "svg"]:
        fig.savefig(Path("options") / (name + "." + ext))
