"""Draw three views of the supplied synthetic errors. Run python3 draw.py."""
from pathlib import Path
import json
import shutil

import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patheffects as effects
import numpy as np

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'options'
OUT.mkdir(exist_ok=True)
W, H = 468, 184
DPI = 288
PAPER = 'STIXGeneral'
INK, SUB, HAIR = '#1D252B', '#48545C', '#CCD3D6'
RUST, OCEAN = '#9D3D13', '#005573'
PAPRIKA, SKY = '#CE652C', '#2285A3'
STYLE = {
    'font.family': PAPER, 'mathtext.fontset': 'stix',
    'font.size': 9.0, 'pdf.fonttype': 42, 'ps.fonttype': 42,
    'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': SUB,
    'xtick.color': SUB, 'ytick.color': SUB, 'axes.linewidth': 0.55,
    'xtick.major.size': 2.5, 'ytick.major.size': 0,
    'xtick.major.width': 0.5, 'xtick.major.pad': 2.5,
    'ytick.major.pad': 3.3, 'lines.solid_capstyle': 'round',
    'lines.solid_joinstyle': 'round', 'path.simplify': False,
    'pdf.compression': 6,
}
mpl.rcParams.update(STYLE)
raw = json.loads((ROOT / 'data.json').read_text())
x = np.asarray(raw['iteration_10000'])
series = raw['error_percent']
conditions = ('direct', 'shortcut')
splits = ('training', 'validation')
times = (15, 30)


def error(condition, depth, split):
    a = np.asarray(series[f'{condition}{depth}'][split])
    assert a.shape == x.shape and np.all(np.isfinite(a))
    return a


def contrast(condition, split):
    return error(condition, 34, split) - error(condition, 18, split)


def sheet():
    return plt.figure(figsize=(W / 72, H / 72), dpi=144, facecolor='white')


def label(f, xpt, ypt, s, size=9, col=INK, **kwargs):
    return f.text(xpt / W, ypt / H, s, fontsize=size, color=col,
                  ha='center', va='center', **kwargs)


def chart(f, box, lo, hi, yticks, xticks, *, start=0, delta=False, end=55,
          guides=True, zero=True):
    l, b, w, h = box
    a = f.add_axes((l / W, b / H, w / W, h / H))
    a.spines[['top', 'left', 'right']].set_visible(False)
    a.set_xlim(start, end)
    a.set_ylim(lo, hi)
    a.set_yticks(yticks, [f'+{y}' if delta and y > 0 else str(y).replace('-', '−')
                          for y in yticks])
    a.set_xticks(xticks)
    for k in yticks:
        if k == lo or (k == 0 and delta):
            continue
        a.axhline(k, color=HAIR, lw=.38, zorder=-5)
    if guides:
        for k in times:
            a.axvline(k, color='#79868E', lw=.65, ls=(0, (3, 2.6)), zorder=-3)
    if delta and zero:
        a.axhline(0, color=INK, lw=.75, zorder=-2)
    return a


def save(f, name):
    for ext in ['pdf', 'png']:
        f.savefig(OUT / f'{name}.{ext}', dpi=DPI, facecolor='white',
                  metadata={'Creator': 'Synthetic error ablation / draw.py'})
    plt.close(f)


def combined():
    """Each pair gets a single origin at equal error. Preserve every crossing."""
    f = sheet()
    a = chart(f, (35, 32, 326, 142), -8.6, 4, range(-8, 5, 2),
              range(0, 56, 5), delta=True)
    label(f, 8, 103, 'Error difference, 34 − 18 layers (pp)', 10, rotation=90)
    label(f, 198, 7, r'Iteration ($\times\,10^4$)', 10)
    for cond, dark, light, label_y in [
            ('direct', RUST, PAPRIKA, (1.05, 2.82)),
            ('shortcut', OCEAN, SKY, (-5.03, -3.04))]:
        for split, ty in zip(splits, label_y):
            y = contrast(cond, split)
            val = split == 'validation'
            c = dark if val else light
            p, = a.plot(x, y, color=c, lw=1.52 if val else .87, zorder=3 if val else 1)
            if val:
                p.set_path_effects([effects.Stroke(linewidth=2.48, foreground='white'),
                                    effects.Normal()])
            a.plot([x[-1], 56.45, 57.0], [y[-1], ty, ty], c=c,
                   lw=.62, clip_on=False, zorder=4)
            a.text(57.55, ty, f'{cond.title()}, {split}', ha='left', va='center',
                   size=9.45, color=dark, weight='bold' if val else 'normal')
    a.text(57.55, 0, 'Equal error', ha='left', va='center', size=9, style='italic', color=SUB)
    save(f, 'one')


