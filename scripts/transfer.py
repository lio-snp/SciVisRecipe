"""Draw a single evidence-bound synthetic transfer using the active paper settings."""
import argparse
import json
import os
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import first_draw, paper, registered, reuse
    from .planning import select
else:
    import first_draw
    import paper
    import registered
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


def registered_axes(fig):
    axes = fig.subplots(2, 1, sharex=True)
    fig.subplots_adjust(left=.18, right=.975, top=.958, bottom=.19, hspace=.17)
    for ax in axes:
        ax.tick_params(length=2, pad=2)
        ax.locator_params(axis="y", nbins=4)
        ax.margins(x=.025, y=.12)
    return axes


def response(fig, d, cfg):
    axes = registered_axes(fig)
    colors = cfg["colors"]
    inputs = [d[k] for k in ("q10", "q50", "q90")]
    for ax, (lo, mid, hi) in zip(axes, (inputs, d["mapped"])):
        ax.fill_between(d["level"], lo, hi, color=colors["auxiliary"], alpha=.18)
        ax.plot(d["level"], mid, color=colors["ink"], lw=1.1)
    axes[0].set_ylabel("Drive")
    axes[1].set_ylabel("Response")
    axes[1].set_ylim(-.04, 1.04)
    axes[1].set_xlabel(f"Input ({d['unit']})")
    return ("Synthetic drive and logistic response at the same inputs. The black median and "
            "pointwise 10th to 90th percentiles in blue pass through the same increasing map. "
            "Lines interpolate between supplied levels. No joint draws or mean are inferred.")


def plate(fig, d, cfg):
    from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 252), ylim=(0, 130))
    ax.set_axis_off()
    c = cfg["colors"]
    ax.add_patch(FancyBboxPatch((68, 5), 116, 120, boxstyle="round,pad=0,rounding_size=5",
                               fc=c["paper"], ec=c["ink"], lw=.7))
    for y, label, fill in [(95, "$z_i$", "paper"), (39, "$x_i$", "grid")]:
        ax.add_patch(Circle((126, y), 13, fc=c[fill], ec=c["ink"], lw=.8))
        ax.text(126, y, label, ha="center", va="center", fontsize=12)
    for x, y, label in [(40, 70, r"$\theta$"), (212, 70, r"$\phi$"),
                        (126, 15, rf"$i=1,\ldots,{d['count']}$")]:
        ax.text(x, y, label, ha="center", va="center", fontsize=10)
    for start, end in [((47, 72), (113, 92)), ((47, 68), (113, 43)), ((126, 82), (126, 52))]:
        ax.add_patch(FancyArrowPatch(start, end, **paper.arrow(cfg)))
    for start, end, arc in [((205, 72), (139, 92), 0), ((137, 46), (137, 88), .65)]:
        ax.add_patch(FancyArrowPatch(start, end, connectionstyle=f"arc3,rad={arc}",
                                    ls="--", **paper.arrow(cfg)))
    return (f"Synthetic independent units. Solid edges use {d['prior']} for the prior "
            f"on z ({d['latent']}) and the likelihood of x ({d['observed']}, shaded). "
            f"Dashed edges use {d['posterior']} to approximate the posterior given x. "
            "Both parameter sets are global. The two laws give separate readings of the pair.")


