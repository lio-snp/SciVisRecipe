"""Three views of the set-to-point task. Drawing units are PDF points."""
import json, shutil
from pathlib import Path
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle, PathPatch
from matplotlib.path import Path as Curve
import numpy as np
from matplotlib.font_manager import fontManager

BASE=Path(__file__).resolve().parent
D=json.loads((BASE/"data.json").read_text())
P=np.array(D['points'])
assert P.shape==(980,4) and D['parts']==['leg','seat','back']
I=242  # same original row in both views
FONT="Arial" if "Arial" in {f.name for f in fontManager.ttflist} else "STIXGeneral"
mpl.rcParams.update({"font.family":FONT,"mathtext.fontset":"stix","pdf.fonttype":42,
                     "ps.fonttype":42,"svg.fonttype":"none","figure.dpi":144})
W,H=468,184
INK="#162d41"; GRAY="#455f72"; LIGHT="#b1c1cc"; MUTED="#8298a6"
TEAL="#00756d"; OCH="#c04c13"; RED="#a03e15"
PARTS=["#27588d","#d09724","#8271a8"]
def create():
    global fig,a
    fig=plt.figure(figsize=(W/72,H/72),facecolor="white")
    a=fig.add_axes([0,0,1,1],xlim=(0,W),ylim=(H,0))
    a.set_axis_off()

def t(x,y,s,size=8.1,c=INK,b=False,ha='center',**kw):
    return a.text(x,y,s,fontsize=size,color=c,fontweight='bold' if b else 'normal',ha=ha,va="center",
                  linespacing=1.15,zorder=5,**kw)

def line(pts,c=GRAY,w=.8,z=2,ls="-"):
    a.plot(*zip(*pts),color=c,lw=w,zorder=z,solid_capstyle='round',solid_joinstyle='round',ls=ls)

def poly(pts,c,z=2):
    a.add_patch(Polygon(pts,closed=True,edgecolor="none",facecolor=c,zorder=z))

def rect(x,y,w,h,c,z=2):
    a.add_patch(Rectangle((x,y),w,h,edgecolor="none",facecolor=c,zorder=z))

def dot(x,y,r,c,ec=None,lw=.7,z=4):
    a.add_patch(Circle((x,y),r,edgecolor=ec or 'none',linewidth=lw,facecolor=c,zorder=z))

def head(p,q,c=GRAY,size=4,z=3):
    e=np.array(q); d=e-np.array(p); d=d/np.linalg.norm(d); n=np.array([-d[1],d[0]])*size*.43
    poly([e,e-size*d+n,e-size*d-n],c,z)

def arr(*pts,c=GRAY,w=.9,size=4.3,z=2):
    q=np.array(pts[-1]); d=q-pts[-2]
    line([*pts[:-1],q-d/np.linalg.norm(d)*size*.8],c,w,z)
    head(pts[-2],pts[-1],c,size,z+1)

def flow(p,b,d,q,c=GRAY,w=.95,tip=True,z=2):
    a.add_patch(PathPatch(Curve([p,b,d,q],[1,4,4,4]),facecolor='none',edgecolor=c,lw=w,zorder=z))
    if tip: head(d,q,c,4,z+1)

def chair(x,y,w,out=False,r=1.16):
    u,v,h,k=P.T
    sx=.816*u+.578*v
    depth=.816*v-.578*u
    sy=-.933*h-.36*depth
    project=lambda z:(z-(z.max()+z.min())/2)*w/np.ptp(sx)
    xs=x+project(sx); ys=y+project(sy)
    order=np.argsort(-depth)
    colors=np.array(PARTS)[k.astype(int)] if out else np.where(depth>.1, "#6c8291", "#374f60")
    a.scatter(xs[order],ys[order],s=r*r,c=colors[order],zorder=3,lw=0)
    xx,yy=xs[I],ys[I]
    dot(xx,yy,3.35,"white",OCH,.94,6);dot(xx,yy,1.85,OCH,z=7)
    return xx,yy

