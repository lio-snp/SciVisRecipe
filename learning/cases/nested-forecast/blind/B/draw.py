"""Draw the synthetic forecast construction at 456 by 236 PDF points."""
import json
from pathlib import Path
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle, Circle
import numpy as np

root = Path(__file__).resolve().parent
data = json.loads((root / 'data.json').read_text())
history = np.array(data['signal'][:data['origin']])
parts = np.asarray(data['contributions'])
widths, knots = data['pool_widths'], data['knot_counts']
blocks = data['blocks']
forecast = parts.sum(axis=0)
assert len(history) == 288 and parts.shape == (3,192) and blocks == 3
assert np.isclose(forecast[0], .02464939)
assert np.allclose(np.repeat(parts / blocks, blocks, axis=0).sum(axis=0), forecast)

mpl.rcParams.update({'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans',
                     'pdf.fonttype':42,'axes.linewidth':.6, 'path.simplify':False})
W,H = 456,236
fig = plt.figure(figsize=(W/72,H/72), dpi=216,facecolor='white')
ax = fig.add_axes([0,0,1,1], xlim=(0,W), ylim=(H,0))
ax.set_axis_off()
ink,blue,green = '#1C2C37','#215A91','#007765'
lightblue,lightgreen = '#E7F0FA','#E0F3ED'
edge, muted = '#A3B1BB','#455866'

def label(x,y,s,size=8,c=ink,ha='center',weight='normal'):
    ax.text(x,y,s,fontsize=size,color=c,ha=ha,va='center',fontweight=weight,
            linespacing=1.1,zorder=7)
def line(points,c=ink,lw=.9,z=2):
    ax.plot(*zip(*points),lw=lw,color=c,zorder=z,solid_capstyle='round')
def arrow(points,c=ink,lw=.95):
    if len(points)>2:
        line(points[:-1],c,lw)
    ax.add_patch(FancyArrowPatch(points[-2],points[-1],arrowstyle='-|>',
                 mutation_scale=7.6,lw=lw,shrinkA=0,shrinkB=0,color=c,zorder=3))
def rect(x,y,w,h,face,stroke):
    ax.add_patch(Rectangle((x,y-h/2),w,h,facecolor=face,edgecolor=stroke,lw=.65,zorder=1))
def node(x,y,c,plus=False):
    ax.add_patch(Circle((x,y),6.9,facecolor=c,lw=0,zorder=4))
    line([(x-3.5,y),(x+3.5,y)],'white',1.35,5)
    if plus:
        line([(x,y-3.5),(x,y+3.5)],'white',1.35,5)

# The full residual, including the unpooled value at 287, reaches subtraction.
label(6,14,r'Residual $r_i$',8.6,blue,'left')
arrow([(53,14),(343,14)],blue,1.23)
ax.add_patch(Circle((62,14),2.25,facecolor=blue,lw=0,zorder=5))
node(350,14,blue)
arrow([(357,14),(373,14)],blue,1.2)
label(378,13,r'$r_{i+1}=r_i-b_i$',9.3,blue,'left')
label(378,26,'288 history samples',7.4,blue,'left')
label(7,53,r'Block $i$',9,ink,'left','bold')
label(7,66,r'$i=1,\ldots,9$',7.4,muted,'left')
arrow([(62,14),(62,56),(76,56)],blue,1.05)
rect(76,56,53,24,'#F2F5F7',edge)
label(102.5,51,'Max pool',8.1)
label(102.5,61,r'width $w$',7.6)
arrow([(129,56),(141,56)])
rect(141,56,32,24,'#F2F5F7',edge)
label(157,56,'MLP',8.5)
line([(173,56),(183,56)])
ax.add_patch(Circle((183,56),1.75,color=ink,lw=0,zorder=5))

# One MLP within the block, followed by distinct heads on distinct grids.
for y,c,bg,head,coef,grid in [(39,blue,lightblue,'Backcast',r'$\theta_i^b$',288),
                               (73,green,lightgreen,'Forecast',r'$\theta_i^f$',192)]:
    arrow([(183,56),(183,y),(194,y)],c)
    rect(194,y,64,19,bg,c)
    label(226,y,head+' head',7.8,c)
    arrow([(258,y),(280,y)],c)
    label(269,y-8,coef,8.1,c)
    rect(280,y,52,24,bg,c)
    label(306,y-5,'Linear',7.5,c)
    label(306,y+5,f'interp. {grid}',7.5,c)

arrow([(332,39),(350,39),(350,21)],blue)
label(361,36,r'$b_i$',8.7,blue)
arrow([(332,73),(343,73)],green)
label(340,64,r'$f_i$',8.7,green)
node(350,73,green,True)
arrow([(357,73),(373,73)],green,1.2)
label(378,72,r'$F_i=F_{i-1}+f_i$',9.3,green,'left')
label(378,85,'192 future samples',7.4,green,'left')
arrow([(334,95),(350,95),(350,80)],green)
label(330,95,r'Previous sum $F_{i-1}$',7.6,green,'right')
line([(6,105),(450,105)],edge,.65)

# Stack recurrence. Only residuals enter the next stack.
label(37,114,r'History $r_1$',8.3,blue)
xx = np.linspace(6,68,history.size)
line([(6,132),(68,132)],edge,.42)
ax.plot(xx,132-history*5.1,color=blue,lw=.88)
label(6,146,'0',7.2,muted,'left')
label(68,146,'287',7.2,muted,'right')
arrow([(71,128),(91,128)],blue,1.1)
rows = [128,157,186]
left,right = 266,449
x = np.linspace(left,right,forecast.size)
scale = 10.05
for a in (left,(left+right)/2,right):
    line([(a,114),(a,227)],'#D0DBDC',.45,0)
for s,(y,w,k,part) in enumerate(zip(rows,widths,knots,parts),start=1):
    b=3*s-2
    rect(91,y,85,21,'#F5F8FC','#8CAAC6')
    label(133.5,y-4.8,rf'Stack {s}    $w={w}$',7.8,ink)
    label(133.5,y+5,rf'$B_{{{b}}}\,\to\,B_{{{b+1}}}\,\to\,B_{{{b+2}}}$',7.7,blue)
    arrow([(133.5,y+10.5),(133.5,y+(18.5 if s<3 else 23))],blue)
    label(122,y+(14.4 if s<3 else 17),rf'$r_{{{b+3}}}$',7.8,blue,'right')
    arrow([(176,y),(191,y)],green)
    label(225,y-5,rf'$f_{{{b}}}+f_{{{b+1}}}+f_{{{b+2}}}$',8.35,green)
    label(225,y+6,f'{k} knots',7.5,muted)
    line([(left,y),(right,y)],'#AFBFBC',.51,0)
    ax.plot(x,y-scale*part,lw=1.08,color=green,zorder=4)
line([(187,198),(450,198)],ink,.65)
label(133.5,216,'Final residual',7.6,blue)
label(224,214,r'$F_9=\sum_{i=1}^{9} f_i$',9.0,ink)
line([(left,219),(right,219)],'#AFBFBC',.51,0)
ax.plot(x,219-scale*forecast,lw=1.33,color=ink,zorder=5)
label(left,231,'288',7.1,muted)
label((left+right)/2,231,'Forecast sample',7.2,muted)
label(right,231,'479',7.1,muted)
for ext in ['pdf','png']:
    fig.savefig(root / ('figure.'+ext),dpi=216,facecolor='white')
plt.close(fig)
