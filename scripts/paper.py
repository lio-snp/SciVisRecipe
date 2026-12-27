"""Portable first-drawing setup. Copy beside appearance.json for an isolated designer."""
import json
from pathlib import Path


def legend_options(spec):
    """Keep shared series keys separate from captions and operation boxes."""
    frame = spec.get("plot_frames")
    if not frame:
        return dict(frameon=False)
    colors = spec["colors"]
    return dict(frameon=True, facecolor=colors["paper"], edgecolor=colors[frame["legend_edge"]],
                borderpad=frame["legend_pad_em"], framealpha=1, fancybox=False, shadow=False)


def apply(cfg=None):
    """Apply author defaults before constructing any Matplotlib artists."""
    import matplotlib as mpl
    from matplotlib import font_manager
    from matplotlib.ft2font import FT2Font
    from matplotlib.rcsetup import cycler

    if cfg is None:
        cfg = json.loads(Path(__file__).with_name("appearance.json").read_text())
    colors, sizes = cfg["colors"], cfg["pt"]
    name = cfg["regular"]["family"]
    path = font_manager.findfont(font_manager.FontProperties(family=[name]), fallback_to_default=False)
    if FT2Font(path).postscript_name != cfg["regular"]["postscript"]:
        raise ValueError("Font changed since preparation. Re-resolve the packet.")
    mpl.rcParams.update({
        "font.family": [name], "font.weight": "normal", "font.size": sizes["module"],
        "mathtext.fontset": cfg["math"], "pdf.fonttype": 42, "svg.fonttype": "path",
        "text.color": colors["ink"], "figure.facecolor": colors["paper"],
        "axes.facecolor": colors["paper"], "axes.edgecolor": colors["ink"],
        "axes.labelcolor": colors["ink"], "axes.labelsize": sizes["axis_label"],
        "axes.linewidth": cfg["plot_frames"]["axis_pt"], "patch.edgecolor": colors["ink"],
        **{f"axes.spines.{side}": True for side in ("left", "bottom", "right", "top")},
        "xtick.top": False, "ytick.right": False, "xtick.bottom": True, "ytick.left": True,
        "patch.linewidth": cfg["boundary_pt"], "xtick.labelsize": sizes["tick"],
        "ytick.labelsize": sizes["tick"], "legend.fontsize": sizes["legend"],
        "xtick.color": colors["ink"], "ytick.color": colors["ink"],
        "axes.prop_cycle": cycler(color=[colors[k] for k in ("primary", "auxiliary", "accent")]),
        "grid.color": colors["grid"], "grid.linestyle": "--", "grid.linewidth": .4,
        **{f"legend.{k}": v for k, v in legend_options(cfg).items()},
        "savefig.dpi": cfg["dpi"],
    })
    if "trace_scale_em" in cfg:
        scale = cfg["trace_scale_em"]
        em = sizes["legend"]
        mpl.rcParams.update({
            "lines.linewidth": scale["line"] * em,
            "lines.marker": "None",
            "lines.markersize": scale["marker"] * em,
            "lines.markeredgewidth": scale["edge"] * em,
            "legend.markerscale": 1.0,
        })
    return cfg


def block(cfg, fill=None):
    """Use only for an operation with a genuine boundary."""
    return dict(facecolor=fill or cfg["colors"]["paper"], edgecolor=cfg["colors"]["ink"],
                linewidth=cfg["boundary_pt"])


def arrow(cfg):
    return dict(arrowstyle="-|>", color=cfg["colors"]["ink"],
                linewidth=cfg["arrow_pt"], mutation_scale=7, shrinkA=1, shrinkB=1)
