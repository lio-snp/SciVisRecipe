"""Membership for one corner of a complete synthetic feature tensor."""

from pathlib import Path
import json
import paper

cfg = paper.apply()
from matplotlib.patches import Polygon, Rectangle
import matplotlib.pyplot as plt

out = Path("options")
out.mkdir(exist_ok=True)
data = json.loads(Path("data.json").read_text())
nx, ny, nz = data["N"], data["C"], data["H"] * data["W"]
assert data["at_nchw"] == [0] * 4
rules = {
    "Batch Norm": (nx, 1),
    "Layer Norm": (1, ny),
    "Instance Norm": (1, 1),
    "Group Norm": (1, data["channels_per_group"]),
}
order = list(rules)
blue = "#0375B9"


def tensor(ax, x0, a, b, target):
    def pos(x, y, z):
        return (
            x0 + 32 * x / nx - 28 * y / ny,
            11 + 13 * x / nx + 16 * y / ny + 42 * z / nz,
        )

    def face(x, y, z, u, v):
        xy = [
            pos(
                x + i * u[0] + j * v[0],
                y + i * u[1] + j * v[1],
                z + i * u[2] + j * v[2],
            )
            for i, j in [(0, 0), (1, 0), (1, 1), (0, 1)]
        ]
        ax.add_patch(
            Polygon(
                xy,
                facecolor=blue if x < a and y < b else "#e7e7e7",
                edgecolor="black",
                lw=0.32,
            )
        )

    dx, dy, dz = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    for x in range(nx):
        for y in range(ny):
            face(x, y, nz, dx, dy)
        for z in range(nz):
            face(x, 0, z, dx, dz)
    for y in range(ny):
        for z in range(nz):
            face(0, y, z, dy, dz)
    for x, label, h in [(16, "N", 10), (-13, "C", 11)]:
        ax.text(x0 + x, h, label, ha="center", va="center", fontsize=7.5)
    ax.text(x0 - 35, 47, "H, W", ha="center", va="center", rotation=90, fontsize=7.5)
    if target:
        ax.plot(*pos(0.5, 0.5, nz), "o", ms=2.55, mec="black", mew=0.55, mfc="white")


for option in ["one", "two", "three"]:
    fig = plt.figure(figsize=(350 / 72, 100 / 72))
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 350), ylim=(0, 100))
    ax.axis("off")
    for i, j in enumerate([0, 1, 2, 3] if option == "one" else [0, 2, 3, 1]):
        x0 = 46 + 87 * i
        name = order[j]
        a, b = rules[name]
        ax.text(
            x0,
            89,
            name,
            fontsize=8,
            ha="center",
            weight="bold" if option == "one" and j == 3 else "normal",
        )
        if option != "three":
            tensor(ax, x0, a, b, option == "two")
        else:
            for x in range(nx):
                for y in range(ny):
                    ax.add_patch(
                        Rectangle(
                            (x0 - 30 + x * 10, 69 - y * 10),
                            10,
                            10,
                            ec="black",
                            lw=0.42,
                            fc=blue if x < a and y < b else "white",
                        )
                    )
            ax.plot(x0 - 25, 74, "o", mfc="white", mec="black", ms=4, mew=0.6)
            ax.text(x0, 6, "Samples", fontsize=7.5, ha="center")
            ax.text(
                x0 - 36,
                49,
                "Channels",
                fontsize=7.5,
                rotation=90,
                va="center",
                ha="center",
            )
    for ext in ("pdf", "svg", "png"):
        fig.savefig(out / f"{option}.{ext}", dpi=300)
    plt.close(fig)
