"""Two linked applications of the SPCI readings on the archived synthetic Wind data."""

import argparse
import json
from pathlib import Path
import sys

import matplotlib as mpl
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT))
from scripts import first_draw, paper
sys.path.insert(0, str(HERE.parent))
from samples import METHODS, rolling, wind

mpl.use("Agg")
from matplotlib import pyplot as plt

WIDTH = 432
SERIES = ("EnbPI", "SPCI")


def axis(fig, x, y, w, h):
    height = fig.get_figheight() * 72
    ax = fig.add_axes((x / WIDTH, y / height, w / WIDTH, h / height))
    ax.tick_params(length=2.5, width=.48, pad=2)
    return ax


def pair():
    """The same trial, lead and targets determine both views."""
    bands = wind(trial=0)
    source = rolling("Wind")
    assert source.window == 50 and len(source.times) == 102
    for name in SERIES:
        band = bands[name, 1]
        i = METHODS.index(name)
        np.testing.assert_array_equal(band.x, source.x)
        np.testing.assert_array_equal(band.observed, bands[SERIES[0], 1].observed)
        np.testing.assert_array_equal(band.hit, source.hits[i, 0])
        np.testing.assert_array_equal(band.width, source.widths[i, 0])
        assert band.hit.sum() == 140 and len(band.x) == 151
    return [bands[name, 1] for name in SERIES], source


def intervals(bands, colors, style):
    fig = plt.figure(figsize=(WIDTH / 72, 222 / 72))
    for row, band in enumerate(bands):
        ax = axis(fig, 31, 118 - row * 90, 395, 81)
        ax.set(xlim=(606, 762), ylim=(0, 10), yticks=[0, 2, 4, 6, 8, 10],
               xticks=range(620, 761, 20))
        ax.tick_params(bottom=bool(row), labelbottom=bool(row))
        ax.fill_between(band.x, band.low, band.high, facecolor=colors["auxiliary"],
                        alpha=style["alpha"], label="Prediction interval")
        for edge in (band.low, band.high):
            ax.plot(band.x, edge, color=colors["auxiliary"], lw=style["edge_pt"])
        for mask, label, face, size in ((band.hit, "Covered", "ink", style["point_pt"]),
                                        (~band.hit, "Missed", "paper", style["point_pt"] + .55)):
            ax.plot(band.x[mask], band.observed[mask], ls="none", marker="o", ms=size,
                    mec=colors["ink"], mfc=colors[face], mew=.5 if face == "paper" else 0,
                    label=label)
    ax.set_xlabel("Observation index")
    fig.text(6 / WIDTH, 113.5 / 222, "Wind speed (a.u.)", rotation=90, ha="center", va="center")
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=3, markerscale=1.5, columnspacing=1.4)
    return fig


def windows(source, colors, style):
    fig = plt.figure(figsize=(WIDTH / 72, 148 / 72))
    left = axis(fig, 35, 28, 176, 97)
    right = axis(fig, 250, 28, 176, 97)
    left.set(ylabel="Rolling coverage (%)", ylim=(78, 102), yticks=range(80, 101, 5))
    right.set(ylabel="Mean width (a.u.)", ylim=(2, 7), yticks=range(2, 8))
    for ax in (left, right):
        ax.set(xlim=(655, 762), xticks=range(660, 761, 20), xlabel="Window end index")
    target = left.axhline(90, color=colors["ink"], alpha=.55, lw=style["target_pt"],
                          linestyle=(0, (4, 3)), label="90% target")
    keys = []
    for name, color, line in zip(SERIES, ("ink", "auxiliary"), ((0, style["secondary_dash"]), "-")):
        i = METHODS.index(name)
        kw = dict(lw=style["line_pt"], color=colors[color], ls=line, label=name,
                  zorder=4 if name == "EnbPI" else 3)
        curve, = left.step(source.times, 100 * source.mean(source.hits[i, 0]), where="post", **kw)
        right.plot(source.times, source.mean(source.widths[i, 0]), **kw)
        keys.append(curve)
    fig.legend(handles=[*keys, target], loc="upper center", ncol=3, columnspacing=1.4)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    out = parser.parse_args().out
    cfg = paper.apply(first_draw.packet())
    mpl.rcParams["svg.hashsalt"] = "spci-matched-window"
    lessons = json.loads((ROOT / "knowledge/relationships.json").read_text())["lessons"]
    bands, source = pair()
    for key, draw, data in (("matched-bands@1", intervals, bands), ("rolling-pair@1", windows, source)):
        lesson = lessons[key]
        fig = draw(data, cfg["colors"], lesson["drawing"])
        dest = out / lesson["mark"]
        dest.mkdir(parents=True, exist_ok=True)
        for ext in ("pdf", "svg", "png"):
            meta = {"CreationDate": None} if ext == "pdf" else {"Date": None} if ext == "svg" else {}
            fig.savefig(dest / f"figure.{ext}", metadata=meta)
        svg = dest / "figure.svg"
        svg.write_text("".join(line.rstrip() + "\n" for line in svg.read_text().splitlines()))
        plt.close(fig)


if __name__ == "__main__":
    main()
