"""A surface-first view of two equal shifts on one cup rim."""
import json

import numpy as np

from sample import CENTER, HERE, LIMIT, RADIUS, RAMP, SHIFTS, field, page, photo
from scripts.groups import group
from scripts.presentation import lettering
from scripts.windows import Window
from scripts.relief import Relief
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Polygon, Rectangle
from matplotlib.patheffects import withStroke


def halo(p, width):
    return [withStroke(linewidth=width, foreground=p.colors["white"])]


def photograph(p, image, draft):
    source = Window(68, 0, 444, 331, 7, 30, .29)
    source.show(p, image).set_interpolation("lanczos")
    cx, cy = CENTER
    n = 2*RADIUS+1
    extent = n*source.pitch
    x, y = source.center(cx, cy)
    x, y = x-extent/2, y-extent/2
    p.ax.add_patch(Rectangle((x, y), extent, extent, ec=p.colors["ink"], fill=False,
                             lw=.85, path_effects=halo(p, 2.1), zorder=4))
    zoom, mid = 2.6, (71, 194)
    r = (RADIUS+.5)*zoom
    u, v = mid
    crop = Window(cx-RADIUS, cy-RADIUS, n, n, u-r, v-r, zoom)
    crop.show(p, image)
    for start, end in [((x, y+extent), (u-r, v-r)), ((x+extent, y+extent), (u+r, v-r))]:
        if not draft:
            p.line([start, end], "slate", .45)
        p.connector(start, end, "magnification", "white")
    p.text(71, 15, "Two 8 px shifts", "panel_label", align="center")
    p.text(71, 262, r"$41\times41$ px window", "object", align="center")
    for name, (dx, dy) in SHIFTS.items():
        color = p.spec["entities"][name]["color"]
        tx, ty = crop.center(cx+dx, cy+dy)
        p.line([mid, (tx, ty)], color, 1.8, path_effects=halo(p, 3.6), zorder=4)
        p.marker(tx, ty, name, "probe", 6)
        p.ax.lines[-1].set_path_effects(halo(p, 2.6))
        p.text(tx+11, ty, name, "panel_label", color, "center", path_effects=halo(p, 2.8))
    p.ax.plot(u, v, "o", ms=5, color=p.colors["ink"], mec=p.colors["white"], zorder=6)


def axes(p, cam, z, draft):
    m = LIMIT
    t = np.arange(-m, m+1)
    for x, y, heights in ((t, m, z[-1, :]), (m, t, z[:, -1])):
        edge = list(zip(*cam(x, y, heights)))
        foot = list(zip(*cam(x, y)))
        p.ax.add_patch(Polygon([*edge, *reversed(foot)], fc=p.colors["jade"], alpha=.13,
                               ec="none", zorder=0))
        p.line(foot, "slate", .65)
    if not draft:
        for x, y in [(-m, m), (m, m)]:
            p.line([cam(x, y), cam(x, y, z[y+m, x+m])], "slate", .45, alpha=.6)
    side, d = (m, -1) if draft else (-m, 1)
    p.line([cam(m, side), cam(m, side, 94 if draft else 100)], "ink", .7, zorder=3)
    for level in range(0, 101, 30 if draft else 20):
        u, v = cam(m, side, level)
        p.line([(u+d*3, v), (u, v)], "ink", .7, zorder=3)
        p.text(u+d*6, v, str(level), "tick", align="right" if draft else "left")
    if draft:
        p.text(193, 222, "RGB difference", "axis_label", "ink", "center", rotation=90)
    else:
        p.text(481, 105, "$D$", "formula", align="center")
    ticks = (-m, 0, m) if draft else (-m, 0)
    for value in ticks:
        u, v = cam(m, value)
        if not draft:
            p.line([(u, v), (u+.45, v+2.45)], "ink", .65)
        p.text(u, v+10, f"${value:d}$", "tick", align="center")
    p.text(357, 263, r"$\Delta y$ (px)", "axis_label", align="center")
    for value in ticks:
        u, v = cam(value, m)
        if not draft:
            p.line([(u, v), (u-2.5, v+1.4)], "ink", .65)
        p.text(u-6, v+3, f"${value:d}$", "tick", align="right")
    if not draft:
        u, v = cam(m, m)
        p.line([(u, v), (u-2, v+2)], "ink", .65)
        p.text(u-6, v+7, r"$(+12,+12)$", "axis_label", align="right")
    p.text(153, 177, r"$\Delta x$ (px)", "axis_label", align="center")


