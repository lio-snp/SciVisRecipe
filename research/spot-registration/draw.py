"""Register synthetic light spots against a common target using the chosen detector axes."""
import argparse
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from scripts.render import DESIGN, Page, configure, resolve
from matplotlib.patches import Ellipse, Rectangle
import numpy as np

AXES = np.array([3., np.sqrt(3)])
# Pixel indices count down from the top left. The target is at the center of the crop.
CENTERS = {"B": (3, 6), "A": (6, 7)}


def frame(row, col):
    kernel = np.array([1, 4, 6, 4, 1])
    counts = np.zeros((11, 11), dtype=int)
    counts[row-2:row+3, col-2:col+3] = np.outer(kernel, kernel)
    return counts


def measure(counts):
    rows, cols = np.indices(counts.shape)
    e = np.array([np.average(cols - 5, weights=counts), np.average(5 - rows, weights=counts)])
    return e, sum((e / AXES) ** 2)


def draw():
    spec = resolve(DESIGN, dict(id="spot-registration", profile="diagnostic", layout="field_links"),
                   publication="single", typography="scientific")
    p = Page(195, spec)
    c = p.colors
    x, y, step = 81, 76, 20
    p.ax.add_patch(Ellipse((x, y), *(2*step*AXES), fc=c["jade"]+"35", ec=c["anchor"], lw=1.1))
    p.connector((9, y), (154, y), "axis", "slate", .65)
    p.connector((x, 134), (x, 14), "axis", "slate", .65)
    p.text(159, 62, r"$\Delta x$", "formula", align="right")
    p.text(73, 13, r"$\Delta y$", "formula", align="right")
    p.text(9, 13, "Offset (px)", "axis_label")
    for s in (-1, 1):
        for v in [1, 2, 3]:
            px = x + step*v*s
            p.line([(px, y-1.8), (px, y+1.8)], "ink", .6)
            p.text(px + (6*s if v==3 else 0), y+(12 if v==3 else 8), f"${s*v}$", "tick", align="center")
        for v in [1, 2]:
            py = y - step*v*s
            p.line([(x-1.8, py), (x+1.8, py)], "ink", .6)
            p.text(x-5, py, f"${s*v}$", "tick", align="right")
    p.ax.plot(x, y, "+", ms=7, mew=1.4, color=c["ink"], zorder=5)
    p.text(182, 10, "Spot and target", "axis_label")
    for i, (case, rc) in enumerate(CENTERS.items()):
        counts = frame(*rc)
        (dx, dy), score = measure(counts)
        ink, shape = ("anchor", "o") if score <= 1 else ("focal", "D")
        px, py = x + step*dx, y - step*dy
        cx, cy = 213, 44 + 66*i
        p.ax.add_patch(Rectangle((cx-27.5, cy-27.5), 55, 55, lw=0, fc=".10"))
        for (r, col), count in np.ndenumerate(counts):
            if not count:
                continue
            shade = .10 + .89*count/counts.max()
            p.ax.add_patch(Rectangle((cx+(col-5.5)*5, cy+(r-5.5)*5), 5, 5, lw=0,
                                     fc=(shade, shade, shade), antialiased=False))
        p.ax.plot(cx, cy, "+", ms=6, color="white", mew=1.1, zorder=6)
        p.ax.plot(cx+dx*5, cy-dy*5, shape, ms=7.6, mfc="none", mec=c[ink], mew=1.25, zorder=7)
        p.connector((px+4, py), (181, cy), "correspondence", ink, .75, via=[(152, py)])
        p.ax.plot(px, py, shape, ms=4, mfc="white",
                  mec=c[ink], mew=1.1, zorder=6)
        p.text(px, py-9 if dy>0 else py+17, case, "condition", ink, "center")
        p.text(190, cy-19, case, "object", "white")
        result = "inside" if score <= 1 else "outside"
        p.text(10 + i*124, 184, rf"{case}   $({dx:g},{dy:g})$    $s={round(score*9)}/9$   {result}",
               "legend", ink)
    p.text(10, 151, r"$s=(\Delta x^2+3\Delta y^2)/9\leq1$", "formula")
    p.text(241, 151, "Synthetic · 11 × 11 px", "source", "slate", "right")
    p.text(10, 166, "Offset from target (+) to intensity centroid", "annotation")
    return p


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE)
    dest = parser.parse_args().out
    dest.mkdir(parents=True, exist_ok=True)
    configure()
    draw().save(dest)
