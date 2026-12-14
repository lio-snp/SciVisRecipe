"""Separate a family optimum at each condition from an advance commitment."""

from math import nan
from typing import TYPE_CHECKING

from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

if TYPE_CHECKING or __package__:
    from . import traces
    from .render import Page
else:
    import traces
    from render import Page


def summarize(plan, rows):
    """Check the complete run grid before filtering. Keep all exact ties."""
    methods, pools = plan["methods"], plan["configurations"]
    keys = [(m, k) for m in methods for k in pools[m]]
    # Reuse the series check for cohort, dimension, finite values and scheduled cells.
    ids = {key: str(i) for i, key in enumerate(keys)}
    series, pairs = [], {}
    for row in rows:
        key = row["method"], row.get("config")
        if key not in ids:
            raise ValueError("Use the declared configurations for every family.")
        series.append(dict(row, method=ids[key]))
        pairs[float(row["x"])] = row["pair_id"]
    runs = dict(
        plan,
        methods=list(ids.values()),
        method="0",
        identity={v: plan["identity"][m] for (m, _), v in ids.items()},
    )
    panels, xs = traces._series(runs, series)
    facet, panel = next(iter(panels.items()))
    optimum = min if plan["direction"] == "lower" else max
    summary = []
    for x in xs:
        for method in methods:
            scores = {k: panel[x, ids[method, k]] for k in pools[method]}
            passed = {k: y for k, (y, ok) in scores.items() if ok}
            best = optimum(passed.values(), default=None)
            fixed = plan["fixed"][method]
            summary.append(
                dict(
                    facet=facet,
                    x=x,
                    pair_id=pairs[x],
                    method=method,
                    unit=plan["unit"],
                    best=best,
                    winners=" | ".join(k for k, y in passed.items() if y == best),
                    fixed=fixed,
                    fixed_value=passed.get(fixed),
                    failed=" | ".join(k for k in scores if k not in passed),
                    eligible=len(passed),
                    tested=len(scores),
                )
            )
    return summary


def draw(plan, rows, spec):
    """Use one scale throughout. NaNs break lines at measured failures."""
    table = summarize(plan, rows)
    methods = plan["methods"]
    xs = next(iter(plan["settings"].values()))
    values = {(r["method"], r["x"]): r for r in table}
    valid = [r[k] for r in table for k in ("best", "fixed_value") if r[k] is not None]
    if not valid or any(
        not any(r["fixed_value"] is not None for r in table if r["method"] == m) for m in methods
    ):
        raise ValueError("A family has no qualifying fixed observations. Use a feasibility table.")
    lo, hi = min(valid), max(valid)
    pad = 0.09 * (hi - lo or abs(hi) or 1)
    ink = spec["colors"]["ink"]
    params = spec["drawing"]
    width, h = spec["width_pt"], params["plot_height_pt"]
    by_rule = plan["variant"] == "rules"
    names = ["Pointwise best", "Fixed"] if by_rule else methods
    header = plan["reading"].get("panel_header", False)
    cols = 2 if width >= 385 else 1
    gap = 27 if header else 16
    height = 39 + (h + gap) * (3 - cols)
    page = Page(height, spec)
    page.used.update(
        panel_order=names,
        settings=xs,
        fixed=plan["fixed"],
        gaps={
            m: {k: [x for x in xs if values[m, x][k] is None] for k in ("best", "fixed_value")}
            for m in methods
        },
    )
    tick = spec["roles"]["tick"]
    font = dict(family=tick["family"], size=tick["size_pt"], weight=tick["weight"])
    modes = ["best", "fixed_value"]
    span = (width - 21) / cols - 26
    handles = []
    for i, name in enumerate(names):
        left, top = 36 + (i % cols) * (span + 26), 23 + (i // cols) * (h + gap) + 11 * header
        if header:
            page.text(left, top - 8, name, "panel_label")
        ax = page.fig.add_axes([left / width, 1 - (top + h) / height, span / width, h / height])
        ax.set_ylim(lo - pad, hi + pad)
        ax.yaxis.set_major_locator(MaxNLocator(5))
        ax.set_yticks([y for y in ax.get_yticks() if lo - pad <= y <= hi + pad])
        ax.set_xticks(xs, [str(x) for x in xs])
        ax.tick_params(direction="out", colors=ink, length=2, pad=2, width=0.45)
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set(**font)
        ax.spines[["top", "right"]].set_visible(False)
        for side in ("bottom", "left"):
            ax.spines[side].set(color=ink, lw=spec["strokes"]["axis"]["width_pt"])
        ax.grid(axis="y", color=spec["colors"]["grid"], lw=spec["strokes"]["grid"]["width_pt"])
        ax.set_axisbelow(True)
        for j in range(2):
            method, key = (methods[j], modes[i]) if by_rule else (methods[i], modes[j])
            ys = [values[method, x][key] for x in xs]
            hue = plan["identity"][method] if by_rule else (ink if j == 0 else spec["colors"]["slate"])
            # The ring is drawn underneath the square so a tie retains both symbols.
            style = dict(
                color=hue,
                lw=params["line_pt"],
                marker="o" if j else "s",
                ms=params["marker_pt"] if j else params["inner_pt"],
                mfc="white" if j else hue,
                mew=0.85 if j else 0.4,
                ls=(0, (3, 2)) if j else "-",
                zorder=3 if j else 4,
            )
            ax.plot(xs, [nan if y is None else y for y in ys], **style)
            if i == 0:
                label = method if by_rule else ["Pointwise best", "Fixed"][j]
                handles.append(Line2D([], [], label=label, **style))
    page.fig.legend(
        handles=handles,
        loc="upper center",
        frameon=False,
        ncols=2,
        prop=font,
        labelcolor=ink,
        handlelength=2.4,
        columnspacing=2,
    )
    page.text(8, height / 2, plan["y"], "axis_label", align="center", rotation=90)
    page.text(width / 2, height - 7, plan["x"], "axis_label", align="center")
    page.fig.canvas.draw()
    for ax in page.fig.axes[1:]:
        bounds = [tick.get_window_extent() for tick in ax.get_xticklabels()]
        if any(a.x1 + 2 > b.x0 for a, b in zip(bounds, bounds[1:])):
            raise ValueError("Increase the placement width to separate measured ticks.")
    return page


def caption(plan, used):
    pools = ", ".join(
        f"{m} {plan['fixed'][m]} of {len(plan['configurations'][m])}" for m in plan["methods"]
    )
    order = " then ".join(used["panel_order"])
    return (
        f"{plan['reading']['caption']} Read {order}. Fixed choices (with pool sizes) were {pools}. "
        f"The best choice can change at each setting. {plan['support']}"
    )
