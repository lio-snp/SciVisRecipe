"""Two unit prototypes and a training-only cosine margin. Radii separate marks."""

import json
import math
from pathlib import Path
import paper
from matplotlib import pyplot as plt
from matplotlib.patches import Wedge

cfg = paper.apply()
data = json.loads(Path("data.json").read_text())
mid = data["unit_prototypes_degrees"]["1"] / 2
half = math.degrees(
    math.asin(data["cosine_margin"] / (2 * math.sin(math.radians(mid))))
)
bounds = (mid - half, mid + half)
Path("options").mkdir(exist_ok=True)


def draw(name):
    faithful = name == "one"
    single = name == "three"
    fig = plt.figure(figsize=(242 / 72, 92.2 / 72))
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 242), ylim=(0, 92.2))
    ax.axis("off")
    colors = (
        ["#395722", "#8a3904"]
        if faithful
        else [cfg["colors"]["primary"], cfg["colors"]["auxiliary"]]
    )

    def text(x, y, label, **kw):
        ax.text(
            x, y, label, va="center", ha="center", fontsize=7.5, linespacing=0.96, **kw
        )

    for j, (x, y) in enumerate([(55, 13)] if single else [(2, 23), (110, 23)]):
        active = single or j == 1

        def point(deg, radius):
            t = math.radians(deg)
            return x + radius * math.cos(t), y + radius * math.sin(t)

        scale = 1.14 if single else 1
        if active:
            ax.add_patch(Wedge((x, y), 81 * scale, *bounds, fc="#deebf5", ec="none"))
        for a in (0, 45):
            ax.annotate(
                "",
                point(a, 94 * scale),
                (x, y),
                arrowprops=dict(
                    arrowstyle="-|>", lw=0.62, color="black", shrinkA=0, shrinkB=0
                ),
            )
        text(x + 51 * scale, y + 64 * scale, r"$W_1$")
        text(x + 92 * scale, y - 6, r"$W_2$")
        for a in [mid, *bounds] if single else bounds if active else [mid]:
            ax.plot(
                *zip((x, y), point(a, 82 * scale)),
                lw=0.65,
                dashes=(3, 2),
                color="#525252",
            )
        for c, angles in data["points_degrees"].items():
            for i, angle in enumerate(angles):
                r = (56, 71, 62, 52, 74, 59, 67, 51, 76, 64, 55, 69)[i] * scale
                inside = abs(angle - mid) < half
                if faithful and active:
                    angle = (
                        36 + (angle - 26) * 0.65
                        if c == "1"
                        else -5 + (angle + 6) * 0.61
                    )
                ring = active and inside and not faithful
                color = colors[int(c) - 1]
                ax.plot(
                    *point(angle, r),
                    "o",
                    ms=3.6 if ring else 3,
                    mew=0.86 if ring else 0.26,
                    zorder=6,
                    mec=color if ring else "white",
                    mfc="white" if ring else color,
                )
        if single:
            text(54, 67, "Class 1", color=colors[0])
            text(93, 4.8, "Class 2", color=colors[1])
            text(182, 66, "Training limit 1")
            text(183, 48, "Score tie")
            text(185, 32, "Training limit 2")
            for a, row in zip([bounds[1], mid, bounds[0]], [66, 48, 32]):
                ax.plot(*zip(point(a, 94), (154, row)), color="black", lw=0.5)
        else:
            text(x + 15, y + 34, "Class 1")
            text(x + 29, y - 7, "Class 2")
            if not active:
                text(x + 89, y + 47, "Decision\nboundary")
            else:
                text(x + 100, y + 56, "Decision\nboundary 1")
                text(x + 109, y + 16, "Decision\nboundary 2")
                if faithful:
                    text(*point(mid, 48), "Margin", rotation=mid)
            text(
                x + 52,
                4.7,
                (
                    ["Original Softmax", "Additive Margin Softmax"][j]
                    if faithful
                    else ["Higher cosine", "Required lead"][j]
                ),
            )
    for ext in ("png", "pdf", "svg"):
        fig.savefig(f"options/{name}.{ext}", dpi=cfg["dpi"])
    plt.close(fig)


for option in ("one", "two", "three"):
    draw(option)