def stack(x,y,w=20,step=8,n=5,sel=2,channels=1):
    for j in range(n):
        yy=y+(j-(n-1)/2)*step
        for i in range(channels):
            width=(w+.65)/channels
            rect(x+i*width,yy-step*.35,width-.65,step*.7,OCH if j==sel else MUTED)

def gbar(x,y,w=44,h=6):
    for j in range(8):
        rect(x+j*(w+.7)/8,y-h/2,(w+.7)/8-.7,h,TEAL)

def maximum(x,y,w=42,step=7.2):
    # Schematic winner positions only, no estimated values.
    for j,row in enumerate([1,4,3,1,0,2,0,4]):
        for i in range(5):
            rect(x+j*(w+.7)/8,y+(i-2)*step-step*.35,(w+.7)/8-.7,step*.7,
                 TEAL if i==row else "#becbd3" if i!=2 else "#e0b097")

def join(x,y,wlocal=18,wglobal=44,step=8):
    stack(x,y,wlocal,step)
    for i in range(5):gbar(x+wlocal+2,y+(i-2)*step,wglobal,step*.70)

def aux(x,y,dim):
    dot(x-15,y,1.5,GRAY)
    arr((x-15,y),(x-15,y-40),(x-8,y-40),size=3.6)
    t(x+5,y-40,"aux.",8,INK,True)
    t(x+5,y-26,"$"+str(dim)+r"\times "+str(dim)+"$",9)
    arr((x,y-19),(x,y-7))
    dot(x,y,6,"white",GRAY,.85)
    line([(x-2.3,y-2.3),(x+2.3,y+2.3)],INK,1,5)
    line([(x-2.3,y+2.3),(x+2.3,y-2.3)],INK,1,5)

def save(name):
    path=BASE/"options"; path.mkdir(exist_ok=True)
    for suffix in ["pdf","png"]:
        fig.savefig(path/(name+"."+suffix),dpi=288,facecolor="white")
    plt.close(fig)

def one():
    create()
    # Straight local path. Only the upper branch reduces across points.
    xx,yy=chair(30,103,48,False,1.37)
    t(xx+5,yy-10,r"$x_i$",10,RED)
    t(30,145,r"$n\times3$",10)
    arr((57,109),(74,109))
    aux(81,109,3)
    arr((88,109),(141,109))
    t(109,89,"shared",7.8); t(109,99,"MLP",7.8,INK,True); t(110,120,"64, 64",8.1)
    aux(148,109,64)
    arr((155,109),(168,109))
    stack(170,109,21,step=9.5)
    t(180.5,78,r"$F$",11)
    t(180.5,143,r"$n\times64$",9.4)
    t(180.5,109,r"$f_i$",8.4,"white")
    arr((193,109),(257,109),c=OCH,w=1.25)
    t(229,99,"keep all rows",8,RED)
    dot(201,109,1.75,INK)
    arr((201,108),(201,32),(220,32))
    t(190,18,"shared MLP",8.1,INK,True,"right")
    t(190,31,"64, 128, 1024",8.1,ha="right")
    maximum(222,32,40,7.7)
    t(242,60,r"$n\times1024$",9.2)
    arr((265,32),(312,32),c=TEAL,w=1.15)
    t(288,22,"max",8.6,TEAL,True)
    t(288,43,"per channel",7.7,TEAL)
    gbar(314,32,42,7)
    t(335,18,r"$g\in\mathbb{R}^{1024}$",10,TEAL)
    arr((359,32),(415,32))
    t(387,22,"MLP",8.1,INK,True)
    t(387,43,r"512, 256, $k$",8.1)
    stack(418,32,39,10,1,None,5)
    t(437,18,r"$k$ object",8.5,INK,True)
    t(437,45,"scores",8.3)
    arr((335,38),(335,73),(300,73),(300,83),c=TEAL,w=1.2)
    t(342,62,"repeat for",8,TEAL,ha="left")
    t(342,72,"each point",8,TEAL,ha="left")
    join(259,109,19,42,9.5)
    t(290,143,r"$n\times(64+1024)$",9.4)
    arr((325,109),(383,109))
    t(354,89,"shared MLPs",8,INK,True)
    t(354,99,"512, 256, 128",7.9)
    t(354,120,r"128, $m$",8.1)
    stack(385,109,16,9.5,channels=3)
    t(393,143,r"$n\times m$",9.3)
    line([(404,109),(414,109)],GRAY,.74,ls=(0,(2,2)))
    xx,yy=chair(440,109,44,True,1.45)
    t(xx,yy-25,r"$i$",10,RED)
    line([(xx,yy-19),(xx,yy-5)],OCH,.66)
    t(437,150,"given labels",8)
    t(67,18,"Each auxiliary net predicts",8,INK,True)
    t(67,30,"one matrix for the entire set.",8)
    line([(7,159),(461,159)],LIGHT,.58)
    t(8,171,"Point scores",8.5,INK,True,"left")
    t(67,171,r"$s_i=\mathrm{MLP}([\,f_i\,\Vert\,g\,])$",10,ha="left")
    t(174,171,"Reordering the rows reorders the part scores and leaves the object scores fixed.",8,ha="left")
    save("one")

