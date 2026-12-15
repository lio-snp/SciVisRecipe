"""Rearrange a single synthetic trace into three sets of cycle strips."""
import argparse
import math
import os
from pathlib import Path
from tempfile import TemporaryDirectory

os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("SOURCE_DATE_EPOCH", "0")

import matplotlib as mpl
from matplotlib import font_manager
from matplotlib.figure import Figure
from matplotlib.patches import Circle, Polygon, Rectangle
from fontTools.ttLib import TTFont

BLUE, RED = "#071a9b", "#a62008"
WIDTH, HEIGHT = 399, 126


def lettering(temp):
    """Select a single local face from the macOS collection for PDF subsetting."""
    collection = Path("/System/Library/Fonts/Supplemental/Futura.ttc")
    if collection.exists():
        path = Path(temp) / "Futura-Bold.ttf"
        with TTFont(collection, fontNumber=2, recalcTimestamp=False) as face:
            if face["name"].getDebugName(6) == "Futura-Bold":
                # These Apple layout tables are unused by the Latin labels.
                for table in ("BUSG", "SOPG", "feat", "morx"):
                    if table in face:
                        del face[table]
                face.save(path)
                return path
    return font_manager.findfont(font_manager.FontProperties(family="DejaVu Sans", weight="bold"))


def example():
    return [0.95 * math.sin(math.tau*t/12) + 0.62 * math.cos(math.tau*t/24)
            + 0.33 * math.sin(math.tau*t/6 + 0.6) + 0.009*t for t in range(72)]


