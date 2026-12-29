"""Look from the same input to two responses on one scale, then remove the guides."""

import json
import matplotlib

matplotlib.use("Agg")
from pathlib import Path
import numpy as np
import paper

spec = paper.apply()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


root = Path(__file__).parent
D = json.loads((root / "data.json").read_text())
COL = spec["colors"]
black, a, b, rust = [COL[k] for k in ("ink", "primary", "auxiliary", "accent")]
x = np.array(D["input"])
A, B = [np.asarray(D["activation"][k]) for k in "AB"]
bias = D["bias"]
w1, w2 = [D["weights"][k] for k in "AB"]
n, t, i = len(A), np.arange(len(x)), np.arange(len(A))
assert len(B) == n == len(x) - 2 and (w1, w2) == (1, -1)
peaks = [np.argmax(c) for c in [A, B]]
assert peaks == [4, 14]
W, H = 414, 187


def canvas():
    global f
    f = plt.figure(figsize=(W / 72, H / 72), dpi=288)


def save(name):
    for ext in ("pdf", "png"):
        f.savefig(root / (name + "." + ext), dpi=288)
    plt.close(f)


def txt(u, v, s, sz=8.5, c=black, h="center", **kw):
    return f.text(u / W, v / H, s, ha=h, va="center", fontsize=sz, color=c, **kw)


def ax(L, Y, w, h, signal=False, ticks=None):
    g = f.add_axes([L / W, Y / H, w / W, h / H])
    g.set_xlim((-0.65, 23.65) if signal else (-1.65, 22.65))
    g.set_xticks(
        ticks
        if ticks is not None
        else ([0, 4, 6, 10, 14, 16, 20, 23] if signal else [0, 4, 8, 12, 14, 18, 21])
    )
    g.tick_params(length=2.1, width=0.48, pad=2.2)
    g.set_axisbelow(True)
    return g


def trace(g, focus=(0, 1)):
    g.set_ylim(-0.13, 2.16)
    g.set_yticks([0, 1, 2])
    for k in focus:
        j = peaks[k]
        g.axvspan(j - 0.48, j + 2.48, color=rust, alpha=0.20, lw=0)
    g.plot(t, x, color=black, marker="o", markeredgewidth=0, ms=2.5)
    for k in focus:
        j = peaks[k]
        g.plot(
            t[j : j + 3],
            x[j : j + 3],
            ls="",
            marker="o",
            ms=3.2,
            mew=0.5,
            mfc=rust,
            mec=black,
        )


def ribbon(g, reach):
    focus = (0, 1)
    # Lines across the inter-axis gap are exact center registrations.
    for k in focus:
        j = peaks[k]
        u = f.transFigure.inverted().transform(g.transData.transform([j, 0]))[0] * W
        v1 = g.get_position().y1 * H
        dx = g.get_position().width * W / 24.3
        for d in [-1, 0, 1]:
            mark = Line2D(
                [u / W, (u + d * dx) / W],
                [(v1 + 1.5) / H, (v1 + reach) / H],
                color=black,
                lw=0.52,
                transform=f.transFigure,
            )
            f.add_artist(mark)
        c = [A, B][k][j]
        g.plot(
            [j, j],
            [c, g.get_ylim()[1]],
            lw=0.54,
            ls=(0, (1.5, 2)),
            color=black,
            zorder=0.2,
        )


def shared_zeros(g, size):
    both_zero = (A == 0) & (B == 0)
    g.plot(
        i[both_zero],
        A[both_zero],
        ls="",
        marker="o",
        fillstyle="left",
        color=a,
        markerfacecoloralt=b,
        ms=size,
        mew=0,
        zorder=3,
    )


def formula(mid, y, which, sz):
    # Measure glyphs to align the colored mathematical terms, including signs.
    op = (np.mean, np.max)[which]
    score = w1 * op(A) + w2 * op(B) + bias
    pieces = [
        (rf"$\frac{{{A.sum():.0f}}}{{{n}}}$" if not which else f"${A.max():.1f}$", a),
        ("${-}$", black),
        (rf"$\frac{{{B.sum():.0f}}}{{{n}}}$" if not which else f"${B.max():.1f}$", b),
        ("${+}$", black),
        (f"${bias:.2f}$", black),
    ]
    result = rf"$\approx {score:.3f}$" if not which else rf"$=+{score:.2f}$"
    words = [txt(0, y, s, sz, c, h="left") for s, c in pieces]
    ren = f.canvas.get_renderer()
    widths = [word.get_window_extent(ren).width * 72 / f.dpi for word in words]
    pad = 2
    u = mid - (sum(widths) + pad * (len(widths) - 1)) / 2
    for word, width in zip(words, widths):
        word.set_x(u / W)
        u += width + pad
    return result


def draw(guides):
    canvas()
    L, w = 29, 235
    g = ax(L, 125, w, 54, True)
    trace(g)
    g.set_ylabel("Vibration (a.u.)", labelpad=4)
    g.text(23, 1.84, "Sample index $t$", ha="right", va="center")
    p = ax(L, 29, w, 66)
    p.set_ylim(-0.1, 3.23)
    p.set_yticks([0, 1, 2, 3])
    p.set_ylabel("Activation (a.u.)", labelpad=4)
    p.set_xlabel("Window start  $i$   ·   samples  $i, i+1, i+2$", labelpad=1.7)
    for k, (c, col) in enumerate([(A, a), (B, b)]):
        j = peaks[k]
        p.fill_between(i, c, color=col, alpha=0.105, lw=0)
        p.plot(i, c, color=col, marker="o", mew=0, ms=2.55, ls=["-", (0, (4, 2))][k])
        p.plot(j, c[j], "o", ms=4.5, mew=0.65, mfc="white", mec=col)
        p.text(
            j + 0.85,
            c[j] + [-0.03, 0.43][k],
            "$" + "AB"[k] + rf"_{{{j}}}={c[j]:.1f}$",
            fontsize=9.5,
            color=col,
            ha="left",
            va="center",
        )
    shared_zeros(p, 2.55)
    if guides:
        ribbon(p, reach=16)
    txt(341, 170, r"$s=P(A)-P(B)+0.05$", 11)
    for k, y0 in enumerate([144, 65]):
        txt(340, y0, ["$P$ = mean", "$P$ = max"][k], 9.5)
        result = formula(340, y0 - 20, k, 12)
        txt(340, y0 - 40, "$s" + result[1:-1] + [" < 0$", " > 0$"][k], 11)
        txt(340, y0 - 54, ["Negative", "Positive"][k], 9.5)
    save("contrast" if guides else "control")


if __name__ == "__main__":
    draw(True)
    draw(False)