def two():
    create()
    # Fold the graph back toward the original cloud. The preserved local tensor
    # drops straight into the concatenation; the pooled context returns to it.
    xx,yy=chair(35,43,50,False,1.32)
    t(66,yy-5,r"$x_i$",10,RED)
    t(35,88,r"$X:\ n\times3$",9.5)
    arr((63,50),(78,50))
    t(92,50,r"$X\,T_3$",12)
    t(91,12,r"$T_3=\mathrm{aux}(X)$",9.8)
    t(90,26,r"$3\times3$",9)
    arr((92,33),(92,41))
    arr((106,50),(161,50))
    t(133,40,"shared MLP",7.6,INK,True)
    t(133,61,"64, 64",8)
    t(176,50,r"$L\,T_{64}$",12)
    t(177,12,r"$T_{64}=\mathrm{aux}(L)$",9.8)
    t(177,26,r"$64\times64$",9)
    arr((177,33),(177,41))
    arr((191,50),(205,50))
    stack(208,50,25,9.5)
    t(220,17,r"$n\times64$",9.4)
    t(220,50,r"$f_i$",8.6,"white")
    arr((236,50),(298,50))
    t(267,39,"shared MLP",8,INK,True)
    t(267,61,"64, 128, 1024",7.8)
    maximum(300,50,43,9.5)
    t(321,17,r"$n\times1024$",9.4)
    arr((346,50),(376,50),c=TEAL)
    t(361,38,"max",8,TEAL,True)
    gbar(378,50,40,7)
    t(398,37,r"$g$",11,TEAL)
    arr((398,55),(398,123),(282,123),(282,129),c=TEAL,w=1.2)
    t(403,67,"1024",8,TEAL,ha='left')
    t(430,11,r"$k$ object scores",8.5,INK,True)
    arr((420,50),(443,50),(443,37))
    t(439,26,r"512, 256, $k$",7.8)
    t(438,62,"MLP",8)
    t(321,85,"Take the maximum over points",8,TEAL,True)
    t(321,96,"separately for each channel.",8,TEAL)
    t(331,113,"copy the same vector to every row",7.8,TEAL)
    arr((220.5,75),(220.5,129),c=OCH,w=1.2)
    t(213,99,"save all rows",8.2,RED,True,"right")
    join(208,154,25,60,9.3)
    t(220,154,r"$f_i$",8.6,"white")
    arr((205,154),(148,154))
    t(177,131,"shared MLP",8,INK,True)
    t(177,143,"512, 256, 128",7.9)
    stack(133,154,12,9.3)
    t(139,119,r"$n\times128$",9)
    arr((130,154),(81,154))
    t(105,131,"shared MLP",7.8,INK,True)
    t(105,143,r"128, $m$",8.2)
    stack(63,154,15,9.3,channels=3)
    t(70,119,r"$n\times m$",9)
    arr((60,154),(52,154),size=3.1)
    xx,yy=chair(27,143,44,True,1.4)
    t(303,142,r"$s_i=\mathrm{MLP}([\,f_i\,\Vert\,g\,])$",11,ha="left")
    t(303,157,"One part score vector per input point.",8.2,INK,True,"left")
    t(303,171,"Only these scores follow the row order.",7.55,ha="left")
    save("two")

