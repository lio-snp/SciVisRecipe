"""Synthetic visual study. Run beside the current paper utility and data.json."""

import json
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import paper

cfg = paper.apply()
import matplotlib.pyplot as plt

d = json.loads(Path("data.json").read_text())
out = Path("options")
out.mkdir(exist_ok=True)
colors = cfg["colors"]
ink, blue, orange = (colors[k] for k in ("ink", "auxiliary", "accent"))


def save(fig, name):
    for ext in ("png", "pdf", "svg"):
        fig.savefig(out / f"{name}.{ext}", dpi=288)
    plt.close(fig)


time, target = d["time"], np.array(d["observed"])


def forecast(ax, idx, variant):
    name = "ABC"[idx]
    y = np.array(d["forecasts"][name])
    mse = np.mean((y - target) ** 2)
    ax.tick_params(labelsize=6.3, length=2, pad=2, width=0.45)
    ax.set_xlim(-3, 123)
    ax.set_ylim(-0.07, 1.1)
    ax.set_yticks([0, 0.5, 1])
    if variant == "one":
        ax.set_facecolor("#eaeaf2")
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.tick_params(length=0)
        ax.set_xticks(range(0, 121, 20))
        ax.set_yticks(np.arange(0, 1.01, 0.2))
        ax.grid(True, color="white", lw=0.42, ls="-")
        ax.plot(time, target, color="#496fa8", lw=1.35, label="Target")
        shade = ("#c54850", "#4fa65c", "#4fa65c")[idx]
        ax.plot(time, y, color=shade, lw=1.1, label="Pred. " + name)
        ax.legend(
            loc="upper right",
            frameon=False,
            fontsize=6.6,
            handlelength=1.45,
            borderpad=0.08,
            handletextpad=0.4,
        )
        ax.text(0.5, 1.065, f"MSE = {mse:.5f}", ha="center", transform=ax.transAxes, fontsize=7)
    elif variant == "two":
        ax.set_xticks([0, 60, 120])
        ax.plot(time, y, color=blue, lw=0.95, label="Forecast")
        ax.plot(time, target, color=ink, lw=0.74, ls=(0, (3, 1.6)), label="Observed")
    else:
        # The zero crossing and the short late pulse share the same error scale.
        ax.set_xticks([0, 60, 120])
        ax.set_ylim(-0.63, 1.08)
        ax.set_yticks([-0.5, 0, 0.5, 1])
        ax.axhline(0, color="0.43", lw=0.48)
        ax.fill_between(time, 0, y - target, color=blue, alpha=0.14)
        ax.plot(time, y - target, color=blue, lw=0.86)


for variant in ("one", "two", "three"):
    full = plt.figure(figsize=(390 / 72, 110 / 72))
    for i in range(3):
        single = plt.figure(figsize=(130 / 72, 110 / 72))
        for fig, n in ((single, 1), (full, 3)):
            left = (i if n == 3 else 0) + 0.138
            ax = fig.add_axes([left / n, 0.18, 0.83 / n, 0.69])
            forecast(ax, i, variant)
        save(single, f"{variant}-{i+1}")
    if variant == "two":
        full.legend(
            *full.axes[0].get_legend_handles_labels(),
            loc="upper center",
            ncol=2,
            borderaxespad=0.03,
            fontsize=7,
            handlelength=2,
        )
    save(full, variant)
