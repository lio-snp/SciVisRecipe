"""Render the three alternatives at finished manuscript size, in PDF points."""
import json
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle, ConnectionPatch
from matplotlib.font_manager import findfont

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "data.json").read_text())
T = np.asarray(DATA["iteration_10000"])
W, H = 468, 184
INK, TICK, GRID, EVENT = "#1e2a32", "#394854", "#dfe3e5", "#89959b"
RED, BLUE = "#a63822", "#145483"
DIRECT, SHORTCUT = "direct", "shortcut"
TRAIN, VALID = "training", "validation"
XM = r"Iteration ($\times 10^{4}$)"
DIFF = "Error difference, 34 − 18 layers (pp)"
PLOT = ROOT / "options"
PLOT.mkdir(exist_ok=True)
mpl.rcParams.update({
    "pdf.fonttype":42, "ps.fonttype":42, "svg.fonttype":"none", "mathtext.fontset":"stix",
    "axes.linewidth":.55, "axes.edgecolor":TICK, "axes.axisbelow":True,
    "axes.labelcolor":INK,"text.color":INK,"font.size":9, "lines.solid_capstyle":"round",
    "xtick.color":TICK,"ytick.color":TICK, "path.simplify":False, "axes.spines.top":False,
    "axes.spines.right":False, "axes.labelsize":9, "xtick.labelsize":8, "ytick.labelsize":8,
    "legend.frameon":False, "legend.handlelength":2.35, "legend.handletextpad":.5,
    "legend.borderpad":0, "legend.borderaxespad":0, "legend.columnspacing":1.8,
    "figure.dpi":144, "savefig.dpi":288, "savefig.facecolor":"white"
})


def series(c, d, s):
    y = np.asarray(DATA["error_percent"][c + str(d)][s])
    assert y.shape == T.shape and np.isfinite(y).all()
    return y


def gap(c, s):
    return series(c, 34, s) - series(c, 18, s)


def canvas(family):
    findfont(family, fallback_to_default=False)
    mpl.rcParams['font.family'] = family
    return plt.figure(figsize=(W/72, H/72))


def rect(f, x, y, w, h):
    ax = f.add_axes((x/W, y/H, w/W, h/H))
    ax.tick_params(length=2.5, width=.55, pad=2.8)
    return ax


def schedules(ax, cut=False):
    for x in [15,30]:
        ax.axvline(x, ymax=.47 if cut and x==30 else 1, lw=.64, color=EVENT, ls=(0,(3,2)), zorder=1.2)


def export(f, option):
    for fmt in ["png", "pdf"]:
        f.savefig(PLOT / f"{option}.{fmt}", metadata={"Creator":"draw.py"})
    plt.close(f)


def one():
    """Put the sign of the two depth contrasts on a common visual baseline."""
    f = canvas("Times New Roman")
    ax = rect(f, 35, 30, 337, 145)
    ax.set(xlim=(0,55), ylim=(-8.6,4.2), xticks=np.arange(0,55,5), yticks=np.arange(-8,5,2))
    ax.set_ylabel(DIFF, labelpad=6, fontsize=10)
    ax.set_xlabel(XM, labelpad=3, fontsize=10)
    ax.tick_params(labelsize=8.6)
    ax.grid(axis="y", lw=.44, color=GRID)
    schedules(ax)
    ax.axhline(0, lw=.78, color=TICK)
    ax.text(57.5, 0, "Equal error", color=TICK, size=9.2, va="center", style="italic")
    labels = {(DIRECT,TRAIN):1.24, (DIRECT,VALID):2.9, (SHORTCUT,TRAIN):-5.48, (SHORTCUT,VALID):-3.02}
    for c, color, pale in [(DIRECT,RED,"#c15c40"),(SHORTCUT,BLUE,"#3e7aa0")]:
        for s in [TRAIN, VALID]:
            y = gap(c,s)
            weight = .76 if s==TRAIN else 1.62
            col = pale if s==TRAIN else color
            ax.plot(T, y, lw=weight, color=col, zorder=3)
            ylab = labels[c,s]
            ax.plot([T[-1],56.5,57], [y[-1],ylab,ylab], lw=.66, color=col, clip_on=False)
            ax.plot([T[-1]], [y[-1]], marker='o', mec="white", mew=.4, ms=3.25, color=col, clip_on=False, zorder=4)
            ax.text(57.5, ylab, f"{c.capitalize()}, {s}", color=color, fontsize=9.5, va="center", clip_on=False)
    i = np.flatnonzero(gap(DIRECT,TRAIN)<0)
    ax.scatter(T[i],gap(DIRECT,TRAIN)[i],s=10, ec=RED, fc="white", lw=.86, zorder=5)
    export(f,"one")


