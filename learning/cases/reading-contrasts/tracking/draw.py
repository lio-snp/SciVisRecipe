"""Synthetic visual study. Run beside the current paper utility and data.json."""

import json
from pathlib import Path
import numpy as np
import matplotlib
import paper
from matplotlib.colors import LinearSegmentedColormap
from matplotlib import patheffects as pe
from matplotlib.collections import LineCollection
from matplotlib.patches import Rectangle
from matplotlib.lines import Line2D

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


films = d["films"]
W, H = 420, 224
line_map = LinearSegmentedColormap.from_list("elapsed", ["#c7257d", "#f06643", "#ffe34b"])
grey = "#667683"
halo = [pe.Stroke(linewidth=1.75, foreground="white"), pe.Normal()]


def view(x, y, w, item, frame, overflow=0):
    ax = fig.add_axes([x / W, y / H, w / W, w * (100 + overflow) / 160 / H])
    ax.imshow(item["images"][str(frame)], vmin=0, vmax=255, cmap="gray", interpolation="nearest")
    ax.set(xlim=(-0.5, 159.5), ylim=(99.5, -0.5 - overflow))
    ax.set_axis_off()
    if overflow:
        ax.add_patch(
            Rectangle(
                (-0.5, -0.5 - overflow), 160, overflow, facecolor="#f6f7fa", edgecolor="none", zorder=0
            )
        )
        ax.axhline(-0.5, lw=0.42, c=grey)
    return ax


def obs(ax, item, start=0, stop=24, source=False):
    for f, xy in item["anchors"].items():
        t = int(f)
        if start <= t <= stop:
            if source:
                ax.plot(*xy, "x", ms=4, mew=0.86, c="#11f7f2", zorder=5)
            else:
                ax.plot(
                    *xy,
                    "o",
                    mfc="none",
                    mec=ink,
                    mew=0.66,
                    ms=7 if t in [0, 24] else 3.1,
                    zorder=4,
                    path_effects=[pe.Stroke(linewidth=1.35, foreground="white"), pe.Normal()],
                )


def path(ax, item, j, source=False):
    pts = np.array(item["tracks"][j])
    if source:
        ax.add_collection(
            LineCollection(
                np.stack([pts[:-1], pts[1:]], axis=1),
                colors=line_map(np.linspace(0, 1, 24)),
                linewidths=1.36,
                capstyle="round",
                zorder=2,
            )
        )
    else:
        ax.plot(*pts.T, c=blue, lw=0.94, path_effects=halo, zorder=3)
        ax.plot(*pts[-1], "o", mfc=blue, mec="white", ms=3.3, mew=0.45, zorder=6)


def txt(x, y, t, align="center"):
    fig.text(x / W, y / H, t, ha=align, va="center", size=8)


def key():
    lns = [
        Line2D([], [], marker="o", mfc="none", mec=ink, mew=0.65, ls="", ms=3.1, label="Intermediate core"),
        Line2D([], [], marker="o", mfc="none", mec=ink, mew=0.65, ls="", ms=7, label="Core at 0 and 24"),
        Line2D([], [], color=blue, lw=0.94, marker="o", ms=3.1, label="Estimate to frame 24"),
    ]
    fig.legend(
        handles=lns,
        loc="lower center",
        bbox_to_anchor=(0.53, 0.0),
        handlelength=1.6,
        handletextpad=0.5,
        ncol=3,
        columnspacing=1.5,
    )


fig = plt.figure(figsize=(W / 72, H / 72))
for j, t in enumerate(["Frame 0", "R", "S", "T"]):
    x = 2 + j * 104.5
    txt(x + 51, 217, t)
    for i, item in enumerate(films):
        ax = view(x, 143 - i * 68, 102.5, item, 0 if not j else 24)
        if j:
            path(ax, item, t, True)
        obs(ax, item, stop=24 if j else 0, source=True)
save(fig, "one")
fig = plt.figure(figsize=(W / 72, H / 72))
for j, t in enumerate(["Frame 0", "R", "S", "T"]):
    x = 37 + j * 96
    txt(x + 46, 218, t)
    for i, item in enumerate(films):
        yy = [154, 81, 20][i]
        if not j:
            txt(33, yy + 28, item["id"], "right")
        ax = view(x, yy, 92, item, 0 if not j else 24, 24 if i == 1 and j else 0)
        if j:
            path(ax, item, t)
        obs(ax, item, stop=24 if j else 0)
key()
save(fig, "two")
fig = plt.figure(figsize=(W / 72, H / 72))
for i, item in enumerate(films):
    x = 27 + i * 131
    txt(x + 62, 217, item["id"])
    for t in [0, 12]:
        y = 158
        ax = view(x + (t > 0) * 64, y, 62, item, t)
        obs(ax, item, t, t)
        txt(x + (t > 0) * 64 + 31, 151, str(t))
    ax = view(x, 33, 126, item, 24, 27)
    obs(ax, item)
    for j, color in zip("RST", [ink, blue, "#b3431b"]):
        xy = np.array(item["tracks"][j])
        ax.plot(*xy.T, c=color, lw=0.85, path_effects=halo, zorder=3)
        ax.plot(*xy[-1], marker="o", mfc=color, mec="white", ms=3.1, mew=0.5, zorder=5)

    if not i:
        txt(23, 174, "Frame", "right")
        txt(23, 84, "24", "right")
lns = [
    Line2D([], [], color=co, lw=0.9, marker="o", ms=3, label=j)
    for j, co in zip("RST", [ink, blue, "#b3431b"])
]
lns.extend(
    [
        Line2D([], [], marker="o", mew=0.65, mec=ink, mfc="none", ms=ms, ls="", label=t)
        for ms, t in [(3.1, "Intermediate core"), (7, "Core at 0 and 24")]
    ]
)
fig.legend(
    handles=lns,
    loc="lower center",
    bbox_to_anchor=(0.52, 0.02),
    handlelength=1.5,
    handletextpad=0.5,
    ncol=5,
    columnspacing=1.5,
)
save(fig, "three")
