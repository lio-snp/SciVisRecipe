"""Reproduce the three designs with python3 draw.py from this directory."""
from pathlib import Path
import json
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle

mpl.rcParams.update({'font.family':'Arial','mathtext.fontset':'stix',
                     'pdf.fonttype':42,'ps.fonttype':42,'axes.unicode_minus':True,
                     'lines.solid_capstyle':'round','lines.solid_joinstyle':'round'})
W,H=468,184
OUT=Path('options')
OUT.mkdir(exist_ok=True)
d=json.loads(Path('data.json').read_text())
xyz=np.array(d['points'])
INK='#202D37'
MUT='#475964'
PAPER='white'
SEA='#006980'
GOLD='#9A4D00'
SLATE='#b4c0c6'
SOFT='#dce3e6'
MORE='#82939e'
VIOLET='#7346A1'
GREEN='#00483C'
BLUE='#224A79'
RUST='#A53B2D'
artists=[]
def start():
    global fig,ax
    artists.clear()
    fig=plt.figure(figsize=(W/72,H/72),dpi=144,facecolor=PAPER)
    ax=fig.add_axes([0,0,1,1],xlim=(0,W),ylim=(H,0))
    ax.axis('off')

def finish(name):
    fig.canvas.draw()
    for t in artists:
        ext=t.get_window_extent().transformed(ax.transData.inverted())
        if ext.xmin<0 or ext.xmax>W or ext.ymin<0 or ext.ymax>H:
            print(name, 'Off canvas',t.get_text(),ext)
    for fmt in ['png','pdf']:
        fig.savefig(OUT/(name+'.'+fmt),dpi=288)
    plt.close(fig)
def txt(x,y,s,sz=8,c=INK,align='center',**kw):
    t=ax.text(x,y,s,ha=align,va='center',fontsize=sz,color=c,zorder=8,**kw)
    artists.append(t)
    return t
def line(points,c=INK,lw=.74,ls='-',z=2):
    ax.plot(*zip(*points),lw=lw,color=c,ls=ls,zorder=z)
def route(points,c=INK,lw=.92,head=4):
    p=np.asarray(points,dtype=float)
    u=p[-1]-p[-2]
    u=u/np.linalg.norm(u)
    base=p[-1]-u*head
    side=np.array([-u[1],u[0]])*head*.458
    v=p[-1].copy()
    p[-1]=base
    line(p,c,lw)
    ax.add_patch(Polygon([base+side,v,base-side],fc=c,ec='none',zorder=3))
def arrow(x,y,X,Y,c=INK,lw=.92,head=4):
    route([(x,y),(X,Y)],c,lw,head)
def dot(x,y,r=1.4,c=INK,edge='none',lw=.65,z=5):
    ax.add_patch(Circle((x,y),r,fc=c,ec=edge,lw=lw,zorder=z))
def rect(x,y,w,h,c='none',e='none',lw=.65,z=3):
    ax.add_patch(Rectangle((x,y),w,h,fc=c,ec=e,lw=lw,zorder=z))
def chair(x,y,w,example=False,mark=GOLD,secondary=False):
    X,Y,Z,lab=xyz.T
    u=.846*X-.533*Y
    v=-.926*Z-.378*(.533*X+.846*Y)
    scale=w/np.ptp(u)
    px=x+(u-(u.max()+u.min())/2)*scale
    py=y+(v-(v.max()+v.min())/2)*scale
    ii=np.argmin((X-.705)**2+(Y+.605)**2+(Z-.43)**2)
    jj=np.argmin((X-.74)**2+(Y-.505)**2+(Z-2.1)**2)
    colors=np.array([['#23507b','#bb6932','#238574'][int(a)] if example else MUT for a in lab])
    ax.scatter(px,py,s=(w*.0205)**2,c=colors,ec='none',alpha=.93,zorder=3)
    for j,m in [(ii,mark)]+([(jj,VIOLET)] if secondary else []):
        dot(px[j],py[j],3.6,PAPER,PAPER,1.75,5)
        dot(px[j],py[j],3.2,'none',m,1.1,6)
        dot(px[j],py[j],1.25,m,z=7)
    return (px[ii],py[ii]),(px[jj],py[jj])
