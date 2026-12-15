"""Draw the conceptual view-synthesis task. Run python3 draw.py in this directory.
All illustrative views use the same hand-constructed mesh. No learned model is used.
"""
from pathlib import Path
import os
HERE = Path(__file__).resolve().parent
os.environ["MPLCONFIGDIR"] = str(HERE/".mpl")
os.environ["XDG_CACHE_HOME"] = str(HERE/".cache")
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import Rectangle, Circle, Polygon
from matplotlib.lines import Line2D
from math import cos, sin, pi, radians
plt.rcParams.update({'font.family':'DejaVu Sans','mathtext.fontset':'dejavuserif',
                     'pdf.fonttype':42, 'pdf.compression':8})
# --- Original toy mesh (x points towards propeller, y follows wings, z up).
meshes=[]
scarlet='#d92a20'
sun='#ffd36a'
cream='#fff2c9'
ink='#213142'
rubber='#242733'
metal='#8d9a9c'
def shell(P,col):
    # P indexed by moving cross-section, then periodic vertex around its rim
    v=np.asarray(P,float)
    u=np.roll(v,-1,axis=1)-np.roll(v,1,axis=1)
    w=np.gradient(v,axis=0)
    normal=np.cross(u,w)
    normal/=np.maximum(1.e-8,np.linalg.norm(normal,axis=-1,keepdims=True))
    idx=np.arange(v.shape[0]*v.shape[1]).reshape(v.shape[:2])
    a,b=idx[:-1],idx[1:]
    c,d=np.roll(b,-1,1),np.roll(a,-1,1)
    tris=np.vstack([np.column_stack([t.ravel() for t in tri]) for tri in [(a,b,c),(c,d,a)]])
    meshes.append((v.reshape(-1,3),normal.reshape(-1,3),tris,np.array(to_rgb(col))))
def lathe(p,q,profile,col,segments=20,aspect=1):
    p,q=np.array(p),np.array(q)
    k=(q-p)/np.linalg.norm(q-p)
    i=np.cross(k,[0,0,1] if abs(k[2])<.98 else [1,0,0])
    i/=np.linalg.norm(i)
    j=np.cross(k,i)
    ang=2*pi*np.arange(segments)/segments
    R=np.outer(np.cos(ang),i)+np.outer(np.sin(ang),j)*aspect
    shell([p+(q-p)*x+r*R for x,r in profile],col)
def rod(p,q,r,col,segments=10):
    lathe(p,q,[(0,.001),(0,r*.93),(.1,r),(.9,r),(1,r*.93),(1,.001)],col,segments)
def oval(p,r,col,n=16):
    t=np.linspace(-pi*.499,pi*.499,11)[:,None]
    a=2*pi*np.arange(n)/n
    v=np.stack([np.broadcast_to(np.sin(t),(len(t),n)),np.cos(t)*np.cos(a),np.cos(t)*np.sin(a)],-1)
    shell(p+r*v,col)
