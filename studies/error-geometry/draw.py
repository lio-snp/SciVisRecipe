"""Compare two matched-length sensor errors in a specified covariance metric."""
import argparse
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from scripts.render import DESIGN, Page, configure, resolve
from matplotlib.patches import Circle, Ellipse
import numpy as np

# Columns are the long and short directions. Length and time units are mm and s.
BASIS = np.array([[3., 4.], [4., -3.]]) / 5
RADII = np.array([6., 2.])
FORECAST = np.array([4, 5, 5, 4, 5, 6, 7, 7, 6, 5, 5, 6])
READINGS = np.array([[4, 5, 6, 5, 6, 9, 8, 7, 6, 6, 8, 10],
                     [4, 4, 5, 4, 6, 10, 9, 7, 5, 4, 4, 3]])
TIMES = np.array([6, 12])
CASES = (("P", "anchor", "o"), ("Q", "focal", "D"))


def values():
    errors = (READINGS - FORECAST)[:, TIMES - 1]
    return errors, np.linalg.norm((errors @ BASIS) / RADII, axis=1)


def page_for(context):
    recipe = dict(id="error-geometry", profile="theory" if context else "motivation",
                  layout="equation_map" if context else "field_links")
    spec = resolve(DESIGN, recipe, publication="single" if context else "double")
    return Page(156 if context else 267, spec)


def plane(page, x, y, scale, context):
    def at(e):
        return x + scale * e[0], y - scale * e[1]

    c = page.colors
    angle = -np.degrees(np.arctan2(*BASIS[::-1, 0]))
    page.ax.add_patch(Ellipse((x, y), *(2 * scale * RADII), angle=angle,
                             fc=c["jade"] + "36", ec=c["anchor"], lw=1.15))
    if not context:
        page.ax.add_patch(Circle((x, y), 4 * scale, fc="none", ec=c["slate"],
                                 lw=.85, ls=(0, (3, 2))))
    for j in range(2):
        direction = BASIS[:, j]
        page.line([at(-direction * RADII[j]), at(direction * RADII[j])],
                  "anchor", .75, ls=(0, (1, 2)))
        axis = np.eye(2)[j]
        page.connector(at(-5.5 * axis), at((6.0 if context else 5.5) * axis), "axis", "slate", .55)
        for v in [-5, 5]:
            px, py = at(v * axis)
            page.line([(px - 2*j, py - 2*(1-j)), (px + 2*j, py + 2*(1-j))], "slate", .6)
            page.text(px - j*5, py + 8*(1-j), f"${v}$", "tick", "ink", "right" if j else "center")
    page.text(x - 4, y - 13, "0", "tick", "ink", "right")
    page.text(x + 5.5*scale, y - 9, r"$e_{6}$", "formula", align="right")
    page.text(x - 7, y - 5.5*scale - (8 if context else 2), r"$e_{12}$", "formula", align="right")
    for i, (name, color, mark) in enumerate(CASES):
        e = values()[0][i]
        px, py = at(e)
        page.line([(x, y), (px, py)], color, 1.35)
        page.ax.plot(px, py, mark, mfc=c["white" if i else color], mec=c[color], mew=1.35,
                     ms=6, zorder=6)
        page.text(px - (14 if context else 8) if not i else px + 7, py - (13 if context and not i else 6), name, "condition", color,
                  "right" if not i else "left")
        if not context:
            page.connector((px+4, py), (271, 12 + 123*i), "correspondence", color, .75,
                           via=[(230, py), (260, 12 + 123*i)])
    page.ax.plot(x, y, "o", ms=2.7, color=c["ink"], zorder=7)


def local():
    p = page_for(True)
    plane(p, 65, 73, 10, True)
    p.text(65, 141, "Signed errors (mm)", "axis_label", align="center")
    p.text(133, 14, "Principal directions", "condition")
    p.text(133, 33, r"$u=(3,4)/5$", "formula", "anchor")
    p.text(133, 50, r"$v=(4,-3)/5$", "formula", "focal")
    p.text(133, 71, r"$d\leq1$    Semiaxes 6, 2 mm", "object")
    p.text(133, 94, r"$d^2=\frac{(u^\top e)^2}{6^2}+\frac{(v^\top e)^2}{2^2}$", "formula")
    p.text(133, 120, r"$P=5u$     $d_P=5/6$", "formula", "anchor")
    p.text(133, 139, r"$Q=5v$     $d_Q=5/2$", "formula", "focal")
    return p