def three():
    create()
    # Column reduction and redistribution share a single vertical axis.
    xx,yy=chair(45,80,78,False,1.72)
    t(xx+6,yy-9,r"$x_i$",11,RED)
    t(45,147,r"$X\in\mathbb{R}^{n\times3}$",11)
    t(45,161,"unordered points",8.1)
    arr((75,27),(125,27))
    t(149,12,"align coordinates",8.6,INK,True)
    t(149,27,r"$X\,T_3(X)$",11.5)
    arr((149,36),(149,58))
    t(155,47,"64, 64",8,ha="left")
    t(143,47,"shared",8,ha="right")
    t(149,66,r"$L\in\mathbb{R}^{n\times64}$",10)
    t(149,81,"align features",8.6,INK,True)
    t(149,96,r"$F=L\,T_{64}(L)$",11.5)
    t(149,131,"Each auxiliary net",8)
    t(149,142,"predicts one matrix",8)
    t(149,153,r"$T_d$ of size $d\times d$.",8.5)
    arr((181,95),(193,95),(193,33),(247,33))
    t(219,11,"shared MLP",8,INK,True)
    t(219,22,"64, 128, 1024",7.8)
    maximum(250,33,79,10)
    t(338,19,r"$H:\ n\times1024$",10,ha="left")
    t(338,35,r"$g_c=\max_{j=1,\ldots,n} H_{jc}$",11,TEAL,ha="left")
    t(338,52,"One maximum per channel",8.1,TEAL,True,"left")
    for i in range(8):
        xx=255+10*i
        arr((xx,59),(xx,71),c=TEAL,w=.74,size=3)
    gbar(250,79,79,9)
    t(242,79,r"$g$",11,TEAL)
    arr((332,79),(399,79))
    t(369,69,r"MLP  512, 256, $k$",8.2)
    t(434,79,r"$k$ object scores",8,INK,True)
    t(399,92,"unchanged by point order",7.9)
    arr((289,87),(289,115),c=TEAL,w=1.2)
    t(296,103,"repeat",8.1,TEAL,True,"left")
    flow((162,104),(171,134),(211,104),(211,116),OCH,1.2)
    t(211,106,"save",8,RED)
    join(199,147,49,79,10.2)
    t(223,147,r"$f_i$",9,"white")
    t(223,178,r"$64$",8)
    t(289,178,r"$1024$",8)
    arr((332,147),(399,147))
    t(365,126,"shared MLPs",8.1,INK,True)
    t(365,137,"512, 256, 128",8.1)
    t(365,158,r"128, $m$",8.1)
    stack(402,147,19,10.2,channels=3)
    t(432,126,r"$s_1$",10)
    t(432,147,r"$s_i$",10,RED)
    t(432,167,r"$s_n$",10)
    t(455,147,r"$m$ scores per point",8,INK,True,rotation=90)
    save("three")

if __name__=="__main__":
    one()
    two()
    three()
    for ext in ("png","pdf"):
        shutil.copyfile(BASE/"options"/("one."+ext),BASE/("figure."+ext))
