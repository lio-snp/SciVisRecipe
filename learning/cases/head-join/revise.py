"""Revisit the same six senders without boxed coordinates or bundled graph edges."""
import json
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import numpy as np
import paper

spec = paper.apply()
from matplotlib import pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
from matplotlib.path import Path as Curve

HERE = Path(__file__).resolve().parent
OUT = HERE / 'options'
OUT.mkdir(exist_ok=True)
DATA = json.loads((HERE / 'data.json').read_text())
N = np.array(DATA['inputs'])
scores, points, weights, means, outputs = [], [], [], [], []
for h in DATA['heads']:
    z = N @ np.array(h['W']).T
    pairs = np.column_stack([np.tile(z[0], (len(z), 1)), z])
    s = pairs @ h['a']
    e = np.maximum(s, .2 * s)
    a = np.exp(e) / np.exp(e).sum()
    m = a @ z
    u = np.where(m < 0, np.expm1(m), m)
    for name, computed in [('z', z), ('score', e), ('alpha', a), ('output', u)]:
        np.testing.assert_allclose(computed, h[name], atol=1e-12)
    scores.append(e)
    points.append(z)
    weights.append(a)
    means.append(m)
    outputs.append(u)
np.testing.assert_allclose(np.concatenate(outputs), DATA['concat'])
assert [int(x.argmax()) + 1 for x in weights] == [2, 4, 5]

K = spec['colors']['ink']
W = spec['colors']['paper']
B = spec['colors']['auxiliary']
G = '#737982'
L = '#A6ADB6'
mpl.rcParams.update({'svg.hashsalt': 'one-path-per-sender', 'lines.solid_capstyle': 'round'})
WIDTH, HEIGHT = 504, 170
CENTERS = [83, 252, 421]
POS = np.array([[-52, 36], [-53, -22], [-5, -48], [48, -31], [54, 27]], float)


def canvas():
    fig = plt.figure(figsize=(WIDTH/72, HEIGHT/72), dpi=spec['dpi'])
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, WIDTH), ylim=(0, HEIGHT))
    ax.axis('off')
    return ax


def text(ax, x, y, value, size=9, color=K, ha='center'):
    return ax.text(x, y, value, ha=ha, va='center', fontsize=size, color=color, zorder=9)


def line(ax, p, q, color=K, lw=.57, **kwargs):
    ax.plot([p[0], q[0]], [p[1], q[1]], lw=lw, color=color, **kwargs)


def arrow(ax, p, q, color=K, lw=.78, tip=5):
    start, finish = np.array(p), np.array(q)
    v = finish-start
    f = v / np.linalg.norm(v)
    side = np.array([-f[1], f[0]])
    root = finish - tip*f
    half = max(tip*.38, lw*.87)
    head = np.array([finish, root+half*side, root-half*side])
    line(ax, start, root + f*.35, color, lw)
    ax.fill(head[:, 0], head[:, 1], color=color, lw=0, zorder=3)


def ring(ax, x, y, label, r=8, color=K, solid=False, size=9):
    ax.add_patch(Circle((x, y), r, facecolor=color if solid else W,
                        edgecolor=color, lw=.83, zorder=6))
    text(ax, x, y, label, size, W if solid else color)


def loop(ax, x, y, r, weight, color):
    v = np.array([[-.65, .65], [-3.5, 5.2], [3.35, 5.2], [.54, .86]])*r + [x, y]
    path = Curve(v, [1, 4, 4, 4])
    ax.add_patch(FancyArrowPatch(path=path, arrowstyle='-|>', mutation_scale=6,
                 linewidth=weight, color=color, zorder=2))


