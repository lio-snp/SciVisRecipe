"""Render three alternative explanations at manuscript size from supplied inputs."""

import json
from pathlib import Path
import re
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import paper

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "data.json").read_text())
SAMPLES = {s["digit"]: s for s in DATA["samples"]}
X = np.array(DATA["shifts"])
W, H = 504, 244
CFG = paper.apply()
# Retain editable SVG lettering. The paper configuration embeds Type 42 PDF text.
mpl.rcParams["svg.fonttype"] = "none"
mpl.rcParams["svg.hashsalt"] = "diagonal-digits"
GRID = CFG["colors"]["grid"]
INK = CFG["colors"]["ink"]
PURPLE, AZURE = CFG["colors"]["primary"], CFG["colors"]["auxiliary"]
D = SAMPLES["3"]
assert np.array_equal(X, np.arange(32))
assert D["standard"][3] == D["filtered"][3] == 0.978


def scene():
    f = plt.figure(figsize=(W / 72, H / 72), dpi=CFG["dpi"])
    a = f.add_axes([0, 0, 1, 1], xlim=(0, W), ylim=(H, 0))
    a.axis("off")
    return a


def label(a, x, y, s, color=INK, size=8.5, ha="center", **kw):
    a.text(x, y, s, ha=ha, va="center", color=color, fontsize=size, zorder=12, **kw)


def line(a, x, y, color=INK, lw=0.7, **kw):
    a.plot(x, y, c=color, lw=lw, solid_capstyle="round", **kw)


def frame(s, shift):
    px = np.array(s["pixels"], dtype=np.uint8)
    base = np.full((96, 96), 255, dtype=np.uint8)
    p = 8 + int(shift)
    base[p : p + 48, p : p + 48] = px
    assert np.array_equal(px, base[p : p + 48, p : p + 48])
    return base


def tile(a, px, left, top, size):
    # Map each image onto a square at its native aspect with upper-left origin.
    a.imshow(
        px,
        extent=(left, left + size, top + size, top),
        cmap="gray",
        origin="upper",
        interpolation="nearest",
        vmin=0,
        vmax=255,
        zorder=4,
        aspect="auto",
    )
    a.add_patch(Rectangle((left, top), size, size, fill=False, lw=0.7, zorder=5))


def axes(a, x0, x1, top, bot, values=(0, 0.5, 1), ticks=None):
    y = lambda p: bot - (bot - top) * np.asarray(p)
    x = lambda s: x0 + (x1 - x0) * np.asarray(s) / 31
    for p in values:
        line(a, [x0, x1], [y(p)] * 2, GRID, 0.5, zorder=0)
        label(a, x0 - 6, y(p), f"{p:g}", ha="right", size=7.5)
    if ticks is not None:
        for s in ticks:
            line(a, [x(s)] * 2, [bot + 1, bot + 4], lw=0.55)
            label(a, x(s), bot + 10, str(s), size=7.5)
    return x, y


def closeup_paths(a, xx, y, idx, ms, lw):
    """A single two-color point marks the shared starting observation."""
    for name, color in (("standard", INK), ("filtered", AZURE)):
        vals = np.asarray(D[name])[idx]
        line(
            a,
            xx,
            y(vals),
            color,
            lw,
            marker="o",
            ms=ms,
            mew=0.35,
            mec="white",
            zorder=6,
        )
    at_tie = idx == 3
    line(
        a,
        xx[at_tie],
        [y(D["standard"][3])],
        INK,
        0,
        marker="o",
        fillstyle="left",
        markerfacecoloralt=AZURE,
        ms=ms * 1.55,
        mec="white",
        mew=0.55,
        zorder=8,
    )


