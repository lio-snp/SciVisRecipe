"""Draw the synthetic window comparison. Run beside data.json with Python and Matplotlib."""
from pathlib import Path
import json

import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / 'data.json').read_text())
q = 3
starts = data["starts"]
x = np.array([data["x"][s:s + 24] for s in starts])
mu, sd = x.mean(axis=1), x.std(axis=1, ddof=0)
z = (x - mu[:, None]) / sd[:, None]
treatments = ("raw", "standardized", "conditioned")
w = np.array([data["weights"][key] for key in treatments])
assert data["synthetic"] and w.shape == (3, 3, 24, 24)
assert np.allclose(w.sum(axis=-1), 1) and w.min() >= 0
assert np.allclose(z, z[0], atol=1e-7)
assert np.all(w[1] == w[1, 0])
assert np.allclose(w[:, 2, q, q], [.14454926, .20206942, .26433165])
W, H = 385, 144
mpl.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7,
                     "pdf.fonttype": 42, "mathtext.fontset": "dejavusans",
                     "lines.solid_capstyle": "round", "lines.solid_joinstyle": "round"})
fig = plt.figure(figsize=(W / 72, H / 72), dpi=216, facecolor="white")
ink, muted, guide = "#202932", "#43515F", "#82919C"
colors = ["#135C99", "#C25605", "#007761"]
symbols = ["o", "s", "D"]
ids = "ABC"
time = np.arange(24)

# Coordinates in physical points from the upper left.
def axes(left, top, width, height):
    return fig.add_axes([left/W, 1 - (top+height)/H, width/W, height/H], frameon=False)

def label(left, top, text, size=7, color=ink, align='center', **kw):
    fig.text(left/W, 1-top/H, text, size=size, color=color, ha=align, va="center", **kw)

def rule(x1, y1, x2, y2, color=guide, lw=.5, **kw):
    fig.add_artist(Line2D([x1/W, x2/W], [1-y1/H, 1-y2/H],
                          color=color, lw=lw, transform=fig.transFigure, **kw))

def mark(xp, yp, i, size=3.4):
    fig.add_artist(Line2D([xp/W], [1-yp/H], transform=fig.transFigure, marker=symbols[i],
                          ms=size, mew=.4, mec=colors[i], mfc=colors[i], ls="none"))

def tidy(ax, xticks=(), yticks=(), ylabels=()):
    ax.set_xticks(xticks)
    ax.set_yticks(yticks, labels=ylabels)
    ax.tick_params(length=1.7, width=.45, color=muted, pad=1.3, labelcolor=muted, labelsize=6.5)
    ax.plot([0, 0, 1], [1, 0, 0], color=muted, lw=.55, transform=ax.transAxes, clip_on=False)

# The three linked readouts always use the same key range and probability scale.
left, span, height = 281, 100, 33
bottoms = [47, 87, 127]
key_x = left + q*span / 23
rule(key_x, 13.7, key_x, 127, lw=.6, ls=(0, (2.3, 2.1)), zorder=-1)
label(331, 6.8, "Attention at query 3", 8.1)
for r, bottom in enumerate(bottoms):
    ax = axes(left, bottom-height, span, height)
    ax.set_xlim(0, 23)
    ax.set_ylim(0, .29)
    tidy(ax, [0, 3, 12, 23] if r == 2 else [], [0, .2], ["0", "0.2"])
    ax.axhline(.2, lw=.45, color="#CDD6DC", zorder=-2)
    if r == 1:
        common = w[r, 0, q]
        ax.plot(time, common, color=ink, lw=1.35)
        ax.plot(q, common[q], marker='o', ms=3.4, color=ink)
        label(355, bottom-26.5, "A = B = C", 7.5)
    else:
        for i in [2, 1, 0]:
            profile = w[r, i, q]
            ax.plot(time, profile, color=colors[i], lw=1.12,
                    ls=(0, (2.3, 1.1)) if i == 1 else "-")
            ax.plot(q, profile[q], marker=symbols[i], color=colors[i],
                    ms=2.8 if r == 2 or i == 2 else 2.1, mew=.2, mec="white")
    if r == 0:
        for i in range(3):
            mark(311+22*i, 20.5, i, 3.1)
            label(318+22*i, 20.5, ids[i], 7, colors[i])
label(357, 134.5, "Key time", 6.8)

# The input coordinate remains the original value, with zero-based local time.
label(62, 6.8, "Aligned windows", 8.1)
ax = axes(17, 15.2, 95, 65)
ax.set_xlim(0, 23)
ax.set_ylim(-.65, 1.26)
tidy(ax, [0, 3, 12, 23], [-.5, 0, .5, 1], ["−0.5", "0", "0.5", "1"])
ax.axhline(0, lw=.48, color="#CCD5DA", zorder=-2)
ax.axvline(q, color=guide, lw=.65, ls=(0, (2.3, 2.1)))
for i in [2, 1, 0]:
    ax.plot(time, x[i], color=colors[i], lw=1.18,
            ls=(0, (2.3, 1.1)) if i == 1 else "-")
    ax.plot(q, x[i, q], marker=symbols[i], ms=3.8, mew=.35, mec="white", color=colors[i])
label(87, 87.6, "Time", 6.7)
label(39, 99, "Start", 7)
label(72, 99, "μ", 8)
label(101, 99, "σ", 8)
rule(5, 104, 113, 104, color="#BECCD2")
for i, start in enumerate(starts):
    yp = 111 + i*11.8
    mark(9, yp, i)
    label(17, yp, ids[i], 7.4, colors[i])
    label(39, yp, str(start), 7.1)
    label(72, yp, f"{mu[i]:.2f}".replace("-", "−"), 7.1)
    label(101, yp, f"{sd[i]:.3f}", 7.1)

# All nine maps use linear, identical colors, with query time increasing downward.
palette = LinearSegmentedColormap.from_list("weight", ["#FAFBFC","#B2D2DB","#548EA4","#244762","#101D36"])
cap = .27
assert w.max() <= cap
side = 30
columns = [169, 202, 235]
for i, col in enumerate(columns):
    mark(col+11, 7, i, 3.35)
    label(col+18.5, 7, ids[i], 7.5, colors[i])
for r, bottom in enumerate(bottoms):
    for i, col in enumerate(columns):
        ax = axes(col, bottom-side, side, side)
        ax.imshow(w[r, i], interpolation="nearest", origin="upper", cmap=palette,
                  vmin=0, vmax=cap, aspect="equal")
        ax.set_axis_off()
        ax.plot(-.58, q, marker=">", ms=2.55, mew=0, color=ink, clip_on=False)
        ax.set_xlim(-.5, 23.5)
        ax.set_ylim(23.5, -.5)
label(163, 32, "Raw", 7.5, align="right")
label(163, 67, "Standardized", 7.1, align="right")
label(163, 77, "per window", 6.65, muted, align="right")
label(163, 107, "Conditioned", 7.35, align="right")
label(163, 117, "with μ, σ", 7, muted, align="right")
bar = axes(185, 134, 60, 4.2)
bar.imshow(np.linspace(0, cap, 256)[None, :], cmap=palette, vmin=0, vmax=cap, aspect='auto')
bar.set_axis_off()
label(181.5, 136, "0", 6.6, muted, align="right")
label(248.5, 136, "0.27", 6.6, muted, align="left")
label(163, 136, "Weight", 6.8, muted, align="right")
for ext in ["pdf", "png"]:
    fig.savefig(ROOT/f"figure.{ext}", dpi=216, facecolor="white")
plt.close(fig)
