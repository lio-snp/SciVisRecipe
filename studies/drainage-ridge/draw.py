"""Render a dimensionless gradient flow at single and double column widths."""
import argparse
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from scripts.render import DESIGN, Page, configure, resolve  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from matplotlib.patheffects import withStroke  # noqa: E402

# The release at x = 0 moves along the divider toward the saddle.
START = {"A": -0.2, "R": 0., "B": 0.2}
IDS = {
    "A": {"shape": "circle", "color": "anchor"},
    "R": {"shape": "square", "color": "ink"},
    "B": {"shape": "diamond", "color": "focal"},
}
LEVELS = np.linspace(0, 3, 13)
RAMP = LinearSegmentedColormap.from_list("potential", ["#fdfcf6", "#dce7ea", "#a9c2ce"])


def potential(x, y):
    return (x*x - 1)**2 + y*y


def velocity(x, y):
    return 4*x*(1-x*x), -2*y


def state(name, t):
    """Closed form for y(0) = 1, including x(0) = 0 without a division by zero."""
    a = START[name]
    return a / np.sqrt(a*a + (1-a*a)*np.exp(-8*t)), np.exp(-2*t)


def check():
    t = np.linspace(0, 4, 1001)
    for name, x0 in START.items():
        x, y = state(name, t)
        assert (x[0], y[0]) == (x0, 1.)
        np.testing.assert_allclose((x[-1], y[-1]), (np.sign(x0), 0), atol=0.00034)
        h = 1e-5
        derivative = (np.array(state(name, t+h)) - np.array(state(name, t-h))) / (2*h)
        np.testing.assert_allclose(derivative, velocity(x, y), atol=1e-8)
        assert np.all(np.diff(potential(x, y)) < 0)
    np.testing.assert_array_equal(potential(*state("A", t)), potential(*state("B", t)))
    assert np.all(state("R", t)[0] == 0)


def page(height, placement):
    recipe = dict(id="drainage-ridge", profile="diagnostic", layout="field_links")
    spec = resolve(DESIGN, recipe, publication=placement, typography="serif",
                   palette="orchard", identities=IDS)
    spec["states"] = {**spec["states"], "release": dict(face="white", edge_pt=1.1),
                      "sample": dict(face="entity", edge_pt=0.7)}
    return Page(height, spec)


def potential_key(p, left, y, width):
    for level in LEVELS[:-1]:
        color = RAMP((level + 0.125)/3)
        p.ax.add_patch(Rectangle((left + width*level/3, y-3), width/12, 6,
                                 facecolor=color, edgecolor="none"))
    p.text(left-6, y, r"$V$", "symbol", align="right")
    for v in range(4):
        x = left + width*v/3
        p.line([(x, y-3), (x, y+3)], "slate", 0.45)
        p.text(x, y+8, str(v), "tick", align="center")


def field(p, *, mid, bottom, scale, xmax, ymin, ymax, xticks, yticks, local):
    # The map uses the same points per unit on both axes, preserving directions.
    def xy(x, y):
        return mid+x*scale, bottom-y*scale

    x = np.linspace(-xmax, xmax, 241)
    y = np.linspace(ymin, ymax, 151)
    values = potential(*np.meshgrid(x, y))
    assert values.max() <= LEVELS[-1]
    grid = xy(x, y)
    p.ax.contourf(*grid, values, levels=LEVELS, cmap=RAMP, zorder=0)
    p.ax.contour(*grid, values, levels=LEVELS[1:-1], colors="#99b1bd", linewidths=.38,
                 zorder=1)
    left, top = xy(-xmax, ymax)
    right, foot = xy(xmax, ymin)
    p.line([(left, top), (left, foot), (right, foot)], "ink", 0.65)
    for tick in xticks:
        px = xy(tick, 0)[0]
        p.line([(px, foot), (px, foot+2)], "ink", 0.55)
        p.text(px, foot+9, f"${tick:g}$", "tick", align="center")
    p.text(right+6, foot, "$x$", "axis_label")
    for tick in yticks:
        py = xy(0, tick)[1]
        p.line([(left, py), (left-2, py)], "ink", 0.55)
        p.text(left-5, py, f"${tick:g}$", "tick", align="right")
    p.text(left-7, top+2, "$y$", "axis_label", align="center")
    # Short vectors encode direction only. Omit those near the paths and labels.
    dense = np.linspace(0, 4, 500)
    xs, ys = xy(*state("B", dense))
    arrows = []
    for dx in np.arange(14, xmax*scale-4, 17):
        for py in np.arange(top+9, foot-7, 17):
            if np.min(np.hypot(xs-mid-dx, ys-py)) < 12:
                continue
            if (local and py < top+38) or (dx < 56 and py < top+25):
                continue
            if not local and py > bottom+7 and (dx < 23 or abs(dx-scale) < 23):
                continue
            for sign in (-1, 1):
                u, v = velocity(sign*dx/scale, (bottom-py)/scale)
                arrows.append((mid+sign*dx, py, u, -v))
    px, py, u, v = np.array(arrows).T
    lengths = np.hypot(u, v)
    p.ax.quiver(px, py, u/lengths, v/lengths, color="#6f8993", angles="xy",
                scale_units="xy", scale=1/8.5, width=.62, units="xy",
                headwidth=4.7, headlength=5.5, pivot="middle", zorder=2)
    return xy


