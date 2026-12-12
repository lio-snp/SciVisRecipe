"""Synthetic bar orientation with a depth head used during training.

Run python3 studies/dual-head-loss/draw.py --out /tmp/head-proofs from the repo.
Lengths are in points. Array indices are displayed starting at one.
"""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from scripts.render import DESIGN, Page, configure, resolve
from matplotlib.patches import Rectangle
import numpy as np


# The signs are fixed templates for falling, vertical and rising bars in image space.
CLASS = np.array([[1, 1, -1, -1, -1, -1, 1, 1],
                  [-1, 1, 1, -1, -1, 1, 1, -1],
                  [-1, -1, 1, 1, 1, 1, -1, -1]])
DEPTH = -np.ones(8, dtype=int)
Y, D = 1, 2.25
TILE = 1  # Zero-based array offset of the second tile, keyed throughout the layout.


def compute():
    row, col = np.indices((8, 16))
    mask = np.abs((row - 3.5) - .42 * (col - 7.5)) < .8
    tiles = mask.reshape(2, 4, 4, 4).transpose(0, 2, 1, 3).reshape(8, 4, 4)
    z = tiles.sum(axis=(1, 2))
    scores = CLASS @ z / 8
    depth = 5 + DEPTH @ z / 8
    cross_entropy = np.logaddexp.reduce(scores) - scores[Y - 1]
    squared = (depth - D)**2
    return mask, tiles, z, scores, depth, cross_entropy, squared


def box(p, x, y, w, h, face="white", edge="white", lw=.5, *, alpha=1., order=1):
    p.ax.add_patch(Rectangle((x, y), w, h,
                             fc=p.colors[face] if face else "none",
                             ec=p.colors[edge], lw=lw, alpha=alpha, zorder=order))


def center(p, x, y, text, role="object", color="ink"):
    p.text(x, y, text, role, color, "center")


def pixels(p, x, y, data, cell, outline="grid"):
    for (r, c), value in np.ndenumerate(data):
        box(p, x + c*cell, y + r*cell, cell, cell, "anchor" if value else "paper",
            "white" if value else "grid", .35)
    h, w = data.shape
    box(p, x, y, w*cell, h*cell, None, outline, 1, order=3)


def frame(p, x, y, w, h):
    box(p, x, y, w, h, None, "white", 2.9, order=4)
    box(p, x, y, w, h, None, "blue", 1.45, order=5)


def mask_view(p, mask, x, y, cell):
    pixels(p, x, y, mask, cell)
    for i in range(1, 4):
        p.line([(x + 4*i*cell, y), (x + 4*i*cell, y+8*cell)], "slate", .7)
    p.line([(x, y+4*cell), (x+16*cell, y+4*cell)], "slate", .7)
    frame(p, x + 4*cell, y, 4*cell, 4*cell)


def counts(p, z, x, y, w, h):
    for j, n in enumerate(z):
        box(p, x + j*w, y, w, h, "anchor")
        center(p, x + (j+.5)*w, y+h/2, str(n), "object", "white")
    frame(p, x + (TILE)*w, y, w, h)


def context(p, mask, tiles, z, *_):
    mask_view(p, mask, 7, 23, 8)
    center(p, 71, 11, "Synthetic mask   $8 \\times 16$", "module")
    pixels(p, 174, 23, tiles[TILE], 16, "blue")
    center(p, 206, 11, "Tile 2", "module", "blue")
    center(p, 206, 98, rf"$z_2 = {z[TILE]}$ lit pixels", "formula")
    center(p, 71, 98, "Count each tile in row order", "annotation")
    center(p, 55, 31, "2", "module", "blue")
    p.connector((71, 107), (71, 119), "transform", "anchor")
    counts(p, z, 40, 123, 22, 18)
    center(p, 25, 132, r"$z^\mathsf{T}$", "formula")
    for j in range(8):
        center(p, 51 + j*22, 151, str(j+1), "annotation", "blue" if j == 1 else "slate")
    center(p, 25, 151, "$i$", "formula")


def weight_row(p, x, y, row, *, training=False):
    for j, weight in enumerate(row):
        color = "warm_sand" if training else ("jade" if weight > 0 else "grid")
        box(p, x+j*18, y, 18, 16, color, alpha=.48 if weight > 0 or training else .22)
        center(p, x+j*18+9, y+8, rf"${weight:+d}$", "object", "ink")