def nested(fig, d, cfg):
    from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 252), ylim=(0, 117))
    ax.set_axis_off()
    ink = cfg["colors"]["ink"]
    groups = len(d["counts"])
    extent = "$d=1,2$" if groups == 2 else rf"$d=1,\ldots,{groups}$"
    for x, y, w, h, label in [
        (32, 5, 214, 80, extent),
        (96, 23, 137, 51, r"$n=1,\ldots,N_d$"),
    ]:
        ax.add_patch(Rectangle((x, y), w, h, fill=False, ec=ink, lw=.6))
        ax.text(x+w-5, y+3, label, ha="right", va="bottom", fontsize=9)
    for x, label, fill in [(64, r"$\theta_d$", "paper"), (128, "$z_{dn}$", "paper"),
                           (196, "$x_{dn}$", "grid")]:
        ax.add_patch(Circle((x, 54), 13, fc=cfg["colors"][fill], ec=ink, lw=.75))
        ax.text(x, 54, label, va="center", ha="center", fontsize=12)
    for x, y, label in [(12, 54, r"$\alpha$"), (149, 104, r"$\beta$")]:
        ax.text(x, y, label, va="center", ha="center", fontsize=13)
    for start, end in [((19, 54), (51, 54)), ((77, 54), (115, 54)),
                       ((141, 54), (183, 54)), ((155, 98), (187, 63.5))]:
        ax.add_patch(FancyArrowPatch(start, end, **paper.arrow(cfg)))
    counts = ", ".join(map(str, d["counts"]))
    return (f"Synthetic model, conditional on counts ({counts}) in group order. "
            f"Each {d['group']} d draws one mixture θ from Dirichlet(α). Each {d['item']} n "
            f"independently draws a {d['latent']} z given that mixture. Row z of the shared "
            f"matrix β generates the observed {d['observed']} x (shaded). Repeated draws may agree.")


def window(fig, d, cfg):
    axes = registered_axes(fig)
    c = cfg["colors"]
    for i, (ax, key) in enumerate(zip(axes, ("first", "second"))):
        ax.axvspan(*d["bounds"], color=c["grid"], alpha=.65, lw=0)
        ax.plot(d["time"], d[key], color=c["ink"], lw=1.05)
        for t in d["selected"]:
            ax.plot(t, d[key][d["time"].index(t)], "o", color=c["auxiliary"], ms=4)
        ax.set_ylabel(f"{d['names'][i]} ({d['units'][i]})")
    axes[1].set_xlabel(f"Time ({d['time_unit']})")
    return (f"Synthetic evaluation sweep. Design choices for {d['names'][0]} and {d['names'][1]} "
            f"were fixed independently of evaluation at {d['selected'][0]} and {d['selected'][1]} "
            f"{d['time_unit']}, respectively. Blue points show both readings at each decision. "
            "Gray marks the interval between choices, with separate vertical scales.")


def forecast(fig, d, cfg):
    c = cfg['colors']
    ax = fig.add_axes([.14, .205, .836, .64])
    ax.plot(d['time'], d['truth'], color=c['ink'], lw=1.05, label='Reference')
    ax.axvline(d['origin'], color=c['ink'], lw=.65, ls='--', zorder=0)
    for m, color, style in zip(d['models'], ('accent', 'auxiliary'), ('-', (0, (4, 1.5)))):
        ax.plot(d['time'][d['split']:], m['prediction'], color=c[color],
                lw=1.2, ls=style, label=m['name'])
    ax.set(xlabel=f"Time ({d['time_unit']})", ylabel=f"{d['quantity']} ({d['unit']})")
    ax.margins(x=.015, y=.08)
    ax.tick_params(length=2, pad=2)
    ax.locator_params(axis='x', nbins=6)
    ax.legend(loc='lower center', ncol=3, bbox_to_anchor=(.5, 1.01), columnspacing=1.2)
    return (f"Synthetic {d['quantity'].lower()} at one site. The dashed divider marks the common "
            f"forecast origin at {d['origin']} {d['time_unit']}. The reference continues through "
            "both forecasts on the original clock.")


