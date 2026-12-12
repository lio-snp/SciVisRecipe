"""A deterministic two-branch patch operator on an original grayscale mountain scene."""
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle

SELECTED = (1, 2)  # zero-based row and column


def scene():
    row, col = np.indices((16, 16))
    image = np.where(row < 4, .6, .8)
    image[(row-3)**2 + (col-12)**2 <= 5] = 1
    left = abs(col-4)
    right = abs(col-10)
    image[row >= 3+left] = .3
    image[(row >= 3+left) & (row < 5)] = 1
    image[row >= 4+right] = .2
    image[(row >= 4+right) & (row < 6)] = 1
    image[(row >= 4+right) & (col > 10) & (row >= 8)] = .4
    image[row >= 13] = .1
    return image


def route(image):
    tiles = image.reshape(4, 4, 4, 4).transpose(0, 2, 1, 3)
    means = tiles.mean(axis=(2, 3))
    bright = means >= .5
    result = np.empty_like(tiles)
    result[bright] = (1 + tiles[bright]) / 2
    result[~bright] = tiles[~bright] / 2
    return tiles, means, bright, result, result.transpose(0, 2, 1, 3).reshape(16, 16)


def draw(Page, design):
    p = Page(252)
    c = design["colors"]
    image = scene()
    tiles, means, bright, output, restored = route(image)
    i, j = SELECTED
    if bright[i, j]:
        route_name, relation, operation = "H", "≥", r"$P'=(1+P)/2$"
    else:
        route_name, relation, operation = "L", "<", r"$P'=P/2$"

    def raster(data, x, y, size):
        # Vector pixels preserve the exact samples and keep SVG editable.
        step = size/len(data)
        for (r, col), value in np.ndenumerate(data):
            # Internal bleed prevents PDF viewers from showing white hairlines.
            width = step + (.45 if col+1 < len(data) else 0)
            height = step + (.45 if r+1 < len(data) else 0)
            p.ax.add_patch(Rectangle((x+col*step, y+r*step), width, height,
                                     facecolor=str(value), edgecolor="none", antialiased=False))
        p.ax.add_patch(Rectangle((x, y), size, size, fill=False, ec=c["slate"], lw=.6))

    def selected(x, y, size):
        for color, width in [("white", 3.2), ("focal", 1.7)]:
            p.ax.add_patch(Rectangle((x, y), size, size, fill=False,
                                     ec=c[color], lw=width, zorder=5))

    original = design["text"] == "original"
    stage = "panel_title" if original else "module"
    item = "panel_title" if original else "object"
    if design["text"] == "standalone":
        p.text(240, 152, "Routing changes patch values and retains their addresses",
               "conclusion", align="center", backgroundcolor="white")
    for x, title in [(10, "Synthetic input"), (132, "Patch gate"), (406, "Reassembly")]:
        p.text(x, 13, title, stage)
    p.text(262, 13, "Routed patches", stage)
    raster(image, 10, 32, 88)
    raster(restored, 406, 32, 88)
    for k in (1, 2, 3):
        p.line([(10+22*k, 32), (10+22*k, 120)], "white", .6)
        p.line([(10, 32+22*k), (98, 32+22*k)], "white", .6)
    for r, col in np.ndindex(4, 4):
        active = bright[r, col]
        x, y = 132+col*22, 32+r*22
        p.ax.add_patch(Rectangle((x, y), 22, 22, facecolor=c["jade" if active else "slate"],
                                 alpha=.25 if active else .1, lw=0))
        p.text(x+11, y+11, "H" if active else "L", "module",
               "anchor" if active else "ink", "center")
    for x in (10, 132, 406):
        selected(x+j*22, 32+i*22, 22)
    p.connector((102, 76), (128, 76), "transform")
    for high, y, name, formula in [(True, 46, "H", r"$(1+P)/2$"), (False, 106, "L", r"$P/2$")]:
        color = "anchor" if high else "ink"
        p.connector((224, 76), (257, y), "transform", color)
        p.connector((371, y), (401, 69 if high else 83), "transform", color)
        p.ax.add_patch(FancyBboxPatch((261, y-23), 106, 46, boxstyle="round,pad=0,rounding_size=3",
                                      facecolor=c["paper"], ec=c[color], lw=.8))
        p.text(267, y-12, name, item, color)
        p.text(284, y-12, formula, "formula", color)
        batch = np.argwhere(bright == high)
        p.text(361, y-12, f"n = {len(batch)}", "annotation", color, "right")
        for k, (r, col) in enumerate(batch):
            x = 266 + 96*k/len(batch)
            size = min(10, 96 / len(batch) - 1.8)
            raster(tiles[r, col], x, y+2, size)
            if (r, col) == SELECTED:
                selected(x, y+2, size)
    p.text(10, 136, "16 × 16 pixels", "annotation")
    p.text(119, 136, r"$\mu(P)\geq 0.5\ \to\ \mathrm{H}$, else L", "formula")
    p.text(406, 136, "Original indices", "annotation")
    p.line([(10, 152), (494, 152)], "grid")
    p.text(10, 169, "Patch (2, 3)", item, "focal")
    raster(tiles[i, j], 14, 180, 60)
    selected(14, 180, 60)
    p.connector((79, 210), (101, 210), "transform")
    p.text(111, 199, r"$\mu(P)=\frac{1}{16}\sum_{a,b}P_{ab}$", "formula")
    p.text(111, 219, f"{means[i,j]:.4f}  {relation}  0.5", color="focal")
    p.connector((204, 210), (229, 210), "transform")
    p.text(243, 199, f"Route {route_name}", stage, "anchor")
    p.text(243, 219, operation, "formula")
    p.connector((315, 210), (340, 210), "transform")
    raster(output[i, j], 350, 180, 60)
    selected(350, 180, 60)
    for x, patch in [(14, tiles[i, j]), (350, output[i, j])]:
        for (r, col), value in np.ndenumerate(patch):
            p.text(x+7.5+15*col, 187.5+15*r, f"{value:g}".lstrip("0"), "annotation",
                   "ink" if value >= .55 else "white", "center")
    p.text(422, 199, "Return to", "annotation")
    p.text(422, 218, "(2, 3)", item, "focal")
    return p
