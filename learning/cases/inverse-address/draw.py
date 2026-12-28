"""Draw three spatial transformer studies from adjacent synthetic data.

Run python3 -B draw.py. Coordinates in this file are PDF points from bottom left.
"""

import json
import re
from pathlib import Path
import shutil
import numpy as np
import matplotlib

matplotlib.use("Agg")
import paper

cfg = paper.apply()
from matplotlib import pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, FancyArrowPatch
from matplotlib.path import Path as Curve
from matplotlib.transforms import Affine2D

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "data.json").read_text())
U, V, gx, gy, theta = (np.array(data[k]) for k in ("U", "V", "gx", "gy", "theta"))
blue, green, gray = "#1365bd", "#38831e", "#525b65"
mark = "#c84212"
matplotlib.rcParams.update({"svg.hashsalt": "stn-study", "image.composite_image": False})
i = (13, 31)
X, Y = np.meshgrid(np.linspace(-1, 1, 51), np.linspace(1, -1, 51))
G = np.stack((X, Y), axis=-1)
Q = np.stack((gx, gy), axis=-1)


def check():
    """Check the full backward map, including interpolation at the padded edges."""
    assert U.shape == V.shape == (51, 51)
    assert np.allclose(G @ theta[:, :2].T + theta[:, 2], Q, atol=1e-10)
    x, y = 25 * (gx + 1), 25 * (1 - gy)
    col, row = np.floor(x).astype(int), np.floor(y).astype(int)
    v = np.zeros_like(V)
    for c in (col, col + 1):
        for r in (row, row + 1):
            valid = (c >= 0) & (c < 51) & (r >= 0) & (r < 51)
            weights = (1 - abs(c - x)) * (1 - abs(r - y))
            v[valid] += weights[valid] * U[r[valid], c[valid]]
    error = abs(v - V).max()
    assert error < 1.01e-5
    print("Bilinear maximum error", error, "target", G[i], "source", Q[i], "output", v[i])


def label(x, y, text, size=8.5, color="black", **kw):
    ax.text(
        x,
        y,
        text,
        fontsize=size,
        color=color,
        ha="center",
        va="center",
        linespacing=1.08,
        zorder=7,
        **kw,
    )


def line(points, ink="black", width=0.75, z=4):
    ax.plot(*np.asarray(points).T, color=ink, lw=width, solid_capstyle="butt", zorder=z)


def arrow(a, b, controls=None):
    opts = dict(
        arrowstyle="-|>,head_length=3.1,head_width=1.36",
        lw=0.78,
        mutation_scale=1,
        color="black",
        joinstyle="miter",
        zorder=5,
    )
    if controls:
        path = Curve([a, *controls, b], [1, 4, 4, 4])
        p = FancyArrowPatch(path=path, **opts)
    else:
        p = FancyArrowPatch(a, b, shrinkA=0, shrinkB=0, **opts)
    ax.add_patch(p)


def bounds(x, y, w, h, ink, radius=8):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle=f"round,pad=0,rounding_size={radius}",
            ec=ink,
            fc="none",
            lw=0.48,
            linestyle=(0, (1.55, 1.8)),
            zorder=3,
        )
    )


def polygon(points, fc, ec="#52565b"):
    ax.add_patch(Polygon(points, closed=True, fc=fc, ec=ec, lw=0.35, zorder=2))


def layer(x, y, w=10, h=28, d=3.25):
    polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], "#769be6")
    polygon([(x, y + h), (x + d, y + h + d), (x + w + d, y + h + d), (x + w, y + h)], "#96b1ef")
    polygon([(x + w, y), (x + w + d, y + d), (x + w + d, y + h + d), (x + w, y + h)], "#5b79b6")


def image_face(array, x, y, w, h, shear=0):
    # Each pixel has a 1/51 share of the face. Map normalized coordinates to
    # pixel centers, keeping row zero at the top even on the oblique surface.
    T = Affine2D.from_values(w, shear, 0, h, x, y)
    rgb = np.repeat((0.234 + 0.766 * array)[..., None], 3, axis=2)
    im = ax.imshow(
        rgb,
        extent=(0, 1, 0, 1),
        origin="upper",
        transform=T + ax.transData,
        interpolation="bilinear",
        aspect="auto",
        zorder=2.2,
    )
    outline = T.transform([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]])
    im.set_clip_path(Polygon(outline, transform=ax.transData))
    line(outline, "#45494c", 0.35, z=2.4)


def cube(x, sym, array, front=False):
    w, h, d, y = 49, 43, 14.4, 9
    polygon([(x, y + h), (x + d, y + h + d), (x + w + d, y + h + d), (x + w, y + h)], "#f2f2f2")
    polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], "#eee")
    polygon([(x + w, y), (x + w + d, y + d), (x + w + d, y + h + d), (x + w, y + h)], "#c6c9ce")
    if front:
        image_face(array, x, y, w, h)
        label(x + w / 2 + 5, y + h + d + 9, sym, 14)
    else:
        image_face(array, x + w, y, d, h, d)
        label(x + w / 2, y + h / 2, sym, 14)