def directions(fig, d, cfg):
    from matplotlib.colors import LinearSegmentedColormap
    c = cfg['colors']
    scale = LinearSegmentedColormap.from_list('signed', [c['primary'], c['paper'], c['accent']], N=257)
    n = len(d['vectors'])
    i, j = n // 4, 3*n // 4
    ticks = sorted({1, i+1, j+1, n})
    strip = fig.add_axes([.11, .795, .79, .19])
    strip.set_aspect('equal', adjustable='datalim')
    strip.set_xlim(0, 41)
    strip.set_axis_off()
    for idx in sorted({round(k*(n-1)/14) for k in range(15)} | {i, j}):
        if idx not in (i, j) and min(abs(i-idx), abs(j-idx))*38/(n-1) < 2:
            continue
        x, y = d['vectors'][idx]
        pos = 1.5 + idx*38/(n-1)
        strip.arrow(pos-x, .5-y, 2*x, 2*y, width=.095, head_width=.75,
                    head_length=.7, length_includes_head=True, color=c['ink'], lw=.35)
        if idx in (i, j):
            strip.text(pos, -1.1, str(idx+1), ha='center', va='top')
    strip.set_ylim(-3, 4)
    for k, (op, formula) in enumerate([('dot', r'$u_i\cdot u_j$'), ('det', r'$\det(u_i,u_j)$')]):
        ax = fig.add_axes([.109+.424*k, .18, .32, .56])
        im = ax.imshow(d[op], cmap=scale, vmin=-1, vmax=1, interpolation='nearest',
                       extent=(.5, n+.5, n+.5, .5))
        ax.set(xticks=ticks, yticks=ticks, xlabel='$j$')
        if k == 0:
            ax.set_ylabel('$i$', rotation=0)
        ax.tick_params(length=2, pad=1.5)
        ax.xaxis.labelpad = 0
        for a, b in ((i, j), (j, i)):
            ax.plot(b+1, a+1, 'o', ms=5.2, mfc='none', mec=c['paper'], mew=1.6)
            ax.plot(b+1, a+1, 'o', ms=5.2, mfc='none', mec=c['ink'], mew=.7)
        fig.text(.269+.424*k, .044, formula, ha='center', va='center', fontsize=10)
    bar = fig.colorbar(im, cax=fig.add_axes([.9, .225, .024, .47]), ticks=[-1, 0, 1])
    bar.ax.tick_params(length=2, pad=2)
    return (f"Synthetic unit tangents in sampling order (subset above). Rings mark sites {i+1} "
            f"and {j+1} in both orders. Rows give the first vector. Swapping them preserves the "
            "dot product and negates the oriented area in a right-handed frame.")


def recovery(fig, d, cfg):
    colors = cfg["colors"]
    axes = fig.subplots(2, 1, sharex=True, sharey=True)
    fig.subplots_adjust(left=.158, right=.98, top=.974, bottom=.18, hspace=.09)
    for ax, model in zip(axes, d["models"]):
        bounds = [[m + sign*s for m, s in zip(model["mean"], model["spread"])] for sign in (-1, 1)]
        ax.fill_between(d["time"], *bounds, color=colors["auxiliary"], alpha=.16, lw=0)
        ax.plot(d["time"], model["mean"], color=colors["auxiliary"], lw=1)
        ax.plot(d["observed_time"], d["values"], "x", color=colors["ink"], ms=4, mew=.85)
        ax.tick_params(length=2, pad=2)
        ax.locator_params(axis="y", nbins=4)
        ax.margins(x=.03, y=.09)
    fig.text(.032, .58, f"{d['quantity']} ({d['unit']})", rotation=90, ha="center", va="center")
    axes[-1].set_xlabel(f"Time ({d['time_unit']})")
    return (f"Synthetic reconstructions. {d['models'][0]['name']} above, {d['models'][1]['name']} below. "
            "Crosses repeat the supplied readings. Blue shows the mean with one supplied spread "
            "on either side. No ground truth is available between observations.")


