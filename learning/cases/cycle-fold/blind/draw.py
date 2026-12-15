"""Draw the anonymous, deterministic 72-sample example. Run with python3 draw.py."""
from pathlib import Path
import os
HERE = Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR", str(HERE / ".mpl"))
os.environ.setdefault("XDG_CACHE_HOME", str(HERE / ".mpl"))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

W, H = 390, 164  # PDF points
T = np.arange(72)
X = (.95 * np.sin(2*np.pi*T/12) + .62 * np.cos(2*np.pi*T/24)
     + .33 * np.sin(2*np.pi*T/6 + .6) + .009*T)
I = 38
PERIODS = (6, 12, 24)
ROWS = (66, 47, 28)
LOCAL = np.array([I - 1, I + 1])
INK, MUTED = "#182634", "#485969"
BLUE, RUST, SHADE = "#006EA0", "#C44E14", "#E5EBEF"
GROUND, GUIDE = "#BAC5CF", "#A2C7D5"
STEP = 343 / len(T)
def px(t):
    return 39 + STEP * (np.asarray(t) + .5)
def py(x):
    return 105 + 17 * np.asarray(x)
def same_phase(period):
    return T[(T != I) & ((T - I) % period == 0)]

plt.rcParams.update({"font.family":"DejaVu Sans", "mathtext.fontset":"dejavusans",
                     "pdf.fonttype":42, "font.size":8, "lines.solid_capstyle":"round"})
fig = plt.figure(figsize=(W/72, H/72))
ax = fig.add_axes([0, 0, 1, 1], xlim=(0, W), ylim=(0, H))
ax.axis("off")
def label(x, y, s, size=8, color=INK, ha="left", **kw):
    ax.text(x, y, s, fontsize=size, color=color, ha=ha, va="center", **kw)
def line(a, b, color=GROUND, width=.5, z=1, **kw):
    ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=width, zorder=z, **kw)
def mark(x, y, kind, size=None):
    sym, col, ms = {"target":("D",INK,3.9), "local":("s",RUST,3.7),
                    "phase":("o",BLUE,5.1)}[kind]
    xx, yy = np.broadcast_arrays(x, y)
    ax.plot(xx, yy, marker=sym, ls="none", ms=size or ms, mec="white",
            mew=.55, mfc=col, zorder=5)
def band(x, y, w, h):
    ax.add_patch(Rectangle((x, y-h/2), w, h, facecolor=SHADE, edgecolor="none", zorder=0))

# A single time axis registers every row to the same observation.
for p, row in zip(PERIODS, ROWS):
    start = (I // p)*p
    assert np.all(LOCAL // p == I // p)
    band(px(start - .5), row, p * STEP, 13)
    line((px(-.5),row), (px(len(T)-.5),row))
    for k in range(0, len(T)+1, p):
        edge = px(k-.5)
        line((edge,row-3.6), (edge,row+3.6), "#8596A4", .6)
    label(31, row, rf"$P={p}$", ha="right")
    mark(px(same_phase(p)), row, "phase")
    mark(px(LOCAL), row, "local")
    mark(px(I), row, "target")

# A guide terminates at the last period for which the phase still matches.
union = np.unique(np.concatenate([same_phase(p) for p in PERIODS]))
for i in union:
    last = min(r for p, r in zip(PERIODS, ROWS) if (i-I) % p == 0)
    line((px(i), py(X[i])), (px(i), last), GUIDE, .55, z=2)
line((px(I),py(X[I])), (px(I),ROWS[-1]), INK, .8, z=2)
for v in (-1, 0, 1, 2):
    label(31, py(v), str(v).replace("-", "−"), 7, MUTED, "right")
    line((36,py(v)), (39,py(v)), MUTED, .6)
line((39,py(-1.8)),(39,py(2)), MUTED,.6)
line((39,py(0)),(382,py(0)), "#D8E0E6",.5)
label(5, py(.2), r"$x_t$", 9)
ax.plot(px(T), py(X), color=INK, lw=1.1, marker="o", ms=1.65, zorder=3)
mark(px(union), py(X[union]), "phase")
mark(px(LOCAL), py(X[LOCAL]), "local")
mark(px(I), py(X[I]), "target")

for i in sorted([*union, I]):
    label(px(i), 9, str(i), 7.5, INK if i == I else MUTED, "center",
          weight="bold" if i == I else "normal")
label(31,9,r"$t$",9,ha="right")

for x, kind, title in [(9, "target","Sample 38"), (81,"local","Neighbors 37, 39"),
                       (181, "phase","Same phase"), (267, "band","Cycle containing 38")]:
    if kind == "band":
        band(x-4.5,155,9,8)
    else:
        mark(x,155,kind,5.6)
    label(x+8,155,title)
for ext in ("pdf", "png"):
    fig.savefig(HERE / f"figure.{ext}", dpi=360, facecolor="white")
