"""Draw three alternatives from the supplied synthetic profiles.

Run python3 draw.py with NumPy and Matplotlib. All layout constants are PDF points.
"""
from pathlib import Path
import json
import os
import shutil
import warnings

ROOT = Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".mpl-tmp"))
os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
import numpy as np
import matplotlib as mpl

mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D

mpl.rcdefaults()
mpl.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix",
    "font.size": 7.0, "pdf.fonttype": 42, "text.hinting": "none",
    "axes.unicode_minus": True, "axes.linewidth": .42,
    "lines.solid_capstyle": "butt", "path.simplify": False,
    "lines.scale_dashes": False, "savefig.facecolor": "white"
})
warnings.filterwarnings("error", message="Glyph .* missing from font.*")
D = json.loads((ROOT / "data.json").read_text())
x, truth, tx, ty = (np.asarray(D[k]) for k in ("x", "truth", "train_x", "train_y"))
profiles = [(name, np.asarray(d["mean"]), 3*np.asarray(d["sd"]))
            for name, d in D["methods"].items()]
assert len(tx) == len(ty) == 20 and np.allclose(truth, x**3)
assert len(profiles) == 4 and all(np.all(h > 0) for _, _, h in profiles)
W, H, DPI = 374, 70, 288
PAPER, INK, AXIS = "#FFFFFF", "#1E2832", "#58636D"
BAND, EDGE, MEAN, POINT = "#A6D6E8", "#5DA5C2", "#005D81", "#B44112"
DASH = (0, (2.2, 1.25))
OPTIONS = ROOT / "options"
OPTIONS.mkdir(exist_ok=True)


def canvas():
    return plt.figure(figsize=(W/72, H/72), dpi=DPI)


def label(fig, xpt, ypt, s, size=7.2, weight="normal", ha="center", **kw):
    return fig.text(xpt/W, ypt/H, s, ha=ha, va="center", color=INK,
                    fontsize=size, fontweight=weight, **kw)


def axes(fig, left, bottom, width, height, ylim, yticks, *, show_x=True,
         show_y=True, log=False, xtick=6):
    a = fig.add_axes([left/W, bottom/H, width/W, height/H])
    if log:
        a.set_yscale("log")
        a.minorticks_off()
    a.set(xlim=(-6, 6), ylim=ylim)
    a.set_xticks([-xtick, 0, xtick] if show_x else [])
    a.set_yticks(yticks, [str(n).replace("-", "−") for n in yticks])
    a.tick_params(axis="both", direction="out", pad=1.5, length=1.6,
                  width=.42, color=AXIS, labelcolor=INK, labelsize=6.6)
    a.tick_params(axis="y", labelleft=show_y, left=show_y)
    a.spines[["top", "right"]].set_visible(False)
    a.spines["bottom"].set_visible(show_x)
    a.spines["left"].set_visible(show_y)
    for spine in a.spines.values():
        spine.set_color(AXIS)
        spine.set_zorder(0)
    if not show_x:
        a.set_xticks([], minor=True)
    return a


def field(a, mean, half, center=False):
    base = truth if center else 0.
    lo, mid, hi = mean - half - base, mean - base, mean + half - base
    assert lo.min() >= a.get_ylim()[0] and hi.max() <= a.get_ylim()[1]
    a.fill_between(x, lo, hi, lw=0, color=BAND)
    a.plot(x, lo, x, hi, color=EDGE, lw=.32, zorder=2)
    a.plot(x, mid, color=MEAN, lw=.87, zorder=3)
    a.plot(x, truth-base, color=INK, ls=DASH, lw=.73, zorder=4)


def observations(a):
    a.scatter(tx, ty, s=2.28**2, c=POINT, edgecolors=PAPER,
              linewidths=.32, zorder=5)


