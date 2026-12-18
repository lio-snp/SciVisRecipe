"""Render editable constructions at final physical size. No network or local skill imports."""
import argparse
from functools import partial
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import tempfile
from typing import TYPE_CHECKING, Any


def font_cache():
    """Reuse only font indexes when a macOS sandbox makes the home cache read-only."""
    import sys

    home = Path.home() / ".matplotlib"
    if (sys.platform != "darwin" or "MPLCONFIGDIR" in os.environ or not home.is_dir()
            or os.access(home, os.W_OK)):
        return None
    scratch = tempfile.TemporaryDirectory(prefix="scivis-fonts-")
    for index in home.glob("fontlist-v*.json"):
        shutil.copyfile(index, Path(scratch.name) / index.name)
    os.environ["MPLCONFIGDIR"] = scratch.name
    return scratch


_CACHE = font_cache()

import matplotlib as mpl
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.patches import FancyArrowPatch

if TYPE_CHECKING or __package__:
    from .paper import legend_options
    from .style import resolve
else:
    from paper import legend_options
    from style import resolve

ROOT = Path(__file__).resolve().parents[1]
DESIGN = json.loads((ROOT / "knowledge/design.json").read_text())
EXAMPLES = sorted(p.parent.name for p in (ROOT / "examples").glob("*/draw.py"))