def star(ax, x, y, k=None, scale=1., annotate=False, focus=None):
    """Geometry is fixed across heads. Stroke width uses the same scale in each view."""
    center = np.array([x, y])
    r = 8.4*scale**.5
    a = weights[k] if k is not None else None
    peak = a.argmax() if a is not None else None
    ring(ax, x, y, '1', r+.8, solid=True)
    for j, d in enumerate(POS*scale, 1):
        selected = j == (peak if focus is None else focus)
        runner = a is not None and a[j] > .3 and not selected
        high = selected or (runner and focus is None)
        ink = B if selected else K if runner or k is None else G
        thick = .72 if a is None else .42+4.4*a[j]
        if focus is not None:
            thick, ink = (1.55, B) if selected else (.6, L)
        p = center+d
        unit = d/np.linalg.norm(d)
        ring(ax, *p, str(j+1), r, B if selected else K,
             size=8.9)
        arrow(ax, p - unit*(r+.4), center + unit*(r+1.7), ink, thick, 5.7 if high else 4.8)
        if annotate and high:
            offset = {1:(2,16), 2:(-1,-16), 3:(18,0), 4:(13,13)}[j]
            text(ax, *(center + .57*d + offset), f'{a[j]:.3f}', 8.5, ink)
    loop(ax, x, y, r+1, .6 if a is None else .42+4.4*a[0], K if k is None else G)


def A1(ax):
    """A reference neighborhood and unconnected symbols on a common coefficient axis."""
    star(ax, 74, 94, scale=1.03)
    text(ax, 74, 14, "Vertex 1 and its neighbors")
    x0, y0, dx, dy = 193, 32, 54, 190
    line(ax, (x0, y0), (x0+dx*5+16, y0))
    line(ax, (x0, y0), (x0, y0+.56*dy))
    for val in [0,.25,.50]:
        y = y0+val*dy
        line(ax, (x0-3, y), (x0, y))
        text(ax, x0-7, y, f'{val:g}', 8, ha='right')
    ax.text(158, 85, 'Attention weight', fontsize=9, ha='center', va='center', rotation=90)
    for j in range(6):
        x = x0+10+j*dx
        text(ax, x, y0-10, '1 (self)' if j == 0 else str(j+1), 8.4)
        for k, a in enumerate(weights):
            ax.plot(x+6*(k-1), y0+a[j]*dy, marker=('o','^','o')[k], ms=4.7,
                    mec=(K,B,K)[k], mew=.8, mfc=(K,B,W)[k], linestyle='none')
    text(ax, 338, 8, 'Source vertex')
    for k in range(3):
        x = 241+k*76
        ax.plot(x, 154, marker=('o','^','o')[k], ms=4.7, mec=(K,B,K)[k], mew=.8,
                mfc=(K,B,W)[k], linestyle='none')
        text(ax, x+9, 154, f'Head {k+1}', 8.8, ha='left')


def A2(ax):
    """Compare influences without writing the same output coordinates twice."""
    for k,x in enumerate(CENTERS):
        star(ax, x, 95, k, 1.08, annotate=True)
        text(ax, x, 16, f'Head {k+1}', 10)


def A3(ax):
    """One fixed pair, read across heads."""
    star(ax, 84, 89, scale=1.21, focus=3)
    text(ax, 84, 11, 'Message from 4 to 1')
    for k,y in enumerate([133,85,37]):
        text(ax, 199, y, f'Head {k+1}', 9.6)
        text(ax, 293, y, rf'$e_{{14}}={scores[k][3]:.3f}$', 11.4)
        arrow(ax, (334,y), (385,y), K, .7)
        text(ax, 437, y, rf'$\alpha_{{14}}={weights[k][3]:.3f}$', 11.4, B if k==1 else K)