def sampler(x, y, r=7.3):
    ax.add_patch(Circle((x, y), r, ec=gray, fc="#d2d2d2", lw=0.38, zorder=4))
    a = r / np.sqrt(2)
    for s in (1, -1):
        line([(x - a, y + s * a), (x + a, y - s * a)], gray, 0.35, 5)


def reference(front):
    cube(12, "$U$", U, front)
    cube(229, "$V$", V, front)
    bounds(81, 10, 141, 108, "black", 10)
    bounds(85, 56, 88.5, 44, blue)
    bounds(154.5, 65.5, 65, 23, green)
    bounds(177, 25, 40, 60, "#87909b")
    label(129, 108.5, "Localisation net", 8.8, blue)
    label(197, 102.5, "Grid\ngenerator", 8.8, green)
    layer(93.5, 61)
    layer(126.5, 61)
    arrow((106.75, 77), (126.4, 77))
    arrow((139.75, 77), (159.5, 77))
    label(164.5, 77, r"$\theta$", 15, blue)
    arrow((170, 77), (182, 77))
    label(199, 77, r"$\mathcal{T}_{\theta}(G)$", 12.5, green)
    arrow((197, 68), (197, 46.2))
    sampler(197, 38.5)
    label(197, 17.5, "Sampler", 8.5, gray)
    arrow((1.5, 38.5), (11.8, 38.5))
    arrow((75.4, 38.5), (98.5, 60.8), [(91, 43), (96, 51)])
    arrow((75.4, 38.5), (189.5, 38.5))
    arrow((204.5, 38.5), (228.8, 38.5))
    arrow((292.4, 38.5), (299, 38.5))


def ring(x, y, radius):
    for color, width in [("white", 2), (mark, 1.08)]:
        ax.add_patch(Circle((x, y), radius, fc="none", ec=color, lw=width, zorder=9))


def grid(center, points):
    # Equal scales. Sampling outside U remains visible beyond its square domain.
    coords = np.array(center) + 15 * points
    if points is Q:
        ax.add_patch(
            Rectangle(
                (center[0] - 15, center[1] - 15), 30, 30, fill=False, ec="#989fa5", lw=0.5, zorder=3
            )
        )
    indices = [1, 7, 13, 19, 25, 31, 37, 43, 49]
    for k in indices:
        line(coords[k, indices], green, 0.43)
        line(coords[indices, k], green, 0.43)
    ring(*coords[i], 1.6)


def trace():
    for x, symbol, array, point in [(5, "$U$", U, Q[i]), (239, "$V$", V, G[i])]:
        image_face(array, x, 5, 56, 56)
        label(x + 15, 69, symbol, 13)
        ring(*(np.array([x + 28, 33]) + 28 * 50 / 51 * point), 2.6)
    bounds(8, 81, 107, 37, blue)
    layer(28, 86, 9, 15, 2.5)
    layer(53, 86, 9, 15, 2.5)
    label(61.5, 110.7, "Localisation net", 8.5, blue)
    arrow((33, 61), (33, 85.8))
    arrow((39.5, 94), (53, 94))
    arrow((64.5, 94), (78, 94))
    label(94.5, 94, r"$\theta \in \mathbb{R}^6$", 10.5, blue)
    bounds(120, 61, 109, 57, green)
    label(143, 110.5, r"Fixed $G$", 8.5, green)
    label(200, 110.5, r"Reads in $U$", 8.5, green)
    grid((143, 83), G)
    grid((198, 83), Q)
    arrow((111, 94), (170.5, 99), [(124, 98), (156, 113)])
    label(170.5, 92, r"$\mathcal{T}_{\theta}$", 11.5, green)
    arrow((160, 83), (181, 83))
    arrow((198, 60.8), (198, 40.5))
    label(175, 50, "Locations", 8.5, green)
    sampler(198, 33)
    label(198, 15, "Bilinear sampler", 8.5, gray)
    arrow((61, 33), (190.5, 33))
    label(111, 42, r"Values from $U$", 8.5)
    arrow((205.5, 33), (238.8, 33))


def draw(name):
    global ax
    fig = plt.figure(figsize=(300 / 72, 122 / 72), dpi=288)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 300), ylim=(0, 122))
    ax.set_axis_off()
    if name == "three":
        trace()
    else:
        reference(name == "two")
    dest = ROOT / "options"
    dest.mkdir(parents=True, exist_ok=True)
    for ext, metadata in [("pdf", {"CreationDate": None}), ("svg", {"Date": None}), ("png", {})]:
        fig.savefig(dest / f"{name}.{ext}", dpi=288, metadata=metadata)
    # Matplotlib's transformed clip identifiers include process-specific IDs.
    svg = dest / f"{name}.svg"
    body = svg.read_text()
    for n, key in enumerate(re.findall(r'<clipPath id="([^"]+)">', body)):
        body = body.replace(key, f"{name}-clip-{n}")
    svg.write_text(body)
    plt.close(fig)


if __name__ == "__main__":
    check()
    for variant in ("one", "two", "three"):
        draw(variant)
    for suffix in ("pdf", "png"):
        file = f"figure.{suffix}"
        shutil.copyfile(ROOT / "options" / f"three.{suffix}", ROOT / file)
