"""Hold the two measured frequencies fixed while testing exact signed labels."""

from pathlib import Path
import json
import matplotlib

matplotlib.use("Agg")
import paper

cfg = paper.apply()
import matplotlib.pyplot as plt

here = Path(__file__).resolve().parent
source = json.loads((here / "data.json").read_text())
assert source["synthetic"] and source["unit"] == "kHz"
pairs = sorted(
    [(v["specimen"], v["before"], v["released"], v["released"] - v["before"]) for v in source["pairs"]],
    key=lambda x: x[1],
)
assert len(pairs) == len({v[0] for v in pairs}) == 10
W, H = 288, 174
colors = cfg["colors"]
purple, blue, black, grid = [colors[k] for k in ("primary", "auxiliary", "ink", "grid")]


def sign(d):
    return f"{d:+d}".replace("-", "−") if d else "0"


def page():
    return plt.figure(figsize=(W / 72, H / 72), dpi=288)


def txt(fig, x, y, s, size=7.5, ha="center", **kw):
    return fig.text(x / W, y / H, s, ha=ha, va="center", fontsize=size, **kw)


def area(fig, x, y, w, h):
    ax = fig.add_axes((x / W, y / H, w / W, h / H))
    ax.tick_params(length=2.3, width=0.48, pad=2.5)
    return ax


def draw(enabled):
    """Follow each pair from its exact readings into a zero-based difference."""
    fig = page()
    ax = area(fig, 101, 26, 184, 129)
    ax.set(xlim=(-7, 38), ylim=(9.5, -0.5), xticks=[-5, 0, 5, 10, 15, 20, 25, 30, 35], yticks=[])
    ax.set_xlabel("Released − before (kHz)", labelpad=2)
    ax.axvline(0, lw=0.58, color=black)
    for x, s in [(11, "ID"), (39, "Before"), (78, "Released")]:
        txt(fig, x, 166.5, s, 8)
        if x != 11:
            txt(fig, x, 158.4, "(kHz)")
    for i, (k, b, r, d) in enumerate(pairs):
        y = 154.55 - (i + 0.5) * 12.9
        txt(fig, 11, y, k, 8.5)
        txt(fig, 47, y, str(b), ha="right")
        txt(fig, 86, y, str(r), ha="right")
        col = purple if d > 0 else blue if d < 0 else black
        ax.plot([0, d], [i, i], color=col, lw=0.9, solid_capstyle="butt")
        ax.plot(d, i, marker="o", ms=4.1, mew=0.78, mfc=col if d else "white", mec=col)
        if enabled:
            ax.annotate(
                sign(d),
                (d, i),
                xytext=(4.4 if d >= 0 else -4.4, -0.4),
                textcoords="offset points",
                fontsize=7.5,
                va="center",
                ha="left" if d >= 0 else "right",
            )
    return fig


for filename, enabled in [("contrast", True), ("control", False)]:
    fig = draw(enabled)
    for extension in ("png", "pdf", "svg"):
        fig.savefig(f"{filename}.{extension}", dpi=288)
    plt.close(fig)