def pair(a, xx, y, s, colors, idx=X, ms=3.5, lw=1):
    # The inner circle leaves the surrounding square visible at an exact tie.
    for name, color, marker, size in zip(
        ("standard", "filtered"), colors, ("s", "o"), (ms, 0.81 * ms)
    ):
        vals = np.asarray(s[name])[idx]
        line(a, xx, y(vals), color, lw, zorder=6)
        tie = np.asarray(s["standard"])[idx] == np.asarray(s["filtered"])[idx]
        # A single nested mark keeps exact ties distinct from close readings.
        for equal in (False, True):
            mask = tie == equal
            if not mask.any():
                continue
            scale = (1.55 if marker == "s" else 1) if equal else 1
            line(
                a,
                np.asarray(xx)[mask],
                y(vals[mask]),
                color,
                0,
                marker=marker,
                ms=size * scale,
                mec="white",
                mew=0.5 if equal else 0.35,
                zorder=8 if marker == "s" else 9,
            )


def key(a, x0, cy, colors):
    for shift, name, marker, col in zip(
        (0, 65), ("Standard", "Filtered"), ("s", "o"), colors
    ):
        cx = x0 + shift
        line(
            a,
            [cx - 8, cx, cx + 8],
            [cy] * 3,
            col,
            1.05,
            marker=marker,
            markevery=[1],
            ms=4.6,
            mec="white",
            mew=0.4,
        )
        label(a, cx + 12, cy, name, ha="left")


def one(a):
    # Independent proposal. Enlarge s=3..5 horizontally with identical y units.
    loc = np.array([3, 4, 5])
    centers = np.array([58, 118, 178])
    for cx, s in zip(centers, loc):
        tile(a, frame(D, s), cx - 25, 6, 50)
        label(a, cx, 65, f"s = {s}")
    xx, y = axes(a, 41, 197, 88, 209, values=(0, 0.25, 0.5, 0.75, 1))
    closeup_paths(a, centers, y, idx=loc, ms=5.5, lw=1.4)
    label(a, 9, 149, "Probability of digit 3", rotation=90)
    label(a, 58, 78, f"Both  {D['standard'][3]:.3f}")
    label(a, 181, 118, f"Filtered  {D['filtered'][5]:.3f}", ha="right")
    label(a, 151, 202, f"Standard  {D['standard'][5]:.3f}", ha="right")
    for cx, s in zip(centers, loc):
        line(a, [cx] * 2, [210, 213], lw=0.55)
        label(a, cx, 219, str(s), size=7.5)
    label(a, 118, 233, "Shift right and down, s (px per axis)")
    xx, y = axes(
        a,
        247,
        493,
        88,
        209,
        values=(0, 0.25, 0.5, 0.75, 1),
        ticks=(0, 3, 5, 8, 12, 16, 20, 24, 28, 31),
    )
    for s, edge in zip((0, 8, 16, 24, 31), (225, 286, 347, 405, 455)):
        tile(a, frame(D, s), edge, 6, 44)
        label(a, edge + 22, 59, f"s = {s}")
    a.axvspan(
        xx(2.5),
        xx(5.5),
        ymin=1 - 209 / H,
        ymax=1 - 82 / H,
        color=GRID,
        alpha=0.55,
        lw=0,
        zorder=0.1,
    )
    label(a, xx(4), 75, "s = 3–5")
    closeup_paths(a, xx(X), y, idx=X, ms=3.8, lw=1.1)
    label(a, 370, 233, "Shift right and down, s (px per axis)")


def two(a):
    # E15 nested tie and E06 repeated pair. Here height gives probability.
    colors = (PURPLE, AZURE)
    label(a, 26, 10, "s = 0")
    label(a, 478, 10, "s = 31")
    label(a, 73, 10, "Correct-class probability", ha="left")
    key(a, 300, 10, colors)
    for i, s in enumerate(SAMPLES.values()):
        t = 24 + i * 50
        tile(a, frame(s, 0), 5, t - 2, 42)
        tile(a, frame(s, 31), 457, t - 2, 42)
        xx, y = axes(
            a,
            67,
            447,
            t,
            t + 38,
            values=(0, 1),
            ticks=(0, 4, 8, 12, 16, 20, 24, 28, 31) if i == 3 else None,
        )
        for k in (4, 8, 12, 16, 20, 24, 28):
            line(a, [xx(k)] * 2, [t, t + 38], GRID, 0.45, ls="--", zorder=0)
        pair(a, xx(X), y, s, colors, ms=3.7, lw=0.96)
        if s["digit"] == "3":
            label(a, xx(3), t - 6, f"s = 3, both {D['standard'][3]:.3f}", size=7.5)

    label(a, 256, 234, "Shift right and down, s (px per axis)")


