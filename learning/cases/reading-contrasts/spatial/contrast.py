"""The same spatial encoder with a spatial or serialized product expression."""
import json
from pathlib import Path

import paper
cfg = paper.apply()
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch

root = Path(__file__).resolve().parent
data = json.loads((root / 'data.json').read_text())
W, H = 422, 188
C = cfg['colors']
DPI = 288
addresses = [v for row in data['addresses'] for v in row]
assert addresses == list('PQRS') and data['synthetic']


def label(x, y, s, role='formula', color='ink'):
    ax.text(x, y, s, va='center', ha='center', fontsize=cfg['pt'][role], color=C[color])


def line(*coords, width=cfg['boundary_pt']):
    ax.add_line(Line2D(*zip(*coords), color=C['ink'], lw=width, solid_capstyle='butt',
                       solid_joinstyle='miter'))


def arrow(*coords):
    if len(coords) > 2:
        line(*coords[:-1], width=cfg['arrow_pt'])
    ax.add_patch(FancyArrowPatch(*coords[-2:], **(paper.arrow(cfg) | dict(shrinkA=0, shrinkB=0))))


def patchmap(left, y, values):
    for k, (a, value) in enumerate(zip(addresses, values)):
        x0 = left + 32 * (k % 2)
        y0 = y - 32 + 32 * (k // 2)
        peak = value == max(values)
        if peak:
            ax.add_patch(Rectangle((x0, y0), 32, 32, fc=C['primary'], ec='none'))
        ink = 'paper' if peak else 'ink'
        label(x0+6, y0+6, a, 'annotation', ink)
        label(x0+16, y0+16, f'{value:g}', color=ink)
    ax.add_patch(Rectangle((left, y-32), 64, 64, fill=False, lw=cfg['boundary_pt']))
    line((left+32, y-32), (left+32, y+32))
    line((left, y), (left+64, y))


def products(y, values, spatial):
    cols = 2 if spatial else 4
    width = 40 if spatial else 35
    half_height = 30 if spatial else 14
    half_width = width * cols / 2
    xmid = 218
    for s in (-1, 1):
        edge = xmid + s * half_width
        line((edge-4*s, y-half_height), (edge, y-half_height),
             (edge, y+half_height), (edge-4*s, y+half_height))
    for k, (a, v) in enumerate(zip(addresses, values)):
        x = xmid + (k % cols - (cols-1)/2) * width
        cy = y + (k // cols - (4/cols-1)/2) * 32
        label(x, cy-9, a, 'annotation')
        label(x, cy, rf'$g\times {v:g}$')
    arrow((85, y), (xmid-half_width-3, y))
    arrow((xmid+half_width+3, y), (351, y))
    arrow((xmid, y-36), (xmid, y-half_height+1))
    return (94+xmid-half_width-3)/2, (351+xmid+half_width+3)/2


def encoder(n, name, xs, spatial):
    mu = sum(xs) / len(xs)
    g = 1 + mu/4
    ys = [x*g for x in xs]
    assert mu == 2 and g == 1.5
    assert ys == [[7.5, 1.5, 3, 0], [1.5, 0, 7.5, 3]][n]
    assert ys.index(max(ys)) == xs.index(max(xs)) == 2*n
    y = 57 + n*94
    label(10, y, name, 'condition')
    patchmap(21, y, xs)
    patchmap(351, y, ys)
    left, right = products(y, xs, spatial)
    label(left, y-12, r'$x_i$')
    label(left, y+12, rf'$x_{{\mathrm{{P}}}}={xs[0]}$')
    label(right, y-12, r'$y_i=g\,x_i$')
    label(right, y+12, rf'$y_{{\mathrm{{P}}}}={ys[0]:g}$')
    branch = y-44
    ax.add_patch(Circle((94, y), 1.35, fc='black', ec='none'))
    arrow((94, y), (94, branch), (100, branch))
    total = r'x_{\mathrm{P}}+' + '+'.join(map(str, xs[1:]))
    label(140, branch, rf'$\mu=\frac{{{total}}}{{4}}={mu:g}$')
    arrow((180, branch), (189, branch))
    label(223, branch, rf'$g=1+\frac{{\mu}}{{4}}={g:g}$')


for spatial, stem in [(True, 'contrast'), (False, 'control')]:
    fig = plt.figure(figsize=(W/72, H/72), dpi=DPI)
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, W), ylim=(H, 0))
    ax.axis('off')
    for n, (name, patch) in enumerate(data['examples'].items()):
        encoder(n, name, sum(patch, []), spatial)
    fig.savefig(root / (stem+'.png'), dpi=DPI)
    out = root / (stem+'.pdf')
    fig.savefig(out, metadata={'CreationDate': None, 'ModDate': None})
    plt.close(fig)