def trace(p, xy, name, duration, sample_time):
    color = IDS[name]["color"]
    t = np.linspace(0, duration, 401)
    x, y = xy(*state(name, t))
    p.line(zip(x, y), "white", 3.5, zorder=3)
    p.line(zip(x, y), color, 1.65, zorder=4)
    if duration > 1:
        p.connector(xy(*state(name, .205)), xy(*state(name, .245)), "vector",
                    color=color, width=1.5)
    a, b = xy(*state(name, 0))
    p.marker(a, b, name, "release", 5)
    p.text(a, b-10, name, "object", color, "center", path_effects=[
        withStroke(linewidth=2, foreground="#d5e3e8")])
    p.marker(*xy(*state(name, sample_time)), name, "sample", 4.6)


def context():
    p = page(183, "single")
    p.text(20, 10, r"$V=(x^2-1)^2+y^2$", "formula")
    potential_key(p, 151, 8, 83)
    xy = field(p, mid=127, bottom=174, scale=125, xmax=.84, ymin=.28, ymax=1.2,
               xticks=(-.8, -.4, -.2, 0, .2, .4, .8), yticks=(.5, 1), local=True)
    for name in ("A", "B"):
        trace(p, xy, name, .4, .4)
        x0 = START[name]
        x, y = xy(x0, 1)
        dx = velocity(x0, 1)[0]
        p.connector((x+np.sign(dx)*4, y), (x+dx*45, y), "vector",
                    color=IDS[name]["color"], width=1)
        p.text(x+np.sign(dx)*44, y-10, rf"$\dot x_0={dx:+.3f}$", "symbol",
               IDS[name]["color"], "center", path_effects=[
                   withStroke(linewidth=2, foreground="#d5e3e8")])
    energy = potential(*state("A", 0))
    p.text(127, 160, rf"$V_A(0)=V_B(0)={energy:.4f}$", "formula", align="center")
    p.text(127, 175, r"Open at $t=0$   ·   Filled at $t=0.4$   ·   $\dot x=4x(1-x^2)$", "legend",
           align="center")
    return p


def readouts(p):
    left, right = 355, 478
    width = right-left
    mid = (left+right)/2
    times = np.linspace(0, 1, 201)
    tx = left+times*width
    selected = int(np.flatnonzero(times == .5)[0])
    p.text(left, 12, r"$\dot x=4x(1-x^2)$", "formula")
    p.text(right, 12, r"$\dot y=-2y$", "formula", align="right")
    p.line([(mid, 27), (mid, 203)], "slate", 0.65, ls=(0, (2.5, 2)))
    for is_energy in (False, True):
        ybase = 201 if is_energy else 64
        scale = 34
        lo = 0 if is_energy else -1
        hi = 2 if is_energy else 1
        top, bottom = ybase - scale*hi, ybase - scale*lo
        p.text(left-13, top-3, "$V(t)$" if is_energy else "$x(t)$", "object",
               align="right")
        p.line([(left, top-3), (left, bottom+3)], "ink", .65)
        for v in range(lo, hi+1):
            y = ybase-v*scale
            p.text(left-5, y, f"${v}$", "tick", align="right")
            p.line([(left, y), (right, y)], "grid", .45)
        for name in START:
            x, y = state(name, times)
            if is_energy and name == "B":
                continue  # Symmetry gives the two releases one shared energy trace.
            values = potential(x, y) if is_energy else x
            yy = ybase - scale*values
            color = "ink" if is_energy else IDS[name]["color"]
            line = (0, (3, 2)) if name == "R" else "-"
            p.line(zip(tx, yy), color, 1.3, ls=line)
            if is_energy and name == "A":
                p.ax.plot(mid, yy[selected], "h", color=p.colors["ink"], ms=5, zorder=5)
                p.text(right+5, yy[-1], "A, B", "object", color)
            else:
                p.marker(mid, yy[selected], name, "sample", 4.6)
                p.text(right+5, yy[-1], name, "object", color)
            if is_energy:
                p.text(mid+4, yy[selected]-10, f"${values[selected]:.3f}$", "symbol", color)
            elif name != "R":
                p.text(mid+4, yy[selected]+np.sign(values[selected])*10,
                       f"${values[selected]:+.3f}$", "symbol", color)
    p.text(mid+9, 117, r"$V_A(t)=V_B(t)$", "formula")
    for t in (0, .5, 1):
        p.text(left+width*t, 211, f"${t:g}$", "tick", align="center")
    p.text(right+9, 211, "$t$", "axis_label")


def full():
    p = page(235, "double")
    p.text(22, 12, r"$V=(x^2-1)^2+y^2$", "formula")
    p.text(104, 12, rf"$x_0=0,\,\pm{START['B']:g}$  ·  $y_0=1$", "condition")
    potential_key(p, 210, 8, 105)
    xy = field(p, mid=170, bottom=161, scale=106, xmax=1.4, ymin=-.4, ymax=1.3,
               xticks=(-1, -.5, 0, .5, 1), yticks=(0, .5, 1), local=False)
    p.line([xy(0, 1), xy(0, -.4)], "slate", .75, ls=(0, (2.5, 2)))
    for name, x0 in START.items():
        trace(p, xy, name, 4, .5)
        x, y = xy(np.sign(x0), 0)
        p.ax.plot(x, y, "P", ms=6.7, mfc=p.colors["ink"], mec="white", mew=.5, zorder=7)
        p.text(x, y+14, "saddle" if name == "R" else "minimum", "object", align="center",
               path_effects=[withStroke(linewidth=2.5, foreground=p.colors["paper"])])
    p.text(22, 227, "Open at release    ·    Filled at $t=0.5$    ·    Crosses at rest    ·    Arrows show direction",
           "legend")
    readouts(p)
    p.text(355, 227, "Analytic gradient flow   ·   Dimensionless", "source")
    return p


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    configure()
    check()
    for name, draw in (("context", context), ("full", full)):
        folder = args.out / name
        folder.mkdir(exist_ok=True, parents=True)
        draw().save(folder)


if __name__ == "__main__":
    main()
