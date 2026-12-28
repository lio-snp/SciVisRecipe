"""Continuous method identities on matched conditions, with local or aligned status."""

from itertools import groupby
from math import ceil, isfinite, log10
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .render import Page
else:
    from render import Page

from matplotlib.font_manager import FontProperties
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
    facets: dict[str, dict[tuple[float, str], tuple[float, bool]]] = {}
    keys: dict[tuple[str, float], tuple[str, int]] = {}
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
        if not pair or not pair.strip() or keys.setdefault((facet, x), (pair, d)) != (pair, d):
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
    settings = plan.get("settings", dict.fromkeys(facets, xs))
    if set(settings) != set(facets):
        raise ValueError("Match the declared populations.")
    for facet, panel in facets.items():
        grid = settings[facet]
        if ({x for x, _ in panel} != set(grid) or len(panel) != len(grid) * len(methods)
                or len({keys[facet, x][1] for x in grid}) != 1):
            raise ValueError("Require a complete grid and constant dimension per facet.")
    return {name: facets[name] for name in settings}, xs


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


def _best_settings(plan, panel, xs):
    """Keep all equal extrema of each series on its own observed domain."""
    choose = {"lower": min, "higher": max}[plan["direction"]]
    result = {}
    for method, ref in plan["reference_settings"]["values"].items():
        values = {x: panel[x, method][0] for x in xs}
        best = choose(values.values())
        result[method] = dict(reference_x=ref, reference_value=values[ref], best_value=best,
                              best_x=[x for x in xs if values[x] == best])
    return result


