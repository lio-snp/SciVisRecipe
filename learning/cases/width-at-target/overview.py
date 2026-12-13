"""All-method alternative. Direct label positions are local to the frozen data."""

import argparse
import csv
from pathlib import Path

from draw import HERE, FOCUS, SERIES, TARGET, comparisons, render


# Offsets in page points from each mean, not data coordinates.
OFFSETS = {
    "Wind": {
        "SPCI": (0, -21),
        "EnbPI": (-7, 12),
        "AdaptiveCI": (5, -12),
        "NEX-CP": (-11, -16),
        "DeepAR": (-9, 0),
        "TFT": (7, 4),
    },
    "Electric": {
        "SPCI": (0, -12),
        "EnbPI": (-6, 17),
        "AdaptiveCI": (-4, -10),
        "NEX-CP": (0, 14),
        "DeepAR": (6, 17),
        "TFT": (0, -29),
    },
    "Solar": {
        "SPCI": (0, -19),
        "EnbPI": (0, 14),
        "AdaptiveCI": (0, -21),
        "NEX-CP": (0, 16),
        "DeepAR": (13, 0),
        "TFT": (-4, -10),
    },
}
SCALES = {
    "Wind": (1, 11, [2, 4, 6, 8, 10]),
    "Electric": (0.12, 0.76, [0.2, 0.4, 0.6]),
    "Solar": (34, 115, [40, 60, 80, 100]),
}


def draw(out):
    render.configure()
    spec = render.resolve(
        render.DESIGN,
        dict(id="width-overview", profile="empirical", layout="controlled_contrast"),
        publication="double",
        typography="manuscript",
        paper_font="Helvetica Neue",
        palette="evergreen",
        marks="light",
    )
    spec["width_pt"] = 482
    page = render.Page(222, spec)
    text, line = page.text, page.line
    with (HERE / "blind/measurements.csv").open() as f:
        data = list(csv.DictReader(f))
    # A fixed comparator across all facets, irrespective of the descriptive screen.
    gaps = {s: v for s, m, *_, v in comparisons() if m == "EnbPI"}
    text(6, 91, "Mean coverage (%)", "axis_label", align="center", rotation=90)
    text(244, 194, "Mean interval width in each series’ units", "axis_label", align="center")
    for j, series in enumerate(SERIES):
        start = 28 + 155 * j
        end = start + 136
        left, right, ticks = SCALES[series]
        scale = (end - start) / (right - left)
        text(start, 8, series, "panel_title")
        text(end, 8, f"{gaps[series]}% narrower", "axis_label", "anchor", "right")
        for rate in [86, 90, 94, 98]:
            y = 25 + 9.8 * (99 - rate)
            if j == 0:
                text(start - 4, y, str(rate), "tick", "ink", "right")
            line(
                [(start, y), (end, y)],
                "slate" if rate == 90 else "grid",
                0.8 if rate == 90 else 0.4,
                ls="--" if rate == 90 else "-",
            )
        line([(start, 165), (end, 165)], "ink", 0.55)
        for tick in ticks:
            x = start + (tick - left) * scale
            line([(x, 165), (x, 168)], "ink", 0.5)
            text(x, 176, str(tick), "tick", align="center")
        for r in data:
            if r["series"] != series:
                continue
            m = r["method"]
            coverage = float(r["coverage"])
            x = start + (float(r["width"]) - left) * scale
            y = 25 + 9.8 * (99 - coverage * 100)
            dx, dy = OFFSETS[series][m]
            focus, short = m == FOCUS, coverage < float(TARGET)
            role = "anchor" if focus else "focal" if short else "slate"
            v = None if r["width_sd"] == "NA" else float(r["width_sd"]) * scale
            page.ax.errorbar(
                x,
                y,
                xerr=v,
                yerr=float(r["coverage_sd"]) * 980,
                fmt="o" if focus else "s",
                markersize=5.5 if focus else 3.8,
                markerfacecolor="white" if short else page.colors[role],
                markeredgecolor=page.colors[role],
                markeredgewidth=0.85 if short else 0.4,
                color=page.colors[role],
                capsize=1.7,
                elinewidth=0.7,
                zorder=4,
            )
            align = "center" if dy != 0 and m != "TFT" else "left"
            if series == "Wind" and m in ("NEX-CP", "EnbPI", "DeepAR"):
                align = "right"
            if m == "TFT" and j != 0:
                align = "center"
            name = m if v is not None else m + "*"
            text(
                x + dx,
                y + dy,
                name,
                "axis_label" if focus else "tick",
                role if focus or short else "ink",
                align,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.5),
            )
    text(
        5,
        213,
        "SPCI widths vs EnbPI. Dashed line at 90% coverage. Whiskers show ±1 SD over three trials. * Width SD unavailable.",
        "legend",
        "ink",
    )
    out.mkdir(exist_ok=True, parents=True)
    page.save(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    draw(parser.parse_args().out)
