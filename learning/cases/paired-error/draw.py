"""Synthetic trajectories. Artwork and manuscript captions are independent."""

import json
from pathlib import Path
import os
import numpy as np
import paper
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator, FixedLocator, FuncFormatter

os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
cfg = paper.apply()
plt.rcParams["svg.hashsalt"] = "paired-error"
out = Path("options")
out.mkdir(exist_ok=True)
data = json.loads(Path("data.json").read_text())
e = np.asarray(data["epochs"])


def export(fig, stem):
    for ext in ("png", "pdf", "svg"):
        fig.savefig(out / (stem + "." + ext), dpi=288)
    plt.close(fig)


def draw(name, which):
    w = 128 * len(which)
    fig = plt.figure(figsize=(w / 72, 157 / 72))
    alternate = name == "three"
    for i, s in enumerate(which):
        obs = data["runs"][3 * s : 3 * s + 3]
        for row in range(2):
            y = (85.0, 19.4)[row]
            ax = fig.add_axes([(i * 128 + 18.2) / w, y / 157, 98.5 / w, 54.2 / 157])
            ax.set_xscale("log")
            ax.set_xlim(0.83, 5100)
            ax.xaxis.set_major_locator(FixedLocator([1, 10, 100, 1000]))
            ax.xaxis.set_minor_locator(NullLocator())
            ax.xaxis.set_major_formatter(FuncFormatter(lambda x, p: "1k" if x == 1000 else str(int(x))))
            ax.tick_params(length=1.35, pad=1.25, labelsize=5.05, width=0.32, labelbottom=bool(row))
            for spine in ax.spines.values():
                spine.set_linewidth(0.39)
                spine.set_edgecolor("#56575a")
            if row:
                ax.set_xlabel("Epochs", fontsize=5.55, labelpad=1.4)
            ax.set_ylabel(("Test error", "Train error")[row], fontsize=5.45, labelpad=0.7)
            if alternate and row:
                ax.set_ylabel("Test − train", fontsize=5.4, labelpad=1)
                ax.axhline(0, color="#686868", lw=0.5, ls="--")
            a, b, by = (
                [(0.05, 0.53, 0.1), (0.26, 0.87, 0.2), (0.06, 0.58, 0.1)],
                [(-0.012, 0.64, 0.2), (-0.016, 0.92, 0.2), (-0.012, 0.74, 0.2)],
            )[row][s]
            if row and alternate:
                a, b, by = -0.21, 0.62, 0.2
            ticks = np.arange(-2, 10) * by
            ax.set_yticks(ticks[(ticks >= a) & (ticks <= b)])
            ax.set_ylim(a, b)
            for j, r in enumerate(obs):
                vals = np.array(r["train" if row else "test"])
                if row and alternate:
                    vals = np.array(r["test"]) - vals
                ax.plot(
                    e,
                    vals,
                    color=("#45075A", "#23828E", "#78D44C")[j],
                    label=f"{r['corruption_pct']}% label noise",
                    lw=0.60,
                    marker="o" if name == "two" else "None",
                    ms=2.25,
                    mew=0.45,
                    mfc="white",
                    markevery=16,
                )
            if not row:
                ax.legend(
                    frameon=False,
                    fontsize=4.55,
                    loc="upper right",
                    handlelength=1.85,
                    handletextpad=0.58,
                    borderaxespad=0.25,
                    labelspacing=0.29,
                    borderpad=0.2,
                )
    export(fig, name if len(which) > 1 else f"{name}-{which[0]+1}")


for n in ("one", "two", "three"):
    draw(n, [0, 1, 2])
    for s in range(3):
        draw(n, [s])