def three(a):
    # E02: match exact image probes to response positions on a 1-D section.
    colors = (PURPLE, AZURE)
    ox, oy, n = 37, 14, 16
    for t, s in ((21, 3), (137, 5)):
        img = frame(D, s)
        tile(a, img, 7, t, 90)
        left, top, r = 7 + ox * 90 / 96, t + oy * 90 / 96, n * 90 / 96
        a.add_patch(
            Rectangle((left, top), r, r, ec="white", fill=False, lw=2, zorder=5)
        )
        a.add_patch(Rectangle((left, top), r, r, ec=INK, fill=False, lw=0.8, zorder=6))
        for sy, dy in ((top, t + 8), (top + r, t + 82)):
            line(
                a,
                [left + r, 112],
                [sy, dy],
                color=INK,
                lw=0.6,
                ls=(0, (3, 3)),
                zorder=6,
            )
        tile(a, img[oy : oy + n, ox : ox + n], 112, t + 8, 74)
        for k in range(1, n):
            p = k * 74 / n
            line(a, [112 + p] * 2, [t + 8, t + 82], GRID, 0.32, zorder=6, alpha=0.65)
            line(a, [112, 186], [t + 8 + p] * 2, GRID, 0.32, zorder=6, alpha=0.65)
        label(a, 52, t - 10, f"s = {s} px")
    label(a, 149, 11, "16 × 16 px")
    label(a, 149, 127, "Same window")
    xx, y = axes(
        a,
        230,
        494,
        51,
        208,
        values=(0, 0.25, 0.5, 0.75, 1),
        ticks=(0, 3, 5, 8, 12, 16, 20, 24, 28, 31),
    )
    label(a, 198, 130, "Probability of digit 3", rotation=90)
    for cy, name, col, m in (
        (14, "Standard", PURPLE, "s"),
        (29, "Filtered", AZURE, "o"),
    ):
        line(
            a,
            [435, 443, 451],
            [cy] * 3,
            col,
            1.05,
            marker=m,
            markevery=[1],
            ms=4.6,
            mec="white",
            mew=0.4,
        )
        label(a, 456, cy, name, ha="left")
    for k in (3, 5):
        line(a, [xx(k)] * 2, [44, 208], INK, 0.55, ls=(0, (3, 3)), zorder=1)
    label(a, 240, 11, "s = 3 px")
    label(a, 240, 25, f"Both  {D['standard'][3]:.3f}")
    label(a, 319, 11, "s = 5 px")
    for cx, col, m, k in (
        (285, PURPLE, "s", "standard"),
        (326, AZURE, "o", "filtered"),
    ):
        line(a, [cx], [25], col, 0, marker=m, ms=4.4)
        label(a, cx + 6, 25, f"{D[k][5]:.3f}", ha="left")
    line(a, [240, 240, xx(3)], [32, 36, 44], lw=0.55)
    line(a, [319, 319, xx(5)], [32, 36, 44], lw=0.55)
    pair(a, xx(X), y, D, colors, ms=4.1, lw=1.1)

    pair(a, [xx(5)], y, D, colors, idx=[5], ms=5.9)
    label(a, 362, 232, "Shift right and down, s (px per axis)")


if __name__ == "__main__":
    out = ROOT / "options"
    out.mkdir(exist_ok=True)
    for draw in (one, two, three):
        ax = scene()
        draw(ax)
        for ext in ("png", "pdf", "svg"):
            target = out / f"{draw.__name__}.{ext}"
            opts = {"metadata": {"CreationDate": None}} if ext == "pdf" else {}
            if ext == "svg":
                opts = {"metadata": {"Date": None}}
            ax.figure.savefig(target, **opts)
            if ext == "pdf":
                print(
                    draw.__name__,
                    re.findall(rb"/BaseFont /([^\s]+)", target.read_bytes()),
                )
        plt.close(ax.figure)
