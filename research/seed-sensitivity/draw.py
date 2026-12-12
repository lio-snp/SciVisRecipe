"""Loss sensitivity across the paired 200M rows of Chu et al., Table 4."""
import csv
from decimal import Decimal
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from scripts.render import DESIGN, Page, configure
from scripts.style import resolve


def draw():
    with (HERE / "data.csv").open() as f:
        rows = list(csv.DictReader(f))
    recipe = dict(id="seed-sensitivity", profile="empirical", layout="controlled_contrast")
    page = Page(167, resolve(DESIGN, recipe, palette="mineral", typography="manuscript"))
    page.text(10, 12, "200M active parameters   ·   10B tokens", "condition")
    page.text(494, 12, "Paired runs from Table 4", "source", align="right")
    for x, label in [(10, "Row"), (40, "Configuration"), (132, "Stored"), (174, "FLOPs"),
                     (222, "Held-out loss (nats)"), (451, "Δ loss")]:
        page.text(x, 33, label, "object")

    def pos(value):
        return 222 + (float(value)-3.085)*5000

    for tick in ["3.09", "3.10", "3.11", "3.12"]:
        x = pos(tick)
        page.line([(x, 45), (x, 128)], "grid", .5)
        page.text(x, 136, tick, "tick", align="center")
    for k, (color, shape) in enumerate([("anchor", "o"), ("focal", "D")]):
        x = 310 + k*58
        page.ax.plot(x, 33, shape, color=page.colors[color], ms=4)
        page.text(x+7, 33, f"Seed {42+k}", "legend", color)
    for i, row in enumerate(rows):
        y = 54+22*i
        a, b = (Decimal(row[key]) for key in ("seed42", "seed43"))
        page.text(10, y, row["row"], "tick")
        page.text(40, y, row["short_name"], "object")
        page.text(132, y, row["stored_M"]+"M", "axis_label")
        page.text(174, y, row["relative_flops"]+"×", "axis_label")
        page.connector((pos(a), y), (pos(b), y), "correspondence")
        for z, color, shape in [(a, "anchor", "o"), (b, "focal", "D")]:
            page.ax.plot(pos(z), y, shape, color=page.colors[color], ms=5)
            left = z == min(a, b)
            page.text(pos(z) + (-5 if left else 5), y, str(z), "tick", color,
                      "right" if left else "left")
        page.text(451, y, f"{b-a:+.3f}".replace("-", "−"), "axis_label")
    page.text(10, 154, "Only rows reporting both seeds", "source")
    page.text(494, 154, r"$\Delta = L_{43} - L_{42}$   ·   lower loss is better", "annotation", align="right")
    return page


if __name__ == "__main__":
    configure()
    draw().save(HERE)
