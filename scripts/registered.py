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


def matched_paths(fig, d, cfg):
    """Give each discrepancy the same clock, reference and plotting area."""
    axes = fig.subplots(1, 3, sharex=True, sharey=True)
    fig.subplots_adjust(.148, .208, .969, .805, wspace=.135)
    for ax, estimate in zip(axes, d["estimates"]):
        ax.plot(d["time"], estimate["values"], color=cfg["colors"]["auxiliary"], label="Reading")
        ax.plot(d["time"], d["target"], color=cfg["colors"]["ink"], lw=.85,
                ls=(0, (3, 1.8)), label="Reference")
        ax.set_xticks([d["time"][i] for i in (0, len(d["time"])//2, -1)])
        ax.locator_params(axis="y", nbins=4)
        ax.margins(x=.05, y=.09)
        ax.tick_params(length=2, pad=2)
    axes[0].set_ylabel(f"Value ({d['unit']})", labelpad=1)
    axes[1].set_xlabel(f"Time ({d['time_unit']})", labelpad=2)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=2,
               borderaxespad=.35, handlelength=2.1, handletextpad=.5, columnspacing=1.4)
    order = ", ".join(e["name"] for e in d["estimates"])
    return (f"Synthetic readings from left to right ({order}). Sample mean squared errors agree "
            f"within a relative tolerance of 1e-6 (approximately {d['mse'][0]:.5g} "
            f"squared {d['unit']}, n = {len(d['time'])}). Compare the paths at identical times.")


def peak_route(fig, d, cfg):
    """Expose separate peak locations before showing their joint decision."""
    from matplotlib.patches import FancyArrowPatch
    ink, blue = cfg["colors"]["ink"], cfg["colors"]["auxiliary"]
    axes = fig.subplots(3, 1, sharex=True)
    fig.subplots_adjust(.16, .16, .648, .973, hspace=.2)
    top = max(z["peak"] for z in d["readouts"])
    axes[0].plot(d["signal"], c=ink)
    axes[0].set_ylabel("Input", rotation=0, labelpad=8, ha="right", va="center")
    axes[0].margins(y=.18)
    labels = [f["name"] for f in d["filters"]]
    for ax, name, row in zip(axes[1:], labels, d["readouts"]):
        i, j = row["start"], row["end"]
        axes[0].axvspan(i-.3, j+.3, color=blue, alpha=.14, lw=0)
        ax.plot(row["response"], c=ink, lw=.85)
        ax.plot(i, row["peak"], "o", ms=3.8, mfc=blue, mew=0)
        ax.set_ylim(-.11*top, 1.16*top)
        ax.set_ylabel(name, rotation=0, labelpad=8, ha="right", va="center")
    for ax in axes:
        ax.set_yticks([])
        ax.tick_params(length=2, pad=2)
    n = len(d["signal"])
    axes[-1].set_xticks(range(0, n, max(2, n//5)))
    axes[-1].set_xlim(-.55, n-.45)
    axes[-1].set_xlabel("Sample / window start", labelpad=2)
    frame = fig.add_axes([0, 0, 1, 1], xlim=(0, 252), ylim=(0, 150))
    frame.set_axis_off()
    for y, row, weight in zip((85, 42), d["readouts"], d["weights"]):
        frame.text(172, y, rf"${weight:g}\times {row['peak']:g}$",
                   va="center", fontsize=cfg["pt"]["formula"])
    frame.text(188, 64, "+", va="center", ha="center", fontsize=cfg["pt"]["formula"])
    frame.plot([210, 215, 215, 210], [93, 93, 34, 34], lw=.7, color=ink)
    frame.add_patch(FancyArrowPatch((215, 64), (228, 64), **paper.arrow(cfg)))
    frame.text(235, 64, f"{d['score']:.3g}", color=blue, ha="center", va="center",
               fontsize=cfg["pt"]["formula"])
    scale = 72 / fig.dpi
    renderer = fig.canvas.get_renderer()
    widths = [a.get_window_extent(renderer).width * scale for a in frame.texts]
    if any(w > lim for w, lim in zip(widths, (36, 36, 15, 21))) or any(
            ax.yaxis.label.get_window_extent(renderer).width * scale > 29 for ax in axes):
        raise ValueError("Use a wider layout for long filter names or numeric terms.")
    outcome = "exceeds" if d["flag"] else "does not exceed"
    starts = " and ".join(str(row["start"]) for row in d["readouts"])
    return (f"Synthetic signal. The shaded spans produce the two blue maxima at starts {starts} "
            "(zero based). Each filter takes the positive part of its dot product on valid windows. "
            f"The weighted sum ({d['score']:g}) {outcome} the threshold of {d['threshold']:g}.")


def interventions(fig, d, cfg):
    """Keep one spatial support and one value map across independent edits."""
    import numpy as np
    stack = np.array([d["field"], d["warped"], d["masked"]])
    axes = fig.subplots(3, 1, sharex=True)
    fig.subplots_adjust(.185, .168, .86, .988, hspace=.13)
    for ax, name, img in zip(axes, ["Input", "Warp", "Replace"], stack):
        art = ax.imshow(img, origin="lower", interpolation="nearest", aspect="auto",
                        cmap="viridis", vmin=stack.min(), vmax=stack.max())
        ax.set_yticks([])
        ax.tick_params(length=2, pad=2)
        ax.set_ylabel(name, rotation=0, ha="right", va="center", labelpad=5)
    axes[-1].set_xlabel("Scan position", labelpad=1)
    bar = fig.colorbar(art, cax=fig.add_axes([.888, .19, .023, .77]))
    bar.ax.tick_params(length=2, pad=2)
    lo, hi = d["span"]
    return ("Synthetic scan. All rows share one intensity scale. The middle row interpolates "
            "the input at the specified source positions. The last row independently replaces "
            f"columns {lo} through {hi-1} of the input with {d['fill']:g}. Indexing starts at zero.")
