"""Reconstruct three scopes of model choice from synthetic counts only."""

import argparse
import csv
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FormatStrFormatter

SCALES = ("0.25", "0.50", "1.00")
W, H = 385.15, 95.04


def series():
    runs: dict[tuple[str, str, str], dict[float, float]] = {}
    with (Path(__file__).parent / "blind/packet/synthetic.csv").open() as f:
        for row in csv.DictReader(f):
            key = row["method"], row["scale"], row["configuration"]
            x = float(row["radius"])
            values = runs.setdefault(key, {})
            if x in values or row["evidence"] != "synthetic" or row["total"] != "500":
                raise ValueError("Bad synthetic count grid")
            values[x] = int(row["certified_correct"]) / 500
    grid = [i / 100 for i in range(401)]
    if len(runs) != 9 or any(sorted(v) != grid for v in runs.values()):
        raise ValueError("Incomplete experiments")
    curves = {k: np.array([v[x] for x in grid]) for k, v in runs.items()}
    if any(np.any(np.diff(y) > 0) or y.min() < 0 or y.max() > 1 for y in curves.values()):
        raise ValueError("Invalid survival counts")
    return np.array(grid), curves


def draw(out, draft=False):
    # Match the observed source glyphs, plot rectangles and ink at publication width.
    mpl.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "mathtext.fontset": "dejavusans",
            "pdf.fonttype": 42,
            "svg.hashsalt": "scope-study",
            "svg.fonttype": "path",
            "text.color": "#242424",
            "axes.labelcolor": "#242424",
        }
    )
    xs, runs = series()
    fig = plt.figure(figsize=(W / 72, H / 72))
    for j in range(3):
        ax = fig.add_axes([(17.35 + 129.215 * j) / W, 15.91 / H, 102.74 / W, 74.08 / H])
        ax.set_facecolor("#eaeaf2")
        ax.set_axisbelow(True)
        ax.grid(color="white", lw=0.28)
        for spine in ax.spines.values():
            spine.set_visible(False)
        end = 3.5 if j == 0 else 4.0
        ax.set(
            xlim=(0, end), ylim=(0, 1), xticks=np.arange(0, end + 0.1, 0.5), yticks=np.linspace(0, 1, 6)
        )
        ax.tick_params(length=0, pad=2.2, labelsize=3.85, colors="#242424")
        for axis in [ax.xaxis, ax.yaxis]:
            axis.set_major_formatter(FormatStrFormatter("%.1f"))
        ax.set_xlabel(r"$\ell_2$ radius", fontsize=4.4, labelpad=0.6 if draft else 1.65)
        ax.set_ylabel(
            "Certified Accuracy" if j else "Accuracy", fontsize=4.4, labelpad=0.8 if draft else 0.3
        )
        for family, label, color in [("A", "Ours", "#4c72b0"), ("B", "Cohen et al.", "#c44e52")]:
            if j == 0:
                best = np.max([v for k, v in runs.items() if k[0] == family], axis=0)
                ax.plot(xs, best, lw=0.55 if draft else 0.41, color=color, label=label + " certified")
                continue
            for scale, shade in zip(SCALES, ["#4c72b0", "#ffa500", "#55a868"]):
                ys = [
                    v
                    for (m, s, c), v in runs.items()
                    if m == family and s == scale and (j == 1 or c == "fixed")
                ]
                ax.plot(
                    xs,
                    np.max(ys, axis=0),
                    color=shade,
                    ls="-" if family == "A" else (0, (2, 2)),
                    lw=0.55 if draft else 0.41,
                    label=label + r"|$\sigma = " + scale + "$",
                )
        key = ax.legend(
            loc="upper right",
            fontsize=4.4,
            facecolor="#eaeaf2",
            edgecolor="#cccccc",
            framealpha=0.87,
            borderaxespad=0.43,
            borderpad=0.38,
            labelspacing=0.46,
            handlelength=2.0,
            handletextpad=0.8 if draft else 0.69,
        )
        key.get_frame().set_linewidth(0.28)
    out.mkdir(parents=True, exist_ok=True)
    for ext, metadata in [("png", {}), ("pdf", {"CreationDate": None}), ("svg", {"Date": None})]:
        fig.savefig(out / ("figure." + ext), dpi=432, metadata=metadata)
    svg = out / "figure.svg"
    svg.write_bytes(b"".join(line.rstrip() + b"\n" for line in svg.read_bytes().splitlines()))
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    draw(args.out, args.draft)
