"""Keep each observation tied to its local waveform and three attention arrays."""
import argparse
import json
from pathlib import Path

import matplotlib as mpl
from matplotlib.figure import Figure
import numpy as np

from matplotlib.patches import Rectangle

SIZE = (385, 144)
STYLE = {"font.family": ["Times New Roman", "Liberation Serif", "STIXGeneral"],
         "mathtext.fontset": "stix", "pdf.fonttype": 42, "svg.hashsalt": "windows"}
TREATMENTS = ("raw", "standardized", "conditioned")


def describe(x, starts, weights, synthetic):
    a = np.asarray(x, dtype=float)
    if synthetic is not True or a.ndim != 1 or not np.isfinite(a).all():
        raise ValueError("Supply one finite synthetic record.")
    if (len(starts) != 3 or any(type(s) is not int or s < 0 for s in starts)
            or np.any(np.diff(starts) < 24) or starts[-1] + 24 > len(a) or len(a) > 240):
        raise ValueError("Need three ordered disjoint 24-sample windows within at most 240 samples.")
    if set(weights) != set(TREATMENTS):
        raise ValueError("Require raw, standardized and conditioned treatments.")
    maps = np.array([weights[k] for k in TREATMENTS], dtype=float)
    if (maps.shape != (3, 3, 24, 24) or not np.isfinite(maps).all()
            or maps.min() < 0 or not np.allclose(maps.sum(axis=-1), 1, atol=1e-6)):
        raise ValueError("Each query must distribute one unit of mass over the same 24 keys.")
    groups = np.stack([a[s:s+24] for s in starts])
    if np.any(groups.std(axis=1) < 1e-8):
        raise ValueError("Cannot standardize a constant window.")
    spread = np.ptp(maps, axis=1).max(axis=(1, 2))
    caption = (f"Synthetic record. Windows I–III start at {starts} (zero based), 24 samples each. "
               "Dashed guides mark each excerpt's own extrema on a common amplitude scale recentered at each midrange. "
               "Each cell is a query-to-key weight (queries downward, keys rightward). "
               f"All arrays use the same scale from 0 to {maps.max():.3f}. "
               "The last treatment uses level and scale again. No model accuracy is implied.")
    return caption, dict(starts=starts, means=groups.mean(1).tolist(),
                         sd=groups.std(1).tolist(), max_window_range=spread.tolist(),
                         common_max=float(maps.max()))


def draw(out, **data):
    _, info = describe(**data)
    x = np.array(data["x"])
    with mpl.rc_context(STYLE):
        fig = Figure(figsize=(385/72, 144/72))
        ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 385), ylim=(144, 0))
        ax.set_axis_off()

        def label(u, v, text, size=6.8, **kw):
            ax.text(u, v, text, ha="center", va="center", fontsize=size, **kw)

        def arrow(u, v, end, y):
            ax.annotate("", (end, y), (u, v), arrowprops=dict(
                arrowstyle="-|>", shrinkA=0, shrinkB=0, lw=1.1, color="black",
                mutation_scale=7, joinstyle="miter"))

        ax.add_patch(Rectangle((2, 44), 61, 44, fc="white", ec="black", lw=.55))
        scale = 30 / np.ptp(x)
        ax.plot(np.linspace(2, 63, len(x)), 66 - (x-(x.min()+x.max())/2)*scale,
                lw=.46, c="#2e2e2e")
        for i, (s, color, letter) in enumerate(zip(data["starts"],
                ("#dc7437", "#6c9d46", "#2f5a91"), ("I", "II", "III"))):
            y = 23+43*i
            a = 2+61*s/len(x)
            w = 61*24/len(x)
            ax.add_patch(Rectangle((a, 44), w, 44, fc=color, ec="none", alpha=.21))
            label(a+w/2, 92, letter, 5.1, weight="bold", color=color)
            arrow(64, 66, 108, y)
            seg = x[s:s+24]
            v = y - (seg-(seg.min()+seg.max())/2)*scale*.82
            ax.add_patch(Rectangle((113, y-16), 48, 32, fc=color, alpha=.16, ec="none"))
            for yy in (y-16, y+16):
                ax.plot([113, 161], [yy, yy], c="#303030", lw=.5)
            for yy in (v.min(), v.max()):
                ax.plot([113, 161], [yy, yy], c="#5c5c5c", lw=.32, ls=(0, (6, 3)))
            ax.plot(np.linspace(113, 161, 24), v, lw=.68, c="#3a3735")
            label(108, y-12.2, letter, 5.9, weight="bold", color=color)
            label(137, y+19.3, rf"$\mu_{i+1},\sigma_{i+1}$", 6.7, color=color)
            arrow(167, y, 206, y)
            for key, cx in zip(TREATMENTS, (228, 294, 360)):
                ax.imshow(data["weights"][key][i], extent=(cx-18.5, cx+18.5, y+18.5, y-18.5),
                          origin="upper", interpolation="nearest", cmap="viridis",
                          vmin=0, vmax=info["common_max"], aspect="auto")
        label(31, 101, "Non-stationary")
        label(31, 112, r"Varied $\mu,\,\sigma$")
        label(94, 59, "Zoom in")
        label(186, 55, "Temporal\nattention")
        for u in (261, 327):
            ax.plot([u, u], [1, 143], c="black", lw=.84, ls=(0, (7, 3)))
        for cx, name in zip((228, 294, 360),
                            ("(a) Raw\ninput", "(b) Standardized\nper window", "(c) Statistics\nreused")):
            label(cx, 136, name, 6, weight="bold" if cx == 360 else "normal")

        out = Path(out)
        out.mkdir(exist_ok=True, parents=True)
        for ext, meta in [("png", {}), ("pdf", {"CreationDate": None}), ("svg", {"Date": None})]:
            fig.savefig(out / f"figure.{ext}", dpi=216, metadata=meta)
        svg = out / "figure.svg"
        svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines()) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    draw(parser.parse_args().out, **json.loads(Path(__file__).with_name("data.json").read_text()))
