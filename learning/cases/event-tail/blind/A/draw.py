"""Render the supplied synthetic record. Run with MPLBACKEND=Agg python3 draw.py."""
import json
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
data = json.loads((HERE / 'data.json').read_text())
ref, full, ablated = [np.asarray(data[k]) for k in ('observed', 'full', 'ablated')]
h = np.arange(len(ref))
start, stop = data['start'], data['stop']
assert data['synthetic'] and (start, stop, len(h)) == (168, 192, 400)
assert ref.shape == full.shape == ablated.shape
W, H = 312, 194
ink, quiet = '#202935', '#58646F'
blue, red, event = '#00679F', '#BC490A', '#FEF1D3'
mpl.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 7.4, 'pdf.fonttype': 42,
    'text.color': ink, 'axes.labelcolor': ink, 'ytick.color': ink,
    'xtick.color': ink, 'axes.spines.top': False, 'axes.spines.right': False,
    'axes.spines.left': False, 'axes.linewidth': .55, 'axes.edgecolor': quiet,
    'path.simplify': False, 'lines.solid_capstyle': 'round',
})
fig = plt.figure(figsize=(W/72, H/72), dpi=216)

def axes(left, bottom, width, height):
    ax = fig.add_axes([left/W, bottom/H, width/W, height/H])
    ax.tick_params(axis='both', labelsize=6.8, pad=2.4, length=2.0,
                   width=.5, color=quiet)
    ax.tick_params(axis='y', length=0, pad=3)
    ax.set_axisbelow(True)
    return ax

styles = [
    dict(color=ink, lw=.68),
    dict(color=blue, lw=.89),
    dict(color=red, lw=.96, ls=(0, (2.8, 1.65))),
]
overview = axes(32, 132, 271, 58)
overview.set(xlim=(0, 399), ylim=(0, 6.3), xticks=[0, 96, 168, 192, 288, 399],
             yticks=[0, 2, 4, 6], ylabel='Value (a.u.)')
overview.axvspan(start-.5, stop-.5, facecolor=event, zorder=0)
for signal, style in zip((ref, full, ablated), styles):
    overview.plot(h, signal, **style)
# Key sits above pre-event data, clear of the spike.
for name, y, style in zip(('Observed', 'Full', 'Ablated'), (5.64, 4.42, 3.20), styles):
    overview.plot([7, 28], [y, y], **style)
    overview.text(34, y, name, va='center', color=style['color'])
overview.annotate('Type A, hours 168–191', xy=(192, 5.43), xytext=(213, 5.43),
                  va='center', color=ink, fontsize=7.3,
                  arrowprops=dict(arrowstyle='-', lw=.65, color=quiet))

during = axes(32, 24, 65, 76)
after = axes(109, 24, 194, 76)
during.set_facecolor(event)
for ax, heading, lo, hi, ticks in [
    (during, 'During type A', start, stop, [168, 180, 191]),
    (after, 'After type A', stop, len(h), [192, 240, 288, 336, 399]),
]:
    ax.set_title(heading, loc='left', fontsize=8.2, fontweight='bold', pad=4.2)
    ax.set(xlim=(lo-.5, hi-.5), ylim=(-.665, 1.08),
           xticks=ticks, yticks=[-.5, 0, .5, 1])
    ax.set_yticklabels(['−0.5', '0', '+0.5', '+1.0'])
    ax.yaxis.grid(color='#C9CED2', lw=.43)
    ax.axhline(0, lw=.75, color=quiet, zorder=1.8)
    ix = slice(lo, hi)
    for pred, style in zip((full, ablated), styles[1:]):
        ax.plot(h[ix], (pred-ref)[ix], **style)
during.set_ylabel('Prediction − observed', labelpad=3.2)
after.tick_params(labelleft=False)

# Point to two actual samples of opposite-signed departures.
for label, pred, color, t, tx, ty, ha in [
    ('Ablated high', ablated, red, 270, 319, .79, 'left'),
    ('Full low', full, blue, 316, 283, -.44, 'right'),
]:
    after.annotate(label, xy=(t, pred[t]-ref[t]), xytext=(tx, ty),
                   fontsize=7.3, ha=ha, va='center', color=color,
                   arrowprops=dict(arrowstyle='-', shrinkB=2, lw=.64, color=color))
fig.text(167.5/W, 5.5/H, 'Hour', ha='center', va='center', fontsize=7.6)
fig.savefig(HERE / 'figure.pdf')
fig.savefig(HERE / 'figure.png', dpi=216)
plt.close(fig)
