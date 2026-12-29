"""Bind a binary outcome and its intersection with an independently recorded qualification."""

from typing import TYPE_CHECKING

from matplotlib.legend_handler import HandlerTuple
from matplotlib.patches import Patch

if TYPE_CHECKING or __package__:
    from .band_views import _axes
    from .comparison import nested_issues
    from .render import Page
else:
    from band_views import _axes
    from comparison import nested_issues
    from render import Page


def counts(plan, rows):
    """Validate both margins of each two-way table, then restore the declared order."""
    issues = nested_issues(plan)
    if issues:
        raise ValueError(issues[0])
    groups, methods = plan["populations"], plan["methods"]
    numeric = ("total", "qualified", "inclusive", "joint")
    fields = {"facet", "method", "sample_id", *numeric}
    checked = {}
    margins: dict[str, int] = {}
    for row in rows:
        if set(row) != fields or any(
            not isinstance(row[k], str) or not row[k].isdecimal() for k in numeric
        ):
            raise ValueError("Supply only the three identifiers and four nonnegative integer counts.")
        facet, method, sample = row["facet"], row["method"], row["sample_id"]
        if facet not in groups or method not in methods or (facet, method) in checked:
            raise ValueError("Require one row per declared population and method.")
        total, qualified, inclusive, joint = (int(row[k]) for k in numeric)
        if (
            sample != groups[facet]["id"]
            or total != groups[facet]["total"]
            or margins.setdefault(facet, qualified) != qualified
        ):
            raise ValueError("Match the sample ID, denominator and qualification margin across methods.")
        only, other = inclusive - joint, qualified - joint
        neither = total - joint - only - other
        if min(only, other, neither) < 0:
            raise ValueError("The joint count and margins must form four nonnegative cells.")
        checked[facet, method] = dict(
            facet=facet,
            method=method,
            sample_id=sample,
            total=total,
            qualified=qualified,
            inclusive=inclusive,
            joint=joint,
            inclusive_only=only,
            qualified_only=other,
            neither=neither,
            inclusive_pct=100 * inclusive / total,
            joint_pct=100 * joint / total,
        )
    if len(checked) != len(groups) * len(methods):
        raise ValueError("Missing population or method. Do not impute a zero.")
    return [checked[f, m] for f in groups for m in methods]


def caption(plan):
    prefix = "Synthetic example. " if plan["evidence"] == "synthetic" else ""
    return (
        prefix
        + plan["reading"]["caption"]
        + " "
        + plan["support"]
        + " Both percentages use all n units in the indicated population. "
        "These are descriptive counts without uncertainty intervals."
    )


def draw(plan, rows, spec):
    data = counts(plan, rows)
    methods, groups = plan["methods"], plan["populations"]
    variant, colors = plan["variant"], plan["identity"]
    # Measure row labels against the selected font before allocating the quantitative axis.
    step, gap, top = 12, 10, 21
    h = step * len(data) + gap * (len(groups) - 1) + 4
    page = Page(top + h + 29, spec)
    positions = [step * (i + 0.5) + gap * (i // len(methods)) + 2 for i in range(len(data))]
    labels = []
    for i, (facet, group) in enumerate(groups.items()):
        center = top + positions[i * len(methods)] + step * (len(methods) - 1) / 2
        labels.append(page.text(2, center - 5, facet))
        labels.append(page.text(2, center + 5, f"n = {group['total']}", "tick"))
    pixels = page.fig.dpi / 72
    offset = max(t.get_window_extent().x1 for t in labels) / pixels + 7
    names = [page.text(offset, top + y, d["method"], "tick") for y, d in zip(positions, data)]
    left = max(t.get_window_extent().x1 for t in names) / pixels + 5
    for name in names:
        name.set(x=left - 5, ha="right")
    width = spec["width_pt"] - left - 9
    if width < 120:
        raise ValueError("Use shorter labels or a wider placement for the percentage axis.")
    ax = _axes(page, left, top, width, h, plan["x"], "")
    ax.set(xlim=(0, 102), ylim=(h, 0), yticks=[], xticks=list(range(0, 101, 20)))
    ax.grid(axis="x", lw=0.36, color=page.colors["grid"])
    light = "#C7CCD1"
    for y, d in zip(positions, data):
        common = dict(color=colors[d["method"]], linewidth=0)
        joint, inclusive = d["joint_pct"], d["inclusive_pct"]
        if variant == "paired":
            ax.barh(y - 2.3, inclusive, height=3.6, color=light)
            ax.barh(y + 2.3, joint, height=3.6, **common)
        elif variant == "overlaid":
            ax.barh(y, inclusive, height=8.4, color=light)
            ax.barh(y, joint, height=4.6, **common)
        elif variant == "partitioned":
            ax.barh(y, joint, height=6.6, **common)
            ax.barh(y, inclusive - joint, left=joint, height=6.6, color=light)
        else:
            raise ValueError("Unknown comparison of the two rates.")
    first, second = plan["outcomes"]["inclusive"], plan["outcomes"]["qualified"]
    labels = [first + (" only" if variant == "partitioned" else ""), first + " & " + second]
    handles = [Patch(facecolor=light), tuple(Patch(facecolor=colors[m]) for m in methods)]
    key = spec["roles"]["legend"]
    page.legend(
        handles,
        labels,
        handler_map={tuple: HandlerTuple(ndivide=None, pad=0.1)},
        loc="upper center",
        ncol=2,
        handlelength=2.3,
        columnspacing=1.5,
        prop=dict(family=key["family"], size=key["size_pt"]),
    )
    page.used.update(
        variant=variant,
        evidence=plan["evidence"],
        method_order=methods,
        outcomes=plan["outcomes"],
        counts=data,
        identities=colors,
        inclusive_fill=light,
        precedent=plan["precedent"],
        axis_unit=plan["unit"],
    )
    return page
