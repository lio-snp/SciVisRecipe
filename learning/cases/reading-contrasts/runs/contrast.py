"""Align two discrete series. Test the extra outline against the same observations."""
import json
from itertools import groupby
from pathlib import Path
import paper

ROOT = Path(__file__).resolve().parent
CFG = paper.apply()
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D

D = json.loads((ROOT / "data.json").read_text())
C, P = CFG["colors"], CFG["pt"]
W, H, DPI = 346, 160, 288
X0, X1 = 32, 342
SHIFTS, TARGET = D["shifts"], D["target_pct"]
COL = (X1-X0)/len(SHIFTS)
assert SHIFTS == list(range(1,17)) and D["total_per_shift"] == 100
assert all(len(D[k]) == len(SHIFTS) for k in ("original", "revised"))
INK, PURPLE, WHITE = C["ink"], C["primary"], C["paper"]
RULE = dict(color=INK, linestyle=(0,(3,2)), linewidth=.48)

def spans(values):
    for qualifies, pairs in groupby(zip(SHIFTS, values), key=lambda p: p[1]>=TARGET):
        indices = [p[0] for p in pairs]
        if qualifies:
            yield (indices[0],indices[-1])

assert list(spans(D["original"])) == [(4,13)]
assert list(spans(D["revised"])) == [(5,10),(12,14)]

def text(fig, x, y, value, size="annotation", **kwargs):
    return fig.text(x/W, y/H, value, fontsize=P[size], va="center", **kwargs)

def bracket(fig, series, y, color):
    for start, stop in spans(D[series]):
        left, right = X0+(start-1)*COL, X0+stop*COL
        center = (left+right)/2
        label = f"{stop-start+1} shifts ({start}–{stop})"
        item = text(fig, center, y, label, ha="center", color=color)
        half = item.get_window_extent(fig.canvas.get_renderer()).width*36/DPI
        gap = half + min(2.6, ((right-left)/2-half)*.5)
        for outer, sign in ((left,-1), (right,1)):
            fig.add_artist(Line2D([outer/W,outer/W,(center+sign*gap)/W],
                                  [(y-4)/H,y/H,y/H], transform=fig.transFigure,
                                  lw=.7, color=color, solid_capstyle="butt"))

def axis(fig, y0, y1, limits, ticks, bottom):
    ax = fig.add_axes((X0/W, y0/H, (X1-X0)/W, (y1-y0)/H))
    ax.set_xlim(.5, len(SHIFTS)+.5)
    ax.set_ylim(*limits)
    ax.set_yticks(ticks)
    ax.set_xticks(SHIFTS)
    ax.tick_params(length=2, width=.48, pad=2)
    ax.tick_params(axis="x", labelbottom=bottom, bottom=bottom)
    ax.axhline(TARGET, zorder=1, **RULE)
    return ax

def rate(ax, shift, value, upper, color, gap=2.8):
    ax.annotate(str(value), (shift,value), xytext=(0,gap if upper else -gap),
                textcoords="offset points", ha="center", va="bottom" if upper else "top",
                color=color, fontsize=P["annotation"], zorder=6)

def hit_mark(hit):
    color = PURPLE if hit else INK
    return dict(linestyle="none", marker="o", markeredgecolor=color,
                markerfacecolor=color if hit else WHITE, color=color)

def split(fig, omit):
    for series, bottom, top in (("original",92.5,145),("revised",25,77.5)):
        ax = axis(fig,bottom,top,(74.5,103.5),[80,90,100], series=="revised")
        data = D[series]
        if not omit:
            # Each horizontal extent is one whole shift aggregate, with a join at its edge.
            # The vertical joint has no measured intermediate value.
            for x, a, b in zip(SHIFTS, data, data[1:]):
                ax.vlines(x+.5, a,b, color=INK, linewidth=.68, zorder=2)
            for x, value in zip(SHIFTS, data):
                ax.plot([x-.5,x+.5],[value,value],color=PURPLE if value>=TARGET else INK,
                        linewidth=.83,solid_capstyle="projecting",zorder=2)
        for shift,value in zip(SHIFTS,data):
            hit = value >= TARGET
            mark = hit_mark(hit)
            ax.plot(shift,value,zorder=3,**mark)
            rate(ax,shift,value,hit,mark["color"])
        text(fig,X0,top+8,series.capitalize(),"module",ha="left")
        bracket(fig,series,top+8,PURPLE)
    fig.legend([Line2D([],[],**hit_mark(p)) for p in (True,False)],
               [f"≥ {TARGET}%",f"< {TARGET}%"], ncol=2, loc="lower right",
               bbox_to_anchor=(X1/W,.8/H), borderaxespad=0, handlelength=.9,
               handletextpad=.28,columnspacing=1,**paper.legend_options(CFG))

def render(name, outline):
    fig = plt.figure(figsize=(W/72,H/72),dpi=DPI)
    split(fig, omit=not outline)
    text(fig,6,85,"Jobs completed on time (%)","axis_label",ha="center",rotation=90)
    text(fig,(X0+X1)/2,6.5,"Shift","axis_label",ha="center")
    for ext in ("png", "pdf", "svg"):
        fig.savefig(ROOT / f"{name}.{ext}", dpi=DPI)
    plt.close(fig)


if __name__ == "__main__":
    render("contrast", outline=False)
    render("control", outline=True)
