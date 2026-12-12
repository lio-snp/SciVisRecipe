"""Render a supported comparison from a fresh selection and normalized observations."""

import argparse
import csv
from hashlib import sha256
import json
from math import ceil, floor, isclose, isfinite
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import render, ratio_view
    from .planning import select
else:
    import render
    import ratio_view
    from planning import select

from matplotlib.text import Text
from matplotlib.ticker import MaxNLocator

LABEL_BG = dict(facecolor="white", edgecolor="none", pad=0.35)


def changes(rows, operations):
    """Savings telescope only on a common base and an uninterrupted chain."""
    by_unit = {}
    for row in rows:
        chain = by_unit.setdefault(row["facet"], [])
        start, end = float(row["before"]), float(row["after"])
        if not (isfinite(start) and isfinite(end) and start >= 0 and end >= 0):
            raise ValueError("Require finite nonnegative levels")
        if int(row["step"]) != len(chain) + 1 or (chain and not isclose(chain[-1][1], start)):
            raise ValueError("Unmatched successive stages")
        chain.append((start, end))
    result = {}
    for unit, chain in by_unit.items():
        base = chain[0][0]
        if not base or len(chain) != len(operations):
            raise ValueError("Need a positive baseline and all named stages")
        result[unit] = [100 * (a - b) / base for a, b in chain]
    return result


def signed_steps(plan, rows, spec):
    operations = plan["operations"]
    if plan["direction"] != "lower":
        raise ValueError("Signed savings require a lower-is-better metric.")
    data = changes(rows, operations)
    width = spec["width_pt"]
    height = 54 + 21 * len(data)
    page = render.Page(height, spec)
    page.colors["saving"] = plan["identity"][plan["method"]]
    axis = page.ax
    span = (width - 124) / len(operations)
    low = min(0, min(min(group) for group in data.values()))
    high = max(0, max(max(group) for group in data.values()))
    limit = max(1, high - low)
    scale = (span - 47) / limit
    ticks = [v for v in MaxNLocator(4).tick_values(low, high) if low <= v <= high]

    def fmt(v):
        return f"{v:.{plan['precision']}f}".replace("-", "−")

    for i, title in enumerate(operations):
        start = 71 + i * span
        zero = start + 22 - low * scale
        page.text(start + span / 2, 9, f"{i+1}   {title}", "panel_title", align="center")
        for t in ticks:
            x = zero + t * scale
            page.line([(x, 20), (x, height - 35)], "grid" if t else "slate", width=0.55, zorder=0)
            page.text(x, height - 26, f"{t:g}", "tick", "slate", align="center")
        for j, (facet, vals) in enumerate(data.items()):
            y = 30 + 21 * j
            delta = vals[i]
            color = "saving" if delta > 0 else "focal" if delta < 0 else "slate"
            if delta:
                axis.barh(y, delta * scale, height=8, left=zero, color=page.colors[color])
            else:
                axis.plot(zero, y, "o", ms=3, mfc="white", mec=page.colors[color], mew=0.65)
            page.text(
                zero + delta * scale + (4 if delta >= 0 else -3),
                y,
                fmt(delta),
                "annotation",
                color,
                align="left" if delta >= 0 else "right",
                bbox=LABEL_BG,
            )
            if not i:
                page.text(1, y, facet, "axis_label")
                page.text(width - 4, y, fmt(sum(vals)) + "%", "condition", align="right")
    page.text(width - 4, 9, "Total", "panel_title", align="right")
    page.text(width / 2, height - 7, plan["x"] + "   (positive = saving)", "axis_label", align="center")
    return page