def align(x,y,k,sy,c=INK):
    # This return path carries a predicted matrix, shared by all rows.
    dy=1 if sy>y else -1
    dot(x,y,4.6,PAPER,c,.78)
    txt(x,y,r'$\times$',10,c)
    txt(x,sy,'T-net',7.6,c)
    txt(x,sy+dy*10,rf'${k}\!\times\!{k}$',8.2,c)
    dot(x-12,y,1.25,c)
    route([(x-12,y),(x-12,sy-dy*9),(x-6,sy-dy*9),(x-6,sy-dy*5)],MUT,.65,2.8)
    arrow(x,sy-dy*5,x,y+dy*5.5,c,.78,3.1)
def tiles(x,y,w=46,h=7,colors=None):
    colors=colors or [SEA]*6
    for i,c in enumerate(colors):
        rect(x+i*w/len(colors),y,w/len(colors)-.68,h,c)
def local(x,y,w=22,h=8,color=GOLD,n=5):
    for k in range(n):
        rect(x,y+k*h,w,h-1.4,color if k==n//2 else SLATE)
def pool(x,y,w=46,h=8,c=SEA,n=5):
    for k in range(n):
        tiles(x,y+k*h,w,h-1.4,[c if k==t else SOFT for t in [1,3,0,4,2,1]])
def scores(x,y,c=GOLD,n=5,w=15,h=8):
    for j in range(n):
        tiles(x,y+j*h,w,h-1.4,[c if j==n//2 else MORE]*3)
def obj(x,y,c=SEA):
    tiles(x,y,29,7,[c]*5)
def rowcopy(x,y,w=46,h=8,c=SEA):
    for i in range(5):
        tiles(x,y+i*h,w,h-1.4,[c]*6)
def one():
    start()
    p,_=chair(38,79,64)
    txt(38,16,r'$X\in\mathbb{R}^{n\times 3}$',10)
    txt(p[0]+4,p[1]+11,r'$p_i$',10,GOLD)
    txt(38,142,'Input points',8.5)
    y=97
    route([(p[0]+4,p[1]),(74,p[1]),(74,y),(85,y)],GOLD,1.15)
    align(90,y,3,58)
    arrow(95,y,143,y,GOLD,1.15)
    txt(112,80,'Shared MLP',7.2)
    txt(113,89,'64, 64',7.6)
    align(148,y,64,58)
    arrow(153,y,164,y,GOLD,1.15)
    local(166,77.7)
    txt(202,63,r'$F\ (n\!\times\!64)$',8.8)
    txt(196,97,r'$f_i$',10,GOLD)
    route([(177,75),(177,33),(242,33)])
    txt(212,16,'Shared MLP',7.7)
    txt(212,25,'64, 128, 1024',7.6)
    pool(244,13.7)
    txt(296,36,r'$H\ (n\!\times\!1024)$',9,INK,'left')
    arrow(267,54,267,75,SEA,1.2)
    txt(275,64,r'$g_c=\max_j H_{jc}$',10,SEA,'left')
    tiles(244,77.5)
    txt(236,81,r'$g$',11,SEA)
    route([(292,81),(349,81),(349,36),(418,36)],SEA,1.12)
    txt(384,19,'Object MLP',8)
    txt(384,28,r'$512,\ 256,\ k$',8.4)
    obj(421,32.5)
    txt(435,49,r'$k$ scores',8,INK)
    arrow(267,86,267,116,SEA,1.12)
    txt(274,102,r'Copy $g$ to every row',8,SEA,'left')
    route([(177,118),(177,138),(219,138)],GOLD,1.2)
    txt(201,128,r'Keep $f_i$',8.5,GOLD)
    local(221,118.7,21)
    rowcopy(244,118.7)
    txt(255,168,r'$[\,f_i\mid g\,]\in\mathbb{R}^{1088}$',10)
    arrow(292,138,369,138,GOLD,1.1)
    txt(330,122,'Shared MLPs',7.9)
    txt(330,131,'512, 256, 128',7.7)
    txt(330,147,r'$128,\ m$',8.6)
    scores(371,118.7)
    txt(366,168,r'Part scores  $n\!\times\!m$',8.2)
    txt(394,138,r'$s_i$',10,GOLD)
    chair(432,132,46,True)
    txt(432,173,'Assigned parts',7.6)
    txt(11,166,'Reordering the points reorders the part scores only.',7.7,MUT,'left')
    finish('one')
def two():
    start()
    keep='#8E3C27'
    copy='#697981'
    p,_=chair(32,42,49,mark=keep)
    txt(32,91,r'$X\ (n\!\times\!3)$',9)
    y=49
    txt(p[0]+4,p[1]+11,r'$p_i$',10,keep)
    route([(p[0]+4,p[1]),(62,p[1]),(62,y),(73,y)],BLUE,1.14)
    align(78,y,3,81)
    arrow(83,y,134,y,BLUE,1.14)
    txt(109,32,'Shared MLP',7.7)
    txt(109,41,'64, 64',7.8)
    align(139,y,64,81)
    arrow(144,y,155,y,BLUE,1.14)
    # One horizontal level connects matching rows. No upsampling.
    local(157,24.7,23,10,keep)
    txt(168,15,r'$n\!\times\!64$',9)
    txt(170,49,r'$f_i$',9.5,PAPER)
    for j in range(5):
        arrow(182,29+10*j,235,29+10*j,keep if j==2 else copy,1.35 if j==2 else .75,4.4)
    txt(209,15,'Save rows',7.8)
    local(237,24.7,23,10,keep)
    txt(249,49,r'$f_i$',9.5,PAPER)
    rowcopy(262,24.7,51,10,GREEN)
    txt(275,15,r'$n\!\times\!(64+1024)$',9)
    arrow(315,49,377,49,BLUE,1.14)
    txt(346,31,'Shared MLPs',7.7)
    txt(346,41,'512, 256, 128',7.7)
    txt(346,58,r'$128,\ m$',8.8)
    scores(379,24.7,keep,w=17,h=10)
    txt(388,15,r'$n\!\times\!m$',9)
    txt(384,83,'Part scores $S$',7.8)
    txt(402,49,r'$s_i$',9,keep)
    chair(435,45,48,True,keep)
    txt(435,92,'Assigned parts',7.7)
    # Maxima are columnwise at this lower level.
    route([(168,76),(168,140),(184,140)],BLUE,1.14)
    txt(174,99,'Shared MLP',7.6,INK,'left')
    txt(174,108,'64, 128, 1024',7.6,INK,'left')
    pool(186,120.7,47,8,GREEN)
    txt(209,170,r'$H\ (n\!\times\!1024)$',9)
    arrow(235,140,262,140,GREEN,1.16)
    txt(248,130,'max',8.2,GREEN)
    tiles(264,136,49,8,[GREEN]*6)
    txt(288,156,r'$g_c=\max_j H_{jc}$',10,GREEN)
    arrow(288,134,288,76,GREEN,1.25,5)
    txt(294,100,r'Copy $g$',8.2,GREEN,'left')
    txt(294,110,r'to every row',8.2,GREEN,'left')
    arrow(315,140,398,140,BLUE,1.14)
    txt(357,122,'Object MLP',7.8)
    txt(357,132,r'$512,\ 256,\ k$',8.7)
    obj(400,136.5,GREEN)
    txt(415,155,r'$k$ object scores',8)
    line([(13,115),(140,115)],SLATE,.65)
    txt(13,126,r'For any row permutation $P$',8,INK,'left')
    txt(13,143,r'$g(PX)=g(X)$',10.8,GREEN,'left')
    txt(13,161,r'$S(PX)=P\,S(X)$',10.8,keep,'left')
    txt(88,143,'Fixed descriptor',7.8,MUT,'left')
    txt(88,161,'Reordered rows',7.8,MUT,'left')
    finish('two')

def three():
    start()
    def sampled(y,c,idx):
        # Show the row inputs at their actual junction, with a visible separator.
        txt(213,y,rf'$f_{idx}$',12,c)
        line([(198,y-8),(192,y-8),(192,y+8),(198,y+8)],INK,.85)
        line([(299,y-8),(305,y-8),(305,y+8),(299,y+8)],INK,.85)
        line([(232,y-7),(232,y+7)],INK,.65)
        txt(245,y,r'$g$',11.2,GREEN)
        tiles(256,y-3.8,42,7.6,[GREEN]*6)
        arrow(308,y,395,y,c,1.12,4.6)
        txt(404,y,rf'$s_{idx}$',11.5,c)
        tiles(416,y-4.1,35,8.2,[c]*3)
    p,q=chair(55,90,96,False,GOLD,True)
    txt(54,173,r'$X$   •   $n$ points in 3D',8.6)
    y=28
    # The set is aligned before channels are expanded.
    arrow(79,y,116,y,INK,1)
    align(121,y,3,54)
    arrow(126,y,181,y,INK,1)
    txt(154,11,'Shared MLP',7.8)
    txt(154,20,'64, 64',7.8)
    align(186,y,64,54)
    arrow(191,y,205,y,INK,1)
    for j,c in enumerate([SLATE,VIOLET,SLATE,GOLD,SLATE]):
        rect(207,10+j*7.5,22,6,c)
    txt(218,56,r'$F\ (n\!\times\!64)$',8.8)
    arrow(231,y,292,y,INK,1)
    txt(261,11,'Shared MLP',7.8)
    txt(261,20,'64, 128, 1024',7.8)
    txt(306,y,r'$H$',12)
    txt(306,41,r'$n\!\times\!1024$',8.7)
    arrow(317,y,345,y,GREEN,1.15)
    txt(331,18,'max',8,GREEN)
    tiles(347,24,42,8,[GREEN]*6)
    txt(368,11,r'$g$',11,GREEN)
    arrow(391,y,431,y,INK,1)
    txt(415,10,'MLP',7.9)
    txt(415,19,r'$512,\ 256,\ k$',8.3)
    obj(433,24.5,GREEN)
    txt(439,42,r'$k$ object scores',8)
    txt(332,56,r'$g_c=\max_r H_{rc}$',10.1,GREEN)
    route([(368,34),(368,77),(275,77),(275,92)],GREEN,1,4.5)
    txt(322,86,'Same context',8.2,GREEN)
    txt(275,124,r'$=$',15,GREEN)
    # These two leaders are cross-references, separate from computational edges.
    line([(q[0]+4,q[1]),(105,83),(125,101)],VIOLET,.85,(0,(2.8,2.1)))
    line([(p[0]+4,p[1]),(122,148),(128,148)],GOLD,.85,(0,(2.8,2.1)))
    txt(145,101,r'$p_j$   Back',8.6,VIOLET)
    txt(144,148,r'$p_i$   Leg',8.6,GOLD)
    route([(218,63),(218,76),(173,76),(173,101),(189,101)],VIOLET,1.03,4.4)
    route([(173,101),(173,148),(189,148)],GOLD,1.03,4.4)
    line([(218,63),(218,76),(173,76),(173,101)],INK,1.13)
    dot(173,101)
    txt(201,86,'Saved rows',7.8)
    sampled(101,VIOLET,'j')
    sampled(148,GOLD,'i')
    txt(352,120,'Shared MLPs',8.1)
    txt(352,131,r'$(512,\ 256,\ 128)\ (128,\ m)$',8.4)
    txt(433,124,r'$m$ part scores',8.1)
    txt(248,170,r'$64+1024=1088$ channels',9)
    txt(397,170,r'$n$ rows follow the input order',8,MUT)
    finish('three')

if __name__=='__main__':
    one()
    two()
    three()
