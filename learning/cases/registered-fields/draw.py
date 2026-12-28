"""Synthetic common-scene comparison. No training or external photographs."""

from pathlib import Path
import os
import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from scipy.ndimage import map_coordinates
import paper

os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
cfg = paper.apply()
plt.rcParams["svg.hashsalt"] = "dome"
d = json.loads(Path("data.json").read_text())
out = Path("options")
out.mkdir(exist_ok=True)
im = np.array(d["rgb"]) / 255.0
y, x = np.mgrid[0:13:160j, 0:13:160j]
gray = np.repeat((im @ np.array([0.299, 0.587, 0.114]))[..., None], 3, axis=-1)


def axes(fig, left, top, w, h):
    return fig.add_axes([left / 240, 1 - (top + h) / 166, w / 240, h / 166])


def field(r):
    v = np.array(r["response"])
    return map_coordinates(v, [y, x], order=1)


def label(ax, t):
    ax.text(
        0.026,
        0.98,
        t,
        va="top",
        ha="left",
        fontsize=7.3,
        transform=ax.transAxes,
        color="w",
        linespacing=1.00,
    )


for name in ("one", "two", "three"):
    f = plt.figure(figsize=(240 / 72, 166 / 72))
    if name != "three":
        for i, r in enumerate([None, *d["classes"]]):
            a = axes(f, 1.3 + 79.8 * (i % 3), 2.2 + 83.5 * (i // 3), 77.8, 77.8)
            a.set_axis_off()
            if not i:
                a.imshow(im)
                a.axhspan(-0.5, 24.5, facecolor="#777777", alpha=0.5)
                a.text(
                    0.5,
                    0.912,
                    d["truth"],
                    color="white",
                    va="center",
                    ha="center",
                    fontsize=9.5,
                    transform=a.transAxes,
                )
            else:
                cmap = "jet" if name == "one" else "inferno"
                color = plt.get_cmap(cmap)(field(r).clip(0, 1))[:, :, :3]
                a.imshow((0.68 * color + 0.32 * im).clip(0, 1))
                label(a, r["name"] + f'\n{r["probability"]:.3f}')
    else:
        for i, r in enumerate(d["classes"]):
            size = 82 if i < 2 else 51
            left = 2 + i * 97 if i < 2 else 2 + (i - 2) * 64
            top = 3 if i < 2 else 110
            a = axes(f, left, top, size, size)
            a.set_axis_off()
            a.imshow(0.72 * gray)
            z = field(r)
            h = a.imshow(z, cmap="inferno", vmin=0, vmax=1, alpha=0.84 * np.clip(z / 0.21, 0, 1))
            label(a, r["name"] + (" (label)" if i == 1 else "") + f'\n{r["probability"]:.3f}')
            if i < 2:
                v = np.array(r["response"]).mean() * 6
                f.text(
                    (left + size / 2) / 240,
                    0.423,
                    f"{v:.3f} + {r['bias']:.3f} = {v+r['bias']:.3f}",
                    ha="center",
                    fontsize=7.25,
                )
        sm = plt.cm.ScalarMappable(norm=Normalize(0, 1), cmap="inferno")
        cax = axes(f, 199, 12, 6, 70)
        cb = f.colorbar(sm, cax=cax, ticks=[0, 0.5, 1])
        cb.ax.tick_params(labelsize=6.4, length=2, pad=1.5)
        cb.set_label("Response", fontsize=7, labelpad=2)
        a = axes(f, 186, 110, 51, 51)
        a.imshow(im)
        a.set_axis_off()
        label(a, "Input")
    for ext in ("png", "pdf", "svg"):
        f.savefig(out / (name + "." + ext), dpi=288)
    plt.close(f)
