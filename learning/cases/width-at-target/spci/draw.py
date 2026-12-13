"""Reconstruct two reading tasks using constructed series. Run from any directory."""

import argparse
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from scripts import render
from scripts.style import face
from matplotlib.transforms import Bbox
from samples import METHODS, PAIRS, rolling, wind

BOOK = json.loads((HERE / "recipe.json").read_text())
WIDTH = BOOK["width_pt"]


def canvas(key):
    item = BOOK[key]
    spec = render.resolve(
        render.DESIGN,
        item,
        publication="single",
        typography="manuscript",
        paper_font=BOOK["plot_face"],
    )
    size = item["plot_size_pt"]
    spec.update(
        width_pt=WIDTH,
        dpi=BOOK["dpi"],
        mathtext=BOOK["math"],
        reference_study=item,
        evidence="synthetic",
        palette="source study",
        marks="source study",
    )
    for k in ["axis_label", "tick", "legend", "condition"]:
        spec["roles"][k].update(size_pt=size, weight=400, **face([BOOK["plot_face"]], 400))
    spec["roles"]["panel_title"] = dict(
        size_pt=BOOK["subfigure_size_pt"], weight=400, **face(BOOK["subfigure_faces"], 400)
    )
    spec["colors"] = {"ink": "#000000"}
    for k in [
        "strokes",
        "connectors",
        "fills",
        "states",
        "entities",
        "scales",
        "importance",
        "selected",
    ]:
        spec.pop(k, None)
    render.mpl.rcParams.update(
        {
            "mathtext.fontset": spec["mathtext"],
            "font.family": spec["roles"]["axis_label"]["family"],
            "font.size": size,
            "axes.labelsize": size,
            "axes.labelpad": 0.6,
            "axes.linewidth": 0.15,
            "xtick.labelsize": size,
            "ytick.labelsize": size,
            "xtick.major.width": 0.14,
            "ytick.major.width": 0.14,
            "xtick.major.size": 0.65,
            "ytick.major.size": 0.65,
            "xtick.major.pad": 0.62,
            "ytick.major.pad": 0.62,
            "legend.fontsize": size,
            "legend.edgecolor": ".75",
        }
    )
    page = render.Page(item["height_pt"], spec)
    page.fig.set_dpi(BOOK["dpi"])
    return page


def axis(page, left, top, width, height):
    # Use physical page measurements. Leave the TeX subfigure labels outside each plot.
    total = page.fig.get_figheight() * 72
    span = page.spec["width_pt"]
    ax = page.fig.add_axes([left / span, 1 - (top + height) / total, width / span, height / total])
    for role in ("axis_label", "tick"):
        page.record("roles", dict(role=role, color="ink"))
    return ax


def export(page, folder, labels, parts):
    """Optionally emit plot-only PDFs and a TeX example with real subcaptions."""
    folder.mkdir(parents=True, exist_ok=True)
    if parts:
        h = page.fig.get_figheight() * 72
        lines = [r"\begin{figure}", r"\centering"]
        for i, (mid, y, name, rect) in enumerate(labels):
            left, top, w, depth = rect
            box = Bbox.from_bounds(left / 72, (h - top - depth) / 72, w / 72, depth / 72)
            filename = f"panel-{i+1}.pdf"
            page.fig.savefig(folder / filename, bbox_inches=box)
            lines.extend(
                [
                    rf"\begin{{subfigure}}{{{w:.2f}bp}}",
                    rf"\includegraphics[width=\linewidth]{{{filename}}}",
                    rf"\caption{{{name}}}",
                    r"\end{subfigure}" + (r"\hfill" if w < 120 and i % 2 == 0 else r"\par"),
                ]
            )
        lines += [
            r"\caption{" + page.spec["reference_study"]["caption"].replace("%", r"\%") + "}",
            r"\end{figure}",
        ]
        (folder / "placement.tex").write_text("\n".join(lines) + "\n")
    for i, (x, y, name, _) in enumerate(labels):
        page.text(x, y, f"({chr(97+i)}) {name}", "panel_title", align="center")
    page.save(folder)