def draw(draft=False, letters=None):
    image = photo()
    z = field(image)
    p = page(277)
    m = LIMIT
    cam = Relief((316, 177), 10.7, 1.03, 16, 31)
    ramp = LinearSegmentedColormap.from_list("shelf", RAMP)
    t = np.arange(-m, m+1)
    axes(p, cam, z, draft)
    maximum = 95 if draft else 100
    cam.surface(p, t, t, z, ramp=ramp, limits=(0, maximum), stride=4, levels=[20, 40, 60, 80])
    photograph(p, image, draft)
    if draft:
        p.text(269, 15, "Mean absolute RGB difference", "condition", align="center")
    else:
        p.text(269, 15, r"Mean absolute RGB difference $D$", "condition", align="center")
        p.ax.imshow(np.linspace(0, maximum, 256)[None, :], extent=(215, 329, 31, 25),
                    cmap=ramp, vmin=0, vmax=maximum, interpolation="bilinear")
        for level in range(0, maximum+1, 20):
            x = 215+114*level/maximum
            p.line([(x, 25), (x, 31)], "white", .75)
            p.text(x, 39, str(level), "tick", align="center")
        p.ax.plot([227, 235, 243], [56]*3, "o-", color=p.colors["slate"], ms=2.5,
                  mfc=p.colors["white"], mew=.65, lw=1.5)
        p.text(249, 56, "Samples every 1 px", "annotation")
    if letters is None:
        letters = lettering(json.loads((HERE / "brief.json").read_text())["presentation"])
    for name, (dx, dy) in SHIFTS.items():
        color = p.spec["entities"][name]["color"]
        if dx*dy or not 0 < dx+dy <= m:
            raise ValueError("This pair compares the positive horizontal and vertical sections")
        steps = np.arange(dx+dy+1)
        i, j = (steps, 0) if dx else (0, steps)
        path = list(zip(*cam(i, j, z[m+j, m+i])))
        p.line(path, color, 2, path_effects=halo(p, 4), zorder=4)
        if not draft:
            p.ax.plot(*zip(*path[1:-1]), "o", color=p.colors[color], ms=2.5,
                      mfc=p.colors["white"], mew=.65, zorder=5)
        u, v = path[-1]
        # Projection foreshortens A. Keep the last one-pixel sample clear.
        tight = dx and not draft
        p.marker(u, v, name, "probe", 5.7 if tight else 7)
        p.ax.lines[-1].set_path_effects(halo(p, 1.7 if tight else 3))
        shift = "along" if dx else "across"
        if draft:
            label = f"{name}   {shift}   {z[m+dy, m+dx]:.2f}"
            p.text(u+14, v-6, label, "panel_label", color, path_effects=halo(p, 3))
        else:
            group(p, u+18, v-9,
                  [(f"{name}   {shift} rim", "condition", color),
                   (f"$D = {z[m+dy, m+dx]:.2f}$", "formula")],
                  meaning="callout", appearance=letters["callout"], color=color, align="left",
                  anchor=(u+(3.6 if dx else 5), v))
    p.ax.plot(*cam(0, 0), "o", ms=5 if draft else 4.2, color=p.colors["ink"],
              mec=p.colors["white"], mew=1 if draft else .8, zorder=6)
    return p