def reduction(fig, d, cfg):
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 252), ylim=(0, 160))
    ax.set_axis_off()
    colors = cfg["colors"]

    def label(x, y, s):
        ax.text(x, y, s, ha="center", va="center", fontsize=cfg["pt"]["object"])

    def edge(start, end):
        ax.annotate("", end, start, arrowprops=dict(arrowstyle="-|>", mutation_scale=7,
                    lw=.75, color=colors["ink"], shrinkA=0, shrinkB=0))

    def node(x, y, s, focal=False):
        ax.add_patch(plt.Circle((x, y), 9, fc=colors["ink" if focal else "paper"],
                               ec=colors["ink"], lw=.7))
        ax.text(x, y, s, ha="center", va="center", fontsize=8,
                color=colors["paper" if focal else "ink"])

    import matplotlib.pyplot as plt
    for group, y in zip(d["groups"], (122, 38)):
        label(48, y+23, group["name"])
        members = group["members"]
        for i, member in enumerate(members):
            node(48 + (i-(len(members)-1)/2)*22, y, member)
        ax.plot([4, 4, 92, 92], [y-12, y-16, y-16, y-12], lw=.65, color=colors["ink"])
        edge((94, y), (105, y))
        label(130, y, f"{group['weight']:g} × mean")
        edge((155, y), (172, 80 + (8 if y > 80 else -8)))
    node(48, 80, d["center"], True)
    edge((58, 80), (168, 80))
    label(109, 88, "Retained")
    node(178, 80, "+")
    edge((187, 80), (230, 80))
    label(209, 93, r"$\max(0,\cdot)$")
    node(240, 80, d["center"]+"′", True)
    return (f"Synthetic update of {d['center']}. Each bracket supplies one weighted mean. "
            "Add both to the retained value before applying the zero floor. "
            f"The sum is {d['total']:.4g} and the result is {d['updated']:.4g}.")


def joint_paths(fig, d, cfg):
    """Read one paired continuation at a time in the same isotropic plane."""
    import matplotlib.patches as patches
    colors = cfg["colors"]
    hues = colors["accent"], colors["auxiliary"]
    cases = d["scenarios"]
    tracks = d["past"] + [p for case in cases for p in case["paths"]]
    xs, ys = zip(*(point for track in tracks for point in track))
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    mid = [(min(vals) + max(vals)) / 2 for vals in (xs, ys)]
    axes = fig.subplots(1, len(cases))
    fig.subplots_adjust(left=.01, right=.99, top=1, bottom=.16, wspace=.06)
    for ax, case, pair in zip(axes, cases, d["marked"]):
        ax.set_aspect("equal")
        ax.set_axis_off()
        ax.set_xlim(mid[0] - span*.56, mid[0] + span*.56)
        ax.set_ylim(mid[1] - span*.56, mid[1] + span*.56)
        for past, path, hue in zip(d["past"], case["paths"], hues):
            ax.plot(*zip(*past), color=hue, lw=2.1, solid_capstyle="round")
            ax.plot(*zip(*path[:-1]), color=hue, lw=1)
            ax.add_patch(patches.FancyArrowPatch(path[-2], path[-1], arrowstyle="-|>",
                         color=hue, mutation_scale=7, shrinkA=0, shrinkB=0, lw=1))
            ax.plot(*path[0], "o", ms=3.3, mfc="white", mec=hue, mew=1)
        for i, (point, hue) in enumerate(zip(pair, hues)):
            ax.plot(*point, "o", ms=8.5 if i == 0 else 5, mec="black", mew=.42, mfc=hue, zorder=4+i)
    from matplotlib.lines import Line2D
    keys = [Line2D([], [], marker="o", lw=0, ms=size, mec="black", mew=.42, mfc=hue)
            for size, hue in zip((7, 4.5), hues)]
    labels = [f"{label} at {d['mark_time']} {d['time_unit']}" for label in d["entities"]]
    fig.legend(keys, labels, loc="lower center", ncol=2, borderaxespad=.1, handlelength=1,
               handletextpad=.4, columnspacing=1.4, **paper.legend_options(cfg))
    return (f"Synthetic paired motion, left to right: {', '.join(c['id'] for c in cases)}. "
            f"{d['entities'][0]} (orange, larger marker) and "
            f"{d['entities'][1]} (blue, smaller marker) follow the thick segments to open circles. "
            f"Each alternative continues both paths. Filled markers show their positions at "
            f"t = {d['mark_time']} {d['time_unit']}. Only a common center denotes coincidence "
            "at that instant. A crossing of paths alone does not.")


