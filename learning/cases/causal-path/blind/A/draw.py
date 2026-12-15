"""Run with python3 draw.py. Coordinates are in PDF points from the top left."""
from pathlib import Path
from math import hypot
import matplotlib as mpl
from matplotlib.figure import Figure
from matplotlib.patches import Circle, Polygon, Rectangle, PathPatch
from matplotlib.path import Path as Curve

mpl.rcParams.update({'font.family':'DejaVu Sans', 'mathtext.fontset':'dejavusans',
                     'pdf.fonttype':42, 'savefig.bbox':None})
out = Path(__file__).resolve().parent
w,h=486,140
fig = Figure(figsize=(w/72,h/72), facecolor='white')
ax = fig.add_axes([0,0,1,1], xlim=(0,w),ylim=(h,0))
ax.axis('off')
ink='#172e42'
blue='#236581'
edge='#57869c'
rust='#b84b1b'
quiet='#556b78'
pale='#cedae1'
pad='#9aa9b1'

def label(x,y,s,size=8,c=ink,weight='normal',align='center',rot=0):
    ax.text(x,y,s,ha=align,va='center',rotation=rot,fontsize=size,
            color=c,weight=weight,zorder=12)
def point(p,r=2.95,fill=blue,stroke='white',lw=.62):
    ax.add_patch(Circle(p,r,facecolor=fill,edgecolor=stroke,lw=lw,zorder=7))
def line(a,b,c,lw,order=3,ls='-'):
    ax.plot([a[0],b[0]],[a[1],b[1]],color=c,lw=lw,solid_capstyle='round',
            zorder=order,linestyle=ls)
def arrow(a,b,color=edge,heavy=False,end=3.1):
    dx,dy=b[0]-a[0],b[1]-a[1]
    norm=hypot(dx,dy)
    u,v=dx/norm,dy/norm
    x,y=b[0]-end*u,b[1]-end*v
    length,wing,lw,level=(4.15,2.03,1.65,5) if heavy else (3.4,1.54,.92,3)
    xb,yb=x-length*u,y-length*v
    if heavy:
        line(a,(xb,yb),'white',lw+1.35,4)
    line(a,(xb,yb),color,lw,level)
    ax.add_patch(Polygon([(x,y),(xb-v*wing,yb+u*wing),(xb+v*wing,yb-u*wing)],
                         lw=0,fc=color,zorder=level))
def cone(position,depth,dilation,accent=()):
    """Trace only edges that lead to the marked output."""
    active={depth:{10}}
    for level in range(depth,0,-1):
        active[level-1]=set()
        for t in sorted(active[level]):
            for k in range(3):
                s=t-k*dilation[level-1]
                a,b=position(level-1,s),position(level,t)
                active[level-1].add(s)
                if s<0:
                    line(a,b,pad,.85,ls=(0,(2,1.5)))
                elif (level,s,t) in accent:
                    arrow(a,b,rust,True)
                else:
                    arrow(a,b)
    for level,times in active.items():
        for t in sorted(times):
            p=position(level,t)
            if t<0:
                point(p,2.4,'white',pad,.95)
            elif any((level,t) in [(j-1,s),(j,d)] for j,s,d in accent):
                point(p,3.42,rust)
            else:
                point(p)
    return active

line((247,5),(247,134),'#d1dce2',.75)
label(7,10,'Three filters reach all 11 observations',9.65,ink,'bold','left')
label(260,10,'One residual block at time 10',9.65,ink,'bold','left')

def left(level,t):
    return 100+13*t,109-26.5*level
ax.add_patch(Rectangle((41.5,21),52,112,fc='#f0f3f5',ec='none',zorder=0))
label(67.5,30,'padding',7.5,quiet)
for level,name in enumerate([r'$x_t$',r'$d=1$',r'$d=2$',r'$d=4$']):
    label(34,left(level,0)[1],name,8.6,ink,'normal','right')
for t in range(-4,11):
    label(left(0,t)[0],124,str(t).replace('-','−'),7.3 if t<0 else 7.9,quiet if t<0 else ink)
label(34,124,r'$t$',8.5,quiet,'normal','right')
highlight=[(1,0,2),(2,2,2),(3,2,10)]
reach=cone(left,3,[1,2,4],highlight)
assert reach[0]==set(range(-4,11))
assert reach[1]=={-2,0,2,4,6,8,10} and reach[2]=={2,6,10}
for level in range(1,4):
    for t in set(range(11))-reach[level]:
        point(left(level,t),1.68,'white',pale,.76)

def right(level,t):
    return 325+28*(t-6),109-22.3*level
label(260,28,r'Each stage at $d=1$',8,ink,'bold','left')
label(260,39,'Causal conv → weight norm',7.9,quiet,'normal','left')
label(260,49.5,'→ ReLU → dropout',7.9,quiet,'normal','left')
for level,name in enumerate(['Input','Stage 1','Stage 2']):
    label(260,right(level,10)[1],name,8.2,ink,'normal','left')
label(260,124,r'$t$',8.5,quiet,'normal','left')
for t in range(6,11):
    label(right(0,t)[0],124,str(t),7.9)
reach2=cone(right,2,[1,1])
assert reach2=={2:{10},1:{8,9,10},0:{6,7,8,9,10}}
add=right(3,10)
x,y=add
arrow(right(2,10),add,end=5.8)
skip=Curve([(x,109),(461,109),(467,109),(467,103),(467,y+6),(467,y),(461,y)],
           [Curve.MOVETO,Curve.LINETO,Curve.CURVE3,Curve.CURVE3,Curve.LINETO,Curve.CURVE3,Curve.CURVE3])
ax.add_patch(PathPatch(skip,fill=False,ec=rust,lw=1.65,zorder=5))
arrow((461,y),add,rust,True,5.8)
label(476,75,'identity',8,rust,'bold',rot=90)
point(add,5.3,'white',ink,1.15)
line((x-2.75,y),(x+2.75,y),ink,1.13,9)
line((x,y-2.75),(x,y+2.75),ink,1.13,9)
arrow(add,(x,20),ink)
point((x,20),3.25,ink)
label(x-8,20,'sum',7.8,ink,'normal','right')
for ext in ['pdf','png']:
    fig.savefig(out/f'figure.{ext}',dpi=216,facecolor='white')
