"""Reproduce matched movie tracking comparisons with the supplied data and paper profile."""

import json
from pathlib import Path
import numpy as np
import paper

SPEC = paper.apply()
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib import patheffects as fx

ROOT = Path(__file__).resolve().parent

D = json.loads((ROOT / "data.json").read_text())
MOVIES = D["films"]
W, H = 420, 224
COL = dict(zip("RST", [SPEC["colors"][c] for c in ("primary", "auxiliary", "accent")]))
TIP = dict(zip("RST", "os^"))
LW = SPEC["pt"]["legend"] * SPEC["trace_scale_em"]["line"]
INK = "#101010"
HALO = [fx.Stroke(linewidth=LW + 0.78, foreground="white"), fx.Normal()]


def sheet():
    fig = plt.figure(figsize=(W / 72, H / 72), dpi=288)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, W), ylim=(H, 0))
    ax.set_axis_off()
    ax.set_aspect("equal", adjustable="box")
    return fig, ax


def label(ax, x, y, s, fs=8.5, ha="center", **kw):
    return ax.text(x, y, s, fontsize=fs, ha=ha, va="center", zorder=12, **kw)


def symbol(ax, point, mark, size, edge, face="none", ew=0.55, order=7, halo=False):
    (line,) = ax.plot(*point, marker=mark, ms=size, mfc=face, mec=edge, mew=ew, ls="none", zorder=order)
    if halo:
        line.set_path_effects([fx.Stroke(linewidth=ew + 0.88, foreground="white"), fx.Normal()])
    return line


def key(ax, x, y, labels, ncol=1):
    handles = []
    for shape, text in labels:
        if shape in COL:
            handles.append(
                Line2D(
                    [],
                    [],
                    color=COL[shape],
                    lw=LW,
                    marker=TIP[shape],
                    ms=3.25,
                    mec=INK,
                    mew=0.38,
                    mfc=COL[shape],
                    label=text,
                )
            )
        else:
            mark, size, fc = {
                "start": ("s", 8.2, "none"),
                "anchor": ("o", 3.4, "none"),
                "target": ("o", 9.2, "none"),
                "mid": ("D", 3.0, "white"),
                "end": ("o", 3.25, "black"),
            }[shape]
            handles.append(
                Line2D(
                    [], [], marker=mark, mec=INK, mew=0.65, mfc=fc, linestyle="none", ms=size, label=text
                )
            )
    legend = ax.legend(
        handles=handles,
        loc="center",
        bbox_to_anchor=(x / W, 1 - y / H),
        ncol=ncol,
        handlelength=1.48,
        handletextpad=0.46,
        columnspacing=1.5,
        labelspacing=0.75,
        borderpad=0.48,
        fontsize=7.5,
    )
    legend.get_frame().set_linewidth(0.48)


def show_frame(ax, movie, n, x, y, w, methods="", midpoint=False, enabled=False):
    """Map pixel centers to the sheet. Predictions keep negative y outside the field."""
    arr = np.asarray(movie["images"][str(n)], dtype=np.uint8)
    assert arr.shape == (D["height"], D["width"])
    scale = w / D["width"]
    h = D["height"] * scale

    def xy(positions):
        return np.array([x, y]) + scale * (np.asarray(positions) + 0.5)

    ax.imshow(
        arr,
        cmap="gray",
        vmin=0,
        vmax=255,
        extent=(x, x + w, y + h, y),
        origin="upper",
        interpolation="nearest",
        zorder=0,
    )
    ax.add_patch(Rectangle((x, y), w, h, fill=False, ec=INK, lw=0.48, zorder=1))
    anchors = {int(i): xy(p) for i, p in movie["anchors"].items() if int(i) <= n}
    paths = {t: xy(movie["tracks"][t][: n + 1]) for t in methods}
    for t, line in paths.items():
        # Full origins are kept even if multiple estimates overlap before a departure.
        ax.plot(
            *line.T,
            color=COL[t],
            lw=LW,
            solid_joinstyle="round",
            solid_capstyle="round",
            zorder=3,
            path_effects=HALO,
        )
    if methods:
        for i, p in anchors.items():
            if 0 < i < n:
                symbol(ax, p, "o", 7.8 if midpoint and i == 12 else 3.4, INK, ew=0.58, order=5, halo=True)
    if n == 0 or methods:
        symbol(ax, anchors[0], "s", min(11.6, scale * 21), INK, ew=0.69, order=6, halo=True)
    if n and n in anchors:
        symbol(ax, anchors[n], "o", min(12.5, scale * 20), INK, ew=0.72, order=6, halo=True)
    for t, line in paths.items():
        if midpoint and enabled:
            symbol(ax, line[12], "D", 3.0, INK, "white", ew=0.55, order=7)
        symbol(ax, line[-1], "o" if midpoint else TIP[t], 3.25, INK, COL[t], ew=0.38, order=8)


def draw(enabled):
    """One full path per view. The middle snapshot can be outside the image."""
    fig, a = sheet()
    for j, t in enumerate("RST"):
        label(a, 162.5 + 103 * j, 5.8, t, fs=9)
    for f, y in zip(MOVIES, (12.5, 83.2, 146.2)):
        label(a, 36.7, y + 29.5, f["id"], ha="right")
        for k, n in enumerate((0, 12)):
            yy = y + 30.8 * k
            label(a, 53, yy + 14.1, str(n), ha="right", fs=7.5)
            show_frame(a, f, n, 57, yy, 44.7)
        for j, t in enumerate("RST"):
            show_frame(a, f, 24, 115.5 + 103 * j, y, 94.0, t, midpoint=True, enabled=enabled)
    key(
        a,
        210,
        215.0,
        [
            ("start", "Start"),
            ("anchor", "Observation"),
            *([("mid", "Estimate at 12")] if enabled else []),
            ("end", "Estimate at 24"),
            ("target", "Core at 24"),
        ],
        ncol=5,
    )
    return fig


for filename, enabled in [("contrast", True), ("control", False)]:
    fig = draw(enabled)
    for extension in ("png", "pdf", "svg"):
        fig.savefig(f"{filename}.{extension}", dpi=288)
    plt.close(fig)
