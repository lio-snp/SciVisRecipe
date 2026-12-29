"""Group independent voices by service outcome or rank only by change."""

import json
from pathlib import Path


import matplotlib

matplotlib.use("Agg")
import paper

cfg = paper.apply()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE / "data.json").read_text())
LIMIT = DATA["limit_ms"]
ROWS = sorted(DATA["pairs"], key=lambda v: v["original"])
COL = cfg["colors"]
INK, PRIMARY, BLUE, ACC = [COL[k] for k in ("ink", "primary", "auxiliary", "accent")]
W, H = 330, 190
OUT = HERE


def base():
    return plt.figure(figsize=(W / 72, H / 72), dpi=288)


def text(fig, x, y, value, size=7.5, ha="center", **kw):
    fig.text(x / W, y / H, value, va="center", ha=ha, fontsize=size, **kw)


def frame(fig, left, bottom, right, top):
    ax = fig.add_axes([left / W, bottom / H, (right - left) / W, (top - bottom) / H])
    ax.tick_params(length=2.35, width=0.48, pad=2.6)
    return ax


def save(fig, name):
    for ext in ["pdf", "png"]:
        fig.savefig(OUT / (name + "." + ext), dpi=288)
    plt.close(fig)


def outcomes():
    groups = [
        (False, True, "Compiled only"),
        (True, False, "Original only"),
        (False, False, "Neither"),
        (True, True, "Both"),
    ]
    ordered = []
    labels = []
    for old, new, name in groups:
        vals = [
            r
            for r in ROWS
            if (r["original"] <= LIMIT) == old and (r["compiled"] <= LIMIT) == new
        ]
        vals.sort(key=lambda r: (r["compiled"] - r["original"], r["original"]))
        labels.append((name, len(ordered), len(vals)))
        ordered += vals
    return ordered, labels


def guides(fig, ax, labels, left, right, top, bottom):
    pitch = (top - bottom) / len(ROWS)
    for name, first, n in labels:
        text(fig, 5, top - (first + n / 2) * pitch, name, ha="left")
        if first:
            fig.add_artist(
                Line2D(
                    [4 / W, left / W],
                    [(top - first * pitch) / H] * 2,
                    lw=0.48,
                    color=COL["grid"],
                    transform=fig.transFigure,
                    zorder=0,
                )
            )
            ax.axhline(first - 0.5, color=COL["grid"], lw=0.48, zorder=-1)
            if right < 310:
                fig.add_artist(
                    Line2D(
                        [right / W, 327 / W],
                        [(top - first * pitch) / H] * 2,
                        lw=0.48,
                        color=COL["grid"],
                        transform=fig.transFigure,
                        zorder=0,
                    )
                )
    return pitch


def change(grouped):
    """How large are the signed changes within each deadline outcome?"""
    fig = base()
    ordered, labels = outcomes()
    if not grouped:
        ordered.sort(key=lambda r: (r["compiled"] - r["original"], r["original"]))
        # Keep the status, even when the neighbours change.
        labels = []
        for i, row in enumerate(ordered):
            a, b = row["original"] <= LIMIT, row["compiled"] <= LIMIT
            name = (
                ("Both" if a else "Compiled only")
                if b
                else ("Original only" if a else "Neither")
            )
            labels.append((name, i, 1))
    L, B, R, T = 165, 28, 325, 165
    ax = frame(fig, L, B, R, T)
    ax.set(
        xlim=(-38, 9),
        xticks=[-30, -20, -10, 0],
        ylim=(11.5, -0.5),
        yticks=[],
        xlabel="Compiled − original (ms)",
    )
    ax.xaxis.labelpad = 2
    ax.axvline(0, color=INK, lw=0.55)
    text(fig, 5, 178, "Real time\n≤ 100 ms", ha="left")
    text(fig, 61, 178, "Voice", ha="left")
    text(fig, 107, 178, "Original\n(ms)")
    text(fig, 143, 178, "Compiled\n(ms)")
    text(fig, 237, 178, "Faster")
    text(fig, 310, 178, "Slower")
    pitch = (T - B) / len(ordered)
    if grouped:
        guides(fig, ax, labels, L, R, T, B)
    else:
        for label, i, _ in labels:
            text(fig, 5, T - (i + 0.5) * pitch, label, ha="left")
    for name, first, n in labels:
        for i in range(first, first + n):
            row = ordered[i]
            a, b = row["original"], row["compiled"]
            d = b - a
            y = T - (i + 0.5) * pitch
            text(fig, 61, y, row["language"], ha="left")
            text(fig, 114, y, str(a), ha="right")
            text(fig, 150, y, str(b), ha="right")
            if d:
                ax.barh(
                    [i],
                    [d],
                    height=0.46,
                    color=PRIMARY if d < 0 else ACC,
                    edgecolor="none",
                )
            ax.annotate(
                f"{d:+d}".replace("-", "−") if d else "0",
                xy=(d, i),
                xytext=(-2.8 if d < 0 else 2.8, 0),
                textcoords="offset points",
                va="center",
                ha="right" if d < 0 else "left",
                fontsize=7.5,
            )
    save(fig, "contrast" if grouped else "control")


if __name__ == "__main__":
    change(True)
    change(False)
