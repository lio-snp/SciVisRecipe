"""Make the fixed-target comparison from published rounded means."""

import argparse
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from scripts import render

FOCUS = "SPCI"
TARGET = D("0.90")
SERIES = ("Wind", "Electric", "Solar")
METHODS = {FOCUS, "EnbPI", "AdaptiveCI", "NEX-CP", "DeepAR", "TFT"}


def comparisons():
    """Select from the full pool twice. This descriptive convention belongs to this case."""
    with (HERE / "blind/measurements.csv").open() as f:
        rows = list(csv.DictReader(f))
    keys = {(r["series"], r["method"]) for r in rows}
    assert len(keys) == len(rows) and keys == {(s, m) for s in SERIES for m in METHODS}
    for series in SERIES:
        data = {
            r["method"]: (D(r["coverage"]), D(r["width"])) for r in rows if r["series"] == series
        }
        cf, wf = data.pop(FOCUS)
        assert cf >= TARGET and all(0 <= c <= 1 and w > 0 for c, w in data.values())
        narrowest = min(w for c, w in data.values())
        screened = min(w for c, w in data.values() if c >= TARGET)
        for name, (c, w) in sorted(data.items(), key=lambda pair: pair[1][1]):
            if w == narrowest or (c >= TARGET and w == screened):
                saving = (100 * (1 - wf / w)).quantize(D("0.1"), rounding=ROUND_HALF_UP)
                yield (series, name, cf, c, wf, w, saving)


def draw(out, trial=False):
    render.configure()
    recipe = dict(id="width-at-target", profile="empirical", layout="controlled_contrast")
    spec = render.resolve(
        render.DESIGN,
        recipe,
        publication="double",
        typography="manuscript",
        paper_font="Helvetica Neue",
        palette="evergreen",
        marks="light",
    )
    spec["width_pt"] = 482
    spec["entities"] = {
        key: dict(shape=shape, hex=spec["colors"][color])
        for key, shape, color in [
            ("focus", "circle", "anchor"),
            ("other", "square", "slate"),
            ("below", "square", "focal"),
        ]
    }
    if not trial:
        # The regular face is the actual font in this native collection.
        spec["roles"]["panel_label"]["weight"] = 400
    page = render.Page(150 if trial else 163, spec)
    text, line = page.text, page.line
    data = list(comparisons())
    assert [(s, m) for s, m, *_ in data] == [
        ("Wind", "EnbPI"),
        ("Electric", "EnbPI"),
        ("Solar", "EnbPI"),
        ("Solar", "AdaptiveCI"),
    ]
    text(3, 9, "Series", "panel_label")
    text(55, 9, "Comparator", "panel_label")
    text(197, 9, "Mean marginal coverage", "panel_label", align="center")
    text(378, 9, "SPCI width reduction", "panel_label", align="center")

    def cx(value):
        return 128 + (float(value) * 100 - 86) * 12.6

    def dx(value):
        return 303 + (2.48 if trial else 2.37) * float(value)

    for tick in [86, 90, 94, 98]:
        x = cx(D(tick) / 100)
        line(
            [(x, 34), (x, 124)],
            "slate" if tick == 90 else "grid",
            0.75 if tick == 90 else 0.4,
            ls="--" if tick == 90 else "-",
        )
        text(
            x,
            25,
            f"{tick}%" + (" target" if tick == 90 else ""),
            "tick",
            "ink" if tick == 90 else "slate",
            "center",
        )
    for tick in [0, 20, 40, 60]:
        x = dx(tick)
        line([(x, 34), (x, 124)], "grid", 0.6)
        text(x, 25, f"{tick}%", "tick", "slate", "center")
    for i, (series, method, cf, c, _, _, percent) in enumerate(data):
        y = 43 + i * 24
        low = c < TARGET
        comp = "focal" if low else "slate"
        if i < 3:
            text(3, y if i < 2 else y + 12, series, "panel_title")
        text(55, y, method, "axis_label", "focal" if low else "ink")
        line([(cx(c), y), (cx(cf), y)], "grid", 1.6)
        page.marker(cx(cf), y, "focus", "active", 4.5)
        page.marker(cx(c), y, "below" if low else "other", "missed" if low else "active", 4)
        for rate, color, side in [
            (cf, "anchor", 1 if cf > c else -1),
            (c, comp, -1 if cf > c else 1),
        ]:
            text(
                cx(rate) + side * 5,
                y,
                f"{rate:.0%}",
                "axis_label",
                color,
                "left" if side > 0 else "right",
                bbox=None if trial else dict(facecolor="white", edgecolor="none", pad=0.65),
            )
        # The alternative missed the target. The effect is still a measured difference.
        shade = ("focal" if trial else "slate") if low else "anchor"
        line(
            [(dx(0), y), (dx(percent), y)],
            shade,
            1.35 if low else 3.2,
            ls=":" if low and trial else "-",
        )
        page.ax.plot(
            dx(percent),
            y,
            "o",
            color=page.colors[shade],
            ms=5.4,
            mfc="white" if low and trial else page.colors[shade],
            mew=1,
            zorder=5,
        )
        text(dx(percent) + 6, y, f"{percent}%", "axis_label", shade)
    line([(46, 91), (42, 91), (42, 115), (46, 115)], "slate", 0.65)
    if trial:
        page.marker(129, 141, "focus", "active", 4.5)
        text(135, 141, "SPCI", "legend")
        page.marker(172, 141, "other", "active", 4)
        text(178, 141, "Comparator", "legend")
        page.marker(241, 141, "below", "missed", 4)
        text(247, 141, "Comparator below target", "legend", "focal")
        text(3, 141, "Mean of 3 trials", "legend", "slate")
        text(479, 141, "Relative to each comparator", "legend", "slate", "right")
    else:
        page.marker(6, 137, "focus", "active", 4.5)
        text(12, 137, "SPCI", "axis_label", "anchor")
        page.marker(62, 137, "other", "active", 4)
        text(69, 137, "Comparator", "axis_label")
        page.marker(143, 137, "below", "missed", 4)
        text(150, 137, "EnbPI below target", "axis_label", "focal")
        text(477, 137, "Means across three trials", "axis_label", "slate", "right")
        text(
            3,
            155,
            "On Solar, AdaptiveCI is the narrowest alternative with mean coverage of at least 90%.",
            "axis_label",
        )
    out.mkdir(exist_ok=True, parents=True)
    page.save(out)
    with (out / "effects.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(
            [
                "series",
                "comparator",
                "spci_coverage",
                "other_coverage",
                "spci_width",
                "other_width",
                "reduction_percent",
            ]
        )
        writer.writerows(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--trial", action="store_true")
    args = parser.parse_args()
    draw(args.out, args.trial)
