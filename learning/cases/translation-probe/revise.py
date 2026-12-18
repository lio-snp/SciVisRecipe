"""Nine post-annotation alternatives. These are revisions, not new blind tests."""
from pathlib import Path
import json

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
import numpy as np
import paper

BASE = Path(__file__).resolve().parent
OUT = BASE / "options"
OUT.mkdir(exist_ok=True)
cfg = paper.apply()
mpl.rcParams.update({"svg.hashsalt":"pixel-test-18", "axes.linewidth":.48,
                     "lines.solid_joinstyle":"round", "lines.solid_capstyle":"round"})
W, H = 504, 170
BLACK, BLUE = (cfg["colors"][k] for k in ("ink","auxiliary"))
GRAY = "#54606A"
data = json.loads((BASE / "data.json").read_text())
X = np.array(data["shifts"])
R = data["samples"]
R3 = R[2]
ST, FI = "standard", "filtered"
RULES = ((ST, BLACK), (FI, BLUE))
assert R3["digit"] == "3" and np.array_equal(X, np.arange(32))
assert R3[ST][3] == R3[FI][3] == .978
assert R3[ST][5] == .018 and R3[FI][5] == .845
for r in R:
    assert all(len(r[k]) == 32 and 0 <= min(r[k]) <= max(r[k]) <= 1 for k, _ in RULES)
    assert np.ptp(r[FI]) < np.ptp(r[ST])


def frame(s, r=R3):
    image = np.full((96,96),255.,dtype=float)
    p = s + 8
    crop = np.array(r["pixels"])
    image[p:p+48,p:p+48] = crop
    assert np.array_equal(image[p:p+48,p:p+48],crop)
    return image


def pos(x,y,w,h):
    return x/W,y/H,w/W,h/H


def text(x,y,s,size=8.5,c=BLACK,ha="center",**kwargs):
    return f.text(x/W, y/H, s, color=c, va="center", ha=ha, size=size, **kwargs)


def image(x,y,w,a,circle=False):
    ax = f.add_axes(pos(x-w/2,y-w/2,w,w))
    ob=ax.imshow(a,interpolation="nearest", cmap="gray", vmin=0,vmax=255)
    ax.set_axis_off()
    if circle:
        ring=Circle((.5,.5),.49,transform=ax.transAxes,lw=.5,fc="none",ec=GRAY)
        ax.add_patch(ring)
        ob.set_clip_path(ring)
    return ax


def glyph(x,y,w,r=R3,s=3):
    image(x,y,w,frame(s,r)[10:62,10:62])


def key(x,y,mark=False):
    for i,(k,c) in enumerate(RULES):
        p=x+70*i
        f.add_artist(Line2D([(p-10)/W,p/W,(p+10)/W], [y/H]*3, transform=f.transFigure,
                            lw=.9, c=c, marker="o" if mark else None, markevery=[1],
                            ms=3, mfc="white", mew=.65))
        text(p+15,y,k.title(),8.5,ha="left")


def chart(x,y,w,h,xt=(0,8,16,24,31),yt=(0,.5,1),xlab=True,ylab=True):
    ax=f.add_axes(pos(x,y,w,h))
    ax.spines[["right","top"]].set_visible(False)
    ax.spines[["bottom","left"]].set_color(GRAY)
    ax.set(xlim=(-.22,31.25),ylim=(-.025,1.025))
    ax.set_xticks(xt, [str(v) for v in xt])
    ax.set_yticks(yt, [f"{v:g}" for v in yt])
    ax.tick_params(axis="both",width=.48,length=2.6,pad=2.4,color=GRAY)
    if xlab:
        ax.set_xlabel("Diagonal shift (px per axis)",labelpad=3)
    if ylab:
        ax.set_ylabel("Correct-class probability",labelpad=4)
    return ax


def plot(ax,r=R3,mark=False,lw=.82):
    for k,c in RULES:
        ax.plot(X,r[k],lw=lw,c=c,marker='o' if mark else None,ms=2.3,mfc='white',mew=.58)


def probes(ax):
    for j in (3,5):
        ax.axvline(j,lw=.5,c="#BBC3CB",ls=(0,(2,2)),zorder=-1)
        for k,c in RULES:
            ax.plot(j,R3[k][j],"o",ms=4.4 if k==ST else 2.8,mec=c,mew=.74,
                    mfc="white" if k==ST else c,zorder=4)


