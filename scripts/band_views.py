"""Show predictive sets or their local trade-off on one matched observation grid."""

from math import ceil
from typing import TYPE_CHECKING

import numpy as np
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator, FuncFormatter, FixedLocator

if TYPE_CHECKING or __package__:
    from .band_data import read_bands, rolling
    from .render import Page
else:
    from band_data import read_bands, rolling
    from render import Page


def _width_unit(plan):
    return "pp" if plan["unit"] == "%" else plan["unit"]


def caption(plan, used):
    parts = ["Synthetic example."] if plan["evidence"] == "synthetic" else []
    parts.extend([plan["reading"]["caption"], f"Forecast lead {used['horizon']}."])
    if plan["mark"] == "rolling-pair":
        parts.append(
            f"Each time marks the end of {plan['window']} consecutive observations. "
            "Coverage counts observations within the closed bounds divided by the "
            "window size. Overlapping windows are dependent."
        )
    else:
        if "landmarks" in used:
            data = used["landmarks"]
            parts.append(
                f"Crosses mark {len(data['samples'])} separate {data['role']} samples. "
                "Only evaluation circles enter coverage. Open circles mark misses. "
                "Width is the mean upper minus lower bound on the evaluation grid."
            )
        else:
            parts.append(plan["support"])
        if not plan["allocation"]["panel_header"]:
            summaries = used["summaries"]
            order = "Top to bottom" if plan["variant"] == "rows" else (
                "Left to right" if len(summaries) == 2 else "Left to right by row"
            )
            details = [
                f"{name} ({s['covered']}/{used['count']} covered, "
                f"mean width {s['mean_width']:.{plan['precision']}f} {used['width_unit']})"
                for name, s in summaries.items()
            ]
            parts.append(f"{order}, " + ", ".join(details) + ".")
    if plan["unit"] == "%":
        parts.append("Widths are in percentage points (pp).")
    return " ".join(parts)


def _fmt(value, _):
    return f"{value:g}".replace("-", "−")


def _axes(page, x, y, w, h, xlabel, ylabel):
    """Place one plot in page points. Use the resolved publication type throughout."""
    width, height = page.fig.get_size_inches() * 72
    ax = page.fig.add_axes([x / width, 1 - (y + h) / height, w / width, h / height])
    ink, gray = page.colors["ink"], page.colors["slate"]
    for side, spine in ax.spines.items():
        spine.set_visible(side in ("left", "bottom"))
        spine.set_color(gray)
        spine.set_linewidth(0.5)
    ax.set_axisbelow(True)
    ax.grid(axis="y", lw=0.36, color=page.colors["grid"], alpha=0.8)
    tick = page.spec["roles"]["tick"]
    ax.tick_params(
        direction="out",
        length=2.2,
        width=0.5,
        pad=2,
        color=gray,
        labelcolor=ink,
        labelsize=tick["size_pt"],
    )
    ax.xaxis.set_major_locator(MaxNLocator(nbins=6 if w < 300 else 8, steps=[1, 2, 2.5, 5, 10]))
    ax.yaxis.set_major_locator(MaxNLocator(nbins=4))
    for axis in [ax.xaxis, ax.yaxis]:
        axis.set_major_formatter(FuncFormatter(_fmt))
        for label in axis.get_ticklabels():
            label.set_fontfamily(tick["family"])
            label.set_fontweight(tick["weight"])
    page.record("roles", {"role": "tick", "color": "ink"})
    if xlabel:
        page.text(x + w / 2, y + h + 21, xlabel, align="center")
    else:
        ax.tick_params(labelbottom=False)
    if ylabel:
        page.text(x - 34, y + h / 2, ylabel, align="center", rotation=90)
    return ax


def _ticks(ax, guide=None):
    """Retain only visible labels for the final-size page check."""
    for axis in (ax.xaxis, ax.yaxis):
        a, b = axis.get_view_interval()
        ticks = [v for v in axis.get_majorticklocs() if a <= v <= b]
        if guide is not None and axis is ax.yaxis:
            ticks = sorted([v for v in ticks if abs(v - guide) > (b - a) * 0.12] + [guide])
        axis.set_major_locator(FixedLocator(ticks))
        if ticks:
            digits = max(len(f"{v:.8f}".rstrip("0").split(".")[1]) for v in ticks)
            if digits < 5:

                def label(v, _, places=digits):
                    return f"{v:.{places}f}".replace("-", "−")

                axis.set_major_formatter(FuncFormatter(label))


def _start(plan, rows, spec, height):
    series = read_bands(plan, rows)
    first = next(iter(series.values()))
    page = Page(height, spec)
    page.used.update(
        facet=first.facet,
        horizon=first.horizon,
        count=len(first.x),
        unit=plan["unit"],
        width_unit=_width_unit(plan),
        summaries={
            m: dict(
                covered=int(b.hit.sum()),
                mean_width=float(b.width.mean()),
                below=int(np.sum(b.observed < b.lower)),
                above=int(np.sum(b.observed > b.upper)),
            )
            for m, b in series.items()
        },
    )
    return series, page


