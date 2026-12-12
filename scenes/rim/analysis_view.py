"""Coordinate audit of the same patch, sized independently for one column."""
from scripts.render import DESIGN, Page, resolve
from sample import IDS, LIMIT, RAMP, SHIFTS, field, photo

import numpy as np
from matplotlib import patheffects
from matplotlib.colors import LinearSegmentedColormap


def draw():
    values = field(photo())
    spec = resolve(DESIGN, dict(id="rim", profile="diagnostic", layout="field_links"),
                   publication="single", typography="serif", palette="tide", identities=IDS)
    spec["states"] = {**spec["states"], "probe": dict(face="entity", edge_pt=0.7)}
    p = Page(162, spec)
    mid, unit, top, origin, width = 66, 3.8, 21, 152, 88
    base = top+24*unit
    zero = top+12*unit
    offsets = np.arange(-LIMIT, LIMIT+1)
    xs, ys = mid+unit*offsets, zero+unit*offsets
    ramp = LinearSegmentedColormap.from_list("cost", RAMP)
    p.ax.pcolormesh(xs, ys, values, shading="gouraud", rasterized=True,
                    cmap=ramp, vmin=0, vmax=100, zorder=0)
    p.ax.contour(xs, ys, values, levels=[20, 40, 60, 80], colors="white", linewidths=.45)
    p.ax.imshow(np.linspace(0, 100, 256)[None, :], cmap=ramp, vmin=0, vmax=100,
                extent=[70, 183, 152, 146], aspect="auto", interpolation="nearest")
    p.text(48, 149, "$D$", "axis_label", align="center")
    for value in (0, 50, 100):
        x = 70+1.13*value
        p.line([(x, 146), (x, 152)], "slate", .5)
        p.text(x, 157, str(value), "tick", align="center")
    p.text(mid, 9, r"$D(\Delta x,\Delta y)$", "formula", align="center")
    p.text(origin+width/2, 9, "Sections through zero", "object", align="center")
    for t in [-12, 0, 12]:
        p.text(mid+unit*t, base+9, f"${t}$", "tick", align="center")
        p.text(xs[0]-3, zero+unit*t, f"${t}$", "tick", align="right")
    p.text(mid, base+21, r"$\Delta x$ (px)", "axis_label", align="center")
    p.text(7, zero, r"$\Delta y$ (px)", "axis_label", align="center", rotation=90)
    p.line([(origin, top), (origin, base), (origin+width, base)], width=.55)
    for tick in (0, 50, 100):
        yp = base-tick*(base-top)/100
        p.text(origin-4, yp, str(tick), "tick", align="right")
        if tick:
            p.line([(origin, yp), (origin+width, yp)], "grid", .5)
    p.text(origin-23, zero, r"$D$ (RGB units)", "axis_label", align="center", rotation=90)
    for t in (0, 4, 8, 12):
        p.text(origin+width*t/12, base+9, str(t), "tick", align="center")
    p.text(origin+width/2, base+21, "Positive shift (px)", "axis_label", align="center")
    for key, (dx, dy) in SHIFTS.items():
        color = IDS[key]["color"]
        axis = values[LIMIT, LIMIT:] if dx else values[LIMIT:, LIMIT]
        sx, sy = origin+np.arange(13)*width/12, base-axis*(base-top)/100
        end = (mid+dx*unit, zero+dy*unit)
        p.line([(mid, zero), end], "white", 2.3)
        p.line([(mid, zero), end], color, 1)
        p.marker(*end, key, "probe", 4)
        label = p.text(end[0]+(0 if dx else 10), end[1]-(8 if dx else 0), key,
                       "panel_label", color, align="center")
        label.set_path_effects([patheffects.withStroke(linewidth=1.6, foreground="white")])
        p.line(list(zip(sx, sy)), color, 1.15, ls="-" if dx else "--")
        step = dx+dy
        p.marker(sx[step], sy[step], key, "probe", 4)
        p.text(sx[step]-4, sy[step]-9, f"{key}  {axis[step]:.2f}", "object", color, align="right")
    p.ax.plot(mid, zero, "o", ms=3, color=p.colors["ink"], zorder=7)
    return p
