"""Draw a single evidence-bound synthetic transfer using the active paper settings."""
import argparse
import json
import os
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import first_draw, paper, reuse
    from .planning import select
else:
    import first_draw
    import paper
    import reuse
    from planning import select


def traces(fig, d, cfg):
    times = d["report_times"]
    colors = cfg["colors"]
    axes = fig.subplots(2, 1, sharex=True, sharey=True)
    fig.subplots_adjust(left=.13, right=.97, top=.965, bottom=.19, hspace=.16)
    for ax, model in zip(axes, d["models"]):
        pre, post = model["before"], model["after"]
        for t in times:
            ax.axvline(t, color=colors["grid"], lw=.7, ls="--", zorder=0)
        for i, xs in enumerate(d["interior_times"]):
            ys = model["inside"][i]
            ax.plot([times[i], *xs, times[i+1]], [post[i], *ys, pre[i+1]],
                    color=colors["primary"], lw=1.15)
        ax.vlines(times, pre, post, color=colors["ink"], lw=.8)
        for values, fill in ((pre, "paper"), (post, "ink")):
            ax.plot(times, values, "o", ms=3.2, mew=.7, mec=colors["ink"],
                    mfc=colors[fill], zorder=3)
        ax.set_xticks(times)
        ax.locator_params(axis="y", nbins=5)
        ax.margins(x=.035, y=.12)
        ax.set_ylabel(f"{d.get('state_label', 'Level')} ({d['state_unit']})")
        ax.tick_params(length=2, pad=2)
    axes[-1].set_xlabel(f"Time ({d['time_unit']})")
    top, bottom = d["models"]
    return (f"Synthetic displays on one clock. {top['name']} (top) and {bottom['name']} (bottom) "
            "share the same reports. Empty and filled circles show levels immediately "
            "before and after each report. Vertical strokes mark corrections. Each connecting "
            "path follows the supplied piecewise linear model, including its interior samples.")


def circuit(fig, d, cfg):
    from matplotlib.patches import Circle, FancyArrowPatch

    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 252), ylim=(0, 152))
    ax.set_axis_off()
    ink, pilot = cfg["colors"]["ink"], cfg["colors"]["primary"]

    def label(x, y, text, color=ink, *, branch=False):
        mark = ax.text(x, y, text, ha="left" if branch else "center", va="center",
                       color=color, fontsize=cfg["pt"]["formula"])
        max_width = 60 if branch else 28
        if mark.get_window_extent(fig.canvas.get_renderer()).width * 72 / fig.dpi > max_width:
            raise ValueError("Use a wider design for these operands.")

    def arrow(start, end):
        ax.add_patch(FancyArrowPatch(start, end, **paper.arrow(cfg)))

    for reverse, y in ((False, 90), (True, 14)):
        p = d["pilot_out" if reverse else "pilot_in"]
        gain = d["inverse_gain" if reverse else "gain"]
        offset = d["inverse_offset" if reverse else "offset"]
        left = d["recovered" if reverse else "signal_in"]
        middle = d["centered" if reverse else "scaled"]
        sign = -1 if reverse else 1
        top = y + 47
        for x in (22, 230):
            label(x, top, f"$p={p:g}$", pilot)
        arrow((126 - sign*87, top), (126 + sign*87, top))
        label(22, y, f"$x={left:g}$")
        label(126, y, f"${middle:g}$")
        label(230, y, f"$y={d['signal_out']:g}$")
        for lo, hi in ((39, 62), (78, 111), (141, 174), (190, 213)):
            start, end = (hi, lo) if reverse else (lo, hi)
            arrow((start, y), (end, y))
        for x, operation, setting in (
            (70, r"\div" if reverse else r"\times", f"1{d['gain_slope']:+g}p={gain:g}"),
            (182, "-" if reverse else "+", f"{d['offset_slope']:g}p={offset:g}"),
        ):
            ax.plot(x, top, "o", ms=2.6, color=ink)
            arrow((x, top), (x, y + 8))
            label(x + 5, y + 27, f"${setting}$", pilot, branch=True)
            ax.add_patch(Circle((x, y), 7, **paper.block(cfg)))
            label(x, y, f"${operation}$")
    return ("Synthetic dimensionless pilot p and signal x. The transmitter (upper path) scales "
            "then shifts x. The receiver (lower path, right to left) recomputes both settings "
            "from the transmitted p, subtracts the offset and divides by the gain. "
            "Positivity is checked at the supplied pilot only.")


def render(task, out):
    result = reuse.guide_task(select(task))
    proposal = result.get("presentation", {})
    views = proposal.get("views", [])
    artists = {"event-clock": (traces, 184), "reverse-coupling": (circuit, 152)}
    if (result["action"] != "propose" or len(views) != 1 or views[0]["view"] not in artists):
        raise ValueError("No unique supported drawing. " + proposal.get("scope", result["reason"]))
    view = views[0]
    if view.get("reuse", {}).get("use") != "visual":
        raise ValueError("The example needs a current visual review before rendering.")
    artist, height = artists[view["view"]]
    os.environ.setdefault("SOURCE_DATE_EPOCH", "0")
    import matplotlib as mpl
    from matplotlib.figure import Figure
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    with mpl.rc_context():
        cfg = paper.apply(first_draw.packet())
        fig = Figure(figsize=(252 / 72, height / 72), dpi=cfg["dpi"])
        FigureCanvasAgg(fig)
        mpl.rcParams["svg.hashsalt"] = view["version"]
        caption = artist(fig, view["binding"], cfg)
        out.mkdir(parents=True)
        for ext in ("png", "pdf", "svg"):
            fig.savefig(out / f"figure.{ext}")
        svg = out / "figure.svg"
        svg.write_bytes(b"".join(line.rstrip() + b"\n" for line in svg.read_bytes().splitlines()))
    receipt = dict(view=view["view"], via=view["via"], version=view["version"],
                   binding=view["binding"], references=view["references"],
                   size_pt=[252, height], appearance=cfg, evidence=task["evidence"])
    (out / "resolved.json").write_text(json.dumps(receipt, indent=2) + "\n")
    (out / "caption.txt").write_text(caption + "\n")
    return view["view"]


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("brief", type=Path)
    cli.add_argument("--out", required=True, type=Path)
    args = cli.parse_args()
    try:
        print(render(json.loads(args.brief.read_text()), args.out))
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
