"""Continuous method identities on matched conditions, with local or aligned status."""

from itertools import groupby
from math import ceil, isfinite
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .render import Page
else:
    from render import Page

from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import MaxNLocator


def _series(plan, rows):
    """Keep a complete observation grid. Never interpolate over an absent row."""
    methods = plan["methods"]
    if (
        not 2 <= len(methods) <= 6
        or len(set(methods)) != len(methods)
        or plan["method"] not in methods
        or not set(methods) <= plan["identity"].keys()
    ):
        raise ValueError("Provide two to six unique, named methods with a common focal identity.")
    if plan["transform"] not in ("native", "root"):
        raise ValueError("Unsupported display transform")
    facets = {}
    keys = {}
    for row in rows:
        facet, method = row["facet"], row["method"]
        x, value, d = float(row["x"]), float(row["value"]), int(row["d"])
        if (
            not isfinite(x)
            or not isfinite(value)
            or d < 1
            or (plan["transform"] == "root" and value <= 0)
        ):
            raise ValueError("Check finite data, positive dimensions and positive root operands.")
        pair = row["pair_id"]
        if not pair or keys.setdefault((facet, x), (pair, d)) != (pair, d):
            raise ValueError("Match samples and units before comparing methods.")
        if row["ok"] not in ("1", "0") or (row["ok"] == "0" and plan["eligibility"] == "none"):
            raise ValueError("Provide explicit pass flags consistent with the declared test.")
        panel = facets.setdefault(facet, {})
        if (x, method) in panel or method not in methods:
            raise ValueError("Supply one value per method and condition.")
        panel[x, method] = (value ** (1 / d) if plan["transform"] == "root" else value, row["ok"] == "1")
    xs = sorted({x for f, x in keys})
    if len(xs) < 2 or not set(plan.get("annotations", [])) <= set(xs):
        raise ValueError("Use at least two measured conditions and only measured anchors.")
    for facet, panel in facets.items():
        if len(panel) != len(xs) * len(methods) or len({keys[facet, x][1] for x in xs}) != 1:
            raise ValueError("Require a complete grid and constant dimension per facet.")
    return facets, xs


def _ranges(panel, names, xs):
    """Break only at a large empty range that no series crosses."""
    intervals = sorted(
        (min(panel[x, m][0] for x in xs), max(panel[x, m][0] for x in xs), m) for m in names
    )
    low, high = intervals[0][0], max(y for x, y, m in intervals)
    for j in range(1, len(names)):
        upper = intervals[j][0]
        lower = max(y for x, y, m in intervals[:j])
        if upper - lower > 0.46 * (high - low) and len(names) > 2:
            return [[m for x, y, m in intervals[:j]], [m for x, y, m in intervals[j:]]]
    return [names]


def _num(value):
    if abs(value) < 1e-14:
        return "0"
    return f"{value/1000:g}k" if abs(value) >= 1000 else f"{value:g}"


