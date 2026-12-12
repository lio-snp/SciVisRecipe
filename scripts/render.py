"""Render editable constructions at final physical size. No network or local skill imports."""
import argparse
import json
import os
from pathlib import Path
import runpy

import matplotlib as mpl
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.patches import FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
DESIGN = json.loads((ROOT / "knowledge/design.json").read_text())
STYLE = DESIGN["render"]
COLORS = DESIGN["colors"]
EXAMPLES = sorted(p.parent.name for p in (ROOT / "examples").glob("*/draw.py"))


class Page:
    """Coordinates in points from the upper left. Keep the entire page on export."""
    def __init__(self, height):
        width = STYLE["width_pt"]
        self.fig = Figure(figsize=(width / 72, height / 72), dpi=144)
        FigureCanvasAgg(self.fig)
        self.ax = self.fig.add_axes([0, 0, 1, 1], xlim=(0, width), ylim=(height, 0))
        self.ax.axis("off")

    def text(self, x, y, value, role="label", color="ink", align="left", **kwargs):
        self.ax.text(x, y, value, fontsize=STYLE[role + "_pt"], color=COLORS[color],
                     ha=align, va="center", weight="bold" if role == "heading" else "normal",
                     zorder=8, **kwargs)

    def line(self, points, color="slate", width=None, **kwargs):
        self.ax.plot(*zip(*points), color=COLORS[color], lw=width or STYLE["guide_pt"],
                     solid_capstyle="round", **kwargs)

    def arrow(self, start, end, color="ink", width=None, **kwargs):
        self.ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=8,
                          color=COLORS[color], lw=width or STYLE["line_pt"],
                          shrinkA=0, shrinkB=0, zorder=4, **kwargs))

    def save(self, folder):
        # A geometry check catches clipped labels. It cannot judge legibility.
        self.fig.canvas.draw()
        for label in self.ax.texts:
            box = label.get_window_extent()
            if not all(self.fig.bbox.contains(*xy) for xy in box.get_points()):
                raise ValueError(f"Outside page: {label.get_text()}")
        for ext in ("png", "pdf", "svg"):
            self.fig.savefig(folder / f"figure.{ext}", dpi=STYLE["dpi"], facecolor="white")
        # Matplotlib leaves trailing blanks on every line of a multi-line SVG path.
        svg = folder / "figure.svg"
        svg.write_bytes(b"".join(line.rstrip() + b"\n" for line in svg.read_bytes().splitlines()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("example", nargs="?", choices=EXAMPLES + ["all"], default="all")
    parser.add_argument("--out", type=Path, default=ROOT / "examples", help="parent of example directories")
    args = parser.parse_args()
    os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
    mpl.rcdefaults()
    mpl.rcParams.update({"font.family": STYLE["sans"], "mathtext.fontset": STYLE["math"],
                         "pdf.fonttype": 42, "svg.fonttype": "path", "svg.hashsalt": "scivisrecipe",
                         "lines.scale_dashes": False})
    for name in EXAMPLES if args.example == "all" else [args.example]:
        folder = args.out / name
        folder.mkdir(exist_ok=True, parents=True)
        draw = runpy.run_path(str(ROOT / "examples" / name / "draw.py"))["draw"]
        page = draw(Page, DESIGN)
        page.save(folder)
        print(f"{name}: {folder} (PNG, PDF, SVG)")


if __name__ == "__main__":
    main()