def A1():
    # The displacement is encoded by a light gray duplicate, independent of curve color.
    a,b=[frame(j)[10:62,10:62] for j in (3,5)]
    image(48,96,86,np.minimum(255-.3*(255-a),b))
    text(48,43,"2 px right and down",8.5)
    ax=chart(123,43,334,83,xt=(0,3,5,10,15,20,25,31))
    plot(ax, lw=.79)
    probes(ax)
    for k,c in RULES:
        tip = R3[k][-1]
        ax.annotate(k.title(),(31,tip),xytext=(6,1.4 if k==FI else -1.4),
                    textcoords="offset points",va="center",fontsize=8.5,color=BLACK)
    ax.annotate("97.8% for both",(3,.978),xytext=(0,11),ha="center",textcoords="offset points",fontsize=8.5)


def A2():
    for x,s in [(35,3),(126,5)]:
        glyph(x,135,58,s=s)
    text(81,135,"+2 px",9)
    text(81,124,"per axis",7.5)
    for k,c in RULES:
        vals = np.array(R3[k])[[3,5]]
        h = 20+66*vals
        f.add_artist(Line2D(np.array([35,126])/W,h/H,lw=1,marker="o",ms=3.6,
                            mfc="white",mew=.8,color=c,transform=f.transFigure))
        text(132,h[1],f"{vals[1]:.1%}",8.5,c,ha="left")
    text(35,96,"Both 97.8%")
    ax=chart(199,32,297,114,xt=(0,3,5,10,15,20,25,31))
    plot(ax)
    probes(ax)
    key(296,160)


def A3():
    # Paired probabilities can be compared across all samples on a common unit square.
    for i,r in enumerate(R):
        x=36+120*i
        ax=chart(x,37,96,96,xt=(0,.5,1),yt=(0,.5,1) if i==0 else (),xlab=False,ylab=False)
        ax.set(xlim=(-.028,1.03),ylim=(-.028,1.03))
        ax.plot([0,1],[0,1],c=GRAY,lw=.55,ls=(0,(4,3)))
        ax.scatter(r[ST],r[FI],s=10,c=BLUE,alpha=.84,edgecolor="white",linewidth=.25)
        glyph(x+48,151,31,r)
    text(10,85,"Filtered probability",rotation=90)
    text(258,10,"Standard probability")


def B1():
    ax=chart(27,32,118,88,xt=(3,4,5),xlab=False,ylab=False)
    ax.set_xlim(2.85,5.15)
    for k,c in RULES:
        ax.plot([3,4,5],R3[k][3:6],c=c,lw=.94,marker='o',ms=3.6,mfc='white',mew=.74)
        ax.annotate(k.title(),(5,R3[k][5]),xytext=(5,0),textcoords="offset points",ha="left",va="center",size=8.2)
    for s in (3,4,5):
        glyph(27+118*(s-2.85)/2.30,145,42,s=s)
    text(87,8,"Shift (px per axis)")
    ax=chart(225,32,270,115,xt=(0,3,5,10,15,20,25,31))
    plot(ax)
    probes(ax)
    text(261,158,"3–5 px")


def B2():
    x=54
    for i,r in enumerate(R):
        y=128-33*i
        glyph(28,y+13,30,r)
        ax=chart(x,y,441,25,xt=(0,4,8,12,16,20,24,28,31) if i==3 else (),yt=(0,1),xlab=i==3,ylab=False)
        if i!=3:
            ax.spines["bottom"].set_visible(False)
        plot(ax,r,lw=.85)
    text(7,91,"Correct-class probability",rotation=90)
    key(208,163)


def B3():
    # The circle on the input is the exact registered aperture used for both crops.
    width=67
    center=(36,89)
    x=center[0]
    y=center[1]+(36-22)*width/52
    glyph(*center,width)
    ax=f.add_axes(pos(0,0,W,H),xlim=(0,W),ylim=(0,H),frameon=False)
    ax.set_axis_off()
    rad=width/52*18*.49
    for c,lw in (("white",1.75),(BLACK,.56)):
        ax.add_patch(Circle((x,y),rad,fill=False,linewidth=lw,edgecolor=c))
    for s,y1,dy in [(3,123,2),(5,51,-2)]:
        ax.plot([x+rad,83],[y+dy,y1],c=GRAY,lw=.5,ls=(0,(2,2)))
        image(112,y1,56,frame(s)[13:31,27:45],circle=True)
        text(112,y1-33,f"{s} px",8)
    ax=chart(187,34,308,111,xt=(0,3,5,10,15,20,25,31))
    plot(ax)
    probes(ax)
    key(292,159)


