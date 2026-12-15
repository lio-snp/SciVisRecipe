"""Reproduce with python3 draw.py, Matplotlib Agg. Coordinates are PDF points."""
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch, FancyBboxPatch
from matplotlib.path import Path

mpl.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans",
                     "pdf.fonttype": 42, "savefig.bbox": None, "axes.linewidth": 0.6})
W, H = 486, 140
fig = plt.figure(figsize=(W/72, H/72), dpi=216)
ax = fig.add_axes([0,0,1,1], xlim=(0,W), ylim=(H,0))
ax.set_axis_off()
ink, muted = "#172c35", "#435863"
teal, lead = "#176a63", "#075853"
purple = "#6b3a99"
edge, faint = "#719692", "#a4b5bd"
paper = "white"

def txt(x, y, s, size=7.8, color=ink, align="left", bold=False):
    ax.text(x, y, s, fontsize=size, color=color, va="center", ha=align,
            fontweight="bold" if bold else "normal", zorder=9)

def line(xs, ys, color, width=.8, z=2, style="-"):
    ax.plot(xs, ys, lw=width, color=color, zorder=z, ls=style, solid_capstyle="round")

def arrow(p, q, color, width=.9, scale=6.5):
    ax.add_patch(FancyArrowPatch(p,q,shrinkA=0,shrinkB=0,arrowstyle="-|>",
                 mutation_scale=scale,linewidth=width,color=color,zorder=6))

def dot(x,y,t,active=True,terminal=False):
    if t<0:
        ax.add_patch(Rectangle((x-4.1,y-4.1),8.2,8.2,ec=muted,fc=paper,lw=.7,zorder=7))
        txt(x,y+.05,"0",6.7,muted,"center")
    elif not active:
        ax.add_patch(Circle((x,y),2.0,ec=faint,fc=paper,lw=.75,zorder=7))
    else:
        c = purple if t==10 else teal
        r = 4.65 if terminal else 3.6 if t==10 else 3.12
        ax.add_patch(Circle((x,y),r,ec=paper,fc=c,lw=.75,zorder=7))
        if terminal:
            ax.add_patch(Circle((x,y),r+1.05,ec=c,fc="none",lw=.85,zorder=7))

def stack(ds, first, trace, pos, lab):
    """Only follow reachable edges. Negative previous-layer indices are zero constants."""
    seen = [{10}]
    for d in ds[::-1]:
        seen.insert(0,{t-i*d for t in seen[0] if t>=0 for i in range(3)})
    assert {t for t in seen[0] if t>=0} == set(range(first,11))
    yy = lambda depth: 33 + 26*depth
    for k,d in enumerate(ds):
        y1, y2 = yy(k), yy(k+1)
        for t in sorted(seen[k+1]):
            if t<0:
                continue
            for s in (t, t-d, t-2*d):
                if s<0:
                    line([pos(s),pos(t)], [y1,y2], muted,.75,2,(0,(1.6,1.5)))
                else:
                    line([pos(s),pos(t)], [y1,y2],edge,.86)
        a,b = trace[k:k+2]
        assert a in (b,b-d,b-2*d)
        line([pos(a),pos(b)],[y1,y2],paper,2.55,3)
        line([pos(a),pos(b)],[y1,y2],lead,1.48,4)
        line([pos(10)]*2,[y1,y2],purple,1.24,4)
        lab(y1+13,k,d)
    for k,active in enumerate(seen):
        for t in sorted(set(range(first,11)) | active):
            dot(pos(t),yy(k),t,t in active,k==len(ds) and t==10 and first==0)
    for t in range(-2 if first==0 else first,11):
        txt(pos(t),21,str(t).replace("-","−"),7.6,
            purple if t==10 else muted,"center",t==10)

def filter_label(y,k,d):
    txt(3.5,y,rf"$d={d}$",8.0)
    arrow((30,y-5.6),(30,y+5.6),muted,.72,6)

def stage_label(y,k,d):
    txt(279,y,f"Stage {k+1}",7.7)
    txt(314,y,rf"$d={d}$",7.65,muted)
    arrow((340,y-5.6),(340,y+5.6),muted,.72,6)

# Individual filters. A faint aligned column marks one address, not one value.
x = lambda t: 81+17*t
ax.add_patch(Rectangle((x(10)-6,26),12,91,facecolor="#f3edf9",edgecolor="none"))
stack([1,2,4],0,[0,0,2,10],x,filter_label)
txt(3.5,8,"Three individual filters",9.0,ink,bold=True)
txt(262,8,"All 11 inputs can reach time 10",7.7,teal,"right")
txt(3.5,21,"Time",7.55,muted)
txt(3.5,33,"Input",7.9)
txt(3.5,111,"Output",7.9)
dot(8.5,129,-1)
txt(17,129,"Zero padding",7.6)
dot(93,129,1)
txt(101,129,"On a path to time 10",7.6)
dot(196,129,1,False)
txt(203,129,"Other sites",7.6)

# A distinct example. Visible positions are a suffix of the block's input.
line([270,270],[3.5,136.5],"#c1cbd0",.64)
txt(279,8,"One residual block",9.0,ink,bold=True)
txt(482,8,"Equal channels",7.7,muted,"right")
txt(279,21,"Time",7.55,muted)
txt(279,33,"Block input",7.9)
xx = lambda t: 353+17*(t-6)
x10 = xx(10)
ax.add_patch(Rectangle((x10-6,26),12,81,facecolor="#f3edf9",edgecolor="none"))
stack([1,1],6,[6,8,10],xx,stage_label)
# Direct identity fork and join. The arrow endpoints stop at the sum ring.
line([x10,472,472],[33,33,105],purple,1.35,5)
arrow((472,105),(x10+6.9,105),purple,1.35,8)
arrow((x10,88),(x10,98),purple,1.2,7.4)
txt(447.5,66,"Identity",7.8,purple,"center")
txt(x10-13,105,"Sum at time 10",7.9,ink,"right")
ax.add_patch(Circle((x10,105),6.1,fc=paper,ec=purple,lw=1.22,zorder=7))
line([x10-3.15,x10+3.15],[105,105],purple,1.28,8)
line([x10,x10],[101.85,108.15],purple,1.28,8)
txt(279,121.5,"Each stage",7.55,ink,bold=True)
txt(332,121.5,"Dilated causal conv → weight norm",7.68)
txt(332,132.2,"→ ReLU → dropout",7.68)

fig.savefig("figure.pdf",bbox_inches=None,pad_inches=0)
fig.savefig("figure.png",dpi=216,bbox_inches=None,pad_inches=0)
plt.close(fig)
