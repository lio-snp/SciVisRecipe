"""Trace a block's residual and contribution through two nested expansions."""
import argparse
import json
from pathlib import Path

import matplotlib as mpl
from matplotlib.figure import Figure
import numpy as np

from matplotlib.patches import FancyBboxPatch, Circle

STYLE = {"font.family": ["STIXGeneral"], "mathtext.fontset": "cm",
         "pdf.fonttype": 42, "svg.hashsalt": "nested-zoom"}
COLORS = ["#ad222c", "#f9bd2e", "#783589"]


def describe(origin, signal, contributions, pool_widths, knot_counts, blocks, synthetic):
    a, c = np.asarray(signal, float), np.asarray(contributions, float)
    if (synthetic is not True or a.shape != (480,) or c.shape != (3, 192)
            or type(origin) is not int or origin != 288 or type(blocks) is not int or blocks != 3
            or not np.isfinite(a).all() or not np.isfinite(c).all()):
        raise ValueError("Use a synthetic 288-site history and 192 future sites, three stacks of three blocks.")
    if (len(pool_widths) != 3 or len(knot_counts) != 3 or
            any(type(x) is not int for x in pool_widths + knot_counts)
            or not 288 >= pool_widths[0] > pool_widths[1] > pool_widths[2] >= 1
            or not 2 <= knot_counts[0] < knot_counts[1] < knot_counts[2] <= 192):
        raise ValueError("Supply descending pooling widths and increasing knot counts.")
    if max(np.abs(a).max(), np.abs(c).max()) > 2.4:
        raise ValueError("The placed axes support normalized values within +/-2.4.")
    return (
        f"Synthetic strip. Only indices 0–{origin-1} enter the model. The rest of the first "
        f"trace gives held-out context. The three contributions start at {origin}. "
        f"Pooling widths {pool_widths} and forecast knot counts {knot_counts} follow stack order. "
        "Dots sample the interpolated grid near knot locations. Each of the three blocks "
        "supplies one third of its stack forecast by construction. Gray arrows carry values, "
        "colored dashes show correspondence or expansion. Subtract each backcast from the "
        "incoming residual and add the forecasts. No backcast values or fit were estimated.",
        dict(last_input=origin-1, component_lengths=[len(x) for x in c],
             forecast=c.sum(0).tolist(), blocks=blocks, pool_widths=pool_widths, knots=knot_counts),
    )