def draw(plan, rows, spec):
    """Draw all traces, preserving values at unsupported settings as descriptive context."""
    panels, xs = _series(plan, rows)
    methods, focal = plan["methods"], plan["method"]
    qualified = plan["eligibility"] != "none"
    variant = plan.get("variant", "overlay")
    if variant not in ("overlay", "aligned"):
        raise ValueError("Choose an overlay or aligned layout.")
    strip = variant == "aligned" and qualified
    split = variant == "aligned" and not qualified
    width = spec["width_pt"]
    colors, strokes = spec["colors"], spec["strokes"]
    ink, grid = colors["ink"], colors["grid"]
    cols = min(len(panels), 3 if width >= 430 else 2 if width >= 310 else 1)
    if split:
        cols = min(cols, 2)
    nrows = ceil(len(panels) / cols)
    inset = len(panels) < cols * nrows and not split
    status_h = 4 * len(methods) + 5 if strip else 0
    plot_h = 86 if not split else 50 * len(methods)
    stride = plot_h + status_h + 39
    legend_rows = ceil((len(methods) + 2 * qualified) / (4 if width >= 430 else 2))
    header = 0 if inset else 15 * legend_rows + 6
    height = header + nrows * stride + 10
    page = Page(height, spec)
    fig = page.fig
    cell = (width - 16) / cols
    span = cell - 35
    delta = (xs[-1] - xs[0]) / (len(xs) - 1)
    limits = xs[0] - 0.5 * delta, xs[-1] + 0.5 * delta
    anchors = set(plan.get("annotations", []))
    ticks = MaxNLocator(4, steps=[1, 2, 2.5, 5, 10]).tick_values(xs[0], xs[-1])
    ticks = [x for x in ticks if xs[0] <= x <= xs[-1]]
    for end in (xs[0], xs[-1]):
        if min(abs(x - end) for x in ticks) > 0.14 * (xs[-1] - xs[0]):
            ticks.append(end)

    marks = sorted(anchors | {min(xs, key=lambda t: abs(t - v)) for v in ticks})
    page.used.update(method_order=methods, marked_conditions=marks, variant=variant, breaks=[])

    def font(role):
        style = spec["roles"][role]
        return dict(family=style["family"], size=style["size_pt"], weight=style["weight"])

    baselines = [m for m in methods if m != focal]
    shapes = dict(zip(baselines, "oDs^v"))
    shapes[focal] = "*"
    lines = dict(zip(baselines, ["--", ":", (0, (4, 1.5, 1, 1.5)), (0, (6, 2)), (0, (2, 1, 2, 2))]))
    lines[focal] = "-"

    def style(name):
        return dict(
            color=plan["identity"][name],
            ls=lines[name],
            lw=strokes["primary"]["width_pt"] * (1.3 if name == focal else 0.77),
        )

    def point(name):
        return dict(marker=shapes[name], ms=5.5 if name == focal else 3.2, mew=0.55)

    def frame(names, x, top, h, bottom, cut=None):
        ax = fig.add_axes([x / width, 1 - (top + h) / height, span / width, h / height])
        ax.set_xlim(*limits)
        values = [panel[t, m][0] for t in xs for m in names]
        low, high = min(values), max(values)
        pad = max(high - low, abs(low) * 0.06, 1e-12) * (0.18 if h < 40 else 0.105)
        ax.set_ylim(low - pad, high + pad)
        ax.yaxis.set_major_locator(MaxNLocator(max(2, int(h / 19)), steps=[1, 2, 2.5, 5, 10]))
        if h < 40:
            interior = [v for v in ax.get_yticks() if low <= v <= high]
            if len(interior) >= 2:
                ax.set_yticks([interior[0], interior[-1]])
            elif high > low:
                ax.set_yticks([low, high], [f"{v:.3g}" for v in (low, high)])
            else:
                ax.set_yticks([low])
        else:
            # Keep non-drawn locator ticks outside the label and export audit.
            lo, hi = ax.get_ylim()
            ax.set_yticks([v for v in ax.get_yticks() if lo <= v <= hi])
            ax.yaxis.set_major_formatter(lambda v, p: _num(v))
        ax.set_xticks(ticks if bottom else [])
        ax.xaxis.set_major_formatter(lambda v, p: f"{v:g}")
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines["bottom"].set_visible(bottom)
        if bottom:
            ax.spines["bottom"].set_position(("outward", status_h))
        for side in ("bottom", "left"):
            ax.spines[side].set(color=ink, lw=strokes["axis"]["width_pt"])
        ax.tick_params(direction="out", colors=ink, length=2, width=0.45, pad=2)
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set(**font("tick"))
        ax.grid(axis="y", lw=strokes["grid"]["width_pt"], color=grid)
        if strip:
            for anchor in anchors:
                ax.axvline(anchor, color=colors["slate"], lw=0.5, ls=(0, (2, 2)), zorder=0)
        if cut is not None:
            ax.plot(
                [-0.016, 0.016],
                [cut - 1 / h, cut + 1 / h],
                color=ink,
                lw=0.75,
                clip_on=False,
                transform=ax.transAxes,
            )
        return ax

    for i, (facet, panel) in enumerate(panels.items()):
        x = 16 + cell * (i % cols) + 28
        top = header + (i // cols) * stride + 17
        page.text(x, top - 10, facet, "panel_label")
        ranges = _ranges(panel, methods, xs)
        if split:
            groups = [
                (frame(methods, x, top + 50 * j, 43, j == len(methods) - 1), [m])
                for j, m in enumerate(methods)
            ]
        elif len(ranges) == 2:
            page.used["breaks"].append(facet)
            groups = [
                (frame(ranges[1], x, top, 24, False, 0), ranges[1]),
                (frame(ranges[0], x, top + 32, plot_h - 32, True, 1), ranges[0]),
            ]
        else:
            groups = [(frame(methods, x, top, plot_h, True), methods)]
        for ax, names in groups:
            for name in reversed([focal, *baselines]):
                if name not in names:
                    continue
                line = style(name)
                ax.plot(xs, [panel[t, name][0] for t in xs], **line)
                for status in (True, False):
                    selected = [t for t in marks if (panel[t, name][1] or strip) == status]
                    ax.plot(
                        selected,
                        [panel[t, name][0] for t in selected],
                        ls="none",
                        color=line["color"],
                        mfc=line["color"] if status else colors["white"],
                        **point(name),
                    )
        if strip:
            # Each row follows the shared legend. Cell boundaries bisect successive samples.
            edges = [limits[0], *((a + b) / 2 for a, b in zip(xs, xs[1:])), limits[1]]
            scale = span / (limits[1] - limits[0])
            for j, m in enumerate(methods):
                page.ax.plot(x - 4, top + plot_h + 4.35 + 4*j, marker=shapes[m], ms=3,
                             color=plan["identity"][m], mew=0.4)
                for ok, run in groupby(range(len(xs)), lambda k: panel[xs[k], m][1]):
                    indexes = list(run)
                    start, end = edges[indexes[0]], edges[indexes[-1] + 1]
                    page.ax.add_patch(
                        Rectangle(
                            (x + scale * (start - limits[0]), top + plot_h + 3 + 4 * j),
                            scale * (end - start),
                            2.7,
                            lw=0,
                            color=plan["identity"][m] if ok else grid,
                        )
                    )
    handles = [Line2D([], [], label=m, **style(m), **point(m)) for m in methods]
    if qualified:
        for status in (True, False):
            handles.append(
                Line2D(
                    [],
                    [],
                    color=ink,
                    ls="none",
                    marker="s" if strip else "o",
                    ms=4,
                    mec=grid if strip and not status else ink,
                    mfc=ink if status else grid if strip else colors["white"],
                    label=(
                        ("Pass" if status else "Miss")
                        if strip
                        else ("Pass at marker" if status else "Miss at marker")
                    ),
                )
            )
    position = (
        (1 - cell / 2 / width, (stride / 2 + 10) / height) if inset else (0.5, 1 - header / 2 / height)
    )
    fig.legend(
        handles=handles,
        loc="center",
        bbox_to_anchor=position,
        frameon=False,
        ncol=1 if inset else min(len(handles), 4 if width >= 430 else 2),
        prop=font("legend"),
        labelcolor=ink,
        handlelength=2.9,
        labelspacing=0.62,
        columnspacing=1.5,
    )
    ytitle = plan.get(
        "ylabel",
        plan["metric"] + (" (root scale)" if plan["transform"] == "root" else f" ({plan['unit']})"),
    )
    page.text(9, height / 2, ytitle, "axis_label", align="center", rotation=90)
    page.text(width / 2, height - 7, plan["axis"], "axis_label", align="center")
    return page