def key(fig, left, bottom, layout="full"):
    # Fit the symbol key into the empty corner of the first response plot.
    origin = left
    for j, text in enumerate((r"$\mu\ \pm\ 3\sigma$", r"$x^3$", "Data")):
        y = bottom + 7.6*(2-j)
        if layout == "compact" and j == 2:
            left, y = origin+23, bottom+7.6
        if layout == "difference" and j == 0:
            left, text = 120, r"$\mu - x^3 \pm 3\sigma$"
        elif layout == "difference":
            left, y = origin, y+6
        def sample(**style):
            fig.add_artist(Line2D([(left+1)/W, (left+10)/W], [y/H, y/H],
                                  transform=fig.transFigure, **style))
        if j == 0:
            sample(lw=4.4, color=BAND)
            sample(lw=.87, color=MEAN)
        elif j == 1:
            sample(lw=.73, color=INK, ls=DASH)
        else:
            fig.add_artist(Line2D([(left+5.5)/W], [y/H], marker="o", ms=2.28,
                                  mew=.32, mec=PAPER, mfc=POINT,
                                  transform=fig.transFigure))
        label(fig, left+13, y, text, 6.8, ha="left")


def direct():
    """One view per configuration in response units."""
    fig = canvas()
    for i, (name, mean, half) in enumerate(profiles):
        left = 23.5 + i*88.8
        a = axes(fig, left, 11.3, 74.7, 57.5, (-335, 380),
                 [-300, 0, 300], show_y=(i == 0))
        field(a, mean, half)
        observations(a)
        label(fig, left+72.2, 18.8, name, 7.45, weight="bold", ha="right")
    label(fig, 3.0, 40.4, r"$y$", 8.5)
    label(fig, 370.6, 4.7, r"$x$", 8.5)
    key(fig, 26, 49)
    return fig


def differences():
    """Show the common response once, then subtract its true value at every x."""
    fig = canvas()
    a = axes(fig, 22.3, 11.3, 62, 57, (-253, 253), [-200, 0, 200], xtick=5)
    a.plot(x, truth, lw=.82, color=INK, ls=DASH)
    observations(a)
    label(fig, 3, 40, r"$y$", 8.5)
    key(fig, 24.5, 45.5, "difference")
    label(fig, 92.5, 39.7, r"$y - x^3$", 8.2, rotation=90)
    for i, (name, mean, half) in enumerate(profiles):
        left = 113.5 + 64.4*i
        a = axes(fig, left, 11.3, 57, 57, (-253, 253),
                 [-200, 0, 200], show_y=(i == 0), xtick=5)
        for v in (tx.min(), tx.max()):
            a.axvline(v, ymin=.28, ymax=.90, color="#AFBAC0", lw=.45, ls=(0, (1, 1.1)), zorder=0)
        field(a, mean, half, center=True)
        label(fig, left+28.5, 20.2, name, 7.35, weight="bold")
    label(fig, 370.6, 4.7, r"$x$", 8.5)
    return fig


def split():
    """Repeat the interval half-width in register below each response."""
    fig = canvas()
    for i, (name, mean, half) in enumerate(profiles):
        left = 23.5 + i*88.8
        a = axes(fig, left, 30.2, 74.7, 38.5, (-335, 380),
                 [-300, 0, 300], show_x=False, show_y=(i == 0))
        field(a, mean, half)
        observations(a)
        label(fig, left+72.2, 35.6, name, 7.35, weight="bold", ha="right")
        b = axes(fig, left, 11.3, 74.7, 14.7, (1, 200),
                 [1, 10, 100], show_y=(i == 0), log=True)
        b.axhline(10, lw=.42, color="#98ADB9", ls=(0, (1, 1.2)), zorder=0)
        b.fill_between(x, 1, half, color="#D3EBF3", lw=0, zorder=-1)
        b.plot(x, half, lw=.79, color=MEAN)
    label(fig, 4.7, 49, r"$y$", 8.5)
    key(fig, 25.5, 48.8, "compact")
    label(fig, 5.5, 17.8, r"$3\sigma$", 7.8)
    label(fig, 370.6, 4.7, r"$x$", 8.5)
    return fig


if __name__ == "__main__":
    for filename, make in (("one", direct), ("two", differences), ("three", split)):
        fig = make()
        for extension in ("png", "pdf"):
            fig.savefig(OPTIONS / f"{filename}.{extension}", dpi=DPI)
        plt.close(fig)
    for ext in ("png", "pdf"):
        shutil.copyfile(OPTIONS / f"three.{ext}", ROOT / f"figure.{ext}")
