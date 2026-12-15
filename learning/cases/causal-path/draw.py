"""A synthetic dependency graph and a separate, unit-spacing residual block."""

import argparse
import json
from pathlib import Path

import matplotlib as mpl
from matplotlib.figure import Figure
from matplotlib.patches import Circle, PathPatch, Polygon, Rectangle
from matplotlib.path import Path as Curve

WIDTH, HEIGHT, DPI = 486, 140, 216
STYLE = {
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Arial", "Liberation Sans", "DejaVu Sans"],
    "mathtext.fontset": "cm",
    "pdf.fonttype": 42,
    "svg.fonttype": "path",
    "svg.hashsalt": "causal-path",
}
BLUE, GREEN, RED = "#009ff7", "#38b52b", "#f28a83"
GOLD, RIM = "#fff0bf", "#dfbb58"


def trace(length, dilations, padding, merge, channels):
    """Walk back from the last position. A padded parent has no incoming edges."""
    if type(length) is not int or not 9 <= length <= 13:
        raise ValueError("This placement supports 9 to 13 observed sites.")
    if (not isinstance(dilations, list) or len(dilations) != 3
            or any(type(d) is not int or not 1 <= d <= 6 for d in dilations)):
        raise ValueError("Provide three positive integer spacings up to six.")
    if padding != "left_zero" or merge != "same_index_add":
        raise ValueError("Require left zero padding and addition at the same index.")
    if (not isinstance(channels, list) or len(channels) != 2
            or any(type(c) is not int or c <= 0 for c in channels) or channels[0] != channels[1]):
        raise ValueError("The concrete identity example requires equal channel counts.")
    end = length - 1
    rows = [[end]]
    edges: list[list[tuple[int, int]]] = []
    for d in reversed(dilations):
        links = [(t - i*d, t) for t in rows[0] for i in range(3)]
        edges.insert(0, links)
        rows.insert(0, sorted({a for a, _ in links if a >= 0}))
    return dict(active=rows, links=edges, nominal_span=1+2*sum(dilations),
                missed=sorted(set(range(length))-set(rows[0])),
                block=[list(range(end-4, end+1)), list(range(end-2, end+1)), [end]],
                identity=end)


def cell(ax, x, y, step, height, fill=GOLD, edge=RIM):
    slant = height*.46
    u, v = step/2, height/2
    pts = [(x-u+slant/2, y-v), (x+u+slant/2, y-v),
           (x+u-slant/2, y+v), (x-u-slant/2, y+v)]
    ax.add_patch(Polygon(pts, fc=fill, ec=edge, lw=.3))


def label(ax, x, y, content, size=6.8, **kw):
    ax.text(x, y, content, fontsize=size, ha=kw.pop("ha", "center"), va="center", **kw)


def segment(ax, start, end, color=BLUE, **kw):
    ax.plot(*zip(start, end), color=color, lw=kw.pop("lw", .48), **kw)


def support(ax, info, dilations):
    end = info["identity"]
    layers = [113, 80.5, 48, 15.5]
    pitch = 171/(end+3)

    def x(index):
        return 170 + (index-end)*pitch

    for level, (y, name) in enumerate(zip(layers, ("Input", "Hidden", "Hidden", "Output"))):
        for t in range(-2 if level < 3 else 0, end+1):
            color, border = GOLD, RIM
            if t < 0:
                color, border = "white", "#cfcfcf"
            elif t == end:
                color = border = BLUE
            elif not level and t in info["missed"]:
                color, border = "#eceef1", "#a7adb5"
            cell(ax, x(t), y, pitch, 9.6, color, border)
        label(ax, 179, y, name, 6.9, family="STIXGeneral", weight="bold", ha="left")
    for j, (links, d) in enumerate(zip(info["links"], dilations)):
        y0, y1 = layers[j:j+2]
        label(ax, 182, (y0+y1)/2, f"$d={d}$", 7, ha="left")
        for src, dest in links:
            # Stop the line at the margin if the padded position is off the sheet.
            a, b = x(src), x(dest)
            fraction = min(1., (b-3)/max(.001, b-a))
            start = b+(a-b)*fraction, y1+(y0-y1)*fraction
            segment(ax, start, (b, y1), color="#8497a5" if src < 0 else BLUE,
                    ls=":" if src < 0 else "-")
    if info["missed"]:
        # When membership has holes, preserve every address for direct lookup.
        for t in range(end+1):
            label(ax, x(t), 121.5, "$x_{"+str(t)+"}$", 6.2)
            label(ax, x(t), 5.8, r"$\hat y_{"+str(t)+"}$", 6.2)
            if t in info["missed"]:
                label(ax, x(t), layers[0], "×", 6.0, color="#687583")
        return
    for t in [0, 1, 2, end-2, end-1, end]:
        xx = x(t) - {end-2: 6, end-1: 2}.get(t, 0)
        u = str(t) if t < 3 else ("T" if t == end else f"T-{end-t}")
        label(ax, xx, 121.5, "$x_{"+u+"}$", 6.4)
        label(ax, xx, 5.8, r"$\hat y_{"+u+"}$", 6.4)
    for y in [5.8, 121.5]:
        label(ax, x(end/2), y, r"$\cdots$", 7)


def plus(ax, x, y):
    ax.add_patch(Circle((x, y), 2.6, color=RED, zorder=4, lw=0))
    label(ax, x, y, "+", 6, weight="bold", zorder=5)


