"""Keep exact local changes beside ambiguous pairs, then remove that single cue."""

import csv
from pathlib import Path
import json
from fractions import Fraction
import paper

style = paper.apply()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent
W, H = 416, 226
colors = style["colors"]
P, B, K, A, G = [colors[s] for s in ("primary", "auxiliary", "ink", "accent", "grid")]
NAMES = ("Base", "Revised", "Small", "Wide", "Panel")
SHARE = "Shape share of cue choices (%)"


def load():
    data = json.loads((ROOT / "data.json").read_text())
    rows = []
    with (ROOT / "support.csv").open("w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            ["silhouette", "group", "shape", "texture", "other", "eligible", "all", "shape_percent"]
        )
        for record in data["records"]:
            row = {"class": record["category"]}
            for name in NAMES:
                c = record["counts"][name]
                shape, texture, other = (c[k] for k in ("shape", "texture", "other"))
                eligible = shape + texture
                total = eligible + other
                assert total == data["trials"] and eligible > 0
                row[name] = Fraction(100 * shape, eligible)
                writer.writerow([row["class"], name, shape, texture, other, eligible, total, row[name]])
            row["change"] = row["Revised"] - row["Base"]
            rows.append(row)
    return rows


ROWS = load()
GAIN = sorted(ROWS, key=lambda row: -row["change"])

N = len(ROWS)

SYMBOLS = {
    "Base": dict(marker="o", ms=4.68, mfc="white", mec=P, mew=0.74),
    "Revised": dict(marker="o", ms=2.48, mfc=P, mec=P, mew=0.23),
    "Small": dict(marker="^", ms=2.72, mfc="white", mec=B, mew=0.65),
    "Wide": dict(marker="s", ms=2.26, mfc=B, mec=B, mew=0.40),
    "Panel": dict(marker="+", ms=4.43, mec=K, mew=0.92),
}


def mark(ax, x, y, name):
    ax.plot(float(x), float(y), ls="none", zorder=5 if name == "Revised" else 4, **SYMBOLS[name])


def key(fig):
    items = [Line2D([], [], ls="none", label=k, **SYMBOLS[k]) for k in NAMES]
    fig.legend(
        handles=items,
        loc="upper center",
        bbox_to_anchor=(0.5, 1 - 2.4 / H),
        ncol=5,
        columnspacing=1.5,
        handlelength=0.95,
        handletextpad=0.33,
        borderaxespad=0,
    )


def figure():
    fig = plt.figure(figsize=(W / 72, H / 72), dpi=288)
    key(fig)
    return fig


def axes(fig, x, y, w, h):
    ax = fig.add_axes([x / W, y / H, w / W, h / H])
    ax.tick_params(width=0.48, length=2.6, pad=2.7)
    ax.set_axisbelow(True)
    return ax


def rows(ax, order, labels=True):
    ax.set_ylim(N - 0.5, -0.5)
    ax.set_yticks(range(N), [r["class"] for r in order])
    ax.tick_params(axis="y", labelleft=labels, length=0, pad=4)


def pair(ax, x0, x1, y0, y1):
    ax.plot([float(x0), float(x1)], [float(y0), float(y1)], lw=1.1, color=P, zorder=3)
    mark(ax, x0, y0, "Base")
    mark(ax, x1, y1, "Revised")


def plot_shares(ax, order):
    ax.set_xlim(-2, 100)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.grid(axis="x")
    ax.axvline(50, c="#969696", lw=0.56)
    for i, r in enumerate(order):
        for name in ("Small", "Wide", "Panel"):
            mark(ax, r[name], i - 0.19, name)
        pair(ax, r["Base"], r["Revised"], i + 0.15, i + 0.15)


def draw(enabled):
    fig = figure()
    ax = axes(fig, 32, 29, 373, 175)
    rows(ax, GAIN)
    plot_shares(ax, GAIN)
    for i, r in enumerate(GAIN):
        if enabled and abs(r["change"]) <= 4:
            delta = int(r["change"])
            txt = f"{delta:+d}" if delta else "0"
            ax.annotate(
                txt.replace("-", "−") + " pp",
                (max(r[k] for k in NAMES[:-1]), i + 0.15),
                xytext=(5, 0),
                textcoords="offset points",
                ha="left",
                va="center",
                fontsize=7.5,
                color=P,
            )
    ax.set_xlabel(SHARE, labelpad=3)
    return fig


for filename, enabled in [("contrast", True), ("control", False)]:
    fig = draw(enabled)
    for extension in ("png", "pdf", "svg"):
        fig.savefig(f"{filename}.{extension}", dpi=288)
    plt.close(fig)
