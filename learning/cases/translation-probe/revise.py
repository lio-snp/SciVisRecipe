"""Synthetic recurrence example from C1. See fe803d5 for the archived gallery."""
from pathlib import Path
import json

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
import paper

BASE = Path(__file__).resolve().parent
OUT = BASE / "selected"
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


def image(x,y,w,a):
    ax = f.add_axes(pos(x-w/2,y-w/2,w,w))
    ax.imshow(a,interpolation="nearest", cmap="gray", vmin=0,vmax=255)
    ax.set_axis_off()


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


def sweep():
    """Keep the constructed order within each input and the same scale across inputs."""
    for i,r in enumerate(R):
        x=61+(i%2)*242
        y=98-(i//2)*68
        glyph(x-33,y+26,29,r)
        ax=chart(x,y,192,51,xt=() if i<2 else (0,8,16,24,31),yt=(0,.5,1),xlab=False,ylab=False)
        plot(ax,r,True,.72)
    key(206,163,True)
    text(7,91,"Correct-class probability",rotation=90)
    text(270,8,"Diagonal shift (px per axis)")


if __name__ == "__main__":
    f = plt.figure(figsize=(W/72, H/72), dpi=300)
    sweep()
    for ext in ("png", "pdf", "svg"):
        meta = {"CreationDate": None} if ext == "pdf" else {"Date": None} if ext == "svg" else {}
        f.savefig(OUT / ("sweep." + ext), dpi=300, metadata=meta)
    plt.close(f)
