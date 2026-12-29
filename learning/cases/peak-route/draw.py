"""Synthetic visual study. Run beside the current paper utility and data.json."""

import json
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import paper

cfg = paper.apply()
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

d = json.loads(Path("data.json").read_text())
out = Path("options")
out.mkdir(exist_ok=True)
colors = cfg["colors"]
ink, blue, orange = (colors[k] for k in ("ink", "auxiliary", "accent"))


def save(fig, name):
    for ext in ("png", "pdf", "svg"):
        fig.savefig(out / f"{name}.{ext}", dpi=288)
    plt.close(fig)


tokens = d["tokens"]
filters = d["filters"]
prob = d["probabilities"]
gray = "#626262"


def rule(x, y, z, t, c=gray, lw=0.5, ls="-"):
    ax.plot([x, z], [y, t], color=c, lw=lw, ls=ls, solid_capstyle="round")


def label(x, y, s, size=7.7, c=ink, align="center"):
    ax.text(x, y, s, color=c, fontsize=size, ha=align, va="center", linespacing=1.14)


def grid(x, y, n, m, w, h, base="white"):
    ax.add_patch(Rectangle((x, y - n * h), m * w, n * h, fc=base, ec=gray, lw=0.55, zorder=2))
    for i in range(1, n):
        rule(x, y - h * i, x + m * w, y - h * i, lw=0.35)
    for j in range(1, m):
        rule(x + j * w, y, x + j * w, y - n * h, lw=0.35)


def brace(a, b, s):
    ax.plot([a, a, b, b], [32, 28, 28, 32], color=gray, lw=0.56)
    label((a + b) / 2, 15, s, 7.2)


def strip(x, y, n, slant):
    corners = [(x, y), (x + 13, y), (x + 13 + n * slant, y - 10 * n), (x + n * slant, y - 10 * n)]
    ax.add_patch(Polygon(corners, fc="white", ec=gray, lw=0.54))
    for i in range(1, n):
        rule(x + i * slant, y - i * 10, x + i * slant + 13, y - i * 10)


def trace(active):
    # Two visible planes. Show one filter at several starts versus all winners.
    grid(66, 150, 8, 6, 10, 11)
    grid(58, 142, 8, 6, 10, 11)
    for i, t in enumerate(tokens):
        label(53, 136.5 - 11 * i, t, 8, ink, "right")
    for i, row in enumerate(filters):
        grid(176 + i * 8, 145 - 5 * i, len(row["response"]), 1, 10, 13)
    if not active:
        for a, c in [(0, "#ce352a"), (3, "#cc8b12"), (6, "#ce352a")]:
            top = 142 - a * 11
            ax.add_patch(Rectangle((58, top - 22), 60, 22, ec=c, lw=0.85, fill=False, zorder=3))
            dest = 130 - 13 * a
            ax.add_patch(Rectangle((200, dest - 13), 10, 13, ec=c, lw=0.85, fill=False, zorder=3))
            rule(118, top, 200, dest, c, 0.6, ":")
            rule(118, top - 22, 200, dest - 13, c, 0.6, ":")
    else:
        ax.add_patch(Rectangle((58, 54), 60, 22, ec=blue, lw=1.25, fill=False, zorder=3))
        rule(118, 76, 200, 52, blue, 0.8)
        rule(118, 54, 200, 39, blue, 0.8)
        ax.add_patch(Rectangle((200, 39), 10, 13, ec=blue, lw=0.9, fc=blue, zorder=3))
        label(224, 61, f"{filters[-1]['peak']:.2f}", 8, blue)
    strip(260, 120, 4, 5)
    strip(343, 110, 2, 5)
    for i in (0, 1):
        rule(210, 130 - i * 91, 260 + 20 * i, 120 - i * 40, blue if active else "#bd5926", 0.6, ":")
        rule(273 + 20 * i, 120 - i * 40, 343 + 10 * i, 110 - i * 20, blue, 0.56, ":")
    brace(52, 130, "Frozen and tuned\nword vectors")
    brace(156, 219, "Convolution\n4 filters")
    brace(245, 309, "Max over\npositions")
    brace(320, 385, "Dense layer\nand softmax")
    if active:
        label(356, 74, f"Positive\n{100*prob[0]:.1f}%", 8)
        label(148, 90, "2 words", 7.2, blue)


def response():
    label(68, 141, "Input words", 8)
    label(184, 141, "Winning span", 8)
    label(263, 141, "Peak", 8)
    for i, t in enumerate(tokens):
        label(66, 124 - i * 14, t, 8, ink, "right")
    for i, f in enumerate(filters):
        x = 73 + 12 * i
        y = 124 - 14 * f["start"]
        yend = y - 14 * (f["width"] - 1)
        color = blue if i == 0 else gray
        ax.plot([x - 3, x, x, x - 3], [y + 4, y + 4, yend - 4, yend - 4], lw=0.77, c=color)
        end = 120 - 30 * i
        phrase = " ".join(tokens[f["start"] : f["start"] + f["width"]])
        label(184, end, phrase, 7.3, color)
        label(263, end, f"{f['peak']:.2f}", 8.3, color)
        label(x, 10, rf"$w_{i+1}$", 8.4, color)
        label(127, end, rf"$w_{i+1}$", 9, color)
    ax.plot([282, 287, 287, 282], [128, 128, 22, 22], color=ink, lw=0.65)
    ax.annotate("", (309, 75), (287, 75), arrowprops=paper.arrow(cfg))
    ax.add_patch(Rectangle((309, 58), 66, 34, **paper.block(cfg)))
    label(342, 75, "Dense softmax")
    ax.annotate("", (342, 39), (342, 58), arrowprops=paper.arrow(cfg))
    label(342, 28, f"Positive {100*prob[0]:.1f}%", 8.3)


# The frontmost map in the drawing belongs to the first two-word kernel.
for version in ("one", "two", "three"):
    fig = plt.figure(figsize=(390 / 72, 155 / 72))
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 390), ylim=(0, 155))
    ax.set_axis_off()
    if version == "three":
        response()
    else:
        filters.reverse()
        trace(version == "two")
        filters.reverse()
    save(fig, version)
