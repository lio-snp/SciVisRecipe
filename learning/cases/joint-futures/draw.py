"""Synthetic paths with new walking silhouettes and oblique ground projections."""
from pathlib import Path
import os,json
os.environ.setdefault("SOURCE_DATE_EPOCH","0")
import paper
cfg=paper.apply()
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Ellipse
from matplotlib.path import Path as Shape
from matplotlib.patches import PathPatch
import numpy as np
W,H=236.22,93.68
data=json.loads(Path('data.json').read_text())
Path('options').mkdir(exist_ok=True)
# Original vector contours. Local coordinates in hundredths of standing height.
def walker(x,y,h,s,c,hat=False):
 def poly(pts):
  ax.add_patch(Polygon([(x+s*a*h/100,y+b*h/100) for a,b in pts],closed=True,fc=c,ec='none',zorder=9))
 def disk(u,v,w,t):
  ax.add_patch(Ellipse((x+s*u*h/100,y+v*h/100),w*h/100,t*h/100,fc=c,ec='none',zorder=9))
 # trouser legs, heel and shoes
 poly([(-11,49),(1,48),(1,36),(-6,22),(-15,6),(-14,4),(-10,2),(-10,0),(-22,0),(-24,3),(-20,12),(-15,26),(-14,35)])
 poly([(-5,46),(10,47),(13,33),(15,24),(21,7),(23,5),(28,3),(28,1),(25,0),(14,0),(13,4),(6,19),(1,30),(-6,37)])
 # forward swinging arm
 poly([(1,77),(8,79),(12,71),(15,60),(24,53),(24,49),(21,48),(11,54),(6,60)])
 disk(23,51,5,6)
 poly([(-10,77),(-6,82),(1,84),(8,79),(9,71),(10,58),(12,44),(-13,43),(-12,61)])
 poly([(-8,80),(-13,72),(-15,62),(-20,50),(-18,47),(-14,48),(-8,60),(-3,73)])
 disk(-18,47,5,7)
 poly([(-4,80),(-4,88),(-6,94),(-4,98),(4,99),(9,96),(9,93),(11,90),(9,89),(8,85),(4,84),(4,78)])
 disk(1,94,16,12)
 if hat:
  disk(2,96,24,4);disk(1,98,16,7)
  poly([(-10,71),(-16,64),(-16,56),(-22,56),(-24,42),(-13,39),(-9,52),(-14,55),(-13,63),(-7,72)])
def arrow(pts,c,width,head,taper=False):
 a=np.array(pts); seg=np.diff(a,axis=0);lens=np.linalg.norm(seg,axis=1)
 total=np.r_[0,lens.cumsum()]
 size=min(head,total[-1]*.32);dist=total[-1]-size
 base=np.array([np.interp(dist,total,a[:,i]) for i in range(2)])
 b=np.vstack([a[total<dist],base])
 v=np.gradient(b,axis=0);norm=np.c_[-v[:,1],v[:,0]]/np.linalg.norm(v,axis=1)[:,None]
 d=norm*width*.5
 if taper:d*=np.linspace(.05,1,len(b))[:,None]**.65
 u=a[-1]-base;n=np.array([-u[1],u[0]])*.53
 ax.add_patch(Polygon(np.vstack([b+d,base+n,a[-1],base-n,(b-d)[::-1]]),fc=c,ec='none'))
def panel(cx,cy,scale,case,mode):
 def m(p):
  x,y=p
  if mode==1:return (cx+scale*(20*x-12*y),cy+scale*(2.9*x+12*y))
  return (cx+scale*(17*x-10*y),cy+scale*(10*x+17*y))
 edge=4.55 if mode==1 else 4.03
 poly=[m((a,b)) for a,b in [(-edge,2.04),(edge,2.04),(edge,-2.04),(-edge,-2.04)]]
 ax.add_patch(Polygon(poly,fc='#e5e5e5' if mode==1 else '#f0f0f0',ec='none'))
 for k,s,c in [('P',1,'#305b9d'),('Q',-1,'#894312')]:
  hist=[m(q[k]) for q in data['history']]
  if mode<3:arrow(hist[:-3],c,2.1*scale,4.4*scale)
  else:
   ax.plot(*zip(*hist),color=c,lw=1.15,zorder=2)
   ax.plot(*hist[-1],marker='o',mfc='white',mec=c,mew=.75,ms=3)
  for name in data['futures'] if case is None else [case]:
   line=[m(v[k]) for v in data['futures'][name]]
   arrow(line[:14] if mode<3 else line[:15],c,2.1*scale if mode==1 else 3.8*scale,4.6*scale if mode==1 else 8*scale,mode<3)
   if mode==2:ax.plot(*line[8],'o',ms=3.5,mfc=c,mec='white',mew=.45)
  at=hist[-1] if mode<3 else line[8]
  walker(*at,(42 if mode!=3 else 23)*scale,s,c,k=='P')
for mode,name in enumerate(['one','two','three'],1):
 fig=plt.figure(figsize=(W/72,H/72),dpi=300)
 ax=fig.add_axes([0,0,1,1],xlim=(0,W),ylim=(0,H));ax.set_axis_off()
 if mode==1:panel(118,39,1,None,mode)
 else:
  for j,case in enumerate(data['futures']):panel(40+78*j,42,.425,case,mode)
 for ext in ('png','pdf','svg'):fig.savefig('options/'+name+'.'+ext)
 plt.close(fig)
