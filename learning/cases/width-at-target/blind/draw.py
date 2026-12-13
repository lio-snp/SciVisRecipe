"""Run python3 draw.py beside measurements.csv. Requires Python 3 and Matplotlib."""
import csv
import os
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
from dataclasses import dataclass

HERE = Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR", str(HERE / ".mplconfig"))
os.environ.setdefault("XDG_CACHE_HOME", str(HERE / ".cache"))
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt

mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "pdf.fonttype": 42,
    "svg.fonttype": "none", "svg.hashsalt": "paired-width",
    "axes.unicode_minus": True, "axes.spines.right": False,
    "axes.spines.top": False, "axes.spines.left": False,
    "axes.spines.bottom": False,
})
INK, OTHER, GRAY = "#162934", "#40525e", "#536672"
SPCI, RIVAL = "#00599d", "#a44905"
LIGHT, RULE = "#e1e7e9", "#6a7982"
WIDTH = 482

@dataclass(frozen=True)
class Entry:
    name: str
    coverage: float
    csd: float
    width: float
    wsd: float | None

def load():
    data = {}
    with (HERE / "measurements.csv").open(newline="", encoding="utf-8") as f:
        for s, method, c, csd, w, wsd in list(csv.reader(f))[1:]:
            data.setdefault(s, []).append(Entry(method, float(c)*100, float(csd)*100,
                                                float(w), None if wsd == "NA" else float(wsd)))
    for rows in data.values():
        rows.sort(key=lambda r: r.width)
        assert len(rows) == 6 and rows[0].name == "SPCI" and rows[1].name == "EnbPI"
    return data

def reduction(focal, rival):
    return 100 * (1 - Decimal(str(focal.width))/Decimal(str(rival.width)))

def percent(value):
    return str(value.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))+"%"

def color(name):
    return {"SPCI": SPCI, "EnbPI": RIVAL}.get(name, OTHER)

def canvas(height):
    fig = plt.figure(figsize=(WIDTH/72, height/72), facecolor="white")
    def text(x, y, label, size=8, col=INK, weight="normal", ha="left", **kw):
        return fig.text(x/WIDTH, y/height, label, ha=ha, va="center", size=size,
                        color=col, weight=weight, **kw)
    return fig, text

def save(fig, name):
    for ext in ("svg", "pdf", "png"):
        fig.savefig(HERE / (name + "." + ext), dpi=288, facecolor="white")
    plt.close(fig)

# Label offsets in PDF points. Positions are tuned to the supplied data only.
offsets = {
    "Electric": {"SPCI": (0, 10, "center"), "EnbPI": (-6, -20, "center"),
                 "NEX-CP": (1, -18, "center"), "AdaptiveCI": (-4, 10, "center"),
                 "TFT": (0, 28, "center"), "DeepAR": (3, -18, "center")},
    "Solar": {"SPCI": (0, 18, "center"), "EnbPI": (0, -11, "center"),
              "NEX-CP": (0, -16, "center"), "AdaptiveCI": (0, 19, "center"),
              "TFT": (-6, 10, "center"), "DeepAR": (13, 0, "left")},
    "Wind": {"SPCI": (0, 21, "center"), "EnbPI": (-5, -9, "right"),
             "NEX-CP": (-8, 15, "center"), "AdaptiveCI": (0, 12, "center"),
             "TFT": (5, -3, "left"), "DeepAR": (-8, 0, "right")},
}

