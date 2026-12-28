"""Run beside the shared first-draw defaults. Only the center mark changes."""

import json
import paper
import matplotlib.pyplot as plt

cfg = paper.apply()
data = json.load(open("sweep.json"))
for marked in (False, True):
    f = plt.figure(figsize=(198 / 72, 148.5 / 72))
    ax = f.add_axes([0.173, 0.375, 0.804, 0.59])
    ax.axhline(0.5, color="black", lw=0.64, ls="--")
    for (name, (est, err)), color in zip(
        data["curves"].items(), ["#dd9900", "#569617", "#de2875", "#14816f"]
    ):
        ax.errorbar(
            data["temperature"],
            est,
            yerr=err,
            color=color,
            lw=1.05,
            elinewidth=0.69,
            capsize=1.65,
            marker="o" if marked else "None",
            ms=2.6,
            mew=0.56,
            label=name,
        )
    ax.set(
        ylim=(0.098, 0.684),
        xlim=(0.208, 1.045),
        xticks=[0.25, 0.5, 0.75, 1],
        yticks=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6],
        xlabel="Sampling temperature",
        ylabel="Win rate",
    )
    ax.tick_params(length=2, pad=2, width=0.48)
    key = ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.47, -0.385),
        ncol=2,
        columnspacing=0.95,
        handlelength=1.6,
        handletextpad=0.48,
        fontsize=7,
        borderaxespad=0,
        **paper.legend_options(cfg)
    )
    key.get_frame().set_linewidth(0.48)
    for ext in [".pdf", ".png"]:
        f.savefig(("centers" if marked else "caps") + ext, dpi=288)
    plt.close(f)
