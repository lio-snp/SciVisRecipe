"""Rebuild the first proposal and the paired-map alternative from the same data."""
import argparse
from functools import partial
from math import sqrt
from pathlib import Path
import sys


from draw import network, sweep, thresholds

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from scripts.render import DESIGN, Page as Canvas
from scripts.style import resolve
import matplotlib as mpl


def snapshots(Page, design):
    page = Page(168)
    for left, r in zip([0, 252], thresholds()):
        count = network(page, (left+27, 129), .157, r, focus=False)
        page.text(left+10, 13, f"r = {r} m", "panel_title")
        page.text(left+242, 13, f"{count} component" + ("s" if count != 1 else ""),
                  "axis_label", "slate", "right")
    page.text(252, 155, "24 synthetic patch centers   ·   disks of radius r/2   ·   dashed link absent",
              "annotation", "slate", "center")
    return page


def first(Page, design):
    page = Page(192)
    local, full = thresholds()
    page.text(10, 12, f"Patch network at {local} m", "panel_title")
    page.text(302, 12, "24 synthetic sites", "annotation", "slate", "right")
    network(page, (22, 161), .208, local, draft=True)
    page.line([(10, 147), (51.6, 147)], "ink", 1.25)
    page.text(30.8, 156, "200 m", "tick", "ink", "center")
    page.text(165, 151, "2 components of 12", "axis_label", "anchor", "center")
    page.text(10, 179, r"Solid links  $d_{ij}\leq r$     ·     disks of radius $r/2$", "axis_label")
    page.text(327, 12, "Connectivity by range", "panel_title")
    xx = lambda d: 342+(d-90)*.86
    yy = lambda n: 151-n*4.4
    page.ax.axvspan(xx(local), xx(full), ymin=41/192, ymax=154/192,
                    color=page.colors["warm_sand"], alpha=.23, lw=0)
    for n in [0, 6, 12, 18, 24]:
        page.line([(xx(90), yy(n)), (xx(270), yy(n))], "grid", .55)
        page.text(xx(90)-6, yy(n), str(n), "tick", "slate", "right")
    for d in [90, local, 190, full, 270]:
        page.text(xx(d), 162, str(d), "tick", "ink", "center")
    events = sweep()
    for idx, color in [(2, "ink"), (1, "anchor")]:
        x = [xx(max(90, sqrt(row[0]))) for row in events]+[xx(270)]
        y = [yy(row[idx]) for row in events]+[yy(events[-1][idx])]
        page.ax.step(x, y, where="post", color=page.colors[color], lw=1.3)
    for x, name, color in [(373, "Isolates", "anchor"), (437, "Components", "ink")]:
        page.line([(x-15, 29), (x-4, 29)], color, 1.5)
        page.text(x, 29, name, "annotation", color)
    page.text(xx(190), 89, "Disconnected", "annotation", "ink", "center")
    page.text(xx(190), 102, "without isolates", "annotation", "ink", "center")
    page.text(xx(full), 132, "L–M", "annotation", "focal", "center")
    page.ax.plot(xx(full), yy(1), "o", color=page.colors["focal"], ms=4)
    page.text(417, 179, r"Link range $r$ (m)", "axis_label", "ink", "center")
    return page


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    mpl.rcdefaults()
    mpl.rcParams.update({"font.family": DESIGN["render"]["sans"], "mathtext.fontset": DESIGN["render"]["math"],
                         "lines.scale_dashes": False})
    spec = resolve(DESIGN, dict(id="habitat-links", profile="diagnostic", layout="ordered_states"), family="legacy")
    for name, func in [("first", first), ("maps", snapshots)]:
        canvas = func(partial(Canvas, spec=spec), DESIGN)
        canvas.fig.savefig(args.out / (name+".png"), dpi=spec["dpi"], facecolor="white")