def B1(ax):
    """The weighted center lies inside the projected neighborhood, before ELU."""
    for k,c in enumerate(CENTERS):
        z, a, m = points[k], weights[k], means[k]
        origin = np.array([c,91])
        # The three frames have independent learned coordinates.
        for d in (np.array([1,0]),np.array([0,1])):
            line(ax,origin-d*59,origin+d*59,L,.45)
            for sig in (-1,1):
                v=origin+d*41*sig
                line(ax,v-d[::-1]*1.6,v+d[::-1]*1.6,G,.5)
        for j,(p,alpha) in enumerate(zip(z,a)):
            xy=origin+41*p
            r=12.6*np.sqrt(alpha)
            ax.add_patch(Circle(xy,r,fc='#F7F8FA',ec=K,lw=.76,zorder=3))
            direct=p/np.linalg.norm(p)
            if k==0 and j==1:direct=np.array([.87,.49])
            if k==0 and j==5:direct=np.array([-.95,-.25])
            if k==1 and j==4:direct=np.array([-1.,-.2])
            if k==2 and j==2:direct=np.array([-.95,.3])
            if k==1 and j==0:direct=np.array([.84,.55])
            text(ax,*(xy+direct*(r+5.4)),str(j+1),8.4)
        ax.plot(*(origin+41*m),'o',ms=6.7,mec=W,mew=.8,color=B,zorder=5)
        text(ax,c,13,f'Head {k+1}',9.6)


def B2(ax):
    """One head: five distinct neighbors and self meet a common denominator."""
    x, y = 143, 84
    a = weights[1]
    for j in range(1,6):
        p=np.array([30., 145.-(j-1)*30.])
        unit=(np.array([x,y])-p)/np.linalg.norm(np.array([x,y])-p)
        hi=j==3
        ring(ax,*p,str(j+1),7.7,B if hi else K,solid=hi)
        arrow(ax,p+unit*8.2,[x-unit[0]*11.5,y-unit[1]*11.5],
              B if hi else G,.39+4.1*a[j],5)
    ring(ax,x,y,'1',10.2,solid=True)
    loop(ax,x,y,11,.8,G)
    text(ax,144,28,'Head 2',9.6)
    text(ax,258,133,r'$[z_1\,\Vert\,z_4]$',13.4)
    arrow(ax,(288,133),(353,133))
    text(ax,321,145,'Pair score',8.4)
    text(ax,401,133,rf'$e_{{14}}={scores[1][3]:.3f}$',12)
    text(ax,331,77,r'$\alpha_{14} = \dfrac{\exp(2.248)}{\sum_{j=1}^{6}\exp(e_{1j})} = 0.514$',13)
    text(ax,331,20,'Softmax over all six sources',9.1)


def B3(ax):
    """Point three distinct outputs into a single open join, with no coordinate tiles."""
    for k,x in enumerate([89,252,415]):
        star(ax,x,119,k,scale=.87)
        text(ax,x,55,rf'$u^{{({k+1})}}$',12)
    for p,q in [((105,52),(216,34)),((252,46),(252,35)),((399,52),(288,34))]:
        arrow(ax,p,q,G,.68,4.5)
    text(ax,252,27,"Concatenate",9.4)
    text(ax,252,10,r"$h_1^\prime$",13)


def C1(ax):
    """A single head explains the same local calculation at two scales."""
    ring(ax,31,116,r'$z_1$',11,size=11.3)
    ring(ax,31,51,r'$z_4$',11,color=B,size=11.3)
    for y in [116,51]:
        arrow(ax,(44,y),(91,84+(y-84)*.26),K,.74)
    text(ax,120,84,'Pair score',9.2)
    arrow(ax,(149,84),(224,84),K,.74)
    text(ax,187,96,'Softmax over 6',8.7)
    text(ax,245,84,r'$\alpha_{14}$',14,B)
    star(ax,348,90,1,scale=1.03)
    text(ax,348,17,'Head 2',9.5)
    arrow(ax,(360,90),(454,90))
    text(ax,425,101,'Pool + ELU',8.8)
    text(ax,474,90,r'$u^{(2)}$',13)


