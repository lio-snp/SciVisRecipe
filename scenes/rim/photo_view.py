"""A reference window, an enlarged displacement diagram and registered residuals."""
from scripts.groups import group
from scripts.windows import Window
from sample import CENTER, IDS, LIMIT, SHIFTS, field, page, patch, photo

import numpy as np
from matplotlib import patheffects
from matplotlib.patches import Circle, Rectangle
from matplotlib.colors import LinearSegmentedColormap


def detail(p, image, label_style, draft):
    overview = Window(45, 0, 440, 400, 2, 2, .5)
    overview.show(p, image)
    x, y = overview.center(*CENTER)
    w = patch(image).shape[0]
    side = overview.pitch*w
    if not draft:
        p.ax.add_patch(Rectangle((x-side/2, y-side/2), side, side, facecolor="none",
                                 edgecolor=p.colors["ink"], lw=2, zorder=2))
    p.ax.add_patch(Rectangle((x-side/2, y-side/2), side, side, facecolor="none",
                             edgecolor=p.colors["white"], lw=1.3, zorder=2))
    label_text = r"$41\times41$ px" + ("" if draft else " window")
    group(p, 15, 26, [(label_text, "formula")], align="left",
          meaning="callout", appearance=label_style, color="ink", anchor=(x-side/2, y-side/2))
    cx, cy, r = 248, 102, 67
    for sign in (-1, 1):
        p.connector((x+side/2, y+sign*side/2), (cx-18, cy+sign*(r-3)),
                    "magnification", color="white", width=.95)
    lens = Circle((cx, cy), r, edgecolor=p.colors["white"], facecolor="none", lw=2, zorder=4)
    p.ax.add_patch(lens)
    pitch = 2.0
    zoom = Window(CENTER[0]-33, CENTER[1]-33, 67, 67, cx-r, cy-r, pitch)
    zoom.show(p, image, clip=lens, zorder=3)
    width = w*pitch
    if not draft:
        p.ax.add_patch(Rectangle((cx-width/2, cy-width/2), width, width, facecolor="none",
                                 edgecolor=p.colors["ink"], lw=1.5, zorder=4))
    p.ax.add_patch(Rectangle((cx-width/2, cy-width/2), width, width, facecolor="none",
                             edgecolor="white", lw=.95, zorder=4))
    for key, (dx, dy) in SHIFTS.items():
        color = IDS[key]["color"]
        u, v = zoom.center(CENTER[0]+dx, CENTER[1]+dy)
        p.line([(cx, cy), (u, v)], "white", 3.2, zorder=4)
        p.line([(cx, cy), (u, v)], color, 1.7, zorder=5)
        p.ax.plot(u, v, "o" if key == "A" else "D", ms=7, color="white", zorder=5)
        p.marker(u, v, key, "probe", 5)
        label = p.text(u+dx*1.6, v+dy*1.6, key, "panel_label", color, align="center")
        if not draft:
            label.set_path_effects([patheffects.withStroke(linewidth=2, foreground=p.colors["white"])])
    p.ax.plot(cx, cy, 'o', color=p.colors["ink"], mec="white", ms=5.5, zorder=6)
    if not draft:
        p.ax.plot(233, 20, "o", color=p.colors["ink"], ms=4)
    p.text(cx+17, 20, "Reference" if draft else "Start center", "condition", align="center")
    p.text(cx+17, 185, "8 px each" if draft else "8 px shifts", "condition", align="center")


def draw(letters, draft=False):
    image = photo()
    costs = field(image)
    p = page(204, "sample_trace")
    detail(p, image, letters["callout"], draft)
    ramp = LinearSegmentedColormap.from_list("difference", ["#f8faf9", "#7db3bb", "#063445"])
    left, col, size = 331, 396, 53
    for x, title in ((left+size/2, "Shifted" if draft else "Shifted crop"),
                     (col+size/2, "Difference"), (476, "Mean" if draft else "Mean diff.")):
        p.text(x, 12, title, "object", align="center")
    source = patch(image).astype(float)
    for i, (key, (dx, dy)) in enumerate(SHIFTS.items()):
        color, top = IDS[key]["color"], 38+i*81
        p.marker(left+3, top-10, key, "probe", 5)
        p.text(left+11, top-10, key, "panel_label", color)
        p.text(left+23, top-10, ("Along rim", "Across rim")[i], "condition", color)
        right = patch(image, dx, dy)
        delta = np.abs(right-source).mean(axis=2)
        value = costs[dy+LIMIT, dx+LIMIT]
        np.testing.assert_allclose(value, delta.mean())
        Window(0, 0, 41, 41, left, top, size/41).show(p, right)
        Window(0, 0, 41, 41, col, top, size/41).show(p, delta, cmap=ramp, vmin=0, vmax=255)
        if not draft:
            p.ax.add_patch(Rectangle((col, top), size, size, facecolor="none",
                                     edgecolor=p.colors["grid"], lw=.5))
        group(p, 458, top+size/2, [(f"{value:.2f}", "panel_label", color)],
              meaning="emphasis", appearance=letters["emphasis"], color=color, align="left")
    p.ax.imshow(np.linspace(0, 255, 256)[None, :], extent=[396, 449, 188, 183],
                cmap=ramp, vmin=0, vmax=255, interpolation="nearest", aspect="auto")
    p.text(390, 185, "0", "tick", align="right")
    p.text(454, 185, "255", "tick")
    p.text(331, 185, "RGB units" if draft else "Abs. RGB diff.", "annotation")
    return p