def plot_band(ax, band, style, *, point_size=0.53, edge=0.18):
    """Keep observed samples in front of the envelope, including all misses."""
    ax.fill_between(
        band.x, band.low, band.high, color=style["color"], alpha=style["alpha"], lw=edge
    )
    ax.plot(band.x, band.observed, "o", ms=point_size, mew=0, color="black")


def intervals(out, parts=False):
    page = canvas("fig5")
    item = BOOK["fig5"]
    examples = wind()
    labels = []
    summaries = []
    for i, (m, h) in enumerate(PAIRS):
        row, col = divmod(i, 2)
        top = 5.8 + 62.3 * row
        x0 = 3.44 + 114.81 * col
        b = examples[m, h]
        ax = axis(page, x0 + (7.86 if i < 3 else 6.55), top, 104.46, 30.53)
        plot_band(ax, b, item)
        ax.set_xlim(600, 766)
        ax.set_xticks(np.arange(625, 751, 25))
        ax.set_xlabel("Prediction Time Index")
        ax.set_ylim(b.low.min() - 0.45, max(b.observed.max(), b.high.max()) + 0.45)
        ax.set_yticks([2.5, 5, 7.5] if i < 3 else [5, 10])
        mean_width = b.width.mean()
        coverage = b.hit.mean()
        line = rf"{m} $C_\alpha(X_t)$ around $Y$, coverage {coverage:.2f}, width {mean_width:.2f}"
        page.record("roles", dict(role="condition", color="ink"))
        ax.set_title(line, pad=0.83, fontsize=item["plot_size_pt"])
        name = f"{m}, {h} step{'s' if h>1 else ''} ahead"
        labels.append((x0 + 56.16, 55.8 + row * 62.3, name, (x0, top - 5.8, 112.32, 46.4)))
        summaries.append(
            dict(
                method=m,
                horizon=h,
                hits=int(b.hit.sum()),
                count=len(b.x),
                mean_width=float(mean_width),
                observed_coverage=float(coverage),
            )
        )
    page.spec["illustrative_summaries"] = summaries
    export(page, out / "fig5", labels, parts)


def monitoring(out, parts=False):
    page = canvas("fig4")
    item = BOOK["fig4"]
    labels = []
    rows = [
        ("Wind", range(660, 761, 20), [4, 6, 8], (2, 9.9)),
        ("Solar", range(1700, 2001, 50), [50, 75, 100, 125], (35, 132)),
        ("Electric", range(2900, 3401, 100), [0.2, 0.4], (0.18, 0.59)),
    ]
    for row, (s, xticks, yticks, limits) in enumerate(rows):
        data = rolling(s)
        for col, raw in enumerate([data.hits, data.widths]):
            # Reserve the extra space for 3-digit tick labels in the middle row.
            width = (106.15, 102.7, 104.1)[row]
            x0 = 11.5 if not col else WIDTH - width - 0.22
            area = axis(page, x0, 1.95 + 61.42 * row, width, 34.25)
            values = data.mean(raw)
            if not col:
                area.axhline(0.9, color=".38", lw=0.24, ls=(0, (0.92, 0.40)))
            for y, color, m in zip(values, item["colors"], METHODS):
                avg, sd = y.mean(0), y.std(0)
                area.fill_between(
                    data.times, avg - sd, avg + sd, alpha=item["alpha"], color=color, lw=0.12
                )
                area.plot(data.times, avg, label=m, lw=0.26, color=color)
            area.set_xticks(list(xticks))
            area.set_xlabel("Data index")
            if not col:
                area.set_ylim(0.6, 1)
                area.set_yticks([0.6, 0.7, 0.8, 0.9, 1])
                area.set_ylabel("Rolling coverage")
                key = area.legend(ncol=2, loc="lower center", borderaxespad=0.5)
                key.get_frame().set_linewidth(0.18)
                page.record("roles", dict(role="legend", color="ink"))
            else:
                area.set_yticks(yticks)
                area.set_ylim(limits)
                area.set_ylabel("Rolling width")
        labels.append((WIDTH / 2, 55.0 + 61.42 * row, s, (0, 61.42 * row, 234, 45.4)))
    export(page, out / "fig4", labels, parts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--parts", action="store_true", help="also save plot-only PDFs for TeX")
    args = parser.parse_args()
    render.configure()
    intervals(args.out, args.parts)
    monitoring(args.out, args.parts)