def tradeoff(data):
    h = 227
    fig, text = canvas(h)
    text(4, 217, "Mean coverage (%)", 9, weight="bold")
    text(478, 217, "SPCI width reduction vs EnbPI, the narrowest alternative", 8.4, SPCI,
         weight="bold", ha="right")
    domains = {"Electric": ((0.13, 0.75), [.2,.4,.6]),
               "Solar": ((34, 114), [40,60,80,100]),
               "Wind": ((1.1, 11.2), [2,4,6,8,10])}
    for j, (s, rows) in enumerate(data.items()):
        left, bottom, width, height = 24+154*j, 51, 143, 139
        ax = fig.add_axes([left/WIDTH, bottom/h, width/WIDTH, height/h])
        text(left, 200, s, 10.8, weight="bold")
        text(left+width, 200, percent(reduction(rows[0], rows[1]))+" narrower", 8.4,
             SPCI, weight="bold", ha="right")
        limits, ticks = domains[s]
        ax.set_xlim(*limits)
        ax.set_xticks(ticks)
        ax.set_ylim(84.5, 99)
        ax.set_yticks([86,90,94,98])
        ax.tick_params(axis="both", length=0, pad=3, labelsize=8, colors=GRAY,
                       labelleft=(j==0))
        for y in ax.get_yticks():
            if y != 90:
                ax.axhline(y, lw=.55, color=LIGHT, zorder=0)
        ax.axhline(90, lw=.9, ls=(0,(4,2)), color=RULE, zorder=0)
        ax.axhline(84.5, color=RULE, lw=.65, clip_on=False)
        for r in rows[::-1]:
            x,y = r.width,r.coverage
            dx,dy,alignment = offsets[s][r.name]
            col = color(r.name)
            shape = {"SPCI": "D", "EnbPI": "o"}.get(r.name, "s")
            ax.errorbar(x, y, xerr=r.wsd, yerr=r.csd, fmt=shape, ecolor=col,
                        mfc=col, mec="white", mew=.5, ms=5 if shape!="s" else 4.4,
                        lw=.9, capsize=1.9, capthick=.95, zorder=2)
            ax.annotate(r.name + ("*" if r.wsd is None else ""), xy=(x,y),
                        xytext=(dx,dy), textcoords="offset points", ha=alignment,
                        va="center", color=col, fontsize=8,
                        fontweight="bold" if shape!="s" else "normal",
                        bbox=dict(boxstyle="square,pad=0.06", fc="white", ec="none"))
    text(WIDTH/2, 26, "Mean interval width (series-specific units)", 9, weight="bold", ha="center")
    text(4, 8, "Dashed line = 90% target. Whiskers show ±1 trial SD (n = 3).  * Width SD unavailable.", 8, GRAY)
    save(fig, "a")

def comparison(data):
    h = 355
    fig, text = canvas(h)
    ax = fig.add_axes([0,0,1,1], xlim=(0,WIDTH), ylim=(0,h))
    ax.set_axis_off()
    def cover(p): return 135 + (p-85)*9.8
    def gain(p): return 325 + p*1.45
    text(4, h-11, "Method", 9, weight="bold")
    text(111, h-11, "Width", 9, weight="bold", ha="right")
    text(111, h-26, "Native units", 7.6, GRAY, ha="right")
    text(135, h-11, "Mean coverage ± 1 SD", 9, weight="bold")
    text(325, h-11, "SPCI width reduction", 9, weight="bold")
    for p in [85,90,95,100]:
        text(cover(p), h-26, str(p)+"%", 7.6, GRAY, ha="center")
    for p in [0,25,50,75]:
        text(gain(p), h-26, str(p)+"%", 7.6, GRAY, ha="center")
    for j, (s, rows) in enumerate(data.items()):
        top = h-42-99*j
        ax.axhspan(top-6.3, top+6.3, color="#eaf0f3", ec="none")
        text(4, top, s, 8.8, weight="bold")
        for p in [85,90,95,100]:
            ax.vlines(cover(p), top-89, top-7, color=RULE if p==90 else LIGHT,
                      ls=(0,(3,2)) if p==90 else "-", lw=.9 if p==90 else .55)
        for p in [0,25,50,75]:
            ax.vlines(gain(p), top-89, top-7, color=LIGHT, lw=.65)
        for i,r in enumerate(rows):
            y=top-14-i*13.6
            col = color(r.name)
            weight = "bold" if i<2 else "normal"
            text(4,y,r.name,8.3,col,weight)
            text(111,y,f"{r.width:.2f}",8.3,col,weight,"right")
            ax.errorbar(cover(r.coverage), y, xerr=r.csd*9.8, fmt="D" if not i else "o",
                        ecolor=col, mfc=col, mec="white", mew=.55, ms=4.6, lw=.9,
                        capsize=1.9)
            text(307,y,f"{r.coverage:.0f}%",8,col,weight,"right")
            if i:
                d = reduction(rows[0],r)
                ax.plot([gain(0),gain(float(d))], [y,y], lw=3.4,
                        color=RIVAL if i==1 else "#8098a6", solid_capstyle="butt")
                text(478,y,percent(d),8.3,col,weight,"right")
            else:
                text(478,y,"—",8,SPCI,ha="right")
    text(4,8,"Dashed line = 90% target. Reduction = 1 − SPCI width / row width. SD across three trials.",8,GRAY)
    save(fig,"b")

if __name__=="__main__":
    groups = load()
    tradeoff(groups)
    comparison(groups)
