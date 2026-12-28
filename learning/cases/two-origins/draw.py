"""Author-comparison study. Run python3 -B draw.py in this directory."""

from pathlib import Path
import os
import json
import shutil

ROOT = Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".mpl"))
os.environ.setdefault("XDG_CACHE_HOME", str(ROOT / ".mpl"))
import matplotlib

matplotlib.use("Agg")
import paper

STYLE = paper.apply()
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon
import numpy as np

D = json.loads((ROOT / "data.json").read_text())
SUPPORT = np.array(D["supports"])
DESC = np.array(D["descriptors"])
Q = np.array(D["query"])
PROTOS = (SUPPORT.mean(1), DESC[:, ::-1])
assert np.max(np.abs(PROTOS[0] - PROTOS[1])) < 1e-4
PAPER = np.array([[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]])
W, H = 376, 104
FILLS = ("#d8f0e6", "#fee6d5", "#e5eaf4")
POINTS = ("#76cbb3", "#fea074", "#9eb1d4")
OPTS = ROOT / "options"
SELECT = "one"


def cell(i, cs):
    """Clip in embedding coordinates against all closer-to-i half planes."""
    poly = PAPER
    for j in range(len(cs)):
        if i == j:
            continue
        v = cs[j] - cs[i]
        mid = (cs[j] + cs[i]) / 2
        out = []
        for a, b in zip(poly, np.roll(poly, -1, axis=0)):
            da, db = (a - mid) @ v, (b - mid) @ v
            if da <= 0:
                out.append(a)
            if (da > 0) != (db > 0):
                out.append(a + (b - a) * da / (da - db))
        poly = np.array(out)
    return poly


def mark(ax, p, r, color):
    ax.add_patch(Circle(p, r, lw=0.66, ec="black", fc=color, zorder=5))


def text(ax, p, value, size):
    ax.text(*p, "$" + value + "$", ha="center", va="center", fontsize=size, color="black", zorder=6)


def arrow(ax, a, b, bend=0, start=0, end=3.4, support=False):
    ax.annotate(
        "",
        xy=b,
        xytext=a,
        zorder=4,
        arrowprops={
            "arrowstyle": "-|>,head_width=.75,head_length=1.9",
            "color": "black",
            "lw": 0.49 if support else 0.67,
            "mutation_scale": 1.21 if support else 1.72,
            "connectionstyle": f"arc3,rad={bend}",
            "shrinkA": start,
            "shrinkB": end,
            "joinstyle": "miter",
            "capstyle": "butt",
        },
    )


def draw_panel(ax, option, side):
    oblique, explicit = option == "one", option == "three"
    origin = (2, 17)[side] if oblique else (34, 46)[side]
    A = np.array([[127, 30], [0, 98]]) if oblique else 98 * np.eye(2)

    def project(p):
        return np.asarray(p) @ A.T + [origin, 3]

    cs = PROTOS[side]
    centers, q, samples = map(project, (cs, Q, SUPPORT))
    r = 2.85 if oblique else 2.35
    for i, color in enumerate(FILLS):
        poly = cell(i, cs)
        ax.add_patch(
            Polygon(
                project(poly),
                closed=True,
                lw=0.67,
                edgecolor="black",
                facecolor=color,
                joinstyle="round",
            )
        )
    for c in centers:
        ax.plot(
            *np.stack((q, c)).T, lw=0.66, ls=(0, (1, 4)), dash_capstyle="round", color="black", zorder=3
        )
        mark(ax, c, r + 0.1, "black")
    mark(ax, q, r, "white")

    if side == 0:
        for i, group in enumerate(samples):
            for j, p in enumerate(group):
                # Two supports lie very close to query segments in these data.
                curve = {(0, 2): 0.27, (2, 2): -0.27}.get((i, j), 0)
                arrow(ax, p, centers[i], curve, r + 0.12, r + 0.51, True)
                mark(ax, p, r, POINTS[i])

    if oblique:
        loc = [(39, 25), (137, 84), (103, 12)] if side == 0 else [(70, 36), (146, 84), (111, 13)]
        vpos = [(11, 39), (189, 68), (179, 20)]
        launches = [(20, 38), (181, 65), (171, 23)]
        xp = (160 if side == 0 else 175, 43)
    else:
        loc = [(55, 22), (121, 94), (114, 12)] if side == 0 else [(77, 36), (131, 84), (113, 13)]
        vpos = [(15, 38), (178, 70), (178, 17)]
        launches = [(24, 36), (169, 68), (169, 21)]
        xp = (153 if side == 0 else 180, 43)
    if explicit and side == 0:
        loc = [(18, 58), (149, 87), (149, 14)]
    for i, pos in enumerate(loc, 1):
        name = r"\mathbf{c}_" + str(i)
        if explicit and side == 0:
            name += r"=\bar{\mathbf{z}}_" + str(i)
        text(ax, pos, name, 11 if explicit and side == 0 else (15.8 if oblique else 13.5))
    if side == 1:
        for i, (p, a, c, bend) in enumerate(zip(vpos, launches, centers, (0.16, -0.23, 0.17)), 1):
            label = r"\mathbf{v}_" + str(i)
            if explicit:
                label = "g(" + label + ")"
                a = np.array(a) + [4 if i == 1 else -4, 0]
            text(ax, p, label, 11 if explicit else (15.8 if oblique else 13.5))
            arrow(ax, a, c, bend, end=r + 0.6)
    text(ax, xp, r"\mathbf{x}", 15.8 if oblique else 13.5)
    arrow(ax, np.array(xp) + [-5.0, 2], q, 0.185, end=r + 0.6)


def render(option, only=None):
    widths, offsets = (167, 198), (0, 178)
    width = W if only is None else widths[only]
    fig = plt.figure(figsize=(width / 72, H / 72), dpi=288)
    for side in range(2) if only is None else [only]:
        x = offsets[side] if only is None else 0
        ax = fig.add_axes([x / width, 0, widths[side] / width, 1], xlim=(0, widths[side]), ylim=(0, H))
        ax.axis("off")
        draw_panel(ax, option, side)
    stem = option if only is None else f"{option}-{only+1}"
    for ext in ("pdf", "png", "svg"):
        fig.savefig(OPTS / f"{stem}.{ext}", dpi=288)
    plt.close(fig)


if __name__ == "__main__":
    OPTS.mkdir(exist_ok=True)
    for option in ("one", "two", "three"):
        for only in (None, 0, 1):
            render(option, only)
    for ext in ("pdf", "png"):
        shutil.copyfile(OPTS / f"{SELECT}.{ext}", ROOT / f"figure.{ext}")
