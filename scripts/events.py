"""Match two predictions to one measured trajectory and an independent clock."""

from typing import TYPE_CHECKING

from matplotlib.ticker import MaxNLocator

if TYPE_CHECKING or __package__:
    from .band_data import _number
    from .band_views import _axes, _ticks
    from .comparison import event_issues
    from .render import Page
else:
    from band_data import _number
    from band_views import _axes, _ticks
    from comparison import event_issues
    from render import Page


def series(plan, rows):
    """Check a complete, regular schedule and a one-to-one sample/time join."""
    issues = event_issues(plan)
    if issues:
        raise ValueError(issues[0])
    (facet, xs), = plan["settings"].items()
    observations: dict[float, tuple[str, float]] = {}
    estimates: dict[str, dict[float, float]] = {m: {} for m in plan["methods"]}
    for row in rows:
        m, pair = row.get("method"), row.get("pair_id")
        x, y, value = (_number(row, k) for k in ("x", "observed", "value"))
        if (row.get("facet"), row.get("time_unit"), row.get("unit")) != (
                facet, plan["event"]["unit"], plan["unit"]):
            raise ValueError("Match one run, clock unit and native response unit.")
        if row.get("horizon") != plan.get("horizon") or row.get("ok", "1") != "1":
            raise ValueError("Match any declared lead and use only unfiltered observations.")
        if not pair or not pair.strip() or observations.setdefault(x, (pair, y)) != (pair, y):
            raise ValueError("Match sample IDs and observations across both predictions.")
        if m not in estimates or x in estimates[m]:
            raise ValueError("Supply one value per named prediction and sample.")
        estimates[m][x] = value
    if any(v.keys() != set(xs) for v in estimates.values()) or len({v[0] for v in observations.values()}) != len(xs):
        raise ValueError("Match every scheduled time with one unique sample and both predictions.")
    return xs, [observations[x][1] for x in xs], {m: [v[x] for x in xs] for m, v in estimates.items()}


def caption(plan):
    e = plan["event"]
    prefix = "Synthetic example. " if plan["evidence"] == "synthetic" else ""
    order = " Top to bottom, " + " and ".join(plan["methods"]) + "." if plan["variant"] == "aligned" else ""
    return (prefix + plan["reading"]["caption"] + order + " " + plan["support"]
            + f" The thick segment marks [{e['onset']}, {e['stop']}) {e['unit']}, including onset "
            "and excluding the stop. Lines connect samples as visual guides.")


def draw(plan, rows, spec):
    xs, observed, estimates = series(plan, rows)
    style = plan["lesson"]["drawing"]
    e, methods = plan["event"], plan["methods"]
    split = plan["variant"] == "aligned"
    groups = [[m] for m in methods] if split else [methods]
    w, h = spec["width_pt"], 87 if split else 121
    bottom = 19 + len(groups) * h + (len(groups) - 1) * 10
    page = Page(bottom + 43, spec)
    page.used.update(variant=plan["variant"], event=e, stop_exclusive=True, count=len(xs),
                     method_order=methods, unit=plan["unit"], evidence=plan["evidence"],
                     active_samples=[x for x in xs if e["onset"] <= x < e["stop"]])
    values = observed + sum(estimates.values(), [])
    margin = (max(values) - min(values)) * 0.085 or 1
    ink = page.colors["ink"]
    # Leave four points around the end markers. The clock uses the same transform.
    pad = 4 * (xs[-1] - xs[0]) / (w - 55 - 8) if "plot_frames" in spec else 0
    limits = (xs[0] - pad, xs[-1] + pad)
    keys = {}
    for i, group in enumerate(groups):
        ax = _axes(page, 43, 19 + i * (h + 10), w - 55, h, "", plan["y"])
        ax.set_xlim(*limits)
        ax.set_ylim(min(values) - margin, max(values) + margin)
        ax.tick_params(bottom=False)
        if "plot_frames" not in spec:
            ax.spines["bottom"].set_visible(False)
        for m in group:
            focal = m == plan["method"]
            keys[m], = ax.plot(xs, estimates[m], color=plan["identity"][m], lw=style["prediction_pt"],
                               ls="-" if focal else (0, (4, 2)), marker="s" if focal else "^",
                               ms=3.5, mew=0.8, mfc="white", clip_on=False)
        keys["Observed"], = ax.plot(xs, observed, color=ink, lw=style["reference_pt"], marker="o",
                                    ms=2.7, mew=0, clip_on=False)
        ax.yaxis.set_major_locator(MaxNLocator(5, steps=[1, 2, 2.5, 5, 10]))
        _ticks(ax)
    tick = spec["roles"]["tick"]
    names = ["Observed", *methods]
    page.legend([keys[n] for n in names], names, ncol=3, loc="upper center",
                labelcolor=ink, prop=dict(size=tick["size_pt"], family=tick["family"]))
    # This axis shares time, but has no response coordinates or y ticks.
    clock = _axes(page, 43, bottom + 5, w - 55, 8, plan["x"], "")
    clock.set_xlim(*limits)
    clock.set_yticks([])
    clock.spines[:].set_visible(False)
    clock.set_ylim(0, 1)
    clock.plot([xs[0], xs[-1]], [0, 0], color=page.colors["slate"], lw=0.65, clip_on=False)
    clock.plot([e["onset"], e["stop"]], [0, 0], color=page.colors["violet"],
               solid_capstyle="butt", lw=style["event_pt"], clip_on=False)
    page.text(36, bottom + 13, "Event", "tick", align="right")
    boundaries = {e["onset"], e["stop"]}
    stride = max(1, round((len(xs) - 1) / (11 if w >= 420 else 6)))
    ticks = [x for x in xs[::stride] if min(abs(x - t) for t in boundaries)
             >= (xs[-1] - xs[0]) * 20 / (w - 55)]
    clock.set_xticks(sorted([*ticks, *boundaries]))
    _ticks(clock)
    return page
