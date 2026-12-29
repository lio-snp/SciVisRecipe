"""Synthetic visual study. Run beside the current paper utility and data.json."""

import json
from pathlib import Path
import numpy as np
import matplotlib
import paper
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


names = ["Panel", "Small", "Wide", "Base", "Revised"]
V = {}
N = {}
for r in d["records"]:
    s = r["category"]
    V[s] = []
    N[s] = []
    for k in names:
        counts = r["counts"][k]
        n = counts["shape"] + counts["texture"]
        assert sum(counts.values()) == 500 and n > 0
        V[s].append(100 * counts["shape"] / n)
        N[s].append(n)
rows = sorted(V, key=lambda k: V[k][0], reverse=True)
changed = sorted(V, key=lambda k: V[k][3] - V[k][4])
colors = ["#ae273f", "#38a1bf", "#354f82", "#465260", "#c88c03"]
styles = ["o", "o", "D", "s", "s"]


def axes(x, y, w, h, order, show=True, limits=(0, 100), ticks=(0, 25, 50, 75, 100)):
    ax = fig.add_axes([x / 416, y / 226, w / 416, h / 226])
    ax.set(
        xlim=limits, ylim=(11.5, -0.5), yticks=range(12), yticklabels=order if show else [], xticks=ticks
    )
    ax.tick_params(axis="both", length=2, pad=2)
    ax.grid(True, lw=0.27, ls="-", color="#e1e4e7")
    ax.set_axisbelow(True)
    return ax


def legend(items):
    fig.legend(
        handles=items,
        loc="upper center",
        bbox_to_anchor=(0.54, 1.007),
        ncol=len(items),
        handlelength=1.3,
        handletextpad=0.25,
        columnspacing=1.3,
    )


def obj(j, marker, c, fc=None):
    return Line2D([], [], marker=marker, ls="none", ms=3.6, mew=0.62, mfc=fc or c, mec=c, label=names[j])


fig = plt.figure(figsize=(416 / 72, 226 / 72))
legend([obj(j, styles[j], colors[j]) for j in range(5)])
for i, (x, idx) in enumerate([(31, [0, 1, 2, 3]), (239, [0, 3, 4])]):
    ax = axes(x, 28, 152, 153, rows, True, (-2, 102))
    ax.set_xlabel("Texture share (%)", labelpad=2)
    top = ax.secondary_xaxis("top", functions=(lambda u: 100 - u, lambda u: 100 - u))
    top.set_xticks([0, 25, 50, 75, 100])
    top.set_xlabel("Shape share (%)", labelpad=2)
    top.tick_params(length=2, pad=1.5)
    # Position is texture share. Complementary top scale names shape.
    for j in idx:
        pooled = np.average([V[r][j] for r in rows], weights=[N[r][j] for r in rows])
        ax.axvline(100 - pooled, c=colors[j], lw=0.5, alpha=0.55)
        ax.scatter(
            [100 - V[r][j] for r in rows],
            range(12),
            s=12.2,
            marker=styles[j],
            facecolors=colors[j],
            linewidths=0,
            zorder=3,
        )
    ax.set_xticklabels([0, 25, 50, 75, 100])
    off = fig.add_axes([(x + 154) / 416, 28 / 226, 22 / 416, 153 / 226], ylim=(11.5, -0.5), xlim=(0, 500))
    for m, j in enumerate(idx):
        off.barh(
            np.arange(12) + (m - (len(idx) - 1) / 2) * 0.156,
            [N[r][j] for r in rows],
            height=0.13,
            color=colors[j],
        )
    off.set_axis_off()
save(fig, "one")


def compare(name, counts):
    global fig
    fig = plt.figure(figsize=(416 / 72, 226 / 72))
    if counts:
        # Plot the two reads on different scales and disclose the denominators for the changing pair.
        a = axes(32, 29, 160, 172, changed, True, (-3, 100))
        b = axes(207, 29, 108, 172, changed, False, (-6.5, 36.5), [-5, 0, 10, 20, 30])
        b.axvline(0, c=ink, lw=0.62)
        b.set_xlabel("Revised − Base (pp)", labelpad=2.6)
        support = axes(335, 29, 74, 172, changed, False, (50, 450), [100, 250, 400])
        support.set_xlabel("Eligible of 500", labelpad=2.6)
    else:
        a = axes(33, 29, 372, 171, changed, True, (-2, 100))
    a.set_xlabel("Shape among cue choices (%)", labelpad=2.6)
    marks = ["+", "^", "v", "o", "o"]
    col = ["#535d68", "#747e86", "#747e86", ink, blue]
    fc = [None, None, "white", "white", blue]
    legend([obj(j, marks[j], col[j], fc[j]) for j in range(5)])
    for i, r in enumerate(changed):
        u, v = V[r][3:]
        diff = v - u
        a.plot([u, v], [i, i], color=blue, lw=0.68, zorder=2)
        for j, t in enumerate(V[r]):
            a.plot(
                t,
                i + ([0, -0.24, 0.24, 0, 0][j]),
                marker=marks[j],
                ms=3.85 if j == 3 else 1.5 if j == 4 and u == v else 2.8,
                ls="none",
                mfc=fc[j] or col[j],
                mec=col[j],
                mew=0.65,
                zorder=3,
            )
        if counts:
            x, y = N[r][3:]
            support.plot([x, y], [i, i], c=blue, lw=0.62)
            for val, face, edge, ms in [(x, "white", ink, 3.8), (y, blue, blue, 1.45 if x == y else 3)]:
                support.plot(val, i, "o", ms=ms, mfc=face, mec=edge, mew=0.62)
            b.plot([0, diff], [i, i], color=blue, lw=0.76)
            b.plot(diff, i, marker="o", ms=2.85, mew=0.63, mfc="white" if not diff else blue, mec=blue)
        elif abs(diff) <= 4:
            # One direct reading next to the neighboring pair.
            label = f"{diff:+.0f}" if diff else "0"
            space = max(V[r][1:]) + 2.2
            a.text(space, i, label.replace("-", "−") + " pp", ha="left", va="center", size=7.5)
    save(fig, name)


compare("two", True)
compare("three", False)
