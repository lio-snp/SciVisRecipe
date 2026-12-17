"""Render alternative views of the supplied synthetic cubic profiles."""
from pathlib import Path
import os
ROOT = Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".mpl-temp"))
os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
import json
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt

W, H, DPI = 374, 70, 288
D = json.loads((ROOT / "data.json").read_text())
X, Y, TX, TY = [np.array(D[k]) for k in ("x", "truth", "train_x", "train_y")]
SERIES = [(name, np.array(data["mean"]), 3*np.array(data["sd"]))
          for name, data in D["methods"].items()]
assert len(TX) == len(TY) == 20 and X.shape == Y.shape == (241,)
assert all(m.shape == h.shape == X.shape and min(h) >= 0 for _,m,h in SERIES)
INK = "#151920"
RULE = "#707985"
XSPAN = (-6.21,6.21)
YSPAN = (-330,370)
OUTPUT = ROOT / "options"


def start(family):
    mpl.rcParams.update({"font.family": family, "mathtext.fontset": "stix",
        "font.size": 7.2, "pdf.fonttype": 42, "text.color": INK,
        "axes.edgecolor": RULE, "axes.linewidth": .38, "axes.labelcolor": INK,
        "xtick.color": INK, "ytick.color": INK, "xtick.labelsize": 6.45,
        "ytick.labelsize": 6.45, "lines.solid_capstyle": "round",
        "lines.scale_dashes": False, "path.simplify": False})
    return plt.figure(figsize=(W/72, H/72), dpi=DPI)


def panel(fig, l, b, w, h, ys, *, yt=(), bottom=True, box=False):
    a=fig.add_axes([l/W,b/H,w/W,h/H],xlim=XSPAN,ylim=ys)
    a.set_xticks([-6,0,6] if bottom else [])
    a.set_yticks(yt)
    a.tick_params(length=1.75,width=.38,pad=1.6,color=RULE)
    for side in ("top","right"):
        a.spines[side].set_visible(box)
    a.spines["left"].set_visible(bool(yt) or box)
    a.spines["bottom"].set_visible(bottom or box)
    return a


def label(fig,x,y,s,size=7.2,**kw):
    fig.text(x/W,y/H,s,fontsize=size,ha="center",va="center",**kw)


def points(a,y,ms):
    a.plot(TX,y,"o",ms=ms,mew=.21,mec="white",mfc="#111218",zorder=5)


def curves(a,ref,m,h,palette,*,edge=.25,alpha=.47,ms=1.95,offset=0):
    blue,red,pale=palette
    assert min(m-h)>a.get_ylim()[0] and max(m+h)<a.get_ylim()[1]
    a.fill_between(X,m-h,m+h,facecolor=pale,alpha=alpha,lw=0,zorder=1)
    for bound in (m-h,m+h):
        a.plot(X,bound,lw=edge,color=pale,zorder=2)
    a.plot(X,m,color=blue,lw=.92,zorder=3)
    a.plot(X,ref,color=red,lw=.78,ls=(0,(2.5,1.4)),zorder=4)
    points(a,TY-offset,ms)


def one():
    """Four direct views with input extent on the baseline."""
    f=start("STIXGeneral")
    for n,(name,m,h) in enumerate(SERIES):
        l=22+89*n
        a=panel(f,l,19,80,49,YSPAN,yt=(-250,0,250) if n==0 else ())
        curves(a,Y,m,h,("#204D7C","#AD4624","#80AFD3"))
        a.plot([TX.min(),TX.max()],[0,0],transform=a.get_xaxis_transform(),
               color="#303A48",lw=1.24,clip_on=False,solid_capstyle="butt")
        label(f,l+40,4.7,name,7.7)
    label(f,4.2,45,"$y$",8.25)
    label(f,4.2,12.5,"$x$",8.25)
    return f


def two():
    """Compare response and band half-width down each column."""
    f=start("Arial")
    colors=("#273B7A","#A54714","#7791DC")
    for n,(name,m,h) in enumerate(SERIES):
        l=26+n*87
        a=panel(f,l,27,81,41,YSPAN,yt=(-250,0,250) if n==0 else (),
                bottom=False,box=True)
        curves(a,Y,m,h,colors,edge=.37,alpha=.35,ms=1.95)
        g=panel(f,l,11.1,81,12.7,(0,185),yt=(0,150) if n==0 else ())
        g.fill_between(X,0,h,facecolor=colors[2],alpha=.35,lw=0)
        g.plot(X,h,lw=.72,c=colors[0])
        for x in (TX.min(),TX.max()):
            g.axvline(x,c="#8D949F",lw=.4,ls=(0,(1,1)),zorder=0)
    label(f,5.8,48.7,"$y$",8.1)
    label(f,5.6,17.25,r"$3\sigma$",7.3)
    label(f,5.8,4.7,"$x$",8.1)
    return f


def three():
    """One response view, four signed deviations from the same cubic."""
    f=start("STIXGeneral")
    colors=("#005D70","#AF5516","#58A6BA")
    a=panel(f,22,19,51,48,(-245,245),yt=(-200,0,200))
    a.plot(X,Y,lw=.9,color=colors[1],ls=(0,(2.5,1.4)))
    points(a,TY,2.12)
    label(f,4.4,43.9,"$y$",8.2)
    label(f,47.5,4.7,"Data",7.5)
    label(f,4.4,12.5,"$x$",8.2)
    for n,(name,m,h) in enumerate(SERIES):
        l=104+68*n
        a=panel(f,l,19,61,48,(-245,245),yt=(-200,0,200) if n==0 else ())
        for x in (TX.min(),TX.max()):
            a.axvline(x,c="#A3ACAF",lw=.39,ls=(0,(1.6,1.6)),zorder=0)
        curves(a,np.zeros_like(X),m-Y,h,colors,alpha=.48,offset=TX**3)
        label(f,l+30.5,4.7,name,7.5)
    label(f,80.7,43.6,"$y-x^3$",7.6,rotation=90)
    return f


if __name__=="__main__":
    OUTPUT.mkdir(exist_ok=True)
    for recipe in (one,two,three):
        fig=recipe()
        for suffix in ("png","pdf"):
            fig.savefig(OUTPUT / (recipe.__name__+"."+suffix),dpi=DPI,facecolor="white")
        plt.close(fig)