def _checkpoint_rows(plan, rows, spec, panels, xs):
    """Use one coordinate system for both sample groups, including flat responses."""
    states: dict[float, str] = {}
    samples: dict[str, str] = {}
    for row in rows:
        x, facet = float(row["x"]), row["facet"]
        sample = (row.get("sample_id") or "").strip()
        if (row.get("unit") != plan["unit"] or float(row["value"]) < 0 or int(row["d"]) != 1
                or not sample or samples.setdefault(facet, sample) != sample
                or states.setdefault(x, row["pair_id"]) != row["pair_id"]):
            raise ValueError("Match saved states, fixed samples and native nonnegative error units.")
    if len(set(samples.values())) != 2 or len(set(states.values())) != len(xs):
        raise ValueError("Use distinct sample groups and one unique state key per checkpoint.")

    variant, methods = plan["variant"], plan["methods"]
    by_method = variant == "by-condition"
    log = variant != "linear"
    groups = {"held_out": "Held-out", "fitting": "Fitting"}
    drawing = spec["drawing"]
    spec["transfer"]["extension"] = plan["lesson"]["extension"]
    width = spec["width_pt"]
    h, gap = drawing["row_pt"], drawing["gap_pt"]
    height = 27 + 2 * h + gap + 29
    page = Page(height, spec)
    ink = spec["colors"]["ink"]
    maximum = max(y for panel in panels.values() for y, _ in panel.values()) or 1
    panels_in_order = methods if by_method else list(groups)
    page.used.update(variant=variant, panel_order=panels_in_order, method_order=methods,
                     x_scale="log" if log else "linear", checkpoints=xs, sample_ids=samples,
                     state_ids=[states[x] for x in xs], unit=plan["unit"], traces=[])
    # Select nearby saved states on the actual axis. Keep both endpoints.
    positions = [log10(x) if log else x for x in xs]
    span = positions[-1] - positions[0]
    ticks = [xs[0]]
    previous = positions[0]
    intervals = 5 if log else 4
    for i in range(1, intervals):
        target = positions[0] + i * span / intervals
        j = min(range(len(xs)), key=lambda k: abs(positions[k] - target))
        if min(positions[j] - previous, positions[-1] - positions[j]) > span / 8:
            ticks.append(xs[j])
            previous = positions[j]
    ticks.append(xs[-1])
    labels = [str(int(x)) if x.is_integer() else str(x) for x in ticks]

    def font(role):
        style = spec["roles"][role]
        return dict(family=style["family"], size=style["size_pt"], weight=style["weight"])

    # Reserve the width of the terminal tick before aligning both rows.
    renderer = page.fig.canvas.get_renderer()
    end_width, _, _ = renderer.get_text_width_height_descent(
        labels[-1], FontProperties(**font("tick")), ismath=False)
    right = max(12, 2 + end_width * 36 / page.fig.dpi)
    handles = []
    for i, key in enumerate(panels_in_order):
        top = 27 + i * (h + gap)
        ax = page.fig.add_axes((40 / width, 1 - (top + h) / height, (width - 40 - right) / width, h / height))
        if log:
            ax.set_xscale("log")
        ax.minorticks_off()
        ax.set_xticks(ticks, labels)
        ax.set_ylim(-0.035 * maximum, maximum * 1.055)
        yticks = MaxNLocator(4).tick_values(0, maximum)
        ax.set_yticks([v for v in yticks if 0 <= v <= maximum * 1.05])
        ax.tick_params(labelbottom=bool(i), colors=ink, length=2, width=0.45, pad=2)
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set(**font("tick"))
        page.plot_frame(ax)
        name = key if by_method else groups[key]
        page.text(13, top + h/2, f"{name}\n{plan['metric']} ({plan['unit']})",
                  "axis_label", rotation=90, align="center", linespacing=1)
        for j, other in enumerate(groups if by_method else methods):
            method, group = (key, other) if by_method else (other, key)
            color = plan["identity"][method]
            style = dict(lw=drawing["line_pt"], ls=(0, drawing["dash_pt"]) if j else "-")
            values = [panels[group][x, method][0] for x in xs]
            ax.plot(xs, values, color=color, **style)
            page.used["traces"].append(dict(group=group, method=method, color=color, values=values))
            if not i:
                handles.append(Line2D([], [], label=groups[other] if by_method else method,
                                      color=ink if by_method else color, **style))
        ax.margins(x=0.015)
    page.legend(handles=handles, ncol=2, loc="center", bbox_to_anchor=(0.5, 1 - 12/height),
                prop=font("legend"), labelcolor=ink, handlelength=2.3)
    page.text(width/2, height-7, plan["axis"] + (" (log scale)" if log else ""),
              "axis_label", align="center")
    page.fig.canvas.draw()
    boxes = [label.get_window_extent() for label in ax.get_xticklabels()]
    if any(a.x1 + 2 > b.x0 for a, b in zip(boxes, boxes[1:])):
        raise ValueError("Checkpoint ticks collide. Widen the placement or use another view.")
    return page


