"""Synthetic transfer after retrieval. One heat pulse, two simulator envelopes."""

import argparse
from pathlib import Path

import numpy as np

from draw import BOOK, axis, plot_band, render
from samples import Band


def pulse(seconds):
    # A finite heating period followed by cooling.
    u = np.maximum(seconds - 10, 0)
    return 22 + 20 * (1 - np.exp(-u / 7)) * np.exp(-np.maximum(u - 20, 0) / 19)


def draw(out):
    render.configure()
    profile = dict(id="heat-pulse", profile="empirical", layout="case_grid")
    spec = render.resolve(render.DESIGN, profile, publication="single")
    spec.update(
        evidence="synthetic",
        seed=231,
        shared_scale=True,
        band=BOOK["fig5"]["color"],
        opacity=BOOK["fig5"]["alpha"],
        source_pattern=BOOK["fig5"]["id"],
    )
    render.mpl.rcParams["font.family"] = spec["roles"]["tick"]["family"]
    page = render.Page(96, spec)
    t = np.arange(81)
    observed = pulse(t) + np.random.default_rng(spec["seed"]).normal(0, 0.54, t.size)
    observed[[26, 50]] += [2.6, -2.4]
    for i, (delay, halfwidth, label) in enumerate(
        [(4, 3.6, "(a) Simulator A"), (0, 1.45, "(b) Simulator B")]
    ):
        x = 25 + 116 * i
        ax = axis(page, x, 4, 105, 56)
        center = pulse(t - delay)
        band = Band(t, observed, center - halfwidth, center + halfwidth)
        plot_band(ax, band, BOOK["fig5"], point_size=1.25, edge=0.35)
        ax.set(xlim=(-2, 82), ylim=(16, 47), xticks=[0, 20, 40, 60, 80], yticks=[20, 30, 40])
        for spine in ax.spines.values():
            spine.set_linewidth(0.45)
        ax.tick_params(labelsize=spec["roles"]["tick"]["size_pt"], width=0.45, length=2, pad=1.5)
        if not i:
            page.text(5, 32, "Temp. (°C)", align="center", rotation=90)
        else:
            ax.tick_params(labelleft=False)
        page.text(x + 52.5, 76, "Time (s)", align="center")
        page.text(x + 52.5, 89, label, role="condition", align="center")
    out.mkdir(parents=True, exist_ok=True)
    page.save(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    draw(parser.parse_args().out)
