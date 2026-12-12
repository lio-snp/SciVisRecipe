"""Compare two seed-specific orders at published precision, in one column."""
import argparse
import csv
from decimal import Decimal
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from scripts.render import DESIGN, Page, configure, resolve
from scripts.groups import group
from scripts.presentation import lettering

DATA = ROOT / "research/seed-sensitivity/data.csv"
IDENTITIES = {"1": dict(color="anchor", shape="diamond"),
              "6": dict(color="focal", shape="circle")}
SEEDS = ("seed42", "seed43")


def read_pair():
    """Keep the printed three decimals when ordering losses and subtracting."""
    with DATA.open() as stream:
        rows = {r["row"]: r for r in csv.DictReader(stream) if r["row"] in IDENTITIES}
    values = {s: {k: Decimal(r[s]) for k, r in rows.items()} for s in SEEDS}
    leads = {s: values[s]["1"] - values[s]["6"] for s in SEEDS}
    if not (leads["seed42"] > 0 > leads["seed43"]):
        raise ValueError("Revisit the claim and rank encoding, including any ties.")
    return rows, values, leads


def draw(brief, recipe, draft):
    rows, values, leads = read_pair()
    presentation = brief["presentation"]
    appearance = lettering(presentation)["callout"]
    spec = resolve(DESIGN, recipe, publication=presentation["placement"], identities=IDENTITIES,
                   **recipe["appearance"])
    p = Page(136 if draft else 150, spec)
    width = spec["width_pt"]
    mid = width / 2
    top, bottom = 40, 91
    left, right = 77, width - 77
    positions = {k: [] for k in rows}
    p.text(mid, 12, "Held-out loss (nats)" if draft else "Held-out loss rank", "object", align="center")
    p.text(mid, top, "Lower" if draft else "Lower loss", "annotation", align="center")
    p.text(mid, bottom, "Higher" if draft else "Higher loss", "annotation", align="center")
    for seed, x, center in zip(SEEDS, (left, right), (38, width - 38)):
        p.text(center, 12, "Seed " + seed[-2:], "panel_label", align="center")
        order = sorted(rows, key=values[seed].__getitem__)
        for k, y in zip(order, (top, bottom)):
            positions[k].append((x, y))
            color = IDENTITIES[k]["color"]
            group(p, center, y, [(rows[k]["short_name"], "object", color),
                                 (str(values[seed][k]), "annotation")],
                  meaning="callout", appearance=appearance, color=color, max_width=74)
        p.text(center, 65, f"Gap {abs(leads[seed])}" + ("" if draft else " nats"), "legend", align="center")
    for k, (start, end) in positions.items():
        if not draft and k == "6":
            # Leave a small break in the underlying stroke. Paths never merge.
            p.line([start, end], "white", 4)
        p.connector(start, end, "correspondence", color=IDENTITIES[k]["color"],
                    width=spec["strokes"]["primary"]["width_pt"])
        for x, y in (start, end):
            p.marker(x, y, k, "active", 5)
    if not draft:
        p.line([(9, 108), (width-9, 108)], "grid", spec["strokes"]["grid"]["width_pt"])
        p.text(28, 116, "Configuration", "legend")
        for x, label in [(143, "Stored"), (213, "Relative FLOPs")]:
            p.text(x, 116, label, "legend", align="center")
        for i, (k, row) in enumerate(rows.items()):
            y = 128+12*i
            p.marker(20, y, k, "active", 4)
            p.text(28, y, row["short_name"], "legend")
            p.text(143, y, row["stored_M"]+"M", "legend", align="center")
            p.text(213, y, row["relative_flops"]+"×", "legend", align="center")
        return p
    for i, (k, row) in enumerate(rows.items()):
        label = f'{row["short_name"]}   {row["stored_M"]}M   {row["relative_flops"]}×'
        p.text(7, 114+12*i, label, "legend", IDENTITIES[k]["color"])
    p.text(width-7, 120, "Stored parameters · relative FLOPs", "legend", align="right")
    return p


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    context = json.loads((HERE / "brief.json").read_text())
    plan = json.loads((HERE / "recipe.json").read_text())
    for name in ("draft", "final"):
        configure()
        destination = args.out / name
        destination.mkdir(exist_ok=True, parents=True)
        draw(context, plan, draft=name == "draft").save(destination)