def draw(out, **data):
    describe(**data)
    with mpl.rc_context(STYLE):
        fig = Figure(figsize=(456/72, 236/72))
        a = fig.add_axes((0, 0, 1, 1), xlim=(0, 456), ylim=(236, 0))
        a.axis("off")
        gray = "#9c9b99"
        blue = "#00568d"

        def text(x, y, label, size=7.7, color="black", align="center", **opts):
            a.text(x, y, label, fontsize=size, color=color, ha=align, va="center", **opts)

        def box(x, y, w, h, color, radius=1.2):
            a.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h,
                        boxstyle=f"round,pad=0,rounding_size={radius}", fc=color, ec="none"))

        def link(*pts, arrow=True, color=gray, lw=.68, ls="-"):
            a.plot(*zip(*pts), color=color, linewidth=lw, ls=ls, zorder=2)
            if arrow:
                a.annotate("", pts[-1], pts[-2], arrowprops=dict(
                    arrowstyle="-|>", color=color, lw=0, shrinkA=0, shrinkB=0,
                    mutation_scale=6.8))

        def node(x, y, op):
            a.add_patch(Circle((x, y), 2.25, fc="white", ec=".26", lw=.38, zorder=4))
            text(x, y+.15, op, 5.8, zorder=5)

        for i, top in enumerate([4, 67, 113, 159]):
            color = COLORS[i-1] if i else "#a4a8bc"
            box(10.5, top+14, 10.5, 29, color)
            text(10.5, top+14, rf"$r_{i}$" if i else "$Y$", 6.9,
                 "white" if i in (1, 3) else "black", rotation=90)
            b = fig.add_axes((23/456, (236-top-28)/236, 160/456, 28/236))
            b.set(xlim=(-20, 500), ylim=(-2.5, 2.5), yticks=[-2, 0, 2])
            b.tick_params(length=0, pad=1.4, labelsize=4.7)
            b.grid(color=".69", lw=.2)
            for spine in b.spines.values():
                spine.set(color=".3", lw=.24)
            b.axvline(data["origin"], color=".1", lw=.62, ls=(0, (1, 2.7)))
            if not i:
                b.plot(data["signal"], color=".4", lw=.34)
                continue
            v = np.array(data["contributions"][i-1])
            ix = np.arange(288, 480)
            loc = np.linspace(0, 191, data["knot_counts"][i-1]).round().astype(int)
            ink = color if i == 1 else ".49"
            b.plot(ix, v, color=ink, lw=.51 if i == 1 else .35)
            if i != 3:
                b.plot(ix[loc], v[loc], "o", ms=2 if i == 1 else 1.46, color=ink, mew=0)

        for x, right, label in [(23, 116, "Backcast period"), (118, 186, "Forecast period")]:
            link((x, 42), (right, 42))
            link((right, 42), (x, 42))
            text((x+right)/2, 48, label, 7.2)
        for x, name, var in [(235, "Model", "t-L:t"), (327, "Stack", "s-1"),
                             (414, "Block", r"\ell-1")]:
            text(x, 37, name+" input")
            text(x, 48, r"$\mathbf{y}_{"+var+"}$", 8)

        for x, y, w, h, col in [(231, 128, 75, 136, "#f0eff2"),
                                 (327, 124, 73, 126, "#f8f2e9"),
                                 (414, 126, 70, 118, "#ecebee")]:
            box(x, y, w+1.8, h+1.8, col)
            box(x, y, w, h, "white")
            box(x, y, w-1.8, h-1.8, col)
        link((96, 52), (96, 55), (235, 55), (235, 74))
        for j, y in enumerate([81, 127, 173]):
            color = COLORS[j]
            for direction in (-1, 1):
                link((186, y+direction*11), (211, y), color=color,
                     lw=.47, ls=(0, (2, 2)), arrow=False)
            box(235, y, 40, 14, color)
            text(235, y+.4, f"Stack {j+1}", color="black" if j == 1 else "white")
            if j != 2:
                link((235, y+7), (235, y+39))
            link((215, y), (211, y), arrow=False)
            a.plot(211, y, "o", ms=3.2, mec="none", mfc=color, zorder=4)
        link((211, 81), (211, 190), (232.5, 190))
        text(243, 190, "sum", 5.8)
        node(235, 190, "+")
        link((235, 192.5), (235, 215))
        text(230, 208, "Global forecast", 8, align="right")
        text(230, 218, "(model output)", 7.3, align="right")
        text(205, 229, r"$\hat{\mathbf{y}}_{t+1:t+H}$", 8)
        for start, end in [(120, 71), (134, 179)]:
            link((252, start), (290, end), arrow=False, color="#dda185", ls=(0, (2, 2)))
        for start, end in [(106, 71), (120, 179)]:
            link((346, start), (379, end), arrow=False, color="#90b1c4", ls=(0, (2, 2)))
        text(282, 117, "Stack\nforecast", 5.6)
        link((297, 128), (269, 128))
        for j, y in enumerate([81, 113, 158]):
            box(327, y, 39, 14, "#dedfdf")
            text(327, y+.4, f"Block {j+1}")
            link((327, [54, 97.3, 129.3][j]), (327, y-7))
            link((334, y+7), (334, y+12))
            link((327, y-12), (350, y-12), (350, y+14), (336, y+14))
            node(334, y+14, "−")
            if j == 1:
                link((316, y+7), (316, 128), (301.4, 128))
            else:
                link((316, y+7), (316, y+9), (299, y+9), (299, 125.5 if j == 0 else 130.5))
            if j != 2:
                link((334, y+16.3), (327, y+16.3), arrow=False)
        node(299, 128, "+")
        link((334, 174.3), (334, 211))
        text(329, 207, "Stack residual", 7.8, align="right")
        text(329, 217, "(to next stack)", 7.3, align="right")
        text(304, 229, r"$\mathbf{y}_{s}$", 8)
        link((414, 54), (414, 75))
        box(414, 83, 45, 14, blue)
        text(414, 83, "MaxPool", color="white")
        box(414, 100, 45, 14, "#dadcdd")
        text(414, 100, "MLP stack")
        link((414, 90), (414, 93))
        for x, v, name, yhat in [(396, "f", "Forecast", r"\hat{\mathbf{y}}_{t+1:t+H,\ell}"),
                                  (431, "b", "Backcast", r"\tilde{\mathbf{y}}_{t-L:t,\ell}")]:
            link((414, 107), (414, 111), (x, 111), (x, 116))
            for y, txt in [(123, "MLP"), (145, rf"$\theta^{{{v}}}_\ell$")]:
                box(x, y, 19, 14, "#dadcdd")
                text(x, y, txt)
                link((x, y+7), (x, y+15))
            box(x, 167, 19, 14, blue)
            a.plot([x-5, x, x+5], [171, 167, 163], "o-", color="white", ms=1.55, lw=.6, mew=0)
            link((x, 174), (x, 201))
            text(x, 207, name)
            text(x, 218, "$"+yhat+"$", 7.0)

        out = Path(out)
        out.mkdir(exist_ok=True, parents=True)
        for ext, meta in [("png", {}), ("pdf", {"CreationDate": None}), ("svg", {"Date": None})]:
            fig.savefig(out / f"figure.{ext}", dpi=216, metadata=meta)
        svg = out / "figure.svg"
        svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    draw(parser.parse_args().out, **json.loads(Path(__file__).with_name("data.json").read_text()))
