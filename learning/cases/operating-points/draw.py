"""Study Fig. 2 with constructed values. Keep both TeX subcaptions outside the plots."""

import argparse
import csv
import json
from pathlib import Path

import matplotlib as mpl
from matplotlib.figure import Figure
import numpy as np

HERE = Path(__file__).resolve().parent


def guide(x, y):
    """Piecewise cubic display guide on this equally spaced, strictly rising example."""
    delta = np.diff(y)
    assert np.allclose(np.diff(x), x[1] - x[0]) and np.all(delta > 0)
    middle = 2 * delta[:-1] * delta[1:] / (delta[:-1] + delta[1:])
    slopes = np.r_[
        max(0, 1.5 * delta[0] - 0.5 * delta[1]), middle, 1.5 * delta[-1] - 0.5 * delta[-2]
    ]
    t = np.linspace(0, 1, 50)[:, None]
    values = (
        y[:-1]
        + (3 - 2 * t) * t * t * delta
        + t * (1 - t) * ((1 - t) * slopes[:-1] - t * slopes[1:])
    )
    return (x[:-1] + t * np.diff(x)).T.ravel(), values.T.ravel()


def render(out, draft=False):
    params = json.loads((HERE / "recipe.json").read_text())
    with (HERE / "blind/packet/synthetic.csv").open() as stream:
        rows = list(csv.DictReader(stream))
    assert len(rows) == 12 and all(r["source"] == "synthetic" for r in rows)
    w, h = params["width_pt"], params["height_pt"]
    mpl.rcParams.update(
        {
            "font.family": params["plot_face"],
            "font.size": params["plot_size_pt"],
            "pdf.fonttype": 42,
            "svg.fonttype": "path",
            "svg.hashsalt": "selective-study",
        }
    )
    fig = Figure(figsize=(w / 72, h / 72))
    for i, case in enumerate(("A", "B")):
        records = [r for r in rows if r["population"] == case]
        x = np.array([float(r["coverage"]) for r in records])
        ax = fig.add_axes(((27.5 + 221.2 * i) / w, 16.4 / h, 169.5 / w, 109.6 / h))
        for key, label, symbol, color in params["series"]:
            y = np.array([float(r[key]) for r in records])
            xp, yp = (x, y) if draft else guide(x, y)
            ax.plot(xp, yp, color=color, lw=0.95 if draft else 0.68, alpha=0.48)
            ax.plot(
                x,
                y,
                color=color,
                marker=symbol,
                ms=3.65 if draft else 2.75,
                mew=0.18,
                ls="none",
                label=label,
            )
        ax.set_xticks(x, [f"{v:.2f}" for v in x])
        ax.margins(x=0.05, y=0.05)
        ax.set_xlabel("Coverage", labelpad=0.25)
        ax.set_ylabel("Selective risk (%)", labelpad=1.4)
        ax.tick_params(length=1, width=0.25, pad=1.1)
        for edge in ax.spines.values():
            edge.set_linewidth(0.26)
        ax.grid(lw=0.26, color="black", alpha=0.43)
        box = ax.legend(
            loc="upper left",
            framealpha=0.78,
            borderpad=0.32 if draft else 0.40,
            labelspacing=0.32 if draft else 0.45,
            handlelength=1.6 if draft else 1.9,
        )
        box.get_frame().set_linewidth(0.34)
    out.mkdir(exist_ok=True, parents=True)
    for fmt in ("pdf", "svg", "png"):
        meta = {"pdf": {"CreationDate": None}, "svg": {"Date": None}}
        fig.savefig(out / f"figure.{fmt}", dpi=params["dpi"], metadata=meta.get(fmt))
    svg = out / "figure.svg"
    svg.write_bytes(b"".join(line.rstrip() + b"\n" for line in svg.read_bytes().splitlines()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    render(args.out, args.draft)
