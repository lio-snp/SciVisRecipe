"""Synthetic sampling alternatives. Draw the clean fields and the comparison strip."""

import json
from pathlib import Path
import paper

cfg = paper.apply()
import matplotlib.pyplot as plt

out = Path("options")
out.mkdir(exist_ok=True)
data = json.loads(Path("data.json").read_text())
base = data["fixed"]
cases = ["fixed", "free", "rescaled", "rotated_after_rescaling"]


def field(ax, name, variant):
    ax.set(xlim=(-3.9, 3.9), ylim=(-3.9, 3.9), aspect="equal")
    ax.axis("off")
    sites = data[name]
    if variant == "one":
        for i in range(-4, 5):
            for fn in [ax.axhline, ax.axvline]:
                fn(i + 0.5, 0.051, 0.949, lw=0.27, ls=(0, (2, 1)), color="#aaaaaa")
        if name != "fixed":
            ax.scatter(*zip(*base), s=5.8, c="#B6DDA4", edgecolors="none")
            for a, b in zip(base, sites):
                if a != b:
                    ax.annotate(
                        "",
                        b,
                        a,
                        arrowprops=dict(
                            arrowstyle=(
                                "-|>"
                                if sum((r - t) ** 2 for r, t in zip(a, b)) > 0.42
                                else "-"
                            ),
                            lw=0.53,
                            mutation_scale=3.6,
                            color="#88ade0",
                            shrinkA=0,
                            shrinkB=0.95,
                        ),
                    )
        ax.scatter(
            *zip(*sites),
            s=5.8,
            c="#518231" if name == "fixed" else "#30549d",
            edgecolors="none",
            zorder=5,
        )
    elif variant == "two":
        for i in (0, 3, 6):
            ax.plot(
                *zip(*sites[i : i + 3]),
                lw=0.82,
                marker="o",
                ms=2.7,
                mew=0,
                color=cfg["colors"]["auxiliary"] if i == 0 else "#868c91",
            )
    else:
        ax.scatter(*zip(*sites), s=7, c="#323539", edgecolors="none")
        for i in (0, 4):
            a, b = base[i], sites[i]
            color = cfg["colors"]["auxiliary"]
            if a != b:
                ax.plot(*zip(a, b), lw=0.75, color=color)
                ax.plot(*a, "o", color=color, mfc="white", mew=0.55, ms=2.5)
            ax.plot(*b, "o", color=color, mew=0, ms=3, zorder=4)


def export(fig, name):
    for ext in ("png", "pdf", "svg"):
        fig.savefig(out / f"{name}.{ext}", dpi=300)
    plt.close(fig)


for option in ("one", "two", "three"):
    fig = plt.figure(figsize=(242 / 72, 65 / 72))
    for i, key in enumerate(cases):
        field(fig.add_axes([i / 4, 0, 0.25, 1]), key, option)
        pane = plt.figure(figsize=(60.5 / 72, 65 / 72))
        field(pane.add_axes([0, 0, 1, 1]), key, option)
        export(pane, option + "-" + key)
    export(fig, option)
