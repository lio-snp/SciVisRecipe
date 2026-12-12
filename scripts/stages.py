"""State trajectories and signed savings on one initial scale."""

from math import ceil, fsum, isclose, isfinite
from string import ascii_uppercase
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .render import Page
else:
    from render import Page


def levels(rows, operations):
    """Give remaining levels and successive savings, both in percent of the first level."""
    if (
        not isinstance(operations, (tuple, list))
        or not operations
        or not all(isinstance(s, str) and s.strip() for s in operations)
    ):
        raise ValueError("Name each operation in the observed order")
    series = {}
    for row in rows:
        values = series.setdefault(row["facet"], [])
        before, after = float(row["before"]), float(row["after"])
        if not (isfinite(before) and isfinite(after) and before >= 0 and after >= 0):
            raise ValueError("Require finite nonnegative levels")
        if not values:
            if not before:
                raise ValueError("Need a positive baseline")
            values.append(before)
        if int(row["step"]) != len(values) or not isclose(values[-1], before, rel_tol=1e-12):
            raise ValueError("Unmatched successive stages")
        values.append(after)
    if not series:
        raise ValueError("Require observed stages")
    result = {}
    for facet, values in series.items():
        if len(values) != len(operations) + 1:
            raise ValueError("Need all named stages")
        initial = values[0]
        states = [v / initial * 100 for v in values]
        savings = [(a - b) / initial * 100 for a, b in zip(values, values[1:])]
        if not all(isfinite(v) for v in states + savings) or not isclose(
            fsum(savings), 100 - states[-1], abs_tol=1e-10, rel_tol=1e-12
        ):
            raise ValueError("Savings do not telescope to the change in the initial level")
        result[facet] = states, savings
    return result


def _signed(value, precision):
    # A small change should never be printed as zero or lose its sign.
    if value == 0:
        return "0"
    amount = f"{abs(value):.{precision}f}" if round(value, precision) else f"{abs(value):.2g}"
    return ("+" if value > 0 else "−") + amount


def draw(plan, rows, spec):
    """Read left to right within each facet, keeping the initial level and order fixed."""
    if plan["direction"] != "lower" or plan["reference"]["kind"] != "fixed":
        raise ValueError("Signed savings require a fixed starting reference and lower-is-better metric")
    if plan["variant"] not in ("staircase", "connected"):
        raise ValueError("Choose staircase or connected")
    data = levels(rows, plan["operations"])
    connected = plan["variant"] == "connected"
    names = [plan.get("initial_label", "Initial"), *plan["operations"]]
    n = len(names)
    width = spec["width_pt"]
    precision = plan["precision"]
    # Preserve physical label size by wrapping panels and the shared key, never shrinking text.
    margin = 31
    gap = 12
    columns = min(len(data), int((width - margin + gap) // (max(93, 24 * n) + gap)))
    if n > len(ascii_uppercase) or columns < 1:
        raise ValueError("Use a wider placement or split the stage sequence")
    span = (width - margin - (columns - 1) * gap - 2) / columns
    dx = span / n
    footnote = width < 440
    key_span = width - (0 if footnote else 115)
    key_cols = min(n, max(1, int(key_span // 88)))
    key_rows = ceil(n / key_cols)
    panel_rows = ceil(len(data) / columns)
    row_height = 105 if connected else 101
    key_top = panel_rows * row_height
    page = Page(key_top + 13 * key_rows + (16 if footnote else 4), spec)
    page.colors = dict(page.colors, terminal=plan["identity"][plan["method"]])
    page.used["terminal"] = page.colors["terminal"]
    strokes = spec["strokes"]
    axis = page.ax
    maximum = max(max(states) for states, _ in data.values())
    scale = 54 / maximum
    for i, (facet, (states, savings)) in enumerate(data.items()):
        col = i % columns
        x0 = margin + col * (span + gap)
        y0 = (i // columns) * row_height
        base = y0 + (77 if connected else 82)
        page.text(x0, y0 + 7, facet, "panel_label")
        for tick in (0, 50, 100):
            y = base - tick * scale
            page.line(
                [(x0, y), (x0 + span, y)],
                "slate" if not tick else "grid",
                width=strokes["axis" if not tick else "grid"]["width_pt"],
                ls=(0, (3, 2)) if tick == 100 else "-",
                zorder=0,
            )
            if not col:
                page.text(x0 - 4, y, str(tick), "tick", "slate", align="right")
        if not col:
            page.text(5, y0 + 48, plan["metric"] + " (% of A)", "axis_label", align="center", rotation=90)
            if connected:
                page.text(margin + 5, base + 19, "Saved", "tick", align="right")
        xs = [x0 + (j + 0.5) * dx for j in range(n)]
        ys = [base - v * scale for v in states]
        curve = []
        for j, (x, y) in enumerate(zip(xs, ys)):
            terminal = j == n - 1
            if connected:
                curve.append((x, y))
                axis.plot(
                    x,
                    y,
                    "o",
                    mfc=page.colors["terminal" if terminal else "white"],
                    mec=page.colors["terminal"],
                    ms=5 if terminal else 3.7,
                    mew=strokes["axis"]["width_pt"],
                    zorder=5,
                )
            else:
                axis.bar(
                    x,
                    base - y,
                    width=dx * 0.78,
                    bottom=y,
                    color=page.colors["terminal"],
                    alpha=1 if terminal else 0.14 + 0.31 * j / (n - 1),
                    zorder=1,
                )
                curve.extend([(x - dx * 0.5, y), (x + dx * 0.5, y)])
            page.text(
                x, base + 8, ascii_uppercase[j], "tick", "terminal" if terminal else "ink", align="center"
            )
            if j:
                gain = savings[j - 1]
                page.text(
                    x,
                    base + 19 if connected else y - 7,
                    _signed(gain, precision),
                    "annotation",
                    "ink" if gain >= 0 else "focal",
                    align="center",
                    bbox=dict(facecolor=page.colors["white"], edgecolor="none", pad=0.2),
                )
        page.line(curve, "terminal", width=strokes["primary"]["width_pt"], zorder=3)
    for j, name in enumerate(names):
        x = 2 + (key_span / key_cols) * (j % key_cols)
        y = key_top + 7 + 13 * (j // key_cols)
        page.text(x, y, ascii_uppercase[j], "panel_label", "terminal")
        page.text(x + 12, y, name, "axis_label")
    if footnote or key_span < width:
        page.text(
            2 if footnote else width - 2,
            key_top + 7 + (13 * key_rows if footnote else 0),
            "Step savings (% of A)",
            "legend",
            "slate",
            align="left" if footnote else "right",
        )
    # Catch overlong names and high-precision numbers in alternate font and placement combinations.
    renderer = page.fig.canvas.get_renderer()
    seen = []
    for text in page.ax.texts:
        bounds = text.get_window_extent(renderer)
        if any(bounds.overlaps(other) for other in seen):
            raise ValueError(
                f"Stage label collision at {text.get_text()}. Widen the placement or shorten labels."
            )
        seen.append(bounds)
    return page
