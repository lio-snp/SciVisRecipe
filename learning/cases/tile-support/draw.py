"""Schematic spatial support and channel depth for one synthetic generator."""

import json
from pathlib import Path
import paper
from matplotlib import pyplot as plt
from matplotlib.patches import Polygon, Rectangle

cfg = paper.apply()
data = json.loads(Path("data.json").read_text())
sizes = [data["projected_HWC"], *data["layers_HWC"]]
Path("options").mkdir(exist_ok=True)


def draw(name):
    faithful = name == "one"
    detail = name == "three"
    fig = plt.figure(figsize=(394 / 72, 157 / 72))
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 394), ylim=(0, 157))
    ax.axis("off")
    accent = cfg["colors"]["auxiliary"]
    ink = "#4d5153" if faithful else "black"
    fill = "#b8e2e5" if faithful else "#f4f5f6"

    def label(x, y, message, color="black", size=7.5):
        ax.text(x, y, message, ha="center", va="center", fontsize=size, color=color)

    def polygon(vertices, color, alpha=1, dashed=False):
        ax.add_patch(
            Polygon(
                vertices,
                fc=color,
                ec=ink,
                lw=0.48,
                alpha=alpha,
                ls="--" if dashed else "-",
            )
        )

    def prism(x, y, w, h, d, face, shade, alpha=1, dashed=False):
        polygon(
            [(x, y), (x - d, y + d), (x - d, y + h + d), (x, y + h)],
            shade,
            alpha,
            dashed,
        )
        polygon(
            [(x, y + h), (x + w, y + h), (x + w - d, y + h + d), (x - d, y + h + d)],
            face,
            alpha,
            dashed,
        )
        polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], face, alpha, dashed)

    cy = 106 if detail else 78
    label(13, cy, r"$100\;z$")
    ax.add_patch(Rectangle((27, cy - 15), 5, 30, fc=fill, ec=ink, lw=0.5))
    ax.annotate(
        "", (53, cy), (35, cy), arrowprops=dict(arrowstyle="-|>", lw=0.85, color=ink)
    )
    label(34, cy - 24, "Project & reshape")
    prev = None
    for i, (pos, w, h, shape) in enumerate(
        zip([65, 152, 235, 302, 374], [63, 48, 33, 21, 4], [18, 30, 46, 63, 91], sizes)
    ):
        h *= 0.57 if detail else 1
        d = h * 0.27
        y = cy - (h + d) / 2
        side, _, channels = shape
        prism(pos, y, w, h, d, fill, "#a6ccd1" if faithful else "#d9dde0")
        if faithful:
            top = y + h + d + 3
            ax.plot(
                [pos - d, pos - d, pos + w - d, pos + w - d],
                [top - 2, top, top, top - 2],
                lw=0.45,
                c=ink,
            )
            label(pos - d + w / 2, top + 5, str(channels))
            label(pos - d - 6, cy + (h * 0.45 if i else 0), str(side))
            label(pos - d / 2 - 6, y - 5, str(side))
        else:
            label(min(366, pos + (w - d) / 2), y - 9, f"{side} × {side} × {channels}")
        if i:
            if not detail and (faithful or i == 1):
                ph = h * 5 / side
                pd = d * 5 / side
                py = cy - ph / 2 + (3 if i == 4 else -2)
                px = pos - d * 0.38
                prism(
                    px,
                    py,
                    w,
                    ph,
                    pd,
                    "#829697" if faithful else accent,
                    "#728689",
                    0.72,
                )
                for v in (0, 1):
                    ax.plot(
                        [prev[0], px - pd],
                        [prev[1] + v * prev[2], py + pd + v * ph],
                        lw=0.55,
                        c=ink,
                        dashes=(3, 2),
                    )
                if faithful:
                    label(pos + w + 4, py + ph / 2 - 4, "5")
                    label(
                        pos + w / 2 if i < 4 else pos - 30,
                        y - 7 if i < 4 else y + 11,
                        "Stride 2",
                        size=6.6,
                    )
                else:
                    label(145, 117, "5 × 5 support", accent)
                    ax.plot([145, 155], [111, py + ph], color=accent, lw=0.6)
            else:
                ax.annotate(
                    "",
                    (pos - d - 1, cy),
                    (prev[0] + 1, cy),
                    arrowprops=dict(
                        arrowstyle="-|>", lw=0.7, color=ink, shrinkA=0, shrinkB=0
                    ),
                )
            if faithful:
                label((prev[0] + pos - d) / 2, max(7, y - 14), f"CONV {i}")
        if i < 4:
            sh = h / side
            sy = cy + (0.24 * h if i else -2)
            if not detail and (faithful or i == 0):
                prism(
                    pos - d * 0.32,
                    sy,
                    w,
                    sh,
                    d / side,
                    "#839899" if faithful else accent,
                    "#687277",
                    0.8,
                    True,
                )
            prev = (pos + w, sy, sh)
    if faithful:
        label(382, 8, "G(z)")
    elif detail:
        for j, x in enumerate([94, 176]):
            s = 42
            ax.add_patch(Rectangle((x, 6), s, s, fc="white", ec="black", lw=0.6))
            for a, (c, color) in enumerate([(1, accent), (2, cfg["colors"]["accent"])]):
                step = s / (4 if not j else 8)
                ax.add_patch(
                    Rectangle(
                        (
                            x + (c if not j else 2 * c - 2) * step,
                            48 - (2 if not j else 5) * step,
                        ),
                        step * (5 if j else 1),
                        step * (5 if j else 1),
                        fc=color,
                        ec=color,
                        alpha=0.42 if j else 1,
                        lw=0.8,
                    )
                )
        ax.annotate(
            "",
            (174, 27),
            (139, 27),
            arrowprops=dict(arrowstyle="-|>", color=ink, lw=0.7),
        )
        label(63, 27, "Two sites")
        label(279, 34, "5 × 5 footprints, stride 2")
        label(279, 20, "3 × 5 shared sites")
    else:
        label(201, 15, "Four stages, each with stride 2")
    for ext in ("png", "pdf", "svg"):
        fig.savefig(f"options/{name}.{ext}", dpi=cfg["dpi"])
    plt.close(fig)


for option in ("one", "two", "three"):
    draw(option)