def full(p, mask, tiles, z, scores, depth, ce, squared):
    # Keep the selected pixel content visible when explaining the encoder.
    mask_view(p, mask, 8, 82, 6)
    pixels(p, 24, 16, tiles[TILE], 10, "blue")
    for a, b in [(32, 24), (56, 64)]:
        p.connector((a, 81), (b, 57), "magnification", "blue")
    p.text(70, 28, "Tile 2", "module", "blue")
    p.text(70, 43, rf"$z_2 = {z[TILE]}$", "formula")
    center(p, 56, 143, "Synthetic mask   $8 \\times 16$", "object")
    center(p, 56, 155, r"$4 \times 4$ px per tile, row order", "annotation")
    p.connector((15, 175), (35, 175), "transform", "anchor")
    p.text(41, 175, "Train and deploy", "legend", "anchor")
    p.connector((15, 188), (35, 188), "dependency", "focal")
    p.text(41, 188, "Training only", "legend", "focal")

    # The matrix columns share the tile order of the count vector.
    p.connector((109, 106), (149, 106), "transform", "anchor")
    center(p, 129, 96, "Count", "annotation")
    counts(p, z, 155, 97, 18, 18)
    p.text(308, 106, r"Shared  $z^\mathsf{T}$", "module", "anchor")
    for j in range(8):
        center(p, 164+j*18, 124, str(j+1), "tick", "blue" if j == 1 else "slate")
    center(p, 144, 124, "Tile", "annotation")
    p.connector((227, 93), (227, 76), "transform", "anchor")
    center(p, 227, 13, r"Orientation   $s = Wz / 8$", "condition", "anchor")
    center(p, 344, 13, "Returned logits", "condition", "anchor")
    for i, (row, s) in enumerate(zip(CLASS, scores)):
        y = 24 + i*16
        weight_row(p, 155, y, row)
        center(p, 112, y+8, str(i+1), "annotation", "slate")
        p.text(120, y+8, ("Falling", "Vertical", "Rising")[i], "module")
        p.connector((303, y+8), (321, y+8), "transform", "anchor")
        box(p, 326, y, 36, 16, "paper", "grid")
        center(p, 344, y+8, rf"${s:g}$", "formula", "anchor")
    frame(p, 173, 24, 18, 48)
    contribution = CLASS[0, TILE] * z[TILE]
    center(p, 182, 84, rf"${contribution:+d}/8$ to $s_1$", "object", "blue")
    center(p, 227, 189, r"Depth   $\hat d = (5 + vz / 8)\,\mathrm{m}$", "condition", "focal")
    p.connector((227, 131), (227, 150), "dependency", "focal")
    weight_row(p, 155, 155, DEPTH, training=True)
    frame(p, 173, 155, 18, 16)
    contribution = DEPTH[TILE] * z[TILE]
    center(p, 182, 141, rf"${contribution:+d}/8\,\mathrm{{m}}$ to $\hat d$", "object", "blue")
    center(p, 144, 163, "$v$", "formula", "focal")
    p.connector((303, 163), (321, 163), "dependency", "focal")
    center(p, 344, 163, rf"${depth:g}\,\mathrm{{m}}$", "formula", "focal")

    # The two targets enter their own loss, downstream of every prediction.
    # Softmax consumes the whole score vector, including the two other classes.
    p.line([(365, 24), (369, 24), (369, 72), (365, 72)], "anchor", .85)
    p.connector((372, 48), (390, 48), "dependency", "focal")
    p.connector((366, 161), (389, 161), "dependency", "focal")
    center(p, 444, 13, rf"Label  $y = {Y}$  (falling)", "module", "focal")
    p.connector((444, 23), (444, 36), "supervision", "focal")
    center(p, 444, 48, r"$C = -\log\,\mathrm{softmax}(s)_y$", "formula")
    center(p, 444, 63, rf"$C \approx {ce:.3f}$", "formula")
    center(p, 444, 189, rf"Target  $d = {D}\,\mathrm{{m}}$", "module", "focal")
    p.connector((444, 180), (444, 171), "supervision", "focal")
    center(p, 444, 160, r"$D = ((\hat d - d)/(1\,\mathrm{m}))^2$", "formula")
    center(p, 444, 144, rf"$D = {squared:g}$", "formula")
    p.connector((444, 73), (444, 92), "dependency", "focal")
    p.connector((444, 135), (444, 116), "dependency", "focal")
    center(p, 444, 104, rf"$L = C+D \approx {ce+squared:.3f}$", "formula")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    parser.add_argument("--typography", choices=["scientific", "serif"],
                        help="Override the recipe for a same-data proof")
    args = parser.parse_args()
    configure()
    recipe = json.loads((HERE / "recipe.json").read_text())
    data = compute()
    for build, placement, height in [(context, "single", 161), (full, "double", 200)]:
        spec = resolve(DESIGN, recipe, publication=placement, typography=args.typography)
        page = Page(height, spec)
        build(page, *data)
        target = args.out / build.__name__
        target.mkdir(parents=True, exist_ok=True)
        page.save(target)


if __name__ == "__main__":
    main()