def C1():
    for i,r in enumerate(R):
        x=61+(i%2)*242
        y=98-(i//2)*68
        glyph(x-33,y+26,29,r)
        ax=chart(x,y,192,51,xt=() if i<2 else (0,8,16,24,31),yt=(0,.5,1),xlab=False,ylab=False)
        plot(ax,r,True,.72)
    key(206,163,True)
    text(7,91,"Correct-class probability",rotation=90)
    text(270,8,"Diagonal shift (px per axis)")


def C2():
    for i,r in enumerate(R):
        x=35+120*i
        ax=chart(x,35,98,99,xt=(0,.5,1),yt=(0,.5,1) if i==0 else (),xlab=False,ylab=False)
        ax.set_xlim((0,1.01))
        for k,c in RULES:
            a=np.sort(r[k])
            ax.step(np.r_[0,a,1],np.r_[0,np.arange(1,33)/32,1],where='post',c=c,lw=.93)
        glyph(x+49,152,30,r)
    text(9,85,"Fraction at or below",rotation=90)
    text(183,10,"Correct-class probability")
    key(312,10)


def C3():
    ax=chart(35,33,271,110,xt=(0,3,5,10,15,20,25,31))
    plot(ax,mark=True,lw=.78)
    probes(ax)
    key(109,157,True)
    for x,s in [(362,3),(448,5)]:
        glyph(x,131,60,s=s)
        text(x,96,f"{s} px")
    for k,c in RULES:
        v=R3[k][5]
        y=19+54*v
        f.add_artist(Line2D(np.array([362,448])/W,np.array([19+54*R3[k][3],y])/H,
                            transform=f.transFigure,c=c,lw=.95,marker="o",ms=3.5,mfc="white",mew=.75))
        text(455,y,f"{v:.1%}",8.8,c,ha="left")
    text(362,82,"97.8%")


def lead():
    """Two registered inputs and one shared starting point at single-column scale."""
    from matplotlib.patches import FancyArrowPatch

    x0, x1 = 56, 155
    for x, shift in [(x0, 3), (x1, 5)]:
        glyph(x, 93, 54, s=shift)
    # Fixed baselines show the small vertical shift without outlining the image.
    for x in (x0,x1):
        f.add_artist(Line2D([(x-19)/W,(x+19)/W],[74/H,74/H],lw=.48,
                           color="#A0A4AB",transform=f.transFigure))
    text(105.5, 101, "+2 px per axis", 9)
    f.add_artist(FancyArrowPatch((79/W, 90/H), (132/W, 90/H),
                 arrowstyle='-|>', mutation_scale=8, color=BLACK, linewidth=.72,
                 transform=f.transFigure))
    for key, color in RULES:
        start, end = np.array(R3[key])[[3,5]]
        y0, y1 = 9+52*start, 9+52*end
        f.add_artist(Line2D([x0/W,x1/W],[y0/H,y1/H],lw=1.32,
                           color=color, transform=f.transFigure))
        f.add_artist(Line2D([x1/W],[y1/H],marker="o",ms=4.6,
                           color=color,transform=f.transFigure))
        text(x1+7, y1, f"{end:.1%}  {key.title()}", 9.4, ha="left")
    f.add_artist(Line2D([x0/W],[y0/H],marker="o",ms=5.3,mew=.96,mfc="white",
                       mec=BLACK,transform=f.transFigure))
    text(x0-6,y0,f"Both {start:.1%}",9.1,ha="right")


if __name__=="__main__":
    for design in [A1,A2,A3,B1,B2,B3,C1,C2,C3,lead]:
        if design is lead:
            W, H = 237, 120
        f=plt.figure(figsize=(W/72,H/72),dpi=300)
        design()
        for ext in ("png","pdf","svg"):
            meta={"CreationDate":None} if ext=="pdf" else {"Date":None} if ext=="svg" else {}
            f.savefig(OUT/(design.__name__+"."+ext),dpi=300,metadata=meta)
        plt.close(f)