def intervals(plan, rows, spec):
    if plan["uncertainty"] != "SD" or plan.get("repeats", 0) < 2:
        raise ValueError("This adapter requires reported SDs and at least two runs")
    data = {}
    for row in rows:
        method = row["method"]
        series = data.setdefault(row["facet"], {})
        mean, sd = float(row["mean"]), float(row["sd"])
        if method in series or not (isfinite(mean) and isfinite(sd) and sd >= 0):
            raise ValueError("Require one finite mean and nonnegative SD per cell")
        series[method] = mean, sd
    methods = list(next(iter(data.values())))
    if any(set(series) != set(methods) for series in data.values()):
        raise ValueError("Explain missing methods before plotting")
    target = plan["reference"].get("value")
    if (
        not isinstance(target, (int, float))
        or not isfinite(target)
        or plan["reference"]["kind"] != "fixed"
    ):
        raise ValueError("Supply a numeric, fixed comparison target")
    lo = floor(min([target] + [m - s for group in data.values() for m, s in group.values()]))
    hi = ceil(max([target] + [m + s for group in data.values() for m, s in group.values()]))
    width, height = spec["width_pt"], 60 + 15 * len(methods)
    page = render.Page(height, spec)
    step = (width - 64) / len(data)
    for j, (facet, series) in enumerate(data.items()):
        start = 62 + j * step

        def pos(v):
            return start + (v - lo) * (step - 20) / max(1, hi - lo)

        page.text(start + (step - 20) / 2, 9, facet, "panel_title", align="center")
        for v in sorted(
            {target, *(v for v in MaxNLocator(6, integer=True).tick_values(lo, hi) if lo <= v <= hi)}
        ):
            page.text(pos(v), height - 27, f"{v:g}", "tick", "slate", align="center")
            page.line(
                [(pos(v), 18), (pos(v), height - 36)],
                "slate" if v == target else "grid",
                width=0.7,
                ls="--" if v == target else "-",
            )
        for i, method in enumerate(methods):
            color = plan["identity"][method]
            m, s = series[method]
            y = 26 + 15 * i
            if not j:
                page.text(1, y, method, "axis_label")
            page.ax.errorbar(
                pos(m),
                y,
                xerr=pos(m + s) - pos(m),
                fmt="o",
                color=color,
                ms=4,
                elinewidth=1.2,
                capsize=2.5,
                capthick=0.9,
            )
            if m <= target or pos(m + s) - pos(m) < 1:
                label = f"{m:.{plan['precision']}f}"
                if pos(m + s) - pos(m) < 1:
                    label += f" ± {s:g}"
                page.text(pos(m + s) + 5, y, label, "annotation", bbox=LABEL_BG)
    page.text(
        width / 2,
        height - 7,
        f"{plan['x']}     Mean ± 1 SD over {plan['repeats']} trials     Dashed line = {target:g}{plan['unit']} target",
        "axis_label",
        align="center",
    )
    return page


DRAW = {"ratio-series": ratio_view.draw, "signed-steps": signed_steps, "interval-rows": intervals}


def generate(brief, data, out):
    decision = select(json.loads(brief.read_text()))
    if decision["action"] != "propose":
        raise ValueError(f"Do not draw: {decision['action']} — {decision['reason']}")
    selected = decision["candidates"][0]
    plan = selected["plan"]
    if plan["mark"] not in DRAW:
        raise ValueError("No automatic renderer for this plan. Follow its explicit handoff.")
    render.configure()
    spec = render.resolve(render.DESIGN, selected, publication="double", family="editorial")
    spec["width_pt"] = plan.get("width_pt", spec["width_pt"])
    with data.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("Empty measurements")
    page = DRAW[plan["mark"]](plan, rows, spec)
    fig = page.fig
    fig.canvas.draw()
    labels = [t for t in fig.findobj(Text) if t.get_visible() and t.get_text()]
    for label in labels:
        bounds = label.get_window_extent()
        if not all(fig.bbox.padded(0.2).contains(*xy) for xy in bounds.get_points()):
            raise ValueError(f"Outside page: {label.get_text()}")
    # Reuse the existing export contract, including embedded-face and SVG inspection.
    page.used.update(
        min_text_pt=min(t.get_fontsize() for t in labels),
        source_sha256=sha256(data.read_bytes()).hexdigest(),
        mark=plan["mark"],
    )
    out.mkdir(parents=True, exist_ok=True)
    page.save(out)
    (out / "selection.json").write_text(json.dumps(decision, indent=2, ensure_ascii=False) + "\n")
    print(selected["id"], plan["mark"], out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("data", type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    generate(args.brief, args.data, args.out)