def station_network(fig, d, cfg):
    from matplotlib.patches import FancyArrowPatch, Circle
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 252), ylim=(0, 134))
    ax.set_axis_off()
    c = cfg["colors"]
    times = d["times"]
    low = min(min(s) for s in d["signals"].values())
    span = max(max(s) for s in d["signals"].values()) - low or 1
    points = {d["hub"]: (126, 67)}
    for names, x in [(d["left"], 37), (d["right"], 215)]:
        for name, y in zip(names, [100, 34]):
            points[name] = x, y
    for a, b in d["links"]:
        ax.add_patch(FancyArrowPatch(points[a], points[b], shrinkA=33, shrinkB=33,
                                     arrowstyle="-|>", mutation_scale=9, lw=.8, color=c["ink"]))
    for name, (x, y) in points.items():
        ax.add_patch(Circle((x, y), 30, lw=.75, fill=False, ec=c["ink"]))
        ax.text(x, y+17, name, ha="center", va="center")
        ax.plot([x-21, x+21], [y-13]*2, color=c["ink"], lw=.4)
        ax.plot([x-21+42*(t-times[0])/(times[-1]-times[0]) for t in times],
                [y-13+21*(v-low)/span for v in d["signals"][name]], color=c["primary"], lw=1.15)
    return (f"Synthetic histories on the same clock ({times[0]} to {times[-1]} {d['unit']}) "
            "and amplitude scale. Arrows show supplied connections only. A matching trace "
            "does not establish a direct link or a causal effect.")


def track_control(fig, d, cfg):
    from matplotlib.patches import FancyArrowPatch
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 252), ylim=(0, 132))
    ax.set_axis_off()
    c = cfg["colors"]
    size = max(max(map(abs, row)) for row in d["tracks"].values()) or 1

    def arrow(a, b, color="ink"):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=7,
                                     shrinkA=0, shrinkB=0, lw=.7, color=c[color]))

    for y, key in zip([82, 50, 18], sorted(d["tracks"])):
        ax.text(7, y, key, va="center", ha="center")
        for x, values in [(17, d["tracks"][key]), (188, d["output"][key])]:
            ax.plot([x, x+60], [y, y], color=".72", lw=.45)
            ax.plot([x+60*i/(len(values)-1) for i in range(len(values))],
                    [y+13*v/size for v in values], color=c["ink"], lw=.95)
        arrow((82, y), (106, y))
        ax.text(127, y, rf"$\times\ s_{{{key}}}$", color=c["primary"],
                va="center", ha="center", fontsize=cfg["pt"]["formula"]+1)
        arrow((148, y), (182, y))
    ax.plot([14, 14, 78], [14, 103, 103], color=c["ink"], lw=.5)
    arrow((46, 103), (46, 115))
    ax.text(44, 120, r"Mean square $p$", ha="center", va="center")
    arrow((82, 120), (101, 120))
    ax.text(138, 120, r"$s=\sigma(Wp)$", va="center", ha="center",
            fontsize=cfg["pt"]["formula"]+1, color=c["primary"])
    ax.plot([114, 110, 110, 114], [95, 95, 5, 5], lw=.6, color=c["primary"])
    ax.plot([140, 144, 144, 140], [95, 95, 5, 5], lw=.6, color=c["primary"])
    arrow((127, 112), (127, 97), "primary")
    return ("Synthetic tracks, with common amplitude and time scales. The vector p contains one "
            "mean square per input. Matrix rows and columns follow sorted track IDs. A joint "
            "logistic controller supplies one gain per track. No samples cross tracks.")


