"""Render the supplied synthetic example at its intended physical size."""
from pathlib import Path
import json
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch

root = Path(__file__).resolve().parent
data = json.loads((root / "data.json").read_text())
history = np.array(data["signal"][:data["origin"]])
curves = np.array(data["contributions"])
blocks = data["blocks"]
assert data["synthetic"] and history.shape == (288,)
assert curves.shape == (3, 192) and blocks == 3
illustrative = np.repeat(curves[:, None, :] / blocks, blocks, axis=1)
assert np.allclose(illustrative.sum(axis=1), curves)
total = illustrative.sum(axis=(0, 1))

mpl.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
                     "pdf.fonttype": 42, "lines.solid_capstyle": "round"})
W, H = 456, 236
fig = plt.figure(figsize=(W / 72, H / 72), dpi=216)
ax = fig.add_axes([0, 0, 1, 1], xlim=(0, W), ylim=(H, 0))
ax.set_axis_off()
ink, muted, grid = "#192C3B", "#425765", "#BACAD0"
blue, copper = "#155888", "#A24810"
pale, blush = "#EDF5FA", "#FFF2E8"

def txt(x, y, s, size=8, color=ink, bold=False, ha="center"):
    ax.text(x, y, s, ha=ha, va="center", size=size, color=color,
            weight="bold" if bold else "normal", zorder=5)

def path(coords, c, lw=.9, z=1):
    ax.plot(*zip(*coords), color=c, lw=lw, zorder=z)

def arrow(x, y, u, v, c=ink, lw=.95):
    ax.add_patch(FancyArrowPatch((x, y), (u, v), arrowstyle="-|>",
                 mutation_scale=7.4, color=c, lw=lw, shrinkA=0, shrinkB=0,
                 zorder=3, joinstyle="miter"))

def box(x, y, w, h, face, border, label=None):
    ax.add_patch(Rectangle((x, y-h/2), w, h, fc=face, ec=border, lw=.72, zorder=2))
    if label:
        txt(x+w/2, y, label, 7.6)

def op(x, y, char, color):
    ax.add_patch(Circle((x, y), 6.4, facecolor="white", edgecolor=color, lw=1.1, zorder=3))
    path([(x-3, y), (x+3, y)], color, 1.2, 4)
    if char == "+":
        path([(x, y-3), (x, y+3)], color, 1.2, 4)

def trace(a, b, y, values, scale, c, width):
    t = np.linspace(a, b, len(values))
    path([(a, y), (b, y)], grid, .62)
    ax.plot(t, y - scale*values, color=c, lw=width, zorder=3, solid_joinstyle="round")

# The residual is carried down. Each stack emits a sum on the same horizon.
txt(37, 7.8, "History", 9.1, blue, True)
txt(129, 7.8, "Residual path", 9.1, blue, True)
txt(313, 7.8, "Stack forecasts", 9.1, copper, True)
txt(430, 7.8, "Sum", 9.1, copper, True)
trace(6, 69, 32, history, 6.25, blue, .86)
txt(37, 49, "0–287", 7.7, muted)
arrow(71, 31, 88, 31, blue, 1.15)
txt(79, 23, r"$r_0$", 8.2, blue)

left, right, scale = 238, 390, 12.0
for x in [left, right]:
    path([(x, 17), (x, 154)], "#DEE5E7", .55)
for i, (y,w,k,curve) in enumerate(zip([31,69,107], data["pool_widths"],
                                       data["knot_counts"], curves)):
    box(88, y, 82, 25, pale, blue)
    txt(129, y-5.3, f"Stack {i+1}    pool {w}", 7.7, blue, True)
    b = 3*i+1
    for n, x in enumerate((103,129,155)):
        txt(x, y+5.1, rf"$B_{{{b+n}}}$", 8.2, ink)
        if n<2:
            arrow(x+7.3, y+5.1, x+18.8, y+5.1, blue, .8)
    if i<2:
        arrow(129, y+12.5, 129, y+25.5, blue, 1.1)
        txt(141, y+18.4, rf"$r_{{{b+2}}}$", 8.4, blue)
    arrow(170, y, 232, y, copper, 1.05)
    txt(201, y-7, f"{k} knots", 7.7, copper, True)
    txt(201, y+8.1, rf"$f_{b}+f_{b+1}+f_{b+2}$", 7.6, copper)
    trace(left, right, y, curve, scale, copper, 1.27)
    arrow(396, y, 423.6 if i else 430, y, copper, 1.13)
    if i:
        op(430, y, "+", copper)
    if i < 2:
        arrow(430, y+(6.4 if i else 0), 430, y+31.6, copper, 1.12)

arrow(129,119.5,129,133,blue,1.1)
txt(129,141, r"$r_9$", 9.2, blue)
txt(110,141,"Final residual",8.0,blue,ha="right")
path([(430,113.4),(430,144)],copper,1.15)
arrow(430,144,396,144,copper,1.15)
txt(230, 142, r"$\hat{y}=\sum_{j=1}^{9} f_j$", 9.9, ink, ha="right")
trace(left, right, 144, total, scale, ink, 1.6)
txt(left,159.5,"288",7.3,muted)
txt(right,159.5,"479",7.3,muted)
txt(314,159.5,"Forecast sample",7.3,muted)

# One block. A bypass carries its full input to the backcast subtraction.
txt(6,169,"Inside block $B_j$",8.8,ink,True,ha="left")
path([(89,169),(449,169)], grid, .7)
txt(17,206,r"$r_{j-1}$",9.4,blue)
arrow(31,206,49,206,blue)
ax.add_patch(Circle((38,206),1.5,facecolor=blue,edgecolor="none",zorder=4))
path([(38,206),(38,180),(400,180)],blue,1.0)
arrow(400,180,400,187.6,blue)
box(49,206,52,20,pale,blue,"Max pool")
arrow(101,206,115,206)
box(115,206,58,20,"#F3F5F6",muted,"Shared MLP")
path([(173,206),(182,206),(182,194)],ink)
path([(182,206),(182,220)],ink)
for y, c, fill, role, sym, count in [(194,blue,pale,"Backcast","b",288),
                                      (220,copper,blush,"Forecast","f",192)]:
    arrow(182,y,192,y,c)
    box(192,y,64,18,fill,c,role+" head")
    arrow(256,y,288,y,c)
    txt(272,y-6.4,rf"$\theta^{{{sym}}}_j$",8.4,c)
    box(288,y,80,18,fill,c,f"Linear to {count}")
arrow(368,194,393.6,194,blue)
txt(380,187.5,r"$b_j$",8.1,blue)
op(400,194,"−",blue)
arrow(406.4,194,424,194,blue)
txt(435,194,r"$r_j$",9.4,blue)
arrow(368,220,424,220,copper)
txt(435,220,r"$f_j$",9.4,copper)

fig.savefig(root/"figure.pdf", metadata={"CreationDate": None, "ModDate": None})
fig.savefig(root/"figure.png", dpi=216)
plt.close(fig)
