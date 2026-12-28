"""Single-column synthetic examples that preserve a shared coordinate frame."""
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import bindings, paper
else:
    import bindings
    import paper


def signatures(fig, d, cfg):
    ink, blue = cfg["colors"]["ink"], cfg["colors"]["auxiliary"]
    axes = fig.subplots(1, 2, sharex=True, sharey=True)
    fig.subplots_adjust(.115, .236, .988, .97, wspace=.105)
    for i, (ax, comparison) in enumerate(zip(axes, d["comparisons"])):
        ax.set_aspect("equal", adjustable="box")
        ax.margins(x=.2, y=.27)
        ax.tick_params(length=2.5, pad=2)
        for c, p in zip(d["classes"], comparison["representatives"]):
            winner = c["name"] == comparison["winner"]
            color = blue if winner else ink
            if not i:
                for a in c["replicates"]:
                    ax.plot(*zip(a, p), color=".55", lw=.5, zorder=0)
                    ax.plot(*a, "o", ms=3.1, mfc="white", mec=ink, mew=.6, zorder=3)
            ax.plot(*zip(d["query"], p), color=color, lw=1.6 if winner else .7,
                    ls="-" if winner else (0, (2, 2)))
            ax.plot(*p, "o", ms=5.5 if winner else 4, color=color, mew=0, zorder=4)
            term = r"Wd" if i else r"\bar{x}"
            ax.annotate(rf"${term}_{{{c['name']}}}$", p, xytext=(0, 8) if i else (-4, 13),
                        textcoords="offset points", ha="center", color=color, size=cfg["pt"]["formula"])
        ax.plot(*d["query"], "D", color=ink, ms=4, mew=.5, mec="white")
    axes[0].set_ylabel("NIR (%)", labelpad=1)
    fig.text(.55, .035, "Red (%)", ha="center", fontsize=cfg["pt"]["axis_label"])
    a, b = (v["winner"] for v in d["comparisons"])
    return (f"For the same synthetic soil sample (diamond), the nearest type is {a} with field means "
            f"(left) and {b} with calibrated library descriptors (right). Open circles are field "
            "replicates. The solid segment is the shortest Euclidean distance in red and near-infrared "
            "reflectance. Both axes use percentage points.")


def registration(fig, d, cfg):
    import numpy as np
    from matplotlib.patches import FancyArrowPatch
    n = d["side"]
    dx, dy = d["offset"]
    field = np.array(bindings.detector_field(d))
    shifted = np.full_like(field, np.nan)
    y, x = np.indices(field.shape)
    valid = (x >= dx) & (x < n+dx) & (y >= dy) & (y < n+dy)
    shifted[valid] = field[y[valid]-dy, x[valid]-dx]
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 252), ylim=(0, 108))
    ax.set_axis_off()
    for left, array, symbol, site in ((3, field, "p", d["source"]), (165, shifted, "q", d["target"])):
        ax.imshow(array, extent=(left, left+84, 20, 104), origin="lower", cmap="cividis",
                  interpolation="nearest", vmin=0, vmax=d["peak"])
        ax.plot([left, left+84, left+84, left, left], [20, 20, 104, 104, 20], lw=.5, color="black")
        edge = "black" if d["value"] / d["peak"] > .52 else "white"
        ax.plot(left+(site[0]+.5)*84/n, 20+(site[1]+.5)*84/n, "o", mfc="none", mec=edge, mew=.8, ms=5.4)
        ax.text(left+42, 6, rf"${symbol}={tuple(site)}$", ha="center", size=cfg["pt"]["formula"])
    ax.add_patch(FancyArrowPatch((161, 76), (91, 76), **paper.arrow(cfg)))
    ax.add_patch(FancyArrowPatch((91, 47), (161, 47), **paper.arrow(cfg)))
    ax.text(126, 82, r"$p=q-\Delta$", ha="center", size=cfg["pt"]["formula"])
    ax.text(126, 33, r"$V(q)=U(p)$", ha="center", size=cfg["pt"]["formula"])
    return (f"The synthetic detector image U (left) moves by {tuple(d['offset'])} pixels to give V "
            f"(right). The output address q selects p by subtracting the shift. Both rings mark "
            f"the same intensity ({d['value']:.2f} units). Coordinates start at zero at lower left. "
            "White regions have no source pixel.")


def pressure(fig, d, cfg):
    from matplotlib.patches import Circle
    w, h = d["plate_mm"]
    for i, load in enumerate(d["loads"]):
        ax = fig.add_axes([(3+111*i)/252, 23/106, 103/252, 77/106])
        grid = bindings.pressure_field(d, load["spot"])
        im = ax.imshow(grid, extent=(0, w, 0, h), origin="lower", cmap="cividis",
                       interpolation="bilinear", vmin=d["scale"][0], vmax=d["scale"][1])
        for x, y, r in d["holes_mm"]:
            ax.add_patch(Circle((x, y), r, facecolor="white", edgecolor="black", lw=.5))
        ax.set_xticks([])
        ax.set_yticks([])
        sign = ">" if load["alarm"] else r"\leq"
        ax.text(.5, -.2, rf"$\bar{{p}}={load['mean']:.1f}{sign}{d['threshold']:g}$",
                transform=ax.transAxes, ha="center", size=cfg["pt"]["formula"])
    key = fig.add_axes([224/252, 23/106, 6/252, 72/106])
    fig.colorbar(im, cax=key)
    key.tick_params(length=2, pad=2)
    key.set_title(d["unit"], size=cfg["pt"]["annotation"], pad=2)
    a, b = d["loads"]
    return (f"{a['name']} (left) and {b['name'].lower()} (right) on the same synthetic plate. "
            f"Sampled peaks are {a['peak']:.1f} and {b['peak']:.1f} kPa. The alarm triggers when mean "
            f"pressure exceeds {d['threshold']:g} kPa. The mean uses {d['area_mm2']} cells of 1 mm² "
            "whose centers lie outside the white holes.")


def reference_matches(fig, d, cfg):
    """Use the same spatial extent for every survey, even at lower resolution."""
    height, width = len(d["levels"][0]), len(d["levels"][0][0])
    for i, (s, grid) in enumerate(zip(d["block_sizes"], d["levels"])):
        ax = fig.add_axes([(29 + 68*i)/252, 30/102, 58/252, 66/102])
        im = ax.imshow(grid, extent=(.5, width+.5, height+.5, .5), aspect="auto",
                       interpolation="nearest", cmap="cividis", vmin=0, vmax=1)
        ax.set_xticks([1, width])
        ax.text(.5, -.06, "Site", ha="center", va="top", transform=ax.transAxes, size=cfg["pt"]["tick"])
        ax.set_yticks([1, height])
        ax.tick_params(length=2, pad=1.5, labelleft=i == 0)
        if not i:
            ax.set_ylabel("Reference", labelpad=1.5)
        ax.set_xlabel(rf"$s={s}$", labelpad=1.5, size=cfg["pt"]["formula"])
    key = fig.add_axes([228/252, 30/102, 4/252, 66/102])
    fig.colorbar(im, cax=key, ticks=[0, .5, 1], format="%g")
    key.tick_params(length=2, pad=1.5)
    return (f"Synthetic cosine similarities of {height} references to {width} ordered samples. "
            "Each column spans s consecutive sample positions. Average individual scores "
            "within each block, keeping each reference separate. The color scale is shared.")
