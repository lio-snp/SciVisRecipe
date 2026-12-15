"""Generate the methods figure at its final 342 x 230 pt manuscript size."""
import os
from pathlib import Path
ROOT = Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".mpl-cache"))
os.environ.setdefault("SOURCE_DATE_EPOCH", "1700000000")
os.environ.setdefault("XDG_CACHE_HOME", str(ROOT / ".mpl-cache"))
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch, Circle
mpl.rcParams.update({"font.family":"DejaVu Sans", "pdf.fonttype":42, "axes.unicode_minus":True})
W,H = 342,230
fig = plt.figure(figsize=(W/72,H/72), dpi=144)
ax = fig.add_axes([0,0,1,1], xlim=(0,W), ylim=(H,0))
ax.set_axis_off()
ink = "#142E43"
blue, pale = "#24577C", "#D9EBF7"
teal, mint = "#006A63", "#DEF3EC"
ochre = "#A84D0A"
gray = "#455A6B"

def label(x,y,s,size=8,c=ink,bold=False,ha="center"):
    return ax.text(x,y,s,fontsize=size,color=c,weight="bold" if bold else "normal",
                   ha=ha,va="center",zorder=7)
def box(x,y,w,h,fc,ec="none",lw=.7):
    ax.add_patch(Rectangle((x-w/2,y-h/2),w,h,fc=fc,ec=ec,lw=lw,zorder=4))
def line(points,color=ink,width=.85):
    ax.plot(*zip(*points), color=color,lw=width, solid_joinstyle="round",solid_capstyle="butt",zorder=1)
def arrow(x,y,xx,yy,color=ink,width=.9):
    ax.add_patch(FancyArrowPatch((x,y),(xx,yy),arrowstyle="-|>",mutation_scale=6.5,
                                lw=width,color=color,shrinkA=0,shrinkB=0,zorder=2))
def join(x,y):
    ax.add_patch(Circle((x,y),6.6,fc=teal,ec="none",zorder=4))
    label(x,y,"C",7.9,"white",True)
def tensor(n,c):
    assert isinstance(n, int) and isinstance(c, int)
    return f"{n}² × {c}"
def block(x,y,n,c,fc=pale,ec=blue,tc=ink):
    box(x,y,64,17,fc,ec)
    label(x,y,tensor(n,c),8.25,tc,True)
def crop(x,y,n,m):
    # The nested squares are scaled locally, preserving the true crop fraction.
    box(x,y,16,16,"#FCE6D5",ochre,.65)
    side = 16*m/n
    box(x,y,side,side,"white",ochre,.6)

# Derive the extent of every tensor directly from the convolution rules.
saved = []
side = 572
for depth in (64,128,256,512):
    side -= 4
    saved.append((side,depth))
    assert side % 2 == 0
    side //= 2
base = side - 4
rows = []
side = base
for original,channels in reversed(saved):
    up = 2*side
    trim = (original-up)//2
    assert original-2*trim == up
    side = up - 4
    rows.append((original,channels,trim,up,side))
assert base == 28 and side == 388
margin = (572-side)//2
X,J,R = 39,206,298
Y = [42,76,110,144]
label(X,9,"Input",8.5,ink,True)
label(X,20,tensor(572,1),8.2)
arrow(X,26,X,32.3,blue)
label(R,9,"Class scores",8.5,ink,True)
label(R,20,tensor(side,2),8.2)
arrow(R,32.8,R,25.3,teal)
label(R+9,28.7,"1×1",7.1,teal,False,"left")

# A one-axis ruler links the pixel scores to their original field of view.
label(163,7.2,"Output support along each input axis",7.5,gray)
k = 130/572
edge = 163-65
for count,fc,tc in [(margin,"#FCE6D5",ochre),(side,mint,teal),(margin,"#FCE6D5",ochre)]:
    box(edge+count*k/2,20.3,count*k,11.4,fc)
    label(edge+count*k/2,20.3,str(count),7.45,tc,True)
    edge += count*k
for index,(n,c,t,u,d) in enumerate(reversed(rows)):
    y = Y[index]
    block(X,y,n,c)
    block(R,y,d,c,mint,teal)
    line([(X+32,y),(82,y)],ochre)
    crop(90,y,n,u)
    label(115.5,y,f"{t} px",7.5,ochre,True)
    arrow(131,y,198.6,y,ochre)
    label(164,y-6.4,tensor(u,c),7.5,ochre)
    join(J,y)
    arrow(J+7,y,R-33,y,teal)
    label(239,y-6.4,f"{2*c} ch",7.5,teal)
    ynext = y+34
    if index < 3:
        arrow(X,y+9,X,ynext-9.5,blue)
    else:
        line([(X,y+9),(X,178)],blue)
    label(X+6,y+17,f"{n//2}²",7.6,blue,False,"left")
    # An up-convolution feeds the lower input port of each merge.
    if index<3:
        line([(R,ynext-8.6),(R,y+17),(J,y+17)],teal)
    else:
        line([(J,178),(J,y+17)],teal)
    arrow(J,y+17,J,y+7.35,teal)
    label(239,y+11.5,tensor(u,c),7.55,teal)
block(122,178,base,1024,blue,blue,"white")
# Route the last pooling and first up-convolution into the bottleneck.
arrow(X,178,89,178,blue)
line([(154.5,178),(J,178)],teal)
label(180.5,171.7,"2×2 up",7.15,teal)
line([(7,193),(335,193)],"#AABBC5",.6)
box(12,203,10,7,pale,blue)
box(22.5,203,10,7,mint,teal)
label(33,203,"Two valid 3×3 convolutions + ReLU shrink each axis by 4 px.",7.6,ink,False,"left")
arrow(11,213.5,11,222.5,blue)
label(18,218,"2×2 max pool",7.5,blue,False,"left")
crop(89,218,20,12)
label(101,218,"Trim per edge",7.5,ochre,False,"left")
arrow(169,222.5,169,213.5,teal)
label(176,218,"2×2 up-convolution",7.5,teal,False,"left")
join(265,218)
label(275,218,"Join channels",7.5,teal,False,"left")
for suffix in ("pdf","png"):
    fig.savefig(ROOT / ("figure."+suffix),dpi=360,facecolor="white")
fig.savefig(ROOT / ".mpl-cache/proof.png", dpi=144, facecolor="white")
