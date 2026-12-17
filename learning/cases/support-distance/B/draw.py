"""Render three 374 x 70 pt alternatives from data.json using NumPy and Matplotlib."""
from pathlib import Path
import os
import tempfile
import json
import warnings

os.environ.setdefault("MPLCONFIGDIR", tempfile.mkdtemp(prefix="mpl-regression-"))
os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "data.json").read_text())
X, T, U, V = (np.array(DATA[k]) for k in ("x", "truth", "train_x", "train_y"))
PRED = [(k, np.asarray(v["mean"]), 3.0 * np.asarray(v["sd"])) for k,v in DATA["methods"].items()]
W,H = 374,70
INK, AX, BLUE, ORANGE = "#202733", "#737982", "#174C83", "#BD4E15"
Y_RANGE = (-335,375)
warnings.filterwarnings("error",message="Glyph .* missing.*")
mpl.rcParams.update({
    "font.family":"STIXGeneral", "mathtext.fontset":"stix",
    "font.size":7, "text.color":INK, "axes.edgecolor":AX,
    "xtick.color":INK, "ytick.color":INK, "axes.linewidth":0.42,
    "pdf.fonttype":42, "pdf.use14corefonts":False, "path.simplify":False,
    "lines.solid_capstyle":"butt", "savefig.facecolor":"white",
})

def page():
    return plt.figure(figsize=(W/72,H/72),dpi=288)

def axes(f,left,bottom,w,h,span,marks,*,show_y=False,show_x=True,mid=False):
    a=f.add_axes([left/W,bottom/H,w/W,h/H])
    a.set(xlim=(-6.4,6.4),ylim=span)
    a.spines[["top","right"]].set_visible(False)
    a.spines["left"].set_visible(show_y)
    a.set_yticks(marks if show_y else [])
    a.set_xticks([-6,0,6] if show_x else [])
    a.tick_params(axis="both",length=1.65,width=.42,pad=1.4,color=AX,labelsize=6.65)
    if mid:
        for y in marks:
            if y != 0:
                a.axhline(y,lw=.35,color="#E1E5EA",zorder=0)
    return a

def interval(a,m,d,col,alpha=.34):
    a.fill_between(X,m-d,m+d,color=col,lw=0,alpha=alpha,zorder=1)
    for side in (m-d,m+d):
        a.plot(X,side,color=col,lw=.3,alpha=.66,zorder=2)

def response(a,m,d,col,*,point=ORANGE):
    interval(a,m,d,col)
    a.plot(X,m,color=col,lw=.92,zorder=3)
    a.plot(X,T,color=INK,lw=.74,ls=(0,(2.65,1.85)),zorder=4)
    a.plot(U,V,"o",ms=2.3,mfc=point,mec="white",mew=.31,zorder=5)

def save(f,key):
    out=ROOT/"options"
    out.mkdir(exist_ok=True)
    for ext in ["png","pdf"]:
        f.savefig(out/(key+"."+ext),dpi=288)
    plt.close(f)

def one():
    f=page()
    for i,(label,m,d) in enumerate(PRED):
        a=axes(f,21+i*87.5,11,82.5,57,Y_RANGE,[-300,0,300],show_y=i==0,mid=True)
        response(a,m,d,BLUE)
        a.text(-5.55,179,label,ha="left",va="center",fontsize=8.3)
    f.text(4.0/W,39/H,"$y$",ha="center",va="center",fontsize=8.3)
    f.text(370.5/W,5/H,"$x$",ha="center",va="center",fontsize=8.3)
    save(f,"one")

def two():
    f=page()
    colors=["#305F94","#B55718","#00766F","#774890"]
    for i,((label,m,d),col) in enumerate(zip(PRED,colors)):
        left=27+i*86
        a=axes(f,left,29.5,81,39,Y_RANGE,[-200,0,200],show_y=i==0,show_x=False)
        response(a,m,d,col,point=INK)
        b=axes(f,left,10.5,81,14.5,(0,185),[0,160],show_y=i==0)
        b.fill_between(X,0,d,color=col,alpha=.15,lw=0)
        b.plot(X,d,color=col,lw=1,clip_on=False)
        b.axhline(160,lw=.35,color="#DEE1E5",zorder=0)
    for yy,txt in [(48,"$y$"),(17.6,r"$3\sigma$")]:
        f.text(5.8/W,yy/H,txt,ha="center",va="center",fontsize=7.8)
    f.text(370.5/W,5/H,"$x$",ha="center",va="center",fontsize=8.3)
    save(f,"two")

def three():
    f=page()
    # Anchor the residual plots with the original observations and cubic.
    a=axes(f,18.5,11,60,56,(-250,250),[-200,0,200],show_y=True)
    a.plot(X,T,color=INK,lw=.79,ls=(0,(2.65,1.85)))
    a.plot(U,V,"o",ms=2.35,mfc=ORANGE,mec="white",mew=.31)
    a.text(-5.7,163,r"$y=x^3$",ha="left",va="center",fontsize=8.3)
    for i,(label,m,d) in enumerate(PRED):
        b=axes(f,108+i*65.5,11,60,56,(-250,250),[-200,0,200],show_y=i==0,mid=True)
        interval(b,m-T,d,BLUE)
        b.plot(X,m-T,color=BLUE,lw=.87,zorder=3)
        b.plot(X,np.zeros_like(T),color=INK,lw=.62,ls=(0,(2.65,1.85)),zorder=4)
        b.plot(U,V-U**3,"o",ms=2.03,mfc=ORANGE,mec="white",mew=.29,zorder=5)
        b.text(0,-134,label,ha="center",va="center",fontsize=7.8)
    f.text(87/W,39/H,r"$y-x^3$",rotation=90,ha="center",va="center",fontsize=8.3)
    f.text(370.5/W,5/H,"$x$",ha="center",va="center",fontsize=8.3)
    save(f,"three")

if __name__ == "__main__":
    one()
    two()
    three()
