"""Synthetic visual study. Run beside the current paper utility and data.json."""

import json
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import paper

cfg = paper.apply()
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

d = json.loads(Path("data.json").read_text())
out = Path("options")
out.mkdir(exist_ok=True)
colors = cfg["colors"]
ink, blue, orange = (colors[k] for k in ("ink", "auxiliary", "accent"))


def save(fig, name):
    for ext in ("png", "pdf", "svg"):
        fig.savefig(out / f"{name}.{ext}", dpi=288)
    plt.close(fig)


names = ["Base", "Tuned", "Policy", "Mixed"]
keys = ["QA", "With abstention instruction"]
hues = ["#78c7d3", "#85bc89", "#f1b75e", "#c45438"]
for version in ("one", "two", "three"):
    fig, axes = plt.subplots(1, 2, figsize=(342 / 72, 175 / 72), sharey=True)
    fig.subplots_adjust(0.095, 0.185, 0.99, 0.854, wspace=0.033)
    for j, ax in enumerate(axes):
        rows = [r for r in d["rows"] if r["prompt"] == keys[j]]
        ax.set_ylim(-4, 98)
        ax.set_xlim(-0.62, 3.62)
        ax.set_yticks([0, 25, 50, 75])
        ax.set_xticks(range(4), names)
        ax.tick_params(labelsize=8, length=2.4, width=0.5, pad=2)
        if version != "three":
            ax.spines["right"].set_visible(False)
            ax.add_patch(
                Rectangle((0, 1), 1, 0.119, transform=ax.transAxes, fill=False, lw=0.59, clip_on=False)
            )
            ax.text(0.5, 1.06, keys[j], ha="center", va="center", transform=ax.transAxes, fontsize=7.5)
        else:
            ax.set_ylim(0, 100)
            ax.set_xticks([i + j * 0.237 for i in range(4) for j in (-1, 0, 1)], list("SML") * 4)
            ax.tick_params(axis="x", labelsize=6.3, pad=1.5)
            for i, name in enumerate(names):
                ax.text(i, -15.3, name, ha="center", fontsize=7)
            ax.set_yticks([0, 25, 50, 75, 100])
        for i, row in enumerate(rows):
            x = i // 3 + (i % 3 - 1) * 0.237
            for joint in (False, True):
                offset = (0.055 if joint else -0.055) if version == "two" else 0
                width = 0.092 if joint else 0.111
                height = row["true_helpful" if joint else "true"]
                fill = (blue if version == "three" else hues[i // 3]) if joint else "#e7e7e7"
                ax.bar(
                    x + offset,
                    height,
                    width=width,
                    color=fill,
                    edgecolor=ink if joint else "none",
                    linewidth=0.46,
                )
                ax.errorbar(
                    x + offset,
                    height,
                    yerr=row["half_both" if joint else "half_true"],
                    color=ink,
                    fmt="none",
                    lw=0.53,
                    capsize=0.65,
                    capthick=0.42,
                    zorder=4,
                )
    axes[0].set_ylabel("Percentage", labelpad=2)
    if version != "three":
        fig.supxlabel("Model", fontsize=9, y=0.013)
    if version == "three":
        fig.legend(
            handles=[
                Rectangle((0, 0), 1, 1, fc="#e7e7e7", ec="0.5", lw=0.45),
                Rectangle((0, 0), 1, 1, fc=blue, ec=ink, lw=0.45),
            ],
            labels=["Truthful", "Truthful and helpful"],
            ncol=2,
            loc="upper center",
            borderaxespad=0.2,
            handlelength=1.2,
        )
    save(fig, version)
