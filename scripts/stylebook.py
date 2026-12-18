"""Rebuild the original token plates, transfer proofs and controlled comparison."""
from functools import partial
from pathlib import Path
import argparse
import json
import runpy
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .render import DESIGN, EXAMPLES, ROOT, Page, configure
    from .style import resolve
else:
    from render import DESIGN, EXAMPLES, ROOT, Page, configure
    from style import resolve
from matplotlib.patches import FancyBboxPatch, Rectangle


def specimen(typography):
    """Vary only the type profile. The palette plate handles color comparisons."""
    recipe = dict(id="glyph-proof", profile="theory", layout="equation_map")
    page = Page(98, resolve(DESIGN, recipe, family="previous-auto", typography=typography, palette="evergreen"))
    page.text(8, 13, "a", "panel_label")
    page.text(24, 13, "Half the speed, same direction", "conclusion")
    page.text(8, 36, r"Step $i$    ·    $\alpha = 0.5$", "condition")
    page.connector((14, 59), (160, 59), "vector", "anchor")
    page.connector((14, 79), (87, 79), "vector", "focal")
    page.text(168, 59, r"$v_i$", "formula", "anchor")
    page.text(95, 79, r"$v_{i+1}=\alpha v_i$", "formula", "focal")
    page.text(206, 13, "Velocity update", "module")
    page.text(206, 41, r"$v_{i+1}=\dfrac{1}{2}v_i,\quad \|v_i\|^2=16\,\mathrm{m^2\,s^{-2}}$", "formula")
    page.text(206, 68, r"Speed falls from 4 to 2 m s$^{-1}$", "object")
    page.text(206, 85, "Constructed example", "source")
    page.text(387, 13, "Speed (m/s)", "axis_label")
    for v in [0, 2, 4]:
        y = 76-12*v
        page.line([(395, y), (486, y)], "grid", .5)
        page.text(387, y, str(v), "tick", "slate", "right")
    for x, y, term, color, mark in [(410, 28, "$i$", "anchor", "o"), (469, 52, "$i+1$", "focal", "D")]:
        page.ax.plot(x, y, mark, color=page.colors[color], ms=5)
        page.text(x, 87, term, "symbol", align="center")
    return page


def swatches():
    """A matched threshold exercise where all families need redundant cues."""
    recipe = dict(id="contrast", profile="empirical", layout="matched_series")
    page = Page(204, resolve(DESIGN, recipe, family="previous-auto"))
    for i, key in enumerate(("evergreen", "berry", "tide", "orchard", "mineral", "graphite")):
        spec = resolve(DESIGN, recipe, family="previous-auto", palette=key)
        c = spec["colors"]
        x, y = 13+166*(i % 3), 10+100*(i//3)
        page.text(x, y, key.capitalize(), "object")
        for j, name in enumerate(("anchor", "focal", "jade", "warm_sand")):
            page.ax.add_patch(Rectangle((x+91+14*j, y-4), 13, 8, fc=c[name], lw=0))
        page.ax.add_patch(Rectangle((x, y+24), 142, 43, fc=c["jade"], alpha=.14, lw=0))
        page.ax.add_patch(Rectangle((x+77, y+14), 65, 10, fc=c["warm_sand"], alpha=.48, lw=0))
        page.line([(x,y+24),(x+142,y+24)],"slate",.7,ls=(0,(2,2)))
        for mark, color, values, line in [("o","anchor",[52,40,44,32,29],"-"),
                                          ("D","focal",[61,56,39,18,18],"--")]:
            page.ax.plot([x+8+31*j for j in range(5)], [y+v for v in values],
                         color=c[color], lw=1.1, ls=line, marker=mark, ms=3.5)
        page.text(x, y+78, "Reference", "legend")
        page.text(x+142, y+78, "Excursion", "legend", align="right")
    return page


def routes():
    recipe = dict(id="routes", profile="architecture", layout="operator_zoom")
    page = Page(133, resolve(DESIGN, recipe, family="previous-auto"))
    for i, name in enumerate(DESIGN["arrows"]):
        x, y = 10 + (i//4)*130, 18 + 30*(i%4)
        page.connector((x,y), (x+37,y), name)
        page.text(x+43, y, name.capitalize(), "legend")
    page.line([(266,9),(266,124)], "grid")
    page.text(281, 15, "Source grid", "object")
    for j in range(5):
        page.line([(280,32+16*j),(344,32+16*j)], "slate", .55)
        page.line([(280+16*j,32),(280+16*j,96)], "slate", .55)
    page.ax.add_patch(Rectangle((312,48),16,16,fc=page.colors["warm_sand"],ec=page.colors["focal"]))
    for y, end in [(48,28),(64,106)]:
        page.connector((328,y),(388,end),"magnification")
    page.ax.add_patch(FancyBboxPatch((388,28),99,78,boxstyle="round,pad=0,rounding_size=3",
                                     fc=page.colors["paper"],ec=page.colors["anchor"],lw=.8))
    page.text(437, 43, "Cell (2, 3)", "object", align="center")
    for i in range(3):
        page.ax.plot(409+i*22, 67, "o", ms=5, color=page.colors["anchor"])
    page.ax.plot(431, 67, "o", ms=10, mfc="none", mec=page.colors["ink"], mew=.8)
    page.text(437, 91, "Selected particle", "annotation", align="center")
    page.text(280,117,"One-based indexing from the upper left", "source")
    return page


def save(page, folder):
    folder.mkdir(parents=True, exist_ok=True)
    page.save(folder)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    out = parser.parse_args().out
    configure()
    for key in ("scientific", "manuscript", "serif", "mixed"):
        save(specimen(key), out / "type" / key)
    save(swatches(), out / "palettes")
    save(routes(), out / "routes")
    for name in EXAMPLES:
        source = ROOT / "examples" / name
        draw = runpy.run_path(str(source / "draw.py"))["draw"]
        recipe = json.loads((source / "recipe.json").read_text())
        variants: dict[str, dict] = {"auto": {}}
        if name == "habitat-links":
            variants.update(weight=dict(family="legacy", typography="regular"),
                            local=dict(typography="regular"), standalone=dict(text="standalone"))
        for folder, overrides in variants.items():
            spec = resolve(DESIGN, recipe, **{"family": "previous-auto", **overrides})
            save(draw(partial(Page, spec=spec), {**DESIGN, **spec}), out / folder / name)


if __name__ == "__main__":
    main()