def prediction_bands(plan, rows, spec):
    """Repeat the observation path and common limits. Only the envelope varies."""
    width, n = spec["width_pt"], len(plan["identity"])
    columns = 1 if plan["variant"] == "rows" else 2
    if columns == 2 and width < 420:
        raise ValueError("Place the stacked proposal at single-column width.")
    levels = ceil(n / columns)
    plot_h = 103 if columns > 1 or width < 360 else 94
    header = plan["allocation"]["panel_header"]
    top, gap = (19, 28) if header else (6, 13)
    stride = plot_h + gap
    series, page = _start(plan, rows, spec, top + (levels - 1) * stride + plot_h + 28)
    page.used["summary_location"] = plan["allocation"]["summary_location"]
    drawing = spec["drawing"]
    first = next(iter(series.values()))
    low = min(first.observed.min(), min(b.lower.min() for b in series.values()))
    high = max(first.observed.max(), max(b.upper.max() for b in series.values()))
    if "landmarks" in drawing:
        data = plan["landmarks"]
        points = data["samples"]
        if data["facet"] != first.facet or data["unit"] != plan["unit"]:
            raise ValueError("Match the support facet and unit to the evaluation series.")
        if {p["id"].strip() for p in points}.intersection(i.strip() for i in first.pair_ids):
            raise ValueError("Keep support and evaluation IDs disjoint.")
        tx, ty = zip(*[(p["x"], p["value"]) for p in points])
        if min(tx) < first.x[0] or max(tx) > first.x[-1]:
            raise ValueError("Supply support times within the plotted evaluation range.")
        low, high = min(low, min(ty)), max(high, max(ty))
        page.used["landmarks"] = data
        spec["transfer"]["extension"] = plan["lesson"]["extension"]
    margin = 0.075 * (high - low) or 1
    gutter = 27
    w = (width - 52 - (columns - 1) * gutter) / columns
    ink = page.colors["ink"]
    for i, (method, band) in enumerate(series.items()):
        row, col = divmod(i, columns)
        x, y = 43 + col * (w + gutter), top + row * stride
        rgb = plan["identity"][method]
        if header:
            label = page.text(x, y - 12, method, "panel_title")
            stats = (
                f"{band.hit.sum()}/{len(band.x)} covered   ·   "
                f"width {band.width.mean():.{plan['precision']}f} {_width_unit(plan)}"
            )
            note = page.text(x + w, y - 12, stats, "annotation", align="right")
            if label.get_window_extent().x1 + 5 >= note.get_window_extent().x0:
                raise ValueError("Use the caption or a wider placement for the method and values.")
        bottom = row == levels - 1 or i + columns >= n
        ax = _axes(page, x, y, w, plot_h, plan["x"] if bottom else "", "" if col else plan["y"])
        if col:
            ax.tick_params(labelleft=False)
        ax.set_ylim(low - margin, high + margin)
        ax.margins(x=0.018)
        ax.fill_between(band.x, band.lower, band.upper, color=rgb, lw=0, alpha=drawing["alpha"])
        for bound in (band.lower, band.upper):
            ax.plot(band.x, bound, color=rgb, lw=drawing["edge_pt"])
        for inside in (True, False):
            mask = band.hit == inside
            hollow = not inside and drawing["miss"] == "open"
            ax.plot(
                band.x[mask],
                band.observed[mask],
                "o",
                ms=drawing["point_pt"] + hollow,
                mew=0.65 if hollow else 0,
                mec=ink,
                mfc="white" if hollow else ink,
            )
        if "landmarks" in drawing:
            style = drawing["landmarks"]
            ax.plot(tx, ty, "x", ms=style["size_pt"], mew=style["stroke_pt"], color=ink, zorder=3)
        _ticks(ax)
    return page


def rolling_pair(plan, rows, spec):
    """Align full trailing windows by right endpoint with a guide only for coverage."""
    width = spec["width_pt"]
    stacked = width < 420
    h = 95
    series, page = _start(plan, rows, spec, 282 if stacked else 150)
    window = plan["window"]
    values = {m: rolling(b, window) for m, b in series.items()}
    page.used.update(
        window=window,
        window_end="inclusive",
        target_fraction=plan["target"],
        first_endpoint=float(next(iter(values.values()))[0][0]),
    )
    keys, drawing = [], spec["drawing"]
    target = plan["target"] * 100
    other_styles = [(0, drawing["secondary_dash"]), ":", "-."]
    for col, ylabel in enumerate(["Rolling coverage (%)", f"Mean width ({_width_unit(plan)})"]):
        span = width if stacked else (width - 9) / 2
        x = 43 if stacked else 43 + col * (span + 9)
        y = 24 + (132 * col if stacked else 0)
        label = drawing["window_label"]
        axis = plan["x"] if label.casefold() in plan["x"].casefold() else f"{label} · {plan['x']}"
        ax = _axes(page, x, y, span - 53, h, axis, ylabel)
        if not col:
            ax.axhline(target, lw=drawing["target_pt"], color=page.colors["slate"], ls=(0, (2, 2)))
            smallest = min(target, min(v[1].min() * 100 for v in values.values()))
            ax.set_ylim(max(-3, smallest - 7), 104)
        ax.margins(x=0.015, y=0.12)
        secondary = iter(other_styles)
        for m, (times, rates, widths) in values.items():
            (line,) = ax.plot(
                times,
                widths if col else 100 * rates,
                color=plan["identity"][m],
                zorder=3 if m != plan["method"] else 2,
                lw=drawing["line_pt"],
                ls="-" if m == plan["method"] else next(secondary),
            )
            if not col:
                keys.append(line)
        _ticks(ax, None if col else target)
    keys.append(Line2D([], [], color=page.colors["slate"], lw=drawing["target_pt"], ls=(0, (2, 2))))
    role = spec["roles"]["legend"]
    page.record("roles", dict(role="legend", color="ink"))
    legend = page.fig.legend(
        keys,
        [*series, f"{target:g}% target"],
        loc="upper center",
        prop=dict(family=role["family"], size=role["size_pt"], weight=role["weight"]),
        labelcolor=page.colors["ink"],
        frameon=False,
        ncol=len(keys),
        handlelength=2.1,
    )
    if legend.get_window_extent().width > page.fig.bbox.width:
        raise ValueError("Allow more width for the method key.")
    return page