def airplane():
    lathe((-1.88,0,.06),(1.4,0,.06),[(0,.01),(.04,.095),(.24,.18),(.5,.334),
           (.73,.399),(.91,.39),(1,.31)],scarlet,28,1.04)
    lathe((1.16,0,.06),(1.49,0,.06),[(0,.39),(.5,.367),(.89,.31),(1,.25),(1,.001)],cream,24)
    lathe((1.44,0,.06),(1.57,0,.06),[(0,.293),(.7,.278),(1,.19),(1,.001)],ink,22)
    oval((-.22,0,.34),(.435,.254,.185),cream)
    oval((-.22,0,.38),(.376,.222,.195),'#274054')
    oval((-.14,-.10,.534),(.126,.049,.032),'#8ec8d9')
    oval((-1.53,0,.16),(.402,.86,.055),sun,24)
    oval((-1.52,0,.304),(.313,.053,.45),scarlet)
    oval((-1.57,0,.51),(.182,.058,.060),cream)
    for z,x,L in [(-.144,.254,1.99),(.775,.390,2.19)]:
        a=2*pi*np.arange(18)/18
        # Cross-sections have a cambered top surface.
        def section(y,scale):
            return np.column_stack([x+.496*scale*np.cos(a)-.09*abs(y),
                        np.full_like(a,y*L),z+.064*scale*np.sin(a)+.016*np.sin(a)**2+.045*y*y])
        shell([section(y,s) for y,s in [(-.915,.91),(-.7,.974),(0,1),(.7,.974),(.915,.91)]],sun)
        for k in [-1,1]:
            shell([section(y*k,s) for y,s in [(.915,.91),(.965,.75),(.991,.5),(1,.01)]],scarlet)
    # One red roundel on the port upper wing makes orientation identifiable.
    oval((.33,1.38,.868),(.216,.218,.018),scarlet)
    oval((.33,1.38,.883),(.108,.109,.012),cream)
    for k in [-1,1]:
        for x in [-.08,.57]:
            rod((x,1.48*k,-.126),(x+.08,1.6*k,.79),.031,ink)
            rod((x,.212*k,.26),(x+.05,.55*k,.758),.03,ink)
        for x in [.01,.83]:
            rod((x,k*.168,-.218),(.605,k*.493,-.615),.04,ink)
        lathe((.605,k*.411,-.615),(.605,k*.598,-.615),[(0,.02),(0,.159),(.2,.204),
                   (.5,.221),(.8,.204),(1,.159),(1,.02)],rubber)
        rod((.605,k*.598,-.615),(.605,k*.61,-.615),.106,metal,16)
        rod((.605,k*.609,-.615),(.605,k*.63,-.615),.051,scarlet,14)
        ang=.52
        lathe((1.613,0,.06),(1.613,k*sin(ang)*.838,.06+k*cos(ang)*.838),
              [(0,.038),(.5,.091),(.8,.096),(.962,.063),(1,.001)],'#503022',10,.45)
    rod((.605,-.49,-.615),(.605,.49,-.615),.041,ink)
    oval((1.65,0,.06),(.173,.141,.141),scarlet)
airplane()
# --- Orthographic triangle rasterizer, with a depth buffer and smooth shading.
def basis(az,el):
    a,e=radians(az),radians(el)
    return np.array([[-sin(a),cos(a),0],[-cos(a)*sin(e),-sin(a)*sin(e),cos(e)],
                     [cos(a)*cos(e),sin(a)*cos(e),sin(e)]])
def render(az,el,res):
    view=basis(az,el)
    pts=np.vstack([m[0] for m in meshes])@view.T
    lo,hi=pts.min(axis=0),pts.max(axis=0)
    scale=res/max(hi-lo)
    W,H=np.ceil((hi-lo)[:2]*scale).astype(int)+4
    buf=np.full((H,W),-99.)
    rgba=np.zeros((H,W,4),np.uint8)
    lamp=np.array([.52,-.28,.808])
    for v,n,tri,color in meshes:
        p=v@view.T
        p[:,:2]=(p[:,:2]-lo[:2])*scale+1
        normals=n*np.where((n@view[2])[:,None]<0,-1,1)
        light=normals@lamp
        rgb=(.69+.31*np.maximum(0,light[:,None])+.11*normals[:,2:3])*color
        gloss=np.maximum(normals@((lamp+view[2])/np.linalg.norm(lamp+view[2])),0)**20
        rgb=np.clip(rgb+.19*gloss[:,None],0,1)*255
        for (i,j,k) in tri:
            x,y,z=p[i]
            u,v1,w=p[j]-p[i]
            s,t,h=p[k]-p[i]
            det=u*t-s*v1
            if abs(det)<1e-6: continue
            left=int(min(x,x+u,x+s)); right=int(max(x,x+u,x+s))+1
            bottom=int(min(y,y+v1,y+t)); top=int(max(y,y+v1,y+t))+1
            dx=np.arange(left,right)-x
            dy=(np.arange(bottom,top)-y)[:,None]
            b=(dx*t-dy*s)/det
            c=(dy*u-dx*v1)/det
            depth=z+b*w+c*h
            rbuf=buf[bottom:top,left:right]
            mask=(b>=-1e-6)&(c>=-1e-6)&(b+c<=1.000001)&(depth>rbuf)
            if not mask.any(): continue
            rbuf[mask]=depth[mask]
            piece=rgba[bottom:top,left:right]
            piece[mask,:3]=rgb[i]+b[mask,None]*(rgb[j]-rgb[i])+c[mask,None]*(rgb[k]-rgb[i])
            piece[mask,3]=255
    return Image.fromarray(rgba[::-1])
