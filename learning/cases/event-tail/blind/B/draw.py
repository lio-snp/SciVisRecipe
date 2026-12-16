"""Render the synthetic paired ablation from the adjacent data.json."""
from pathlib import Path
import json

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

ROOT = Path(__file__).resolve().parent
record = json.loads((ROOT / 'data.json').read_text())
obs = record['observed']
hours = range(len(obs))
assert record['synthetic'] and len(obs) == len(record['full']) == len(record['ablated']) == 400
assert (record['start'], record['stop']) == (168, 192)

# Sheet coordinates are in PDF points, measured from the lower left.
W, H = 312, 194
LEFT, RIGHT = 34, 303
ink, rule, event = '#202735', '#68737B', '#E8E6DD'
colors = {'full': '#0067A5', 'ablated': '#BD4C10'}
mpl.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 7.5, 'text.color': ink,
    'axes.labelcolor': ink, 'axes.edgecolor': rule, 'axes.linewidth': .45,
    'xtick.color': ink, 'ytick.color': ink, 'xtick.labelsize': 7,
    'ytick.labelsize': 7, 'axes.unicode_minus': True, 'axes.labelsize': 8,
    'lines.solid_joinstyle': 'round', 'lines.solid_capstyle': 'round',
    'path.simplify': False, 'pdf.fonttype': 42, 'savefig.bbox': None,
})
fig = plt.figure(figsize=(W / 72, H / 72), dpi=216, facecolor='white')


def row(bottom, height, limits, ticks, bottom_axis=False):
    ax = fig.add_axes([LEFT / W, bottom / H, (RIGHT - LEFT) / W, height / H])
    ax.set_xlim(-1, 400)
    ax.set_ylim(*limits)
    ax.set_yticks(ticks)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.tick_params(axis='both', length=2.1, width=.45, pad=2.1, color=rule)
    ax.set_xticks([0, 60, 120, 180, 240, 300, 360, 399] if bottom_axis else [])
    # Shade whole hourly cells centered at integer indices 168 through 191.
    ax.axvspan(record['start'] - .5, record['stop'] - .5,
               facecolor=event, edgecolor='none', zorder=0)
    return ax


# Each observation keeps its hour and value. Only the predicted series changes.
rows = [('full', 132, 325, 'Full below at 325'),
        ('ablated', 80, 252, 'Ablated above at 252')]
for method, bottom, t, label in rows:
    ax = row(bottom, 44, (0, 6.2), [1, 3, 5])
    y, color = record[method], colors[method]
    ax.plot(hours, y, color=color, lw=1.2, zorder=2)
    ax.plot(hours, obs, ls='none', marker='o', ms=.83, mec='white',
            mew=.12, mfc=ink, zorder=3)
    # A short vertical rule measures one concrete mismatch within each excursion.
    ax.plot([t, t], [y[t], obs[t]], lw=1.05, color=color, zorder=4)
    ax.plot(t, obs[t], 'o', ms=1.9, mfc=ink, mec='white', mew=.3, zorder=5)
    ax.plot(t, y[t], 'o', ms=2.7, mfc=color, mec='white', mew=.38, zorder=5)
    ax.annotate(label, xy=(t, max(y[t], obs[t])), xytext=(t, 4.45),
                va='bottom', ha='center', color=color, fontsize=7.35,
                arrowprops=dict(arrowstyle='-', color=color, lw=.55,
                                shrinkA=1, shrinkB=2.15))
fig.text(11 / W, 128 / H, 'Value (a.u.)', ha='center', va='center',
         rotation=90, fontsize=8)

# Keep the same x coordinates. The vertical coordinate now measures signed error.
delta = row(24, 48, (-.68, 1.12), [-.5, 0, .5, 1], bottom_axis=True)
delta.set_yticklabels(['−0.5', '0', '+0.5', '+1'])
delta.axhline(0, lw=.62, color=rule, zorder=1)
for method, _, t, _ in reversed(rows):
    error = [p - o for p, o in zip(record[method], obs)]
    color = colors[method]
    delta.plot(hours, error, color=color, lw=.69, zorder=2)
    for h in (180, t):
        delta.plot(h, error[h], 'o', ms=2.7, mfc=color, mec='white',
                   mew=.42, zorder=4)
delta.text(6, .81, 'Prediction − observed', ha='left', va='center', fontsize=7.5)
fig.text(5.5 / W, 48 / H, 'Error', ha='center', va='center', rotation=90, fontsize=8)
delta.set_xlabel('Hour', labelpad=2.1)

key = [
    Line2D([], [], ls='none', marker='o', ms=2.6, color=ink, label='Observed'),
    Line2D([], [], lw=1.6, color=colors['full'], label='Full'),
    Line2D([], [], lw=1.6, color=colors['ablated'], label='Ablated'),
    Patch(facecolor=event, edgecolor='none', label='Type A (168–191)'),
]
fig.legend(handles=key, ncol=4, loc='center', bbox_to_anchor=(.53, 186 / H),
           frameon=False, borderaxespad=0, borderpad=0, handlelength=1.65,
           columnspacing=1.7, handletextpad=.55, fontsize=7.8)
fig.savefig(ROOT / 'figure.pdf', metadata={'CreationDate': None})
fig.savefig(ROOT / 'figure.png', dpi=216)
plt.close(fig)
