"""Paired ratios on a complete, equally spaced integer grid at paper width."""

from itertools import groupby
from math import ceil, floor, isclose, isfinite, log10
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .render import Page
else:
    from render import Page
from matplotlib.lines import Line2D
from matplotlib.ticker import NullLocator


def _direct_ratio(plan):
    reading = plan.get("reading", {})
    return any("anchor_ratio" in needs for needs in (
        plan.get("must", []), reading.get("primary", []), reading.get("local", [])
    ))


def _points(rows, plan):
    """Convert validated comparisons to display coordinates without imputing support."""
    if plan["reference"]["kind"] not in ("fixed", "changing"):
        raise ValueError("A ratio series needs a fixed or changing denominator.")
    facets: dict[str, dict[int, tuple[float | None, str, bool, bool]]] = {}
    fixed = plan["reference"]["kind"] == "fixed"
    for r in rows:
        points = facets.setdefault(r["facet"], {})
        x = int(r["x"])
        if x in points or any(r[k] not in ("1", "0") for k in ("focal_ok", "ref_ok")):
            raise ValueError("Supply one row per facet and condition, with binary pass flags.")
        own, other = r["focal_ok"] == "1", r["ref_ok"] == "1"
        ref = r["ref"]
        if ref == plan["method"]:
            raise ValueError("The focal method cannot be its own comparator.")
        if fixed and (ref != plan["reference"]["name"] or ref not in plan["identity"]):
            raise ValueError("The denominator does not match the fixed comparator.")
        v = float(r["value"]) if r["value"] not in ("", None) else None
        if v is not None:
            numerator, denominator = float(r["numerator"]), float(r["denominator"])
            if (
                not isfinite(numerator)
                or not isfinite(denominator)
                or denominator <= 0
                or not isclose(v, numerator / denominator, rel_tol=1e-10)
            ):
                raise ValueError("The ratio must match the two positive native operands.")
        if other and (not ref or ref not in plan["identity"]):
            raise ValueError("Identify every eligible denominator in the method palette.")
        if own and other and (not ref or v is None):
            raise ValueError("A passing pair needs a named denominator and a ratio.")
        if v is not None and (not isfinite(v) or v <= 0):
            raise ValueError("Use positive finite ratios.")
        points[x] = (v, ref, own, other)
    if not facets:
        raise ValueError("At least one panel is required.")
    grid = sorted(next(iter(facets.values())))
    if (
        len(grid) < 2
        or grid != list(range(grid[0], grid[-1] + 1))
        or any(sorted(d) != grid for d in facets.values())
    ):
        raise ValueError("Include every integer target, even across missing stretches.")
    if not set(plan.get("landmarks", {})).issubset(facets):
        raise ValueError("Unknown landmark facet.")
    if not set(plan["annotations"]).issubset(grid):
        raise ValueError("Annotate measured conditions only.")
    if _direct_ratio(plan):
        if any(
            not (series[x][2] and series[x][3]) for series in facets.values() for x in plan["annotations"]
        ):
            raise ValueError("A requested direct ratio needs a qualified pair at each anchor.")
    return facets, grid


def _ranges(xs):
    """Format the exact support, without merging across gaps."""
    groups = groupby(enumerate(xs), lambda pair: pair[1] - pair[0])
    runs = [tuple(x for i, x in run) for _, run in groups]
    return ", ".join(str(r[0]) if len(r) == 1 else f"{r[0]}–{r[-1]}" for r in runs) or "none"


def _limits(ax, values, changing):
    if changing:
        lo, hi = min([1, *values]), max([1, *values])
        ax.set_yscale("log")
        if lo < 0.125 or hi > 4:
            bottom, top = floor(log10(lo)), ceil(log10(hi))
            ticks = [10.0**i for i in range(bottom, top + 1)]
            ax.set_ylim(min(ticks) / 3, max(ticks) * 1.6)
        else:
            ticks = [0.125, 0.25, 0.5, 1, 2, 4]
            ax.set_ylim(0.085, 4.6)
    else:
        peak = max([1, *values])
        step = next((n for n in (0.25, 0.5, 1, 2, 5, 10) if 6 * n >= peak), ceil(peak / 6))
        ticks = sorted({1, *(k * step for k in range(1, ceil(peak / step) + 1))})
        ax.set_ylim(0, ticks[-1] * 1.04)
    ax.set_yticks(ticks, [f"{v:g}" for v in ticks])
    ax.yaxis.set_minor_locator(NullLocator())


def _ratio(v, digits):
    return (f"{v:.{digits}f}" if round(v, digits) else f"{v:.2g}") + "×"


