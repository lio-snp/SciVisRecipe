"""Three synthetic channel scaling views. Run beside data.json and the paper adapter."""

import paper
import json
from pathlib import Path
import numpy as np
from matplotlib.figure import Figure
from matplotlib.patches import Polygon, Rectangle, FancyArrowPatch, Circle

paper.apply()
Path("options").mkdir(exist_ok=True)
d = json.load(open("data.json"))
u = np.array(d["U"])
z = u.mean(axis=(1, 2))
s = 1 / (1 + np.exp(-np.array(d["W2"]) @ np.maximum(np.array(d["W1"]) @ z, 0)))
v = u * s[:, None, None]
assert np.allclose(v, d["Y"], atol=1e-6)


def text(x, y, label, sz=9, col="black"):
    ax.text(x, y, label, ha="center", va="center", fontsize=sz, color=col)


def arrow(x, y, a, b):
    ax.add_patch(
        FancyArrowPatch(
            (x, y),
            (a, b),
            arrowstyle="-|>",
            mutation_scale=6,
            color="black",
            lw=0.68,
            shrinkA=0,
            shrinkB=0,
        )
    )


def shape(points, color):
    ax.add_patch(Polygon(points, closed=True, fc=color, ec="black", lw=0.64))


def block(x, name, colors, first=False):
    w = 30
    for i, c in enumerate(colors):
        a = x + i * w / len(colors)
        b = x + (i + 1) * w / len(colors)
        shape([(a, 15), (b, 15), (b, 53), (a, 53)], c)
        shape([(a, 53), (b, 53), (b + 14, 67), (a + 14, 67)], c)
    shape([(x + w, 15), (x + w + 14, 29), (x + w + 14, 67), (x + w, 53)], colors[-1])
    text(x + 25, 76, name, 10)
    if n == 0:
        q = "'" if first else ""
        text(x + 15, 8, "$C" + q + "$")
        text(x + 42, 15, "$W" + q + "$")
        (
            text(x + 22, 40, "$H" + q + "$")
            if first or x == 103
            else text(x + 49, 53, "$H$")
        )


def vector(x, colors):
    for i, c in enumerate(colors):
        ax.add_patch(Rectangle((x + 7 * i, 70), 7, 7, fc=c, ec="black", lw=0.55))
    text(x + 14, 63, r"$1\!\times\!1\!\times\!C$", 7)


for n, name in enumerate(("one", "two", "three")):
    fig = Figure(figsize=(420.2 / 72, 87.4 / 72), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 420.2), ylim=(0, 87.4))
    ax.axis("off")
    if n == 0:
        colors = ["#e8550a", "#f88e6d", "#cc1878", "#ffbc49"]
        arrow(1, 37, 16, 37)
        block(19, "$X$", ["white"], True)
        arrow(67, 37, 100, 37)
        text(83, 46, "$F_{tr}$")
        block(103, "$U$", ["white"])
        arrow(154, 37, 338, 37)
        arrow(154, 50, 192, 73)
        text(164, 73, "$F_{sq}(\u00b7)$")
        vector(196, ["white"] * 4)
        arrow(229, 73, 264, 73)
        text(247, 82, r"$F_{ex}(\cdot,W)$", 8)
        vector(268, colors)
        arrow(300, 72, 338, 46)
        text(292, 46, r"$F_{scale}(\cdot,\cdot)$")
        block(343, r"$\widetilde X$", colors)
        arrow(399, 37, 418, 37)
    elif n == 1:
        text(10, 34, "$X$", 11)
        arrow(22, 34, 62, 34)
        text(41, 44, "$F_{tr}$")
        colors = ["white", "#8ebce9", "white", "white"]
        block(68, "$U$", colors)
        ax.plot(128, 34, "ko", ms=2.4)
        arrow(114, 34, 302, 34)
        ax.plot([128, 128], [34, 69], "k", lw=0.67)
        arrow(128, 69, 144, 69)
        text(180, 69, "Spatial mean")
        arrow(213, 69, 241, 69)
        text(227, 78, "$z$")
        text(309, 69, r"$s=\sigma(W_2\,\mathrm{ReLU}(W_1 z))$", 10)
        arrow(311, 59, 311, 43)
        text(323, 51, "$s_c$", 10, "#1B76D2")
        text(203, 24, "$U_{cij}$", 10)
        ax.add_patch(Circle((311, 34), 8, fc="white", ec="black", lw=0.7))
        text(311, 34, r"$\times$", 12)
        arrow(319, 34, 354, 34)
        block(360, r"$\widetilde X$", colors)
    else:
        text(8, 27, "$X$", 11)
        arrow(17, 27, 42, 27)
        text(29, 38, "$F_{tr}$")
        text(51, 27, "$U$", 11)
        arrow(62, 27, 106, 27)
        ax.plot(81, 27, "ko", ms=2)
        ax.plot([81, 81], [27, 70], "k", lw=0.65)
        arrow(81, 70, 101, 70)
        text(150, 70, "All channel means")
        arrow(199, 70, 222, 70)
        text(279, 70, r"$s=\sigma(W_2\,\mathrm{ReLU}(W_1 z))$", 10)
        text(210, 79, "$z$")
        arrow(278, 59, 278, 35)
        ax.add_patch(Circle((278, 27), 8, fc="white", ec="black", lw=0.7))
        text(278, 27, r"$\times$", 12)
        text(298, 48, "$s_2$", 10, "#1B76D2")
        arrow(179, 27, 269, 27)
        arrow(287, 27, 337, 27)
        for x, img, title in [(116, u[1], "$U_2$"), (347, v[1], r"$\widetilde X_2$")]:
            ax.imshow(
                img,
                extent=(x, x + 54, 9, 45),
                vmin=0,
                vmax=3,
                cmap="Blues",
                interpolation="nearest",
            )
            ax.add_patch(Rectangle((x, 9), 54, 36, ec="black", fill=False, lw=0.6))
            text(x + 27, 52, title)
    for ext in ["png", "pdf", "svg"]:
        fig.savefig(Path("options") / (name + "." + ext))
