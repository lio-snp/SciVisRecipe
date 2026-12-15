"""Reconstruct U-Net Fig. 1 from tensor sizes and editable vector primitives."""

import argparse
from math import hypot
from pathlib import Path

import matplotlib as mpl
from matplotlib.figure import Figure
from matplotlib.patches import Polygon, Rectangle

FILL, EDGE, NUMBER = "#729fcf", "#3465a4", "#808080"
CONV, COPY, POOL, UP, PROJECT = "#000080", "#b3b3b3", "#800000", "#008000", "#008080"
WIDTH, HEIGHT = 348, 228
STYLE = {
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
    "pdf.fonttype": 42,
    "svg.fonttype": "path",
    "svg.hashsalt": "crop-join",
}


def dimensions(side, channels, classes):
    """Return (side, planes) per stack, both paths indexed from finest to coarsest."""
    if any(type(v) is not int or v <= 0 for v in (side, channels, classes)):
        raise ValueError("Supply positive integers for side, channels and classes.")
    encoder, decoder = [], []
    n, planes = side, 1
    for i in range(5):
        out = channels * 2**i
        if n <= 4:
            raise ValueError("Insufficient pixels for two valid convolutions.")
        encoder.append(((n, planes), (n - 2, out), (n - 4, out)))
        if i < 4 and (n - 4) % 2:
            raise ValueError("Every 2x2 pool must divide its input evenly.")
        n, planes = (n - 4) // 2, out
    n, planes = encoder[-1][-1]
    for row in reversed(encoder[:-1]):
        source, saved = row[-1]
        n, planes = 2 * n, planes // 2
        if n <= 4 or n > source or (source - n) % 2 or planes != saved:
            raise ValueError("The centered join or its convolutions cannot be formed.")
        decoder.append(((n, saved + planes), (n - 2, planes), (n - 4, planes)))
        n -= 4
    return encoder, decoder[::-1], (n, classes)


def arrow(ax, start, end, color):
    """The shaft and head have fixed optical weight across horizontal and vertical runs."""
    x, y = start
    dx, dy = end[0] - x, end[1] - y
    length = hypot(dx, dy)
    dx, dy = dx / length, dy / length
    neck = length - min(4.6, length * 0.75)
    shape = [(0, -1), (neck, -1), (neck, -2.1), (length, 0),
             (neck, 2.1), (neck, 1), (0, 1)]
    xy = [(x + s * dx - t * dy, y + s * dy + t * dx) for s, t in shape]
    ax.add_patch(Polygon(xy, color=color, lw=0.14, joinstyle="round"))


