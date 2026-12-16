"""Synthetic teaching figure. Run with MPLBACKEND=Agg python3 draw.py."""
import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
import numpy as np

ROOT = Path(__file__).resolve().parent
source = json.loads((ROOT / 'data.json').read_text())
series = np.asarray(source['x'])
starts = source['starts']
windows = np.stack([series[s:s + 24] for s in starts])
means, spreads = windows.mean(axis=1), windows.std(axis=1, ddof=0)
treatments = ['raw', 'standardized', 'conditioned']
weights = np.array([source['weights'][name] for name in treatments])
assert source['synthetic'] and weights.shape == (3, 3, 24, 24)
assert np.allclose(weights.sum(axis=-1), 1) and weights.min() >= 0
assert np.all(weights[1] == weights[1, 0])
assert all(len(np.unique(a, axis=0)) == 3 for a in weights[[0, 2]])
assert weights.max() <= .27

# Top-left origin, coordinates in PDF points. Each square shows all 576 entries.
W, H = 385, 144
mpl.rcParams.update({'font.family': 'DejaVu Sans', 'mathtext.fontset': 'dejavusans',
                     'pdf.fonttype': 42, 'savefig.facecolor': 'white',
                     'axes.linewidth': .45, 'lines.solid_capstyle': 'round'})
fig = plt.figure(figsize=(W / 72, H / 72), dpi=216)
paper = fig.add_axes([0, 0, 1, 1], xlim=(0, W), ylim=(H, 0))
paper.set_axis_off()
ink, muted, accent = '#172E41', '#465B68', '#006963'
cmap = LinearSegmentedColormap.from_list('weight', [
    (0, '#fcf9ed'), (.13, '#badfd7'), (.31, '#4fa6af'),
    (.60, '#285882'), (1, '#150f3d')])
scale = Normalize(0, .27)

def label(x, y, s, size=7.1, color=ink, bold=False, ha='center'):
    paper.text(x, y, s, ha=ha, va='center', fontsize=size, color=color,
               fontweight='bold' if bold else 'normal')

def rectangle(x, y, w, h):
    return [x / W, (H - y - h) / H, w / W, h / H]

def rule(x1, x2, y):
    paper.plot([x1, x2], [y, y], color='#b5c4ca', lw=.5)

label(78, 5.8, 'Two periods per window', 8.2, bold=True)
rule(3, 153, 12)
label(270, 5.8, 'Temporal attention', 8.2, bold=True)
rule(162, 381, 12)
centers = [183, 247, 311]
for x, title in [(18, 'Time'), (68, 'Signal'), (119, r'$\mu$'), (143, r'$\sigma$'),
                 (183, 'Raw'), (247, 'Standardized'), (311, r'With $\mu$, $\sigma$'), (361, 'Weight')]:
    label(x, 18.2, title, 8.2 if x in (119, 143) else 7.2, muted)

side = 34
for row, y in enumerate([41.5, 78, 114.5]):
    s, wave, mu, sd = starts[row], windows[row], means[row], spreads[row]
    label(18, y, f'{s}–{s+23}', 7.1)
    label(119, y, f'{mu:.2f}'.replace('-', '−'), 7.3)
    label(143, y, f'{sd:.2f}', 7.3)
    # The zero value stays at the same height in each row's plotting region.
    t = np.linspace(37, 99, len(wave))
    zero = y + 4.5
    unit = 16.8
    mid = zero - unit * mu
    paper.fill_between(t, mid - unit * sd, mid + unit * sd, color='#c9e6df', lw=0)
    paper.plot(t, np.full_like(t, mid), color=accent, lw=.65, dashes=(2, 2))
    paper.plot(t, zero - unit * wave, color=ink, lw=1.15)
    for col, x in enumerate(centers):
        ax = fig.add_axes(rectangle(x - side/2, y - side/2, side, side))
        ax.imshow(weights[col, row], cmap=cmap, norm=scale, origin='upper',
                  interpolation='nearest', aspect='equal')
        ax.set_axis_off()

# Keep the probability mapping global, including the low-contrast raw column.
bar = fig.add_axes(rectangle(347, 32, 6, 92))
bar.imshow(np.linspace(.27, 0, 512)[:, None], cmap=cmap, norm=scale,
           interpolation='nearest', aspect='auto', origin='upper')
bar.set_axis_off()
for value in (0, .09, .18, .27):
    y = 124 - 92 * value / .27
    paper.plot([353, 356], [y, y], color=muted, lw=.6)
    label(359, y, f'{value:.2f}', 7, muted, ha='left')

paper.fill_between([23, 40], 135.5, 141.5, color='#c9e6df', lw=0)
paper.plot([23, 40], [138.5, 138.5], lw=.65, color=accent, dashes=(2, 2))
label(44, 138.5, 'Window mean ± 1 SD', 7, muted, ha='left')
for x, name in zip(centers, ['Distinct', 'Identical', 'Distinct again']):
    label(x, 138.5, name, 7.1, accent, bold=True)

fig.savefig(ROOT / 'figure.pdf', metadata={'CreationDate': None, 'ModDate': None})
fig.savefig(ROOT / 'figure.png', dpi=216)
plt.close(fig)