def sectors(fig, d, cfg):
    import math
    from matplotlib.patches import Wedge
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 252), ylim=(0, 126))
    ax.set_axis_off()
    ink, blue = cfg["colors"]["ink"], cfg["colors"]["auxiliary"]
    angle = d["separation_deg"]
    for i, origin in enumerate((9, 137)):
        def point(v, r):
            theta = math.radians(v)
            return origin + r*math.cos(theta), 12 + r*math.sin(theta)
        if i:
            ax.add_patch(Wedge((origin, 12), 99, *d["bounds"], color=blue, alpha=.14))
        for v in (0, angle):
            ax.annotate("", point(v, 101), (origin, 12),
                        arrowprops=dict(arrowstyle="-|>", lw=.75, color=ink, shrinkA=0))
        for v in d["bounds"] if i else [angle/2]:
            ax.plot(*zip((origin, 12), point(v, 99)), color=ink, ls="--", lw=.65)
        for v in d["bearings_deg"]:
            lost = i and v in d["lost"]
            ax.plot(*point(v, 83), "o", ms=4, mfc="white" if lost else ink, mec=blue if lost else ink)
        ax.text(origin+105, 12, "A", va="center")
        ax.text(*point(angle, 104), "B", ha="center")
    return (f"Synthetic bearings. Both receivers keep their direction. Left, choose the higher cosine. "
            f"Right, require a lead above {d['lead']:g}. Open circles lose eligibility. "
            "The radius has no physical meaning.")


def tiles(fig, d, cfg):
    from matplotlib.patches import Polygon, Rectangle
    ax = fig.add_axes((0, 0, 1, 1), xlim=(0, 252), ylim=(0, 110))
    ax.set_axis_off()
    ink, blue = cfg["colors"]["ink"], cfg["colors"]["auxiliary"]
    previous = 0
    for i, (side, bands, box) in enumerate(zip(d["sides"], d["channels"], d["half_open_boxes"])):
        s = (57, 39, 27, 21)[i]
        w = (5, 9, 14, 20)[i]
        x, y = (4, 82, 146, 205)[i], 53-s/2
        ax.add_patch(Polygon([(x, y+s), (x+w, y+s+w*.55), (x+s+w, y+s+w*.55),
                              (x+s+w, y+w*.55), (x+s, y)], fc=cfg["colors"]["grid"], ec=ink, lw=.6))
        ax.plot([x+s, x+s+w], [y+s, y+s+w*.55], lw=.55, color=ink)
        ax.add_patch(Rectangle((x, y), s, s, fc="white", ec=ink, lw=.65))
        r0, r1, c0, c1 = box
        ax.add_patch(Rectangle((x+s*c0/side, y+s*(1-r1/side)), s*(c1-c0)/side, s*(r1-r0)/side,
                               fc=blue, ec="none"))
        ax.text(x+(s+w)/2, 7, f"{side} × {side} × {bands}", ha="center", fontsize=cfg["pt"]["annotation"])
        ax.text(x+s/2, 98, f"{r1-r0} × {c1-c0}", ha="center", color=blue)
        if i:
            ax.annotate("", (x-1, 53), (previous+1, 53),
                        arrowprops=dict(arrowstyle="-|>", color=ink, lw=.65, shrinkA=0, shrinkB=0))
        previous = x+s+w
    r0, r1, c0, c1 = d["half_open_boxes"][0]
    return ("Synthetic survey. Each non-overlapping reduction mixes all bands in a 2 × 2 tile. "
            f"Blue traces the support of output {tuple(d['target'])} back to rows {r0}–{r1-1} "
            f"and columns {c0}–{c1-1} from zero. Top numbers count sites. Bottom labels give height, "
            "width and bands. Shapes are schematic.")


