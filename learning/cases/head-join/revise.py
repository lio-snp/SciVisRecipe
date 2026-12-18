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
OUT = HERE / 'selected'
OUT.mkdir(exist_ok=True)
DATA = json.loads((HERE / 'data.json').read_text())
N = np.array(DATA['inputs'])
weights, outputs = [], []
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
    weights.append(a)
    outputs.append(u)
np.testing.assert_allclose(np.concatenate(outputs), DATA['concat'])
assert [int(x.argmax()) + 1 for x in weights] == [2, 4, 5]

K = spec['colors']['ink']
W = spec['colors']['paper']
B = spec['colors']['auxiliary']
G = '#737982'
mpl.rcParams.update({'svg.hashsalt': 'one-path-per-sender', 'lines.solid_capstyle': 'round'})
WIDTH, HEIGHT = 236, 99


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


def lead(ax):
    """Compare aligned heads. One mathematical join replaces three output routes."""
    offsets = np.array([[-24,17],[-25,-7],[0,-23],[25,-7],[24,17]])
    for k,x in enumerate([38,118,198]):
        center = np.array([x, 53])
        a = weights[k]
        peak = int(a.argmax())
        loop(ax, center[0], center[1], 4.4, .48 + 3*a[0], G)
        for j,offset in enumerate(offsets, 1):
            end = center + offset
            unit = offset / np.linalg.norm(offset)
            color = B if j == peak else '#858B93'
            arrow(ax, end - 3*unit, center + 5*unit, color, .28 + 5.1*a[j], 4)
            ax.add_patch(Circle(end, 3.45 if j == peak else 2.45,
                                fc=color, ec='none', zorder=4))
            if j == peak:
                label = end + ([9, 0] if j == 3 else unit*9.4)
                text(ax, label[0], label[1], str(j+1), 9.2, B)
        ring(ax, center[0], center[1], '1', 4.9, solid=True, size=7.2)
        text(ax, x, 92, f"Head {k+1}", 9.2)
    text(ax,118,10,r"$h^{\prime}_{1}= u^{(1)}\,\Vert\,u^{(2)}\,\Vert\,u^{(3)}$",13.8)


if __name__ == "__main__":
    axes = canvas()
    lead(axes)
    for label in axes.texts:
        box = label.get_window_extent(axes.figure.canvas.get_renderer())
        assert axes.figure.bbox.contains(*box.min) and axes.figure.bbox.contains(*box.max), label
    for ext in ("pdf", "svg", "png"):
        meta = {"CreationDate": None} if ext == "pdf" else {"Date": None} if ext == "svg" else {}
        axes.figure.savefig(OUT / ("unboxed." + ext), metadata=meta)
    plt.close(axes.figure)