def _callouts(ax, d, marked, width, height, digits, color, font):
    """Use the emptier side of each sampled value, in physical points."""
    zero, high = ax.get_ylim()
    left, right = ax.get_xlim()

    def to_y(v):
        if ax.get_yscale() == "log":
            return height * log10(v / zero) / log10(high / zero)
        return height * (v - zero) / (high - zero)

    taken = [to_y(1)]
    for x in marked:
        v = d[x][0]
        side = -1 if x > (left + right) / 2 else 1
        neighbors = [
            to_y(row[0])
            for k, row in d.items()
            if row[0] is not None and 12 < side * (k - x) * width / (right - left) < 76
        ]
        spots = range(8, height - 6)

        def cost(y):
            near_label = min(abs(y - loc) for loc in taken)
            near_data = min([abs(y - loc) for loc in neighbors] + [height])
            distance = abs(y - to_y(v))
            return 8 * max(0, 12 - near_label) + 6 * max(0, 10 - near_data) + abs(distance - 10)

        label_y = min(spots, key=cost)
        taken.append(label_y)
        ax.annotate(
            f"{x}: {_ratio(v, digits)}",
            xy=(x, v),
            xytext=(side * 21, label_y - to_y(v)),
            textcoords="offset points",
            ha="right" if side < 0 else "left",
            va="center",
            color=color,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.4),
            arrowprops=dict(arrowstyle="-", color=color, lw=0.6),
            **font,
        )


def _tracks(fig, ax, panel, grid, keys, left, bottom, width, height, aw, text):
    for j, (label, fill) in enumerate(keys):
        y = bottom - 5 - j * 7
        band = fig.add_axes((left / width, (y - 2.25) / height, aw / width, 4.5 / height))
        band.set_xlim(ax.get_xlim())
        band.set_ylim(0, 1)
        band.set_axis_off()
        # A single rectangle per uninterrupted run prevents hairlines in vector viewers.
        for state, group in groupby(grid, lambda x: panel[x][j + 2]):
            run = list(group)
            band.axvspan(run[0] - 0.5, run[-1] + 0.5, color=fill[state], lw=0)
        text(left - 4, y, label, color=fill[True], align="right")