def raw_zoom():
    """Whole-run absolute traces with aligned enlargements after the second cut."""
    f = sheet()
    for j, cond in enumerate(conditions):
        left = 33 + j * 224
        a = chart(f, (left, 46, 201, 129), 20, 80, range(20, 81, 10), [0, 15, 30, 45, 55])
        a.tick_params(labelsize=8.1)
        b = chart(f, (left + 79, 113, 122, 62), 22, 37, [24, 28, 32, 36],
                  [30, 40, 50, 55], start=30, guides=False)
        b.tick_params(labelsize=7.9, pad=2)
        b.spines['left'].set_visible(True)
        for depth, c in [(18, RUST), (34, OCEAN)]:
            for split in splits:
                yy = error(cond, depth, split)
                val = split == 'validation'
                for ax in (a, b):
                    ax.plot(x, yy, lw=1.12 if val else .7,
                            ls=(0, (3, 1.8)) if val else '-', c=c, zorder=3 if val else 1)
        a.add_patch(mpl.patches.Rectangle((30, 22), 25, 15, ec=SUB, lw=.55,
                                          fc='none', zorder=5))
        for xx in (30, 55):
            f.add_artist(mpl.patches.ConnectionPatch((xx, 37), (xx, 22),
                         'data', 'data', axesA=a, axesB=b, color='#A4ABB1',
                         lw=.48, zorder=3))
        for tick in b.get_xticklabels() + b.get_yticklabels():
            tick.set_bbox(dict(fc='white', ec='none', pad=.55))
            tick.set_zorder(10)
        a.set_zorder(1)
        b.set_zorder(4)
        a.text(8.45, 73.4, cond.title(), size=10.5, weight='bold', ha='center')
    label(f, 7, 111, 'Error (%)', 10, rotation=90)
    label(f, 245, 21, r'Iteration ($\times\,10^4$)', 9.7)
    for name, lw, color, dashes, pos in [
            ('18 layers', 1.5, RUST, '-', 73), ('34 layers', 1.5, OCEAN, '-', 158),
            ('Training', .75, INK, '-', 245), ('Validation', 1.12, INK, (0, (3, 1.8)), 325)]:
        f.add_artist(mpl.lines.Line2D([pos/W, (pos+19)/W], [7/H, 7/H], color=color,
                                      lw=lw, ls=dashes, transform=f.transFigure))
        f.text((pos+24)/W, 7/H, name, size=9.2, va='center', ha='left')
    save(f, 'two')


def separated():
    """Aligned contrast strips, with zero at the base of every discrete segment."""
    f = sheet()
    for j, split in enumerate(splits):
        bottom = 110 - j * 79
        a = chart(f, (60, bottom, 350, 68), -8.6, 4, [-8, -4, 0, 4],
                  range(0, 56, 5), delta=True)
        a.tick_params(labelsize=8.4)
        label(f, 23.5, bottom + 34, split.title(), 10, rotation=90, weight='bold')
        if not j:
            a.spines['bottom'].set_visible(False)
            a.tick_params(labelbottom=False, bottom=False)
        for cond, c, pastel in [('shortcut', OCEAN, '#74A8B7'),
                                 ('direct', RUST, '#D4926F')]:
            y = contrast(cond, split)
            a.vlines(x, 0, y, lw=1.12, color=pastel, zorder=-2.5)
            a.scatter(x, y, color=c, s=3.2, marker='o', linewidth=0, clip_on=False)
            a.text(56.4, np.median(y[-12:]), cond.title(), color=c,
                   weight='bold', fontsize=9.35, va='center')
    label(f, 7, 103, 'Error difference, 34 − 18 layers (pp)', 9.7, rotation=90)
    label(f, 235, 7, r'Iteration ($\times\,10^4$)', 10)
    save(f, 'three')


if __name__ == '__main__':
    combined()
    raw_zoom()
    separated()
    for ext in ('png', 'pdf'):
        shutil.copyfile(OUT / f'one.{ext}', ROOT / f'figure.{ext}')
