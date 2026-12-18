"""Rebuild three alternative drawings of one hidden graph update."""
import json
from math import cos, pi, sin
from pathlib import Path
import re

import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import paper

style = paper.apply()
mpl.rcParams["svg.hashsalt"] = "neighborhood"
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Arc, FancyArrowPatch

base = Path(__file__).resolve().parent
opts = base / "options"
opts.mkdir(exist_ok=True)
preview = base / "previews"
preview.mkdir(exist_ok=True)
D = json.loads((base / "data.json").read_text())
C = style["colors"]
black, white, grid = C["ink"], C["paper"], C["grid"]
inks = [C[x] for x in ("primary", "auxiliary", "accent")]
heads = D["heads"]
W, H = 504, 244


def check():
    """Check each projected pair in the order actually used by the artwork."""
    all_out = []
    for h in heads:
        z = np.array(D["inputs"]) @ np.array(h["W"]).T
        scores = np.column_stack((np.tile(z[0], (6, 1)), z)) @ np.array(h["a"])
        e = np.maximum(scores, .2 * scores)
        alpha = np.exp(e) / np.exp(e).sum()
        total = alpha @ z
        out = np.where(total >= 0, total, np.expm1(total))
        for given, actual in zip(["z", "score", "alpha", "output"], [z, e, alpha, out]):
            np.testing.assert_allclose(h[given], actual)
        all_out.extend(out)
    np.testing.assert_allclose(D["concat"], all_out)


def start():
    global fig, ax
    fig = plt.figure(figsize=(W / 72, H / 72))
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, W), ylim=(H, 0))
    ax.axis("off")


def text(x, y, s, size=8.5, color=black, ha="center", **kw):
    ax.text(x, y, s, fontsize=size, ha=ha, va="center", color=color, zorder=6, **kw)


def link(x, y, X, Y, color=black, width=.7, z=1, **kw):
    ax.plot([x, X], [y, Y], color=color, lw=width, zorder=z, solid_capstyle="butt", **kw)


def arrow(x, y, X, Y):
    ax.add_patch(FancyArrowPatch((x, y), (X, Y), arrowstyle="-|>", mutation_scale=7.8,
                                 lw=.75, color=black, shrinkA=0, shrinkB=0, zorder=4))


def box(x, y, w, h, fill=white, edge=black, lw=.7):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor=edge, lw=lw, zorder=3))


def disk(x, y, n, fill=white, r=8.5):
    ax.add_patch(Circle((x, y), r, ec=black, fc=fill, lw=.7, zorder=4))
    text(x, y, str(n), 8.5, white if fill in (black, inks[0], inks[1]) else black)


def points(x, y, r):
    return [(x, y)] + [(x + r*cos(t), y + r*sin(t))
                       for t in np.arange(5)*2*pi/5 - pi/2]


def fmt(v):
    return f"{v:.2f}".replace("-", "−")


def cell(x, y, w, h, k, value):
    box(x, y, w, h, inks[k], white, .55)
    text(x+w/2, y+h/2, fmt(value), 8.5, white if k < 2 else black)


def one():
    """Read one pair at left, compare six weights across the three lanes."""
    start()
    text(78, 13, "Vertex 1 and its five neighbors")
    p = points(74, 72, 42)
    for j, (x, y) in enumerate(p[1:], 1):
        link(74, 72, x, y, black, 1.6 if j == 1 else .7)
    for j, (x, y) in enumerate(p):
        disk(x, y, j+1, black if not j else white)
    text(88, 29, r"$h_2$", 10.5, ha="left")
    text(85, 57, r"$h_1$", 10.5, ha="left")
    text(79, 132, r"Project in head $k$", 8.5)
    text(79, 148, r"$z_j^k=W^k h_j$", 11.5)
    text(79, 170, r"Pair 1 with each $j$, including 1")
    text(79, 188, r"$e_{1j}^k=\mathrm{LeakyReLU}_{0.2}\! \left((a^k)^\top [z_1^k\!\parallel\! z_j^k]\right)$", 10.5)
    text(79, 214, "Normalize six scores per head")
    text(79, 231, r"$\alpha_{1j}^k=\mathrm{softmax}_{j=1,\ldots,6}(e_{1j}^k)$", 10.5)
    text(256, 13, r"Sender $j$")
    text(396, 13, "Weighted sum, then ELU")
    text(475, 13, r"$h'_1$", 12)
    for j in range(6):
        disk(196+24*j, 31, j+1, black if j == 0 else white, 7)
    for k, head in enumerate(heads):
        y = 86 + 62*k
        text(171, y-26, "Head", 7.5)
        text(171, y-13, str(k+1), 9.5)
        link(184, y-36, 327, y-36, grid, .45, ls="--")
        link(184, y, 327, y)
        text(327, y-43, "0.5", 7.5, ha="right")
        for j, a in enumerate(head["alpha"]):
            x = 196+24*j
            box(x-8, y-72*a, 16, 72*a, inks[k], "none")
            if a == max(head["alpha"]):
                text(x, y-36*a, fmt(a), 7.5, white if k < 2 else black)
        arrow(332, y-18, 349, y-18)
        text(396, y-18, rf"$\mathrm{{ELU}}\left(\sum_j \alpha_{{1j}}^{k+1}z_j^{k+1}\right)$", 10.5)
        arrow(441, y-18, 455, y-18)
        for m, v in enumerate(head["output"]):
            cell(458, y-49 + 31*m, 34, 31, k, v)
    text(255, 230, r"Weight $\alpha_{1j}^k$", 8.5)
    text(475, 232, "Concatenate", 7.5)