# --- Layout coordinates are TeX points. Blue marks are the observed camera poses.
fig=plt.figure(figsize=(345/72.27,145/72.27))
ax=fig.add_axes([0,0,1,1],xlim=(0,345),ylim=(0,145),aspect='equal')
ax.axis('off')
blue='#195f92'; teal='#00745e'; slate='#1b3245'
def text(x,y,s,fs=8,col=slate,weight='normal',ha='center'):
    ax.text(x,y,s,fontsize=fs,color=col,weight=weight,ha=ha,va='center',zorder=15)
def line(p,q,c,width=.7,z=2,**kwargs):
    ax.add_line(Line2D([p[0],q[0]],[p[1],q[1]],color=c,lw=width,zorder=z,**kwargs))
def box(x,y,w,h,c,f):
    ax.add_patch(Rectangle((x,y),w,h,ec=c,lw=.62,fc=f,zorder=7))
def place(cx,cy,w,h,az,el):
    im=render(az,el,int(max(w,h)*8))
    scale=min(w/im.width,h/im.height)
    u,v=im.width*scale/2,im.height*scale/2
    ax.imshow(im,extent=(cx-u,cx+u,cy-v,cy+v),zorder=10,interpolation='lanczos')
def dot(p,r,c,ec='white',lw=.55,z=6):
    ax.add_patch(Circle(p,r,fc=c,ec=ec,lw=lw,zorder=z))
cx,cy,R=161,48,78
az0,el0=-41,19
def project(a,e):
    v=basis(az0,el0)@basis(a+az0,e)[2]
    return np.array([cx,cy])+v[:2]*R
def arc(ps,light=False):
    x,y=np.array(ps).T
    ax.plot(x,y,c='#d8e3ec' if light else '#adc4d5',lw=.41,zorder=1)
for e in [0,24,49,72]:
    arc([project(a,e) for a in np.linspace(-180,180,181)],e>0)
for a in np.arange(-165,180,30):
    arc([project(a,e) for e in np.linspace(0,90,72)],True)
# 100 equal-area sample directions in a golden-angle spiral, all above z=0.
poses=[((i*137.507764+180)%360-180,np.rad2deg(np.arcsin((i+.5)/100))) for i in range(100)]
for a,e in poses:
    x,y=project(a,e)
    dot((x,y),1.16,'#81a9c5' if abs(a)>90 else '#578bae','white',.24,3)
for yc,desired in zip([104.5,63,21.5],[(-115,45),(-95,12),(-53,4)]):
    a,e=min(poses,key=lambda p:(p[0]-desired[0])**2+(p[1]-desired[1])**2)
    xy=project(a,e)
    line((69,yc),xy,blue,.87,5)
    dot(xy,3,blue)
    box(2,yc-19.35,67,38.7,'#88b1ce','#f5f9fc')
    place(35.5,yc,62,35,az0+a,e)
qa,qe=72,12
q=project(qa,qe)
f1=(164,71); f2=(161,33)
ax.add_patch(Polygon([q,f1,f2],color='#c3eadb',alpha=.68,lw=0,zorder=4))
for end in [f1,(162,52),f2]:
    line(q,end,teal,.7,5)
line(q,(248,71),teal,1,5)
dot(q,3.9,teal)
place(cx,cy+9,96,59,az0,el0)
box(248,37,95,74,teal,'#f3faf7')
place(295.5,74,90,68,qa+az0,qe)
text(40.5,136,'100 posed views',8.0,blue,'bold')
text(161,136,'One shared field',8.3,slate,'bold')
text(295.5,136,'Novel view',8.3,teal,'bold')
text(295.5,120,'Integrate along rays',7.35,teal)
text(295.5,26,'Simulated target',7.5,teal)
text(161,9,r'$F(\mathbf{x},\mathbf{d})\,=\,(\sigma,\mathbf{c})$',10.2)
fig.savefig(HERE/'figure.png',dpi=360)
fig.savefig(HERE/'figure.pdf',dpi=500)