def draw(plan, rows, spec):
    """Draw all traces, preserving values at unsupported settings as descriptive context."""
    panels, xs = _series(plan, rows)
    methods, focal = plan["methods"], plan["method"]
    qualified = plan["eligibility"] != "none"
    variant = plan.get("variant", "overlay")
    if variant in ("checkpoints", "linear", "by-condition"):
        return _checkpoint_rows(plan, rows, spec, panels, xs)
    if variant not in ("overlay", "aligned", "sampled"):
        raise ValueError("Unknown series layout.")
    sampled = variant == "sampled"
    roles = spec["drawing"].get("landmarks") if sampled else None
    replay = spec["style"] in ("auto", "legacy", "previous-auto")
    # Sampled captions already name every panel in order. Other multi-panel
    # views need a short ID to match each curve to its condition or table row.
    identify = plan.get("reading", {}).get("panel_header", False)
    caption_only = not identify and (sampled or (not replay and len(panels) == 1))
    strip = variant == "aligned" and qualified
    split = variant == "aligned" and not qualified
    width = spec["width_pt"]
    colors, strokes = spec["colors"], spec["strokes"]
    ink, grid = colors["ink"], colors["grid"]
    cols = min(len(panels), 3 if width >= 430 else 2 if width >= 310 else 1)
    if split or sampled:
        cols = min(cols, 2)
    if sampled and width < 400:
        cols = 1
    nrows = ceil(len(panels) / cols)
    inset = len(panels) < cols * nrows and not split
    status_h = 4 * len(methods) + 5 if strip else 0
    plot_h = 108 if sampled else (86 if not split else 50 * len(methods))
    stride = plot_h + status_h + (26 if caption_only else 39)
    legend_cols = (5 if roles else 4) if width >= 430 else 2
    legend_rows = ceil((len(methods) + (3 if roles else 2 * qualified)) / legend_cols)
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
    if not replay:
        page.used["panel_order"] = list(panels)

    def font(role):
        style = spec["roles"][role]
        return dict(family=style["family"], size=style["size_pt"], weight=style["weight"])

    baselines = [m for m in methods if m != focal]
    shapes = dict(zip(baselines, "oDs^v"))
    shapes[focal] = "*"
    lines = dict(zip(baselines, ["--", ":", (0, (4, 1.5, 1, 1.5)), (0, (6, 2)), (0, (2, 1, 2, 2))]))
    lines[focal] = "-"
    if sampled:
        drawing = spec["drawing"]
        shapes = dict(zip(methods, "so"))
        page.used.update(settings=plan["settings"], ties={}, panel_order=list(panels))
        del page.used["marked_conditions"]

    if roles:
        spec["transfer"]["extension"] = plan["lesson"]["extension"]
        page.used.update(reference_settings=plan["reference_settings"], direction=plan["direction"],
                         by_method={})
        symbols = {
            "Sample": dict(marker="o", ms=roles["sample_pt"], mew=0),
            "Predeclared": dict(marker="o", ms=roles["reference_pt"], mfc="white", mew=roles["stroke_pt"]),
            "Best tested": dict(marker="D", ms=roles["diamond_pt"], mew=0),
            "Both": dict(marker="D", ms=roles["both_pt"], mfc="white", mew=roles["stroke_pt"]),
        }
        active = set()

    def style(name):
        if roles:
            return dict(color=plan["identity"][name], ls="-" if name == methods[0] else "--",
                        lw=drawing["line_pt"])
        if sampled:
            return dict(color=plan["identity"][name], ls="-", lw=drawing["line_pt"])
        return dict(
            color=plan["identity"][name],
            ls=lines[name],
            lw=strokes["primary"]["width_pt"] * (1.3 if name == focal else 0.77),
        )

    def point(name):
        if roles:
            return symbols["Sample"]
        if sampled:
            size = drawing["square_pt" if shapes[name] == "s" else "circle_pt"]
            return dict(marker=shapes[name], ms=size, mew=0)
        return dict(marker=shapes[name], ms=5.5 if name == focal else 3.2, mew=0.55)

    def frame(names, x, top, h, bottom, cut=None):
        ax = fig.add_axes((x / width, 1 - (top + h) / height, span / width, h / height))
        ax.set_xlim(*limits)
        if roles:
            values = [value for group in panels.values() for value, _ in group.values()]
        else:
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
        if sampled:
            ax.set_xticks(ticks, [str(v) for v in ticks])
        # An offset eligibility strip or a broken axis needs an open boundary.
        page.plot_frame(ax, continuous=cut is None and not status_h)
        if bottom:
            ax.spines["bottom"].set_position(("outward", status_h))
        elif cut is not None or status_h or "plot_frames" not in spec:
            ax.spines["bottom"].set_visible(False)
        ax.tick_params(direction="out", colors=ink, length=2, width=0.45, pad=2)
        for label in ax.get_xticklabels() + ax.get_yticklabels():
            label.set(**font("tick"))
        ax.grid(axis="both" if sampled else "y", lw=strokes["grid"]["width_pt"], color=grid)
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
        if sampled:
            xs = ticks = marks = plan["settings"][facet]
            margin = (xs[-1] - xs[0]) * 0.055
            limits = xs[0] - margin, xs[-1] + margin
        if caption_only:
            top -= 13
        else:
            page.text(x, top - 10, facet, "panel_label" if replay else "condition")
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
            if sampled:
                square, circle = methods
                ties = [t for t in xs if panel[t, square][0] == panel[t, circle][0]]
                page.used["ties"][facet] = ties
                if roles:
                    results = _best_settings(plan, panel, xs)
                    page.used["by_method"][facet] = results
                    if any(t in ties for row in results.values()
                           for t in [row["reference_x"], *row["best_x"]]):
                        raise ValueError("Coincident method values hide a role. Separate the traces.")
                for name in methods:
                    ax.plot(xs, [panel[t, name][0] for t in xs], **style(name))
                    visible = [t for t in xs if name == square or t not in ties]
                    if roles:
                        row = results[name]
                        # Partition before painting so a combined role replaces both single marks.
                        by_role: dict[str, list[float]] = {label: [] for label in symbols}
                        for t in visible:
                            ref = t == row["reference_x"]
                            best = t in row["best_x"]
                            label = ("Both" if best else "Predeclared") if ref else ("Best tested" if best else "Sample")
                            by_role[label].append(t)
                        for label, points in by_role.items():
                            if points:
                                active.add(label)
                                ax.plot(points, [panel[t, name][0] for t in points], ls="none",
                                        color=plan["identity"][name], zorder=3, **symbols[label])
                    else:
                        ax.plot(visible, [panel[t, name][0] for t in visible], ls="none",
                                color=plan["identity"][name], zorder=3, **point(name))
                if roles:
                    continue
                ax.plot(ties, [panel[t, circle][0] for t in ties], ls="none", marker="o",
                        color=plan["identity"][circle], ms=drawing["tie_pt"], mec="white",
                        mew=0.42, zorder=4)
                continue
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
    if roles:
        page.used["role_key"] = [label for label in symbols if label != "Sample" and label in active]
        handles.extend(Line2D([], [], color=ink, ls="none", label=label, **symbols[label])
                       for label in page.used["role_key"])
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
    page.legend(
        handles=handles,
        loc="center",
        bbox_to_anchor=position,
        ncol=1 if inset else min(len(handles), legend_cols),
        prop=font("legend"),
        labelcolor=ink,
        handlelength=roles["handle_em"] if roles else 2.9,
        **({"handletextpad": 0.4} if roles else {}),
        labelspacing=0.62,
        columnspacing=1.5,
    )
    ytitle = plan.get(
        "ylabel",
        plan["metric"] + (" (root scale)" if plan["transform"] == "root" else f" ({plan['unit']})"),
    )
    page.text(9, height / 2, ytitle, "axis_label", align="center", rotation=90)
    page.text(width / 2, height - 7, plan["axis"], "axis_label", align="center")
    if sampled:
        fig.canvas.draw()
        for panel_ax in fig.axes[1:]:
            boxes = [tick.get_window_extent() for tick in panel_ax.get_xticklabels()]
            if any(a.x1 + 2 > b.x0 for a, b in zip(boxes, boxes[1:])):
                raise ValueError("Measured ticks collide. Widen the placement or use another view.")
    return page


def sampled_caption(plan, used):
    panels = []
    for facet in used["panel_order"]:
        tied = ", ".join(str(x) for x in used["ties"][facet])
        panels.append(f"{facet} (equal at {tied})" if tied else facet)
    if "by_method" in used:
        both = "An open diamond marks both roles. " if "Both" in used["role_key"] else ""
        return (f'{plan["reading"]["caption"]} Read {" then ".join(panels)}. '
                f'{plan["metric"]} is measured in {plan["unit"]}. The response scale is shared. '
                f'{plan["direction"].capitalize()} is better. Each series marks all its best tested settings. '
                f'{both}{plan["support"]}')
    return (f'{plan["reading"]["caption"]} Read {" then ".join(panels)}. '
            f'Compare within panels. Scales may differ. {plan["support"]}')