def trace(p, i):
    name, color, mark = CASES[i]
    top = 12 + 123*i
    errors, scores = values()
    a, b = errors[i]

    def xy(t, v):
        return 284 + (t-1)*17, top + 84 - (v-2)*6

    p.ax.plot(276, top, mark, ms=5, mfc=p.colors["white" if i else color],
              mec=p.colors[color], mew=1.2)
    p.text(286, top, rf"{name}    $e=({a},{b})$ mm", "condition", color)
    decision = "inside" if scores[i] <= 1 else "outside"
    p.text(492, top, rf"$d={np.linalg.norm(errors[i]):g}/{RADII[i]:g}$   {decision}",
           "condition", color, "right")
    for v in (3, 6, 9):
        p.line([xy(1, v), xy(12, v)], "grid", .52)
        p.text(277, xy(1, v)[1], str(v), "tick", "slate", "right")
    for t in [1, 6, 12]:
        p.text(xy(t, 0)[0], top+95, str(t), "tick", "slate", "center")
    for t, delta in zip(TIMES, errors[i]):
        px, y = xy(t, READINGS[i, t-1])
        base = xy(t, FORECAST[t-1])
        p.line([base, (px, y)], color, 3.5, alpha=.38)
        p.ax.plot(*base, "o", mec=p.colors["slate"], mfc="white", ms=3.7, mew=.8, zorder=5)
        p.ax.plot(px, y, mark, mec=p.colors[color], mfc=p.colors["white" if i else color],
                  ms=4.7, mew=1.2, zorder=6)
        p.text(px if t == 6 else px+6, y-10 if t == 6 else (base[1]+y)/2, f"${delta:+}$", "formula", color, "center" if t == 6 else "left")
    for seq, ink, dash in [(FORECAST, "slate", (0, (3, 2))), (READINGS[i], color, "-")]:
        p.line([xy(t, v) for t, v in enumerate(seq, 1)], ink, 1 if ink == "slate" else 1.45, ls=dash)
    p.text(420, top+95, "Time (s)", "axis_label", align="center")


def full():
    p = page_for(False)
    plane(p, 122, 118, 19, False)
    p.text(8, 12, "Error (mm)", "axis_label")
    p.line([(9,224), (24,224)], "slate", .85, ls=(0,(3,2)))
    p.line([(172,224), (187,224)], "anchor", 1.15)
    p.text(29, 224, r"Disk    $\|e\|_2\leq 4$ mm", "legend", "slate")
    p.text(238, 224, r"Ellipse    $d\leq 1$", "legend", "anchor", "right")
    p.text(9, 248, r"$d^2=\left(\frac{u^\top e}{6}\right)^2+\left(\frac{v^\top e}{2}\right)^2$", "formula")
    p.text(144, 241, r"$u=(3,4)/5$", "formula", "anchor")
    p.text(144, 255, r"$v=(4,-3)/5$", "formula", "focal")
    for i in range(2):
        trace(p, i)
    p.line([(272, 245), (288, 245)], "ink", 1.45)
    p.text(292, 245, "Observed (mm)", "legend")
    p.line([(356, 245), (372, 245)], "slate", 1, ls=(0, (3, 2)))
    p.text(376, 245, "Forecast", "legend")
    p.text(492, 245, r"$e_t=y_t-\hat y_t$", "formula", align="right")
    p.text(271, 259, "Synthetic sensor traces", "source", "slate")
    return p


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    dest = parser.parse_args().out
    configure()
    for name, draw in [("context", local), ("full", full)]:
        (dest / name).mkdir(parents=True, exist_ok=True)
        draw().save(dest / name)