@mpl.rc_context(STYLE)
def draw(out, side=572, channels=64, classes=2, draft=False):
    enc, dec, output = dimensions(side, channels, classes)
    fig = Figure(figsize=(WIDTH / 72, HEIGHT / 72))
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, WIDTH), ylim=(HEIGHT, 0))
    ax.set_axis_off()
    # Centerlines in points, with the origin at the top left.
    ys = [52.1, 129.3, 172.3, 197.6, 214.5]
    left = [(29.7, 38.2, 47.4), (47.4, 56.5, 66.5), (66.5, 78.6, 92.2),
            (92.2, 107.9, 125.3), (125.3, 149.3, 178.4)]
    right = [(257.8, 268.3, 278.7), (237.9, 249.1, 258.5),
             (210.4, 226.4, 239.3), (172.9, 196.1, 213.1)]
    scale = 87.3 / side

    def stack(x, i, j, tensor, *, join=False, crop=None, label=True, terminal=False):
        n, planes = tensor
        w = 0.24 if terminal else 1.37 * planes / channels
        y, h = ys[i], n * scale
        a, b = x - w / 2, x + w / 2
        top, bottom = y - h / 2, y + h / 2
        ax.add_patch(Rectangle((a, top), w, h, fc=FILL, ec=EDGE, lw=0.24))
        if join:
            ax.add_patch(Rectangle((a, top), w / 2, h, fc="white", ec=EDGE, lw=0.24))
        if crop is not None:
            length = crop * scale
            ax.add_patch(Rectangle((a, y - length / 2), w, length, fc="none",
                                   ec=EDGE, lw=0.72, ls=(0, (1.8, 1.7))))
        if label:
            ax.text(x, top - 1, str(planes), color=NUMBER, fontsize=5.3, ha="center")
        size = f"{n} x {n}" if i == 0 else f"{n}²"
        # A short stack cannot accommodate a vertical label beside an incoming arrow.
        anchor = bottom
        if not draft:
            anchor -= 0.6
            if j:
                floor = (23.5 if i == 0 else 10.4 if n >= 100 else 7.4)
                anchor = max(anchor, y + floor + 2.6)
            elif i >= 3:
                anchor = max(anchor, y + 5.7)
        ax.text(a - 2.4, anchor, size, rotation=90, ha="left", va="center",
                rotation_mode="anchor", fontsize=5.3, color=NUMBER)
        return a, b, top, bottom

    def convolutions(i, boxes):
        for first, second in zip(boxes, boxes[1:]):
            arrow(ax, (first[1] + 0.8, ys[i]), (second[0] - 0.3, ys[i]), CONV)

    saved: list[tuple[float, float, float, float]] = []
    joined: list[tuple[float, float, float, float]] = []
    for i, row in enumerate(enc):
        boxes = [stack(x, i, j, tensor, terminal=(i == j == 0),
                       label=draft or i == 0 or j == 1 or (i < 4 and j == 2),
                       crop=dec[i][0][0] if i < 4 and j == 2 else None)
                 for j, (x, tensor) in enumerate(zip(left[i], row))]
        convolutions(i, boxes)
        if i:
            x = left[i][0]
            gap = 1 if draft else (2.4, 1.9, 1.1, 1.3)[i - 1]
            arrow(ax, (x, saved[-1][3] + gap), (x, boxes[0][2] - gap), POOL)
        saved.append(boxes[2])

    for i, row in enumerate(dec):
        boxes = [stack(x, i, j, tensor, join=(j == 0), label=draft or i == 0 or j < 2)
                 for j, (x, tensor) in enumerate(zip(right[i], row))]
        convolutions(i, boxes)
        joined.append(boxes[0])
        gap = 1 if draft else (15.4, 14.6, 14.0, 7.6)[i]
        arrow(ax, (saved[i][1] + gap, ys[i]), (boxes[0][0] - gap, ys[i]), COPY)
        if i == 0:
            end = stack(287.7, 0, 3, output, terminal=True)
            arrow(ax, (boxes[2][1] + 0.8, ys[i]), (end[0] - 0.3, ys[i]), PROJECT)
        else:
            x = right[i][2]
            gap = 1 if draft else (5.4, 2.6, 1.2)[i - 1]
            arrow(ax, (x, boxes[2][2] - (1 if draft else 0.3)), (x, joined[i - 1][3] + gap), UP)
    x = left[4][2]
    arrow(ax, (x, saved[4][2] - (1 if draft else 1.4)), (x, joined[3][3] + (1 if draft else 1.2)), UP)

    ax.text(26.5, 50.9, "input\nimage\ntile", fontsize=7.5, ha="right", va="center")
    ax.text(293.3, 55.3, "output\nsegmentation\nmap", fontsize=7.5, va="center")
    for y, color, text, dy in [
        (174, CONV, "conv 3x3, ReLU", 0), (184, COPY, "copy and crop", 0),
        (197, POOL, "max pool 2x2", 3.6), (207.6, UP, "up-conv 2x2", -3.6),
        (218.8, PROJECT, "conv 1x1", 0),
    ]:
        if dy:
            arrow(ax, (277.5, y - dy), (277.5, y + dy), color)
        else:
            arrow(ax, (271, y), (279.6, y), color)
        ax.text(281.2, y, text, fontsize=7.5, va="center",
                color="black" if color == COPY else color)

    out = Path(out)
    out.mkdir(exist_ok=True, parents=True)
    metadata = {"pdf": {"CreationDate": None}, "svg": {"Date": None}}
    for fmt in ("pdf", "svg", "png"):
        fig.savefig(out / f"figure.{fmt}", dpi=360, metadata=metadata.get(fmt))
    svg = out / "figure.svg"
    svg.write_bytes(b"".join(line.rstrip() + b"\n" for line in svg.read_bytes().splitlines()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    draw(args.out, draft=args.draft)