def offsets(fig, d, cfg):
    sites = d["sites"]
    blue = cfg['colors']['auxiliary']
    axes = fig.subplots(1, 3, sharex=True, sharey=True)
    fig.subplots_adjust(.02, .18, .98, .98, wspace=.12)
    for ax, case in zip(axes, [None, *d['alternatives']]):
        ax.set_aspect("equal", adjustable="box")
        ax.axis('off')
        ax.margins(.12)
        ax.scatter(*zip(*sites), s=10, edgecolors='black', linewidths=.65, facecolors='white', zorder=3)
        ax.text(.5, -.06, case['name'] if case else 'Reference', transform=ax.transAxes,
                ha='center', va='top', fontsize=cfg['pt']['annotation'])
        if case:
            for a, b in zip(sites, case['ends']):
                ax.plot(*zip(a, b), color=blue, linewidth=.8)
                ax.plot(*b, 'o', color=blue, ms=3.25 if a != b else 1.6, mew=0, zorder=4)
    return ("Synthetic alternatives on common coordinates. Rings mark the reference sites. "
            "Each blue dot is paired to its own ring. A centered dot denotes zero displacement. "
            "The two changes are independent, not consecutive.")


def pools(fig, d, cfg):
    from matplotlib.patches import Polygon
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 252), ylim=(0, 106))
    ax.axis('off')
    blue = cfg['colors']['auxiliary']
    nx, ny, nz = d['shape']
    for i, group in enumerate(d['groups']):
        x0 = 42 + 84*i
        a, b = group['extent']

        def project(x, y, z):
            return x0+30*(x/nx-y/ny), 14+14*(x/nx+y/ny)+44*z/nz

        def face(origin, u, v, member):
            x, y, z = origin
            corners = [project(x+u[0]*r+v[0]*s, y+u[1]*r+v[1]*s, z+u[2]*r+v[2]*s)
                       for r, s in ((0, 0), (1, 0), (1, 1), (0, 1))]
            ax.add_patch(Polygon(corners, facecolor=blue if member else '#f3f4f5',
                                 edgecolor='#252525', lw=.38))
        dx, dy, dz = (1, 0, 0), (0, 1, 0), (0, 0, 1)
        for x in range(nx):
            for y in range(ny):
                face((x, y, nz), dx, dy, x < a and y < b)
            for z in range(nz):
                face((x, 0, z), dx, dz, x < a)
        for y in range(ny):
            for z in range(nz):
                face((0, y, z), dy, dz, y < b)
        for off, label, angle in ((17, d['axes'][0], 23), (-17, d['axes'][1], -23)):
            ax.text(x0+off, 12, label, ha='center', va='center', fontsize=7.5, rotation=angle)
        ax.text(x0-36, 50, d['axes'][2], ha='center', va='center', rotation=90, fontsize=7.5)
        ax.text(x0, 95, group['name'], ha='center', fontsize=8)
    return ("Synthetic complete measurements. Blue identifies each reference set from the same "
            "front corner, including all repeats along the vertical axis. Counts in order are "
            + ", ".join(str(group['count']) for group in d['groups']) + ".")


def render(task, out):
    result = reuse.guide_task(select(task))
    proposal = result.get("presentation", {})
    views = proposal.get("views", [])
    artists = {"two-origins": (registered.signatures, 126), "inverse-address": (registered.registration, 108),
               "registered-fields": (registered.pressure, 106),
               "matched-loss": (registered.matched_paths, 119), "peak-route": (registered.peak_route, 150),
               "field-interventions": (registered.interventions, 148),
               "fixed-references": (registered.reference_matches, 102),
               "site-offsets": (offsets, 96), "pooled-support": (pools, 106),
               "bearing-gap": (sectors, 126), "tile-support": (tiles, 110),
               "site-histories": (station_network, 134), "track-gains": (track_control, 132),
               "joint-futures": (joint_paths, 90),
               "known-sites": (recovery, 173), "group-update": (reduction, 160),
               "shared-origin": (forecast, 151), "ordered-pairs": (directions, 166),
               "event-clock": (traces, 184), "reverse-coupling": (circuit, 152),
               "linked-quantiles": (response, 184), "shared-latent": (plate, 130),
               "decision-window": (window, 184), "nested-draws": (nested, 117)}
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