def draw(out, values, periods, probe, draft=False):
    """Write figure.{pdf,svg,png}. Each requested period must divide the length."""
    values = [float(x) for x in values]
    n = len(values)
    if not (0 <= probe < n and all(map(math.isfinite, values))):
        raise ValueError("Expected a valid probe and finite samples.")
    if (len(periods) != 3 or list(periods) != sorted(set(periods))
            or any(type(p) is not int or p < 2 or n % p or n // p < 2 for p in periods)):
        raise ValueError("Supply three increasing periods with at least two complete cycles each.")
    lo, hi = min(values), max(values)
    level = [(v-lo)/(hi-lo) if hi > lo else 0.5 for v in values]
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temp, mpl.rc_context({
        "svg.hashsalt": "cycle-fold-v1", "svg.fonttype": "path", "pdf.fonttype": 42,
        "lines.solid_capstyle": "round", "lines.dash_capstyle": "round",
    }):
        font = font_manager.FontProperties(fname=lettering(temp))
        fig = Figure((WIDTH/72, HEIGHT/72))
        ax = fig.add_axes((0, 0, 1, 1), xlim=(0, WIDTH), ylim=(HEIGHT, 0))
        ax.set_axis_off()

        def label(x, y, text, size=5, color="black", align="left", rotation=0):
            ax.text(x, y, text, fontproperties=font, size=size, ha=align, va="center",
                    color=color, rotation=rotation, linespacing=1.25, zorder=8)

        def stroke(coords, color="black", width=0.5, dash=None, z=2):
            line, = ax.plot(*zip(*coords), color=color, lw=width, zorder=z)
            if dash:
                line.set_dashes(dash)

        def arrow(start, end, color="black", width=0.9, length=3.7, dash=None):
            x, y = end
            angle = math.atan2(y-start[1], x-start[0])
            u, v = math.cos(angle)*length, math.sin(angle)*length
            base = (x-u, y-v)
            stroke((start, base), color, width, dash, 4)
            ax.add_patch(Polygon([end, (x-u+v*.36, y-v-u*.36), (x-u-v*.36, y-v+u*.36)],
                                 fc=color, ec="none", zorder=5))

        def point(pos, selected=False, r=1.65):
            ax.add_patch(Circle(pos, r, facecolor="black" if selected else "none",
                                edgecolor="white" if selected else "black", lw=.66, zorder=6))

        def wash(x, y, w, h, color):
            ax.add_patch(Rectangle((x, y), w, h, fc=color, alpha=.103, ec="none", zorder=0))

        # Raw series. The three spans measure time in this axis' own coordinates.
        dt = 105/(n-1)
        trace = [(13 + t*dt, 64-25.5*u) for t, u in enumerate(level)]
        stroke(trace, "#878787", .84)
        arrow((11, 66.5), (121, 66.5), width=.73)
        arrow((11, 66.5), (11, 31 if draft else 34), width=.73)
        label(6, 51, "Value", 4.7, align="center", rotation=90)
        label(118, 71, "Time", 4.7, align="center")
        point(trace[probe], True, 1.75)
        px, py = trace[probe]
        if draft:
            label(px+2.4, py-3.1, f"t = {probe}", 4.3)
        elif min(y for x, y in trace if abs(x-px) <= 7.2) < py-2:
            stroke([(px, py), (px, 66.5)], "#626262", .4, dash=(3, 5))
            stroke([(px, 66.5), (px, 68)], width=.65)
            label(px+1.8, 71.3, f"t = {probe}", 4.45, align="right")
        else:
            label(px, py-5, f"t = {probe}", 4.45, align="center")

        # The same time index is visible in the raw signal, both overlays and the fold.
        def overlay(p, x, y):
            phase = probe % p
            matches = range(phase, n, p)
            cycle = range(probe-phase, probe-phase+p)
            lower = [(x+5+71*t/(n-1), y+11.0+(17 if draft else 14.5)*(.5-v)) for t, v in enumerate(level)]
            upper = [(a+20.5, b-16.8) for a, b in lower]
            for coords, color, left, top in [(lower, RED, x, y), (upper, BLUE, x+20.5, y-16.8)]:
                wash(left, top, 82, 22.2, color)
                stroke(coords, "#878787" if draft else "#a5a5a5", .58, z=1)
            # Parallel links can coincide for different values. Keep the probe's
            # link first, then draw only well-separated leaders. All rings stay.
            offsets: list[float] = []
            leaders = matches if draft else sorted(matches, key=lambda t: abs(t-probe))
            for t in leaders:
                a, b = lower[t]
                offset = (16.8*a+20.5*b)/math.hypot(16.8, 20.5)
                if draft or all(abs(offset-d) > 2.75 for d in offsets):
                    stroke((lower[t], upper[t]), width=.43, dash=(6, 4.5), z=2)
                    offsets.append(offset)
            stroke([lower[t] for t in cycle], RED, 1.02, z=3)
            stroke([upper[t] for t in matches], BLUE, .89, z=3)
            for t in matches:
                for coords in (lower, upper):
                    point(coords[t], t == probe, 1.45 if not draft and len(matches) > 8 and t != probe else 1.65)
            for coords, indices, color in [(lower, cycle, RED), (upper, matches, BLUE)]:
                a, b = coords[indices[-1]]
                if draft:
                    arrow((a, b), (a+4.1, b), color, .87, length=3.1)
                elif color == BLUE:
                    arrow((a+1.6, b), (a+6.6, b), color, .87, length=3.1)
                else:
                    # End on the last sample of this cycle. A broad head
                    # remains visible even on the five-interval segment.
                    u, v = coords[indices[-2]]
                    theta = math.atan2(b-v, a-u)
                    dx, dy = math.cos(theta), math.sin(theta)
                    ax.add_patch(Polygon([(a, b), (a-2.2*dx+1.4*dy, b-2.2*dy-1.4*dx),
                                          (a-2.2*dx-1.4*dy, b-2.2*dy+1.4*dx)],
                                         fc=color, ec="none", zorder=5))

        def reshape_arrow(x, y):
            # A hollow transformation arrow is distinct from both directions of variation.
            shape = [(0, -2), (7, -2), (7, -4), (10.1, 0), (7, 4), (7, 2), (0, 2)]
            ax.add_patch(Polygon([(x+a, y+b) for a, b in shape], fc="white", ec="black",
                                 lw=.82, joinstyle="round"))

        def fold(p, left, bottom, width, depth):
            # Horizontal translation selects a cycle. Diagonal motion advances phase.
            count = n // p
            pitch = width/count
            top = bottom-depth
            right = left+width
            for i in range(count+1):
                x = left+i*pitch
                stroke([(x, bottom), (x+depth, top)], width=.44)
            stroke([(left, bottom), (right, bottom)], width=.44)
            stroke([(left+depth, top), (right+depth, top)], width=.44)
            for i in range(count):
                series = []
                for j in range(p):
                    t = i*p+j
                    rise = depth*(.075+.85*j/(p-1))
                    offset = pitch*(.12+.76*level[t] if draft else .155+.69*level[t])
                    series.append((left+i*pitch+rise+offset, bottom-rise))
                stroke(series, width=.68 if depth > 20 else .86)
                if i == probe//p:
                    point(series[probe % p], True, 1.42)
            arrow((left+depth+0.5, top-3.4), (right+depth+1, top-3.4), BLUE)
            arrow((right+5.8, bottom), (right+depth+5.8, top), RED)

        # Each row has N/p strips. Their depth changes with the number of phases.
        rows = [
            ((97.3, 98.5), (95.5, 85.4), (204.5, 104.3), (207.6, 120.3, 148.5, 13.5)),
            ((139.5, 64), (138, 50.5), (246.5, 68.8), (243, 94.8, 99.5, 26)),
            ((182, 28.8), (180.5, 15.7), (289, 34.2), (285.5, 58.4, 50.2, 45)),
        ]
        for rank, (p, (origin, target, turn, layout)) in enumerate(zip(periods, rows)):
            y = 35.3-9.8*rank
            x = 13+p*dt
            stroke([(x, y), (x, 65.7)], width=.63, dash=(4, 4.2))
            arrow((13, y), (x, y), width=.76, length=2.2)
            arrow((x, y), (13, y), width=.76, length=2.2)
            for edge in (13, x):
                stroke([(edge, y-1), (edge, y+1)], width=.52)
            name = f"Period {p}"
            cx = max(24, (13+x)/2)
            if draft:
                label(cx, y-4.3, name, 5.15, align="center")
                start = cx+12
            else:
                # Keep text clear of the longer spans and their vertical guides.
                cx = max(18, (13+x)/2)
                label(cx, y-4.3, name, 4.85, align="center")
                start = cx + (13.5 if p < 10 else 15)
                if rank == 0:
                    start = max(start, 13+periods[1]*dt+2)
                target = (origin[0]-(3.2 if p < 10 else 5.7), target[1])
            arrow((start, y-3.8), (target[0]-1.5 if not draft else target[0]-1, target[1]-2),
                  width=.8, dash=(8, 5))
            label(*target, name, 4.85 if draft else 4.65)
            overlay(p, *origin)
            reshape_arrow(*turn)
            fold(p, *layout)
        stroke([(13, 35.3), (13, 65.7)], width=.63, dash=(4, 4.2))

        label(358.4, 4.1, "Interperiod variation", 5.05, BLUE, "center")
        label(382.4 if draft else 381.4, 44.6, "Intraperiod\nvariation", 4.95, RED, "center")
        point((15.3, 94.2))
        point((22, 94.2))
        label(29.3, 94, "Same phase across cycles", 4.55)
        point((18.6, 100.2), True, 1.85)
        label(29.3, 100, f"Sample {probe}", 4.55)
        for y, color, name in [(108.3, BLUE, "Across cycles"), (117.2, RED, "Within a cycle")]:
            wash(9.5, y-3.45, 18.2, 6.9, color)
            arrow((13.4, y), (24.2, y), color)
            label(29.3, y, name, 5.15, color)
        for ext in ("pdf", "svg", "png"):
            fig.savefig(out / f"figure.{ext}", dpi=360)
        svg = out / "figure.svg"
        svg.write_bytes(b"".join(line.rstrip() + b"\n" for line in svg.read_bytes().splitlines()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    draw(args.folder, example(), [6, 12, 24], 38, args.draft)