def two():
    """Repeated fixed operand, aligned senders and one contiguous result."""
    start()
    text(15, 13, r"$z_j^k=W^k h_j$", 11, ha="left")
    arrow(80, 13, 108, 13)
    arrow(286, 13, 314, 13)
    text(198, 13, r"$e_{1j}^k=\mathrm{LeakyReLU}_{0.2}((a^k)^\top [z_1^k\parallel z_j^k])$", 11)
    text(406, 13, r"$\alpha_{1j}^k=\mathrm{softmax}_{j=1,\ldots,6}(e_{1j}^k)$", 11)
    text(27, 39, "Vertex")
    text(73, 39, "Fixed")
    text(108, 39, "Sender")
    for k in range(3):
        x = 162 + k*116
        text(x+47, 39, rf"Head {k+1}   $\sum_j \alpha_{{1j}}^{k+1}=1$", 9)
    for j in range(6):
        y = 60+j*20
        disk(27, y, j+1, black if j == 0 else white, 7.5)
        box(56, y-8, 34, 16, black, black)
        box(90, y-8, 35, 16, black if not j else white)
        text(73, y, r"$z_1^k$", 10.5, white)
        text(107, y, rf"$z_{j+1}^k$", 10.5, white if j==0 else black)
        if not j:
            link(90, y-8, 90, y+8, white, .6, z=5)
        link(125, y, 473, y, grid, .45, ls="--")
        for k, head in enumerate(heads):
            x = 162 + k*116
            a = head["alpha"][j]
            link(x+79, y-2, x+79, y+2, black, .4)
            box(x, y-5, 158*a, 10, inks[k], "none")
            if a == max(head["alpha"]):
                text(x+158*a-4, y, fmt(a), 7.5, white if k < 2 else black, ha="right")
    for k in range(3):
        x = 162 + k*116
        link(x, 51, x, 169)
        text(x+79, 174, "0.5", 7.5)
        arrow(x+46, 171, x+46, 179)
        text(x+46, 193, rf"$\mathrm{{ELU}}\left(\sum_j \alpha_{{1j}}^{k+1} z_j^{k+1}\right)$", 10.5)
        arrow(x+46, 206, x+46, 213)
        for m, v in enumerate(heads[k]["output"]):
            cell(x-12+58*m, 215, 58, 20, k, v)
    text(11, 187, "Each head weights its own", 8.5, ha="left")
    text(11, 199, r"projected features $z_j^k$.", 8.5, ha="left")
    text(136, 225, r"Concatenate into $h'_1$", 9.5, ha="right")


def three():
    """Show all coefficients in place. Keep locations fixed across heads."""
    start()
    text(15, 14, r"$z_j^k = W^k h_j$", 11, ha="left")
    arrow(80, 14, 108, 14)
    text(198, 14, r"$e_{1j}^k = \mathrm{LeakyReLU}_{0.2}((a^k)^\top [z_1^k \parallel z_j^k])$", 11)
    arrow(286, 14, 314, 14)
    text(406, 14, r"$\alpha_{1j}^k=\mathrm{softmax}_{j=1,\ldots,6}(e_{1j}^k)$", 11)
    for k, head in enumerate(heads):
        x, y = 91 + 161*k, 96
        c = inks[k]
        text(x-65, 40, f"Head {k+1}", 9, ha="left")
        p=points(x, y, 51)
        for j, (xx, yy) in enumerate(p[1:], 1):
            a = head["alpha"][j]
            link(x, y, xx, yy, c, a*18)
        ax.add_patch(Arc((x, y+11), 10.5, 19, theta1=0, theta2=360, color=c,
                         lw=head["alpha"][0]*18, zorder=2))
        for j, (xx, yy) in enumerate(p):
            disk(xx, yy, j+1, black if j == 0 else white)
        j = int(np.argmax(head["alpha"]))
        xx, yy = p[j]
        text((x+xx)/2 + [8,12,-12][k], (y+yy)/2 - [0,1,1][k],
             fmt(head["alpha"][j]), 8, ha="right" if k==2 else "left")
        text(x, 166, rf"$u^{k+1}=\mathrm{{ELU}}\left(\sum_{{j=1}}^6\alpha_{{1j}}^{k+1} z_j^{k+1}\right)$", 11)
        arrow(x, 183, x, 193)
        for m, v in enumerate(head["output"]):
            cell(x-80.5+80.5*m, 196, 80.5, 18, k, v)
    text(252, 231, r"$h'_1=[u^1\parallel u^2\parallel u^3]$", 11)
    text(13, 231, r"Weight $\alpha_{1j}^k$", 7.5, ha="left")
    for m, a in enumerate([.1, .5]):
        x=63+50*m
        link(x, 231, x+19, 231, black, a*18)
        text(x+23, 231, str(a), 7.5, ha="left")
    text(492, 231, "Each loop includes vertex 1 once.", 7.5, ha="right")


def save(name):
    for suffix in ("pdf", "svg", "png"):
        fig.savefig(opts / f"{name}.{suffix}", dpi=300)
    fig.savefig(preview / f"{name}.png", dpi=144)
    fig.savefig(preview / f"{name}-placed.png", dpi=96)
    data = (opts / f"{name}.pdf").read_bytes()
    print(name, set(re.findall(rb"/BaseFont /([^\s/]+)", data)))
    plt.close(fig)


if __name__ == "__main__":
    check()
    for design in (one, two, three):
        design()
        save(design.__name__)
