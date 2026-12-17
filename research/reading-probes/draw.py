"""Two exposed, synthetic probes. All quantities are constructed here."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.font_manager import findfont

ROOT = Path(__file__).resolve().parent
INK, PALE, FOCUS, OTHER = '#182a36', '#a7b1ba', '#ac3c15', '#1e657f'
mpl.rcParams.update({'font.family': 'STIXGeneral', 'mathtext.fontset': 'stix',
                     'font.size': 10, 'pdf.fonttype': 42, 'svg.fonttype': 'path',
                     'svg.hashsalt': 'reading-probes', 'text.color': INK,
                     'xtick.color': INK, 'ytick.color': INK, 'axes.labelcolor': INK})
findfont('STIXGeneral', fallback_to_default=False)


def save(fig, name):
    for ext in ['pdf', 'png', 'svg']:
        fig.savefig(ROOT / f'{name}.{ext}', dpi=216, metadata={'Creator': 'SciVisRecipe'})
    svg = ROOT / f"{name}.svg"
    svg.write_bytes(b"".join(line.rstrip() + b"\n" for line in svg.read_bytes().splitlines()))
    plt.close(fig)


def stations():
    """Follow one station across a permutation and a shared threshold."""
    x = np.array([3, 8, 5])
    order = [2, 0, 1]
    m = np.median(x)
    assert m == np.median(x[order]) == 5
    alert = x > m + 2
    assert alert[order].tolist() == [False, False, True]
    fig = plt.figure(figsize=(432/72, 141/72))
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 432), ylim=(0, 141))
    ax.axis('off')
    ax.text(12, 123, 'Station reading')
    ax.text(129, 123, 'After reorder')
    ax.text(228, 123, r'Local $x_i$ and median $m$', ha='left')
    ax.text(396, 123, r'$x_i > m+2$', ha='center')
    heights = [98, 61, 24]
    for i in [0, 2, 1]:
        y, z = heights[i], heights[order.index(i)]
        c = FOCUS if alert[i] else INK
        for start, h in [(12, y), (132, z)]:
            ax.text(start, h, 'ABC'[i], va='center', color=c)
            ax.plot([start+16, start+16+4*x[i]], [h, h], color=c, lw=3.2,
                    solid_capstyle='butt')
            ax.text(start+54, h, str(x[i]), va='center', color=c)
        ax.plot([78, 121], [y, z], lw=1.25 if alert[i] else .65,
                color=c if alert[i] else PALE)
        ax.plot([199, 251], [z, z], lw=.8, color=c if alert[i] else PALE)
        ax.text(264, z, str(x[i]), ha='center', va='center', color=c)
        ax.plot([279, 279], [z-5, z+5], color=PALE, lw=.65)
        ax.text(294, z, str(int(m)), ha='center', va='center', color=OTHER)
        ax.plot([310, 363], [z, z], lw=.8, color=c if alert[i] else PALE)
        ax.text(395, z, 'Alarm' if alert[i] else 'Quiet', ha='center', va='center', color=c)
    ax.plot([294, 294], [31, 54], lw=1, color=OTHER)
    ax.plot([294, 294], [68, 91], lw=1, color=OTHER)
    save(fig, 'stations')


def refine():
    """Keep absolute level, clock and mesh hue when comparing two conditions."""
    t = np.arange(41)
    fig, axes = plt.subplots(1, 2, figsize=(432/72, 156/72), sharey=True)
    fig.subplots_adjust(left=.092, bottom=.24, top=.95, right=.98, wspace=.095)
    for j, ax in enumerate(axes):
        base = 4 + 5*np.exp(-t/10) - 1.4*(t >= 18) - .4*j
        gap = (1-2*j)*(.35 + .9*(1-np.exp(-t/12)))
        for mesh, c, label in [(0, OTHER, 'Coarse'), (1, FOCUS, 'Fine')]:
            audit = base + mesh*gap
            solver = audit - .49 + .11*np.sin(t*.82+mesh)
            assert not mesh or np.all((solver - (base - .49 + .11*np.sin(t*.82))) * gap > 0)
            ax.plot(t, solver, color=c, lw=.72)
            ax.plot(t, audit, color=c, lw=1.6)
            ax.text(41, audit[-1], label, color=c, va='center', fontsize=9)
        ax.text(.97, .92, ['Unmodified', 'Preconditioned'][j], ha='right',
                va='top', transform=ax.transAxes)
        ax.set(xlim=(0, 51), ylim=(0, 10), xticks=[0, 10, 20, 30, 40], xlabel='Iteration')
        ax.spines[['top','right']].set_visible(False)
        for sp in ax.spines.values():
            sp.set_linewidth(.6)
            sp.set_color(PALE)
        ax.tick_params(length=2.5, width=.55, labelsize=8.5)
    axes[0].set_ylabel('Relative error (%)')
    save(fig, 'refine')


if __name__ == '__main__':
    stations()
    refine()