def two():
    """Compare raw depths within condition, with matched late-training windows."""
    f = canvas("Arial")
    colors = {18:"#265384",34:"#a43b36"}
    for j, (c, name) in enumerate([(DIRECT,"Direct"), (SHORTCUT,"Identity shortcut")]):
        x0 = 30 + j*221
        ax = rect(f, x0, 31, 206, 128)
        ax.set(xlim=(0,55),ylim=(20,80),xticks=[0,10,15,20,30,40,50],yticks=[20,30,40,50,60,70,80])
        ax.grid(axis="y", color=GRID, lw=.44)
        if j:
            ax.tick_params(axis='y', labelleft=False)
        else:
            ax.set_ylabel("Error (%)", labelpad=3.5)
        ax.set_xlabel(name + r"   ·   " + XM, labelpad=3.6)
        schedules(ax, cut=True)
        inset = rect(f,x0+78,107,120,51)
        inset.set(xlim=(36,54.8),ylim=(22,37),xticks=[36,42,48,54],yticks=[24,29,34])
        inset.tick_params(labelsize=7.2,pad=2.1,length=2.1)
        inset.grid(axis="y", color=GRID, lw=.44)
        inset.spines[['top','right']].set_visible(True)
        inset.spines[:].set_linewidth(.48)
        inset.spines[:].set_color(EVENT)
        focus = Rectangle((36,22),18.8,15,fc="none",ec=EVENT,lw=.58,zorder=2)
        ax.add_patch(focus)
        for x in [36,54.8]:
            f.add_artist(ConnectionPatch((x,37), (x,22), ax.transData, inset.transData,
                         color="#b7c1c6",lw=.47, zorder=-.2, clip_on=False))
        ax.patch.set_alpha(0)
        for a in [ax,inset]:
            for s in [TRAIN,VALID]:
                for d in [18,34]:
                    a.plot(T,series(c,d,s), color=colors[d],
                           alpha=.85 if s==TRAIN else 1, lw=.74 if s==TRAIN else 1.13,
                           linestyle=(0,(2.1,1.65)) if s==TRAIN else "solid", zorder=3)
    key = [Line2D([0],[0],color=col,lw=1.45,label=f"{d} layers") for d,col in colors.items()]
    key += [Line2D([0],[0],color=INK,ls=(0,(2.1,1.65)),lw=.82,label="Training"),
            Line2D([0],[0],color=INK,lw=1.13,label="Validation")]
    f.legend(handles=key,ncol=4,loc="center",bbox_to_anchor=(.52,173/H),fontsize=8.6)
    export(f,"two")


def three():
    """Read from training to validation at the same time and on identical scales."""
    f = canvas("Arial")
    traces = [(DIRECT,"#A53B2D","#da9486"),(SHORTCUT,"#314B85","#89a8cb")]
    for k, (s,name) in enumerate([(TRAIN,"Training"),(VALID,"Validation")]):
        ax=rect(f, 39, 109-k*79, 366, 68)
        ax.set(xlim=(-.35,55.15),ylim=(-8.6,4),xticks=np.arange(0,55,5),yticks=[-8,-4,0,4])
        ax.tick_params(axis='y', labelsize=7.9)
        ax.set_ylabel(name,fontsize=9.3,labelpad=4.8)
        ax.grid(axis="y",lw=.42,color=GRID)
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0)
        if k==0:
            ax.tick_params(labelbottom=False)
        else:
            ax.set_xlabel(XM, labelpad=4)
            ax.spines['bottom'].set_visible(True)
            ax.tick_params(axis="x", length=2.15)
        schedules(ax)
        ax.axhline(0, color=INK,lw=.69,zorder=2.1)
        for c,fg,bg in traces:
            y = gap(c,s)
            ax.vlines(T,0,y,lw=.55,color=bg,zorder=1.7)
            ax.scatter(T,y, s=1.83**2, ec="none",fc=fg, zorder=3)
            if s==VALID:
                ax.plot(T,y,lw=.58,color=fg,zorder=2.9)
            ax.text(56.1, np.median(y[-18:]), c.capitalize(), va="center",color=fg,fontsize=9)
        if s==TRAIN:
            i = np.flatnonzero(gap(DIRECT,TRAIN)<0)
            ax.scatter(T[i],gap(DIRECT,TRAIN)[i],s=3.15**2,ec=traces[0][1],fc="white",lw=.8,zorder=4)
    f.text(7.6/W,104/H,DIFF, ha="center",va="center",rotation=90,fontsize=8.2)
    export(f,"three")


if __name__ == "__main__":
    one()
    two()
    three()