def draw(plan, rows, style):
    """Render a changing reference sweep or a fixed-reference diagnostic."""
    facets, grid = _points(rows, plan)
    changing = plan["reference"]["kind"] == "changing"
    ref = plan["reference"]["name"]
    method = plan["method"]
    identities = plan["identity"]
    colors = style["colors"]
    ink, slate, guide = (colors[k] for k in ("ink", "slate", "grid"))
    focal = identities[method]
    strokes = style["strokes"]
    marks = plan["annotations"]
    replay = style["style"] in ("auto", "legacy", "previous-auto")
    identify = replay or len(facets) > 1 or plan.get("reading", {}).get("panel_header", False)
    ranges = plan.get("show_ranges", replay and "reading" not in plan)
    # Reserve a line only when it carries a distinction the reader needs.
    header = 11 * (int(identify) + int(ranges))
    if replay:
        header = 22 if changing else 11
    digits = plan["precision"]
    columns = min(3 if changing else 2, len(facets))
    stride = (112 if changing else 126) + header
    width = plan.get("width_pt", style["width_pt"])
    height = 36 + stride * ceil(len(facets) / columns)
    page = Page(height, style)
    fig = page.fig
    left = 43 if changing else 56
    gap = left - 1
    aw = (width - left - (columns - 1) * gap - 5) / columns

    def font(role):
        spec = style["roles"][role]
        return dict(family=spec["family"], weight=spec["weight"], size=spec["size_pt"])

    def text(x, y, label, role="annotation", color=ink, align="left"):
        fig.text(x / width, y / height, label, ha=align, va="center", color=color, **font(role))

    text(1, height - 7, f"{method} / {ref}", "axis_label", focal if replay else ink)
    ylabel = plan["y"] + (" (log scale)" if changing else "")
    fig.text(
        5.5 / width, 0.49, ylabel, rotation=90, va="center", ha="center", color=ink, **font("axis_label")
    )
    text(width / 2, 5.5, plan["axis"], "axis_label", align="center")
    styles = {}
    if changing:
        names = sorted({refname for d in facets.values() for _, refname, a, b in d.values() if a and b})
        # Bind shape to the paper palette so subsetting an experiment keeps its keys.
        symbols = ("^", "o", "s", "D", "v", "P")
        markers = {k: symbols[i % len(symbols)] for i, k in enumerate(sorted(set(identities) - {method}))}
        if len({markers[k] for k in names}) != len(names):
            raise ValueError("Split the sweep to distinguish the displayed denominators.")
        for name in names:
            symbol = markers[name]
            hollow = symbol in ("s", "v", "D")
            styles[name] = dict(
                marker=symbol,
                ms=3.5 if hollow else 3.9,
                mfc=colors["white"] if hollow else identities[name],
                mec=identities[name],
                mew=0.95 if hollow else 0,
            )
        keys = [Line2D([], [], label=f"vs {name}", ls="none", **styles[name]) for name in names]
    else:
        keys = [
            Line2D([], [], label="Both pass", color=focal, marker="o", ms=2.5, lw=1.1),
            Line2D([], [], label="Unqualified ratio", color=slate, lw=0.95, ls=":"),
        ]
    keys.extend(
        [Line2D([], [], label="Pass", color=slate, lw=4), Line2D([], [], label="Miss", color=guide, lw=4)]
    )
    page.legend(
        handles=keys,
        loc="center right",
        bbox_to_anchor=(0.994, 1 - 7 / height),
        ncol=len(keys),
        handlelength=1.45,
        columnspacing=1.8,
        handletextpad=0.45,
        borderaxespad=0,
        prop=font("legend"),
        labelcolor=ink,
    )

    shared = [v for d in facets.values() for v, *_ in d.values() if v is not None]
    ticks = [x for x in grid if x % (5 if len(grid) <= 20 else 10) == 0]
    ticks = sorted(set(ticks + [grid[0], grid[-1]]))
    for i, (facet, d) in enumerate(facets.items()):
        x0 = left + (aw + gap) * (i % columns)
        top = height - 25 - stride * (i // columns)
        h = 72 if changing else 87
        bottom = top - header - h
        ax = fig.add_axes((x0 / width, bottom / height, aw / width, h / height))
        good = [x for x in grid if d[x][2] and d[x][3]]
        if identify:
            text(x0, top, facet, "panel_label" if replay else "condition")
        if replay and changing:
            if ranges:
                text(x0, top - 10, f"Both pass  {_ranges(good)}", color=slate)
            notes = [f"{x}: {_ratio(d[x][0], digits)}" if x in good else f"{x}: no pair" for x in marks]
            text(x0 + aw, top, ", ".join(notes), color=focal, align="right")
        elif replay and ranges:
            text(x0 + aw, top, f"Both pass  {_ranges(good)}", color=focal, align="right")
        elif not replay:
            if ranges:
                text(x0 + aw, top - (header - 11), f"Both pass  {_ranges(good)}", align="right")
            page.used.setdefault("support", {})[facet] = dict(
                focal=_ranges([x for x in grid if d[x][2]]),
                reference=_ranges([x for x in grid if d[x][3]]),
                joint=_ranges(good),
                anchors={str(x): d[x][0] if x in good else None for x in marks},
            )
        ax.set_xlim(grid[0] - 0.5, grid[-1] + 0.5)
        _limits(ax, [d[x][0] for x in good] if changing else shared, changing)
        ax.spines["bottom"].set_position(("outward", 17))
        ax.set_xticks(ticks)
        ax.tick_params(direction="out", length=2, width=0.5, pad=2, colors=ink)
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set(**font("tick"))
        # The bottom axis sits below the qualification rows, outside the data area.
        page.plot_frame(ax, open_color="slate", continuous=False)
        ax.grid(axis="y", color=guide, lw=strokes["grid"]["width_pt"])
        ax.set_axisbelow(True)
        ax.axhline(1, lw=strokes["reference"]["width_pt"], ls=(0, (3, 2)), color=slate)
        for x in marks:
            if x in grid and changing and plan.get("guides", "reading" not in plan):
                ax.axvline(x, color=guide, lw=0.7)
        for x in grid:
            v, name, _, _ = d[x]
            if x in good:
                if x - 1 in good and d[x - 1][1] == name:
                    ax.plot(
                        [x - 1, x],
                        [d[x - 1][0], v],
                        color=focal,
                        lw=strokes["primary"]["width_pt"],
                        zorder=3,
                    )
                marker = styles[name] if changing else dict(marker="o", ms=2.5, color=focal, mew=0)
                ax.plot(x, v, ls="none", zorder=4, **marker)
            elif not changing and v is not None:
                if x - 1 in d and x - 1 not in good and d[x - 1][0] is not None:
                    ax.plot([x - 1, x], [d[x - 1][0], v], color=slate, lw=0.7, ls=":")
                ax.plot(x, v, "o", ms=1.4, mew=0, color=slate)
        tracks = [
            (method, [guide, focal]),
            ("Ext." if changing else ref, [guide, slate if changing else identities[ref]]),
        ]
        _tracks(fig, ax, d, grid, tracks, x0, bottom, width, height, aw, text)
        extra = plan.get("landmarks", {}).get(facet, []) if changing else marks
        if any(x not in good for x in extra):
            raise ValueError("Only annotate eligible effects")
        if changing and not replay and _direct_ratio(plan):
            extra = list(dict.fromkeys([*extra, *marks]))
        _callouts(ax, d, extra, aw, h, digits, focal if replay else ink, font("annotation"))
    return page