def block(ax):
    def arrow(start, end):
        ax.annotate("", xy=end, xytext=start, arrowprops=dict(
            arrowstyle="-|>", lw=.46, color="black", mutation_scale=5, shrinkA=0, shrinkB=0))

    for i, name in enumerate(["Dilated Causal Conv", "WeightNorm", "ReLU", "Dropout"]*2):
        y = 101-i*10.3
        w = 48 if i % 4 == 0 else 36
        fill, edge = (GOLD, RIM) if i % 2 else ("#d7e7d4", "#86bc70")
        ax.add_patch(Rectangle((257-w/2, y-3.5), w, 7, fc=fill, ec=edge, lw=.35))
        label(ax, 257, y, name, 4.4, weight=500)
        arrow((257, y+6.8), (257, y+3.5))
    segment(ax, (257, 107.6), (257, 110), "black")
    segment(ax, (257, 110), (313, 110), "black")
    ax.add_patch(Circle((313, 110), 3.2, color="black", lw=0))
    arrow((313, 124), (313, 113))
    arrow((313, 107), (313, 75))
    ax.add_patch(Rectangle((299, 61), 28, 14, fc="#e1efde", ec="#649c5b", lw=.4, ls=":"))
    label(ax, 313, 68, "1×1 Conv\n(optional)", 4.5, style="italic")
    arrow((313, 61), (313, 31.5))
    arrow((275, 28.9), (310.5, 28.9))
    plus(ax, 313, 28.9)
    arrow((313, 26), (313, 4))
    for y, power in [(5.7, "i"), (121, "i-1")]:
        part = r"\hat z^{("+power+")}"
        label(ax, 309, y, "$"+part+"=("+part+r"_0,\ldots,"+part+"_T)$", 5.7, ha="right")


def detail(ax, rows, indexed):
    end = rows[-1][0]

    def x(index):
        return 457+(index-end)*16

    for r, row in enumerate(rows):
        y = 98-33*r
        cell(ax, x(row[0]-1), y, 16, 12, "white", "#dddddd")
        for t in row:
            cell(ax, x(t), y, 16, 12)
            if r:
                for i in range(3):
                    segment(ax, (x(t-i), y+33), (x(t), y), lw=.37)
    for t in rows[0]:
        u = "T" if t == end else f"T-{end-t}"
        if indexed:
            u = str(t)
        label(ax, x(t), 109, "$x_{"+u+"}$", 6.0)
    # Retain a pale neighboring calculation to show the same rule in translation.
    for j in (1, 2):
        y = 98-33*j
        for t in rows[j]:
            for i in range(3):
                if (t-1) not in rows[j]:
                    segment(ax, (x(t-i-1), y+33), (x(t-1), y), ls=":", alpha=.25, lw=.35)
    ax.add_patch(Circle((441, 32), 2.5, color=RED, alpha=.23, lw=0))
    label(ax, 441, 32, "+", 5.8, color="#bfa69e")
    label(ax, 439, 20, r"$\hat z^{(1)}_{T-1}$", 6.5)
    points = [(457, 98), (486, 75), (486, 53), (457, 32)]
    codes = [Curve.MOVETO]+[Curve.CURVE4]*3
    bend = Curve(points, codes)
    prior = Curve([(a-16, b) for a, b in points], codes)
    ax.add_patch(PathPatch(prior, ec=GREEN, lw=.4, ls=":", alpha=.45, fc="none"))
    ax.add_patch(PathPatch(bend, ec=GREEN, lw=.55, fc="none"))
    plus(ax, 457, 32)
    label(ax, 457, 20, r"$\hat z^{(1)}_T$", 7)
    for y, c, name in [(32, BLUE, "Convolutional filter"), (41, GREEN, "Identity map")]:
        segment(ax, (352, y), (361, y), c)
        label(ax, 363, y, name, 5.7, ha="left")


def draw(out, **data):
    info = trace(**data)
    with mpl.rc_context(STYLE):
        fig = Figure(figsize=(WIDTH/72, HEIGHT/72), dpi=DPI)
        ax = fig.add_axes((0, 0, 1, 1), xlim=(0, WIDTH), ylim=(HEIGHT, 0))
        ax.set_axis_off()
        support(ax, info, data["dilations"])
        for x0, width, name in [(216, 118, "Residual block (k, d)"),
                                (349, 133, "Residual block (k=3, d=1)")]:
            ax.add_patch(Rectangle((x0, 12), width, 103, ec="black", fc="none",
                                   lw=.52, ls=(0, (1.7, 2.6))))
            label(ax, x0+1.8, 16.7, name, 6.5, weight="bold", family="Arial", ha="left")
        block(ax)
        detail(ax, info["block"], bool(info["missed"]))
        for x, s in [(104, "(a)"), (276, "(b)"), (415, "(c)")]:
            label(ax, x, 134, s, 8.6, family="STIXGeneral")
        out = Path(out)
        out.mkdir(parents=True, exist_ok=True)
        for ext, meta in [("png", {}), ("pdf", {"CreationDate": None}), ("svg", {"Date": None})]:
            fig.savefig(out/f"figure.{ext}", dpi=DPI, metadata=meta)
        # Matplotlib leaves trailing spaces inside multiline SVG path data.
        svg = out / "figure.svg"
        svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    draw(args.out, **json.loads(Path(__file__).with_name("data.json").read_text()))
