"""Synthetic visual study. Run beside the current paper utility and data.json."""

import json
from pathlib import Path
import numpy as np
import matplotlib
import paper

matplotlib.use("Agg")
import matplotlib.pyplot as plt

cfg = paper.apply()
d = json.loads(Path("data.json").read_text())
out = Path("options")
out.mkdir(exist_ok=True)
colors = cfg["colors"]
ink, blue, orange = (colors[k] for k in ("ink", "auxiliary", "accent"))


def save(fig, name):
    for ext in ("png", "pdf", "svg"):
        fig.savefig(
            out / f"{name}.{ext}",
            dpi=288,
            metadata={"Date": None} if ext == "svg" else {"CreationDate": None} if ext == "pdf" else {},
        )
    plt.close(fig)


# Read all batches in a single physical plane. No marginals are extra observations.


def make(name):
    fig = plt.figure(figsize=(450 / 72, 160 / 72))
    if name == "one":
        order = "ABCDEFGHIJKL"
        step = 75
        width = 73
    elif name == "two":
        order = "ABFHEJGC LIDK".replace(" ", "")
        step = 73
        width = 68
    else:
        order = "AHEBCGDIJFLK"
        step = 74
        width = 64
    assert sorted(order) == sorted(d["batches"])
    for i, c in enumerate(order):
        x, y = np.asarray(d["batches"][c]).T
        offset = {"one": 1, "two": 12, "three": 8}[name]
        left = offset + (i % 6) * step
        bottom = (1 - i // 6) * 77 + (5 if name == "one" else 11)
        ax = fig.add_axes([left / 450, bottom / 160, width / 450, width / 160])
        ax.set(xlim=(-3, 3), ylim=(-3, 3), aspect="equal", xticks=[-2, 0, 2], yticks=[-2, 0, 2])
        ax.tick_params(labelbottom=False, labelleft=False, length=0)
        ax.set_axisbelow(True)
        if name == "one":
            ax.set_facecolor("#ededf3")
            ax.grid(True, ls="-", lw=0.47, color="white")
            for b in ax.spines.values():
                b.set_visible(False)
        else:
            ax.text(0.052, 0.95, c, transform=ax.transAxes, va="top", size=7.5)
            if name == "two":
                for b in ax.spines.values():
                    b.set_edgecolor("#a7adb3")
                ax.axhline(0, lw=0.38, color="#d0d4d6", zorder=0)
                ax.axvline(0, lw=0.38, color="#d0d4d6", zorder=0)
                if i == 6:
                    ax.tick_params(length=1.7, labelbottom=True, labelleft=True, pad=1)
            else:
                ax.set_axis_off()
                ax.plot([-1, 1], [0, 0], c=blue, lw=0.74, zorder=1)
                ax.plot([0, 0], [-1, 1], c=blue, lw=0.74, zorder=1)
        ax.scatter(
            x,
            y,
            c="#23272d" if name == "one" else ink,
            s=0.93 if name == "one" else 1.45,
            edgecolors="none",
            alpha=0.85,
        )
    if name == "three":
        fig.text(0.022, 0.016, "Arms  1 mm", color=blue, size=7.5)
    if name != "one":
        fig.text(
            0.57,
            0.016,
            r"$\bar{x}=\bar{y}=0$ mm          $s_x=s_y=1$ mm          $r=0$",
            ha="center",
            size=8.2,
        )
    save(fig, name)


for option in ("one", "two", "three"):
    make(option)