def C2(ax):
    """A shared number line with exact labels for the two largest coefficients."""
    x0, y0, delta = 69, 32, 731
    line(ax,(x0,y0),(x0+.56*delta,y0))
    for i in range(12):
        x=x0+i*delta/20
        line(ax,(x,y0),(x,y0-3))
        if i%2==0:text(ax,x,22,f'{i/20:g}',8.4)
    flat=x0+delta/6
    line(ax,(flat,y0),(flat,144),L,.65,ls=(0,(3,3)))
    text(ax,flat,156,'Equal weights',8.3)
    for k, y in enumerate([134,96,58]):
        a=weights[k]
        text(ax,13,y,f'Head {k+1}',9.5,ha='left')
        prior=[]
        for j in np.argsort(a):
            x=x0+a[j]*delta
            dy=next(shift for shift in (0,6,-6,12,-12) if
                    all(np.hypot(x-old,shift-offset)>5.7 for old,offset in prior))
            prior.append((x,dy))
            key=j in a.argsort()[-2:]
            ax.plot(x,y+dy,'o',ms=4.9,mew=.78,mec=B if key else G,
                    mfc=B if key else W,zorder=5)
            if key:
                height=12 if j==a.argmax() else -11
                text(ax,x+(8 if k==2 and j==2 else 0),y+height,f'Node {j+1}   ({a[j]:.3f})',8.4)
    text(ax,272,8,'Attention weight',9)


def C3(ax):
    """One shared star. Label each head only at its strongest source."""
    center=np.array([231,86])
    nodes=[(117,139),(116,39),(227,18),(368,41),(361,140)]
    ring(ax,*center,'1',10,solid=True)
    loop(ax,*center,10,.6,G)
    peaks={int(a.argmax()):k for k,a in enumerate(weights)}
    for j,pos in enumerate(nodes,1):
        p=np.array(pos)
        delta=center-p
        unit=delta/np.linalg.norm(delta)
        win=j in peaks
        ring(ax,*p,str(j+1),8.6,B if win else K,solid=win)
        arrow(ax,p+unit*9,center-unit*12,B if win else L,1.45 if win else .62)
        if win:
            k=peaks[j]
            text(ax,*(p+np.array({1:(-20,0),3:(-20,0),4:(20,0)}[j])),
                 f'Head {k+1}   ({weights[k][j]:.3f})',9.7,
                 ha='right' if j!=4 else 'left')


def lead(ax):
    """Compare aligned heads. One mathematical join replaces three output routes."""
    offsets = [[-24,17],[-25,-7],[0,-23],[25,-7],[24,17]]
    for k,x in enumerate([38,118,198]):
        center = np.array([x, 66])
        a = weights[k]
        peak = int(a.argmax())
        loop(ax, x, 66, 4.4, .48 + 3*a[0], G)
        for j,offset in enumerate(offsets, 1):
            end = center + offset
            unit = offset / np.linalg.norm(offset)
            color = B if j == peak else '#858B93'
            arrow(ax, end - 3*unit, center + 5*unit, color, .28 + 5.1*a[j], 4)
            ax.add_patch(Circle(end, 3.45 if j == peak else 2.45,
                                fc=color, ec='none', zorder=4))
            if j == peak:
                label = end + ([9, 0] if j == 3 else unit*9.4)
                text(ax, *label, str(j+1), 9.2, B)
        ring(ax,x,66,'1',4.9,solid=True,size=7.2)
        text(ax,x,26, f"Head {k+1}",9.2)
    text(ax,118,10,r"$h^{\prime}_{1}= u^{(1)}\,\Vert\,u^{(2)}\,\Vert\,u^{(3)}$",13.8)


if __name__ == '__main__':
    for fn in [A1,A2,A3,B1,B2,B3,C1,C2,C3,lead]:
        if fn is lead:
            WIDTH, HEIGHT = 236, 99
        axes=canvas()
        fn(axes)
        for label in axes.texts:
            box=label.get_window_extent(axes.figure.canvas.get_renderer())
            assert axes.figure.bbox.contains(*box.min) and axes.figure.bbox.contains(*box.max), (fn,label)
        for ext in ('pdf','svg','png'):
            meta={'CreationDate':None} if ext=='pdf' else {'Date':None} if ext=='svg' else {}
            axes.figure.savefig(OUT / (fn.__name__+'.'+ext),metadata=meta)
        plt.close(axes.figure)
