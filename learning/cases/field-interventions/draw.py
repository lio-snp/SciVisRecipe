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


a = np.asarray(d["base"])
time = np.linspace(0.0, 1.0, a.shape[1])
warped = np.array([np.interp(d["warp_read"], time, row) for row in a])
bands = a.copy()
bands[slice(*d["band_mask"])] = 0
frames = a.copy()
frames[:, slice(*d["time_mask"])] = 0
fields = [a, warped, bands, frames]
names = ["Input", "Warp", "Band mask", "Time mask"]
lo, hi = a.min(), a.max()


def show(x, y, w, h, array, delta=False):
    ax = fig.add_axes([x / 222, y / 151, w / 222, h / 151])
    lim = max(np.abs(a - warped).max(), np.abs(a).max())
    img = ax.imshow(
        array,
        origin="lower",
        aspect="auto",
        interpolation="nearest",
        cmap="RdBu_r" if delta else "viridis",
        vmin=-lim if delta else lo,
        vmax=lim if delta else hi,
    )
    ax.set_axis_off()
    return img


def text(x, y, s, ha="center"):
    fig.text(x / 222, y / 151, s, fontsize=7.5, ha=ha, va="center", color=ink)


for version in ["one", "two", "three"]:
    fig = plt.figure(figsize=(222 / 72, 151 / 72))
    for i, z in enumerate(fields):
        if version == "one":
            show(0, 119 - 39.66 * i, 222, 32, z)
        elif version == "two":
            img = show(45, 123 - 34 * i, 177, 28, z)
            text(42, 137 - 34 * i, names[i], "right")
        else:
            text(42, 126 - 27 * i, names[i], "right")
            img = show(45, 114 - 27 * i, 83, 24, z)
            if i:
                diff = show(135, 114 - 27 * i, 87, 24, z - a, True)
    if version == "two":
        text(40, 11, "0", "left")
        text(135, 11, "Frame")
        text(222, 11, "383", "right")
    elif version == "three":
        text(83, 145, "Feature value")
        text(178, 145, "Change from input")

        for obj, x in [(img, 51), (diff, 144)]:
            cb = fig.colorbar(
                obj,
                cax=fig.add_axes([x / 222, 18 / 151, 70 / 222, 5 / 151]),
                orientation="horizontal",
                ticks=[-2, 0, 2],
            )
            cb.ax.tick_params(labelsize=7, pad=1, length=1.5)
            cb.outline.set_visible(False)
    save(fig, version)
