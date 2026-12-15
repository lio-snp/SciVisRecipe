"""One structural example, in PDF points from the upper left."""
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle
from matplotlib.lines import Line2D

OUT = Path(__file__).resolve().parent
mpl.rcParams.update({'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans',
                     'pdf.fonttype':42,'ps.fonttype':42, 'savefig.bbox':None})
W, H = 486, 140
fig = plt.figure(figsize=(W / 72, H / 72), dpi=216, facecolor="white")
ax = fig.add_axes((0,0,1,1), xlim=(0,W), ylim=(H,0))
ax.set_axis_off()

ink, sub, gray = '#152936', '#415763', '#6A7881'
teal, edge, bright = '#075B65', '#51888E', '#B44B14'
mute, white = '#D4DFE0', '#FFFFFF'

def text(x,y,s,size=8,color=ink,ha='left',weight='normal',angle=0):
    ax.text(x,y,s,fontsize=size,color=color,ha=ha,va='center',
            fontweight=weight,rotation=angle,zorder=8)

def stroke(points, color, lw=.9, z=2, dash='solid'):
    xs,ys = zip(*points)
    ax.add_line(Line2D(xs,ys,lw=lw,color=color,linestyle=dash,
                        solid_capstyle='round',solid_joinstyle='round',zorder=z))

def arrow(p,q,c,lw=1,scale=7):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=scale,
                     linewidth=lw,color=c,shrinkA=0,shrinkB=0,zorder=3))

def disk(x,y,r,fc,ec=white,lw=.75):
    ax.add_patch(Circle((x,y),r,facecolor=fc,edgecolor=ec,linewidth=lw,zorder=5))

def node(x,y,t):
    if t<0:
        disk(x,y,6.0,white,gray,1)
        text(x,y,'−2',6.9,sub,'center')
    else:
        disk(x,y,6.5,bright if t==10 else teal)
        text(x,y,str(t),7.3,white,'center')

def taps(targets,d):
    return [(i - j*d, i) for i in sorted(targets) if i>=0 for j in range(3)]

def trace(ds):
    layers=[{10}]
    paths=[]
    for d in ds[::-1]:
        links=taps(layers[0],d)
        paths.insert(0,links)
        layers.insert(0,{s for s,t in links})
    return layers,paths

# The highlighted index stays at 10 in every row. An early observation x_0
# can take 0 -> 0 -> 2 -> 10. A padded first-layer index -2 stops there.
layers,links=trace([1,2,4])
assert layers==[set(range(-2,11)),set(range(-2,11,2)),{2,6,10},{10}]
assert all((s,t) in p for s,t,p in zip([0,0,2],[0,2,10],links))
# In the independent block, x_6 -> h_8 -> F_10 joins the unchanged x_10.
block,paths=trace([1,1])
assert block==[set(range(6,11)),{8,9,10},{10}]
assert (6,8) in paths[0] and (8,10) in paths[1]

def fans(X,ys,paths):
    for j,items in enumerate(paths):
        for s,t in items:
            assert s<=t
            c = gray if s<0 else edge
            stroke([(X(s),ys[j]),(X(t),ys[j+1])],c,
                   1.05 if s>=0 else .9,2,(0,(2,1.7)) if s<0 else 'solid')

# Common horizontal time coordinates. Quiet dots retain non-ancestor positions.
X=lambda i:105+15*i
ys=[102,75,48,21]
ax.add_patch(Rectangle((35,65),62.5,52,fc='#EFF2F3',ec='none',zorder=0))
stroke([(97.5,65),(97.5,117)],'#AFBBC1',.75)
fans(X,ys,links)
for j,row in enumerate(layers):
    for i in range(11):
        if i not in row:
            disk(X(i),ys[j],1.38,mute,mute,0)
    if j:
        for i in sorted(row):
            node(X(i),ys[j],i)
for i in range(-4,11):
    x=X(i)
    if i in layers[0]:
        if i<0:
            disk(x,102,3.35,white,gray,1)
        else:
            disk(x,102,4.05,teal if i<10 else bright)
    else:
        stroke([(x-2.5,102),(x+2.5,102)],'#98A8AF',1)
    text(x,112,str(i).replace('-','−'),7.5,sub if i<0 else ink,'center')

text(4,8,'Three successive filters',9.5,ink,weight='bold')
text(255,7,'Output',8,bright,'center')
for j,d in enumerate((1,2,4)):
    y=(ys[j+1]+ys[j])/2
    text(3,y,rf'$d={d}$',8,ink)
    arrow((30,y+8),(30,y-8),sub,.95,6.5)
text(30,103,'Input',8,sub,'right')
text(66,73,'Zero',7.5,sub,'right')
text(66,82,'padding',7.5,sub,'right')

def bracket(a,b,c,label):
    stroke([(a,119),(a,122),(b,122),(b,119)],c,.88)
    text((a+b)/2,131,label,8,c,'center')
bracket(40,92,sub,'4 nominal pads')
bracket(101,259,teal,'All 11 observations can reach time 10')

# The inset is a separate two-stage operation. Every labeled node is a time.
stroke([(273,3),(273,136)],'#C9D4D6',.8)
B=lambda i:434+20*(i-10)
by=[101,77,53]
fans(B,by,paths)
text(285,8,'One residual block',9.5,ink,weight='bold')
text(285,23,r'$d=1$, equal channels',8.2,sub)
text(285,53,'Transformed input',8,teal)
text(285,101,'Block input',8,ink)
for n,y in enumerate([89,65],1):
    text(285,y,'Stage '+str(n),8,sub)
    arrow((326,y+6.5),(326,y-6.5),sub,.95,6.5)
for j,row in enumerate(block):
    for i in range(6,11):
        if i in row:
            node(B(i),by[j],i)
        else:
            disk(B(i),by[j],1.38,mute,mute,0)

# Distinct routes stop at an arithmetic join. There is no channel split.
stroke([(434,101),(471,101),(471,29)],bright,1.45)
arrow((471,29),(441.6,29),bright,1.45,8.5)
text(461,65,'Identity',8,bright,'center',angle=90)
arrow((434,46.7),(434,36.4),teal,1.3,7.5)
disk(434,29,6.9,white,ink,1.15)
stroke([(430.3,29),(437.7,29)],ink,1.2,7)
stroke([(434,25.3),(434,32.7)],ink,1.2,7)
arrow((434,21.9),(434,11),ink,1.2,7)
text(421,29,'Sum at 10',8,ink,'right')
text(443,8,'Output',8,ink)
text(285,117,'Each stage',7.6,teal,weight='bold')
text(336,117,'Causal conv → weight norm → ReLU → dropout',6.38,ink)
text(285,131,'1 × 1 projection only if channel counts differ',7.8,sub)
fig.savefig(OUT/'figure.pdf',format='pdf')
fig.savefig(OUT/'figure.png',format='png',dpi=216)