class Page:
    """Coordinates in points from the upper left. Keep the entire page on export."""
    def __init__(self, height, spec):
        self.spec = spec
        self.colors = spec["colors"]
        self.used: dict[str, Any] = {"roles": [], "connectors": [], "markers": [], "line_overrides": []}
        width = spec["width_pt"]
        self.fig = Figure(figsize=(width / 72, height / 72), dpi=144)
        FigureCanvasAgg(self.fig)
        self.ax = self.fig.add_axes((0, 0, 1, 1), xlim=(0, width), ylim=(height, 0))
        self.ax.axis("off")

    def plot_frame(self, ax, *, open_color="ink", open_width=None, continuous=True):
        """Apply a closed boundary only to a continuous rectangular measurement view."""
        frame = self.spec.get("plot_frames") if continuous else None
        color = self.colors["ink" if frame else open_color]
        width = frame["axis_pt"] if frame else open_width or self.spec["strokes"]["axis"]["width_pt"]
        for side, spine in ax.spines.items():
            spine.set(visible=bool(frame) or side in ("bottom", "left"), color=color, lw=width)

    def legend(self, *args, **kwargs):
        return self.fig.legend(*args, **{**legend_options(self.spec), **kwargs})

    def record(self, key, item):
        if item not in self.used[key]:
            self.used[key].append(item)

    def text(self, x, y, value, role="axis_label", color="ink", align="left", **kwargs):
        if role not in self.spec["roles"]:
            raise ValueError(f"No {role} role at this placement and profile")
        style = self.spec["roles"][role]
        # A light accent identifies a mark. Use readable ink for its small label.
        color = DESIGN["palettes"][self.spec["palette"]].get("text_colors", {}).get(color, color)
        self.record("roles", {"role": role, "color": color})
        return self.ax.text(x, y, value, fontsize=style["size_pt"], color=self.colors[color],
                            family=style["family"], math_fontfamily=self.spec["mathtext"],
                            ha=align, va="center", weight=style["weight"], zorder=8, **kwargs)

    def line(self, points, color="slate", width=None, **kwargs):
        if width is not None:
            linestyle = kwargs.get("ls", "-")
            self.record("line_overrides", {"color": color, "width_pt": width, "linestyle": linestyle})
        self.ax.plot(*zip(*points), color=self.colors[color],
                     lw=width or self.spec["strokes"]["leader"]["width_pt"],
                     solid_capstyle="round", **kwargs)

    def connector(self, start, end, kind, color=None, width=None, via=()):
        arrow = self.spec["connectors"][kind]
        stroke = self.spec["strokes"][arrow["stroke"]]
        color, width = color or stroke["color"], width or stroke["width_pt"]
        self.record("connectors", dict(kind=kind, color=color, width_pt=width))
        kwargs: dict = {"ls": (0, stroke["dash_pt"])} if stroke["dash_pt"] else {}
        if arrow["head"] == "none":
            self.line([start, *via, end], color, width, **kwargs)
            return
        if via:
            raise ValueError("Headed connectors require a straight segment")
        head = "-|>" if arrow["head"] == "filled" else "->"
        style = f'{head},head_length={arrow["length_pt"]},head_width={arrow["width_pt"]/2}'
        self.ax.add_patch(FancyArrowPatch(start, end, arrowstyle=style, mutation_scale=1,
                          color=self.colors[color], lw=width,
                          shrinkA=0, shrinkB=0, zorder=4, **kwargs))

    def marker(self, x, y, entity, state, size, *, selected=False):
        identity, status = self.spec["entities"][entity], self.spec["states"][state]
        self.record("markers", dict(entity=entity, state=state, size_pt=size, selected=selected))
        shape = {"circle": "o", "diamond": "D", "square": "s"}[identity["shape"]]
        color = identity["hex"]
        face = color if status["face"] == "entity" else self.colors[status["face"]]
        self.ax.plot(x, y, shape, ms=size, mec=color, mfc=face, mew=status["edge_pt"], zorder=6)
        if "overlay" in status:
            self.ax.plot(x, y, status["overlay"], ms=size, color=color, zorder=7)
        if selected:
            ring = self.spec["selected"]
            self.ax.plot(x, y, "o", ms=max(ring["size_pt"], size*1.6), mfc="none",
                         mec=self.colors[ring["edge"]], mew=ring["edge_pt"], zorder=7)

    def save(self, folder):
        self.fig.canvas.draw()
        for label in self.ax.texts:
            box = label.get_window_extent()
            if not all(self.fig.bbox.contains(*xy) for xy in box.get_points()):
                raise ValueError(f"Outside page: {label.get_text()}")
        for ext in ("png", "pdf", "svg"):
            self.fig.savefig(folder / f"figure.{ext}", dpi=self.spec["dpi"], facecolor="white")
        svg = folder / "figure.svg"
        svg.write_bytes(b"".join(line.rstrip() + b"\n" for line in svg.read_bytes().splitlines()))
        report = dict(self.spec, height_pt=round(self.fig.get_figheight()*72, 3), used=self.used)
        pdf = (folder / "figure.pdf").read_bytes()
        report["export"] = {
            "pdf_faces": sorted(set(re.findall(r"/BaseFont /(?:[A-Z]+\+)?([^\s/]+)", pdf.decode("latin1")))),
            "svg_outlines": sorted(set(re.findall(r'<path id="(.+?)-[0-9a-f]+"', svg.read_text()))),
        }
        if self.spec["typography"] == "academic":
            for names in report["export"].values():
                if any(name.startswith("DejaVu") for name in names):
                    raise ValueError(f"Unexpected academic font substitution: {names}")
        (folder / "resolved.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


def configure():
    os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
    mpl.rcdefaults()
    mpl.rcParams.update({"font.family": DESIGN["typography"]["families"]["academic"],
                         "mathtext.fontset": DESIGN["render"]["math"],
                         "pdf.fonttype": 42, "svg.fonttype": "path", "svg.hashsalt": "scivisrecipe",
                         "lines.scale_dashes": False})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("example", nargs="?", choices=EXAMPLES + ["all"], default="all")
    parser.add_argument("--out", type=Path, default=ROOT / "proofs")
    parser.add_argument("--style", choices=DESIGN["style_families"], default="auto",
                        help="Auto uses academic-default for new work. Use previous-auto to replay the gallery.")
    for flag, key in (("typography", "type_profiles"), ("palette", "palettes"),
                      ("marks", "marks"), ("text", "text_strategies")):
        parser.add_argument("--"+flag, choices=DESIGN[key])
    parser.add_argument("--paper-font")
    args = parser.parse_args()
    overrides = {k: getattr(args, k) for k in ("typography", "palette", "marks", "text", "paper_font")}
    if args.out.resolve() == (ROOT / "examples").resolve() and (
            args.style != "legacy" or any(overrides.values())):
        parser.error("Only the archived --style legacy preset can overwrite examples")
    configure()
    for name in EXAMPLES if args.example == "all" else [args.example]:
        source = ROOT / "examples" / name
        recipe = json.loads((source / "recipe.json").read_text(encoding="utf-8"))
        spec = resolve(DESIGN, recipe, family=args.style, **overrides)
        folder = args.out / name
        folder.mkdir(exist_ok=True, parents=True)
        draw = runpy.run_path(str(source / "draw.py"))["draw"]
        page = draw(partial(Page, spec=spec), {**DESIGN, **spec})
        page.save(folder)
        print(f"{name}: {folder} (PNG, PDF, SVG, resolved.json)")


if __name__ == "__main__":
    main()
