"""Build the editable, synthetic L2 specimens and offline index. Standard library only."""
import argparse
from html import escape
import json
from math import cos, exp, pi, sin, sqrt
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .svg_type import preview, study_links
else:
    from svg_type import preview, study_links

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "stylebook" / "primitives"
PAPER, INK, GREEN, RUST, FAINT, MINT, SAND, GRAY = (
    "#ffffff", "#2d3236", "#024638", "#bf5700", "#d9dde0", "#d5e6e2", "#fae4d1", "#68737d"
)


def path(points, color=GREEN, width=2, fill="none", dash=""):
    points = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return (f'<polyline points="{points}" fill="{fill}" stroke="{color}" '
            f'stroke-width="{width}" stroke-dasharray="{dash or "none"}"/>')


def line(x, y, u, v, *args):
    return path([(x, y), (u, v)], *args)


def arrow(x, y, u, v, color=GREEN, width=2):
    length = ((u-x)**2 + (v-y)**2)**.5
    a, b = (u-x)/length, (v-y)/length
    head = [(u-7*a+3*b, v-7*b-3*a), (u, v), (u-7*a-3*b, v-7*b+3*a)]
    return line(x, y, u, v, color, width) + path(head, color, width)


def box(x, y, w, h, fill=MINT, stroke="none", width=1.5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{width}"/>')


def dot(x, y, r=4, fill=GREEN, stroke="none"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>'


def text(x, y, word, color=INK, align="middle", *, role="object"):
    if word == "":
        return ""
    return (f'<text x="{x}" y="{y}" text-anchor="{align}" fill="{color}" '
            f'data-role="{role}">{escape(str(word))}</text>')


def row(items):
    return "\n".join(items)


def series(points, color=GREEN):
    return row(dot(x, y, 3.8, color) for x, y in points)


def cells(rows, x, y, pitch, palette, gap=1):
    return row(box(x+j*pitch, y+i*pitch, pitch-gap, pitch-gap, palette[int(value)])
               for i, values in enumerate(rows) for j, value in enumerate(values))


def trace(values, x=30, y=92, step=20, color=GREEN):
    return path([(x+i*step, y-v) for i, v in enumerate(values)], color)


def axis(left="0", right="", top="", *, right_role="tick", top_role="tick"):
    return (path([(30, 16), (30, 92), (230, 92)], GRAY, 1) + text(30, 109, left, role="tick")
            + text(230, 109, right, align="end", role=right_role)
            + text(23, 21, top, align="end", role=top_role))


def samples():
    pixels = ["11111222222","11112223332","11122333333","11223334433",
              "12233444443","12333444433","22333333332","22223333222"]
    crop = cells(pixels, 64, 12, 12, [PAPER, "#f1f1ef", "#c5cac8", "#88928e", "#36453f"], 0)
    yield "sample", crop + text(53, 28, "S7", GREEN, "end")
    yield "mask", cells([[int(int(c) >= 3) for c in r] for r in pixels], 64, 12, 12,
                        [FAINT, GREEN]) + text(211, 29, "0", role="legend") + text(211, 63, "1", role="legend")
    outline = [(36, 59), (76, 29), (112, 38), (168, 13), (220, 41), (183, 67),
               (166, 96), (120, 80), (79, 102), (36, 59)]
    yield "landmarks", path(outline, GRAY, 1.4, MINT) + row(
        dot(*outline[i], 5, RUST) + text(outline[i][0], outline[i][1]+dy, name)
        for i, dy, name in [(1, -10, "P"), (4, -11, "Q"), (7, 21, "R")])
    yield "bounding-box", crop + box(123, 47, 62, 38, "none", RUST, 2.5) + text(213, 69, "A") + line(186, 65, 203, 65, RUST, 1)
    yield "contour", path(outline) + arrow(112, 38, 145, 23, RUST) + dot(36, 59)
    hull = [(30, 61), (58, 21), (166, 12), (227, 53), (172, 99), (68, 91), (30, 61)]
    cloud = series(hull[:-1] + [(66, 45), (72, 31), (89, 42), (140, 78), (148, 52),
                               (181, 53), (190, 65), (171, 40), (153, 64), (173, 79)])
    yield "point-cloud", cloud
    yield "convex-hull", path(hull, GREEN, 1.5, MINT) + cloud
    cube = path([(70, 37), (142, 37), (174, 13), (102, 13), (70, 37)], GREEN, 1, MINT)
    cube += path([(142, 37), (174, 13), (174, 85), (142, 109), (142, 37)], GREEN, 1, "#87b0a6")
    yield "voxel", cube + box(70, 37, 72, 72, PAPER, GREEN) + text(106, 77, "i, j, k", role="formula")
    yield "mesh", (path(outline, GREEN, 1.4, MINT) + series(outline) +
                   row(line(*outline[a], *outline[b], GREEN, 1.2)
                       for a, b in [(0, 2), (2, 8), (2, 7), (2, 5), (3, 5), (5, 7)]))
    yield "spectrum", axis("0", "10 Hz", "1") + row(
        line(30+i*20, 92, 30+i*20, 92-v, GREEN, 5)
        for i, v in enumerate([0, 5, 12, 70, 18, 3, 5, 43, 7, 3, 2]) if v)
    yield "token-sequence", row(
        box(x, 41, w, 38, MINT if i != 1 else SAND) + text(x+w/2, 65, s) + text(x+w/2, 31, i)
        for i, (x, w, s) in enumerate([(21, 67, "re"), (91, 71, "##use"), (165, 74, "re")]))


def dynamics():
    times = [39, 61, 64, 93, 146, 174, 182, 223]
    values = [12, 21, 20, 48, 40, 55, 68, 57, 40, 22, 29]
    yield "trajectory", axis("0", "10 s") + trace(values) + series(
        [(30+i*20, 92-v) for i, v in enumerate(values)])
    yield "event-train", (line(30, 68, 230, 68, GRAY, 1) + text(30, 90, "0", role="tick") +
                          text(230, 90, "10 s", role="tick") + row(line(x, 33, x, 68) for x in times))
    yield "spike-raster", axis("0", "10 s") + row(
        text(18, 29+i*18, i+1, role="tick") + row(line(x, 18+i*18, x, 30+i*18) for x in trial)
        for i, trial in enumerate([times, [51, 94, 101, 113, 178, 193], [56, 93, 174], [92, 117, 181]]))
    yield "interval-track", (axis("0", "10 s") + box(46, 28, 110, 18, GREEN)
                             + box(101, 57, 89, 18, RUST) + text(19, 41, "A") + text(19, 71, "B"))
    yield "step-response", (axis("0", "10 s") + path([(30, 85), (70, 85), (70, 40), (230, 40)],
                            RUST, 1.5, "none", "4 3") + trace([7, 7, 7, 36, 70, 58, 47, 49, 53, 52, 52]))
    spiral = [(130+90*cos(i/10)*exp(-i/90), 60-50*sin(i/10)*exp(-i/90)) for i in range(210)]
    yield "phase-portrait", (line(30, 60, 230, 60, FAINT) + line(130, 8, 130, 109, FAINT)
                             + path(spiral) + arrow(*spiral[9], *spiral[11], RUST)
                             + text(240, 65, "x", role="symbol") + text(118, 17, "v", role="symbol"))
    yield "recurrence-map", (cells([[int((i+j)%4 == 1) for i in range(10)] for j in range(10)],
                                    85, 9, 9, [FAINT, GREEN]) + text(129, 114, "time", role="axis_label")
                             + text(57, 53, "time", role="axis_label") + arrow(57, 39, 57, 19))
    yield "spectrogram", (axis("0", "2 s", "Hz", top_role="axis_label") + cells(
        [[max(0, 4-round(abs(6-i-.35*j)*2)) for j in range(20)] for i in range(7)],
        31, 21, 10, ["#f2f5f4", MINT, "#96bfb5", "#548d80", GREEN]))
    yield "lag-correlation", (line(30, 56, 230, 56, GRAY, 1) + text(16, 60, "0", role="tick")
                              + text(30, 113, "0", role="tick") + text(215, 113, "lag 10", role="tick") + row(
        line(30+20*i, 56, 30+20*i, 56-v, GREEN if v >= 0 else RUST, 4)
        for i, v in enumerate([43, 12, -22, -13, 12, 26, 6, -16, -6, 5, 14])))
    cycle = [(130+r*sin(i*pi/6), 60-r*cos(i*pi/6))
             for i, r in enumerate([34, 27, 17, 21, 39, 46, 31, 24, 25, 29, 26, 36])]
    yield "seasonal-cycle", (dot(130, 60, 49, PAPER, FAINT) + path(cycle+[cycle[0]], GREEN, 2, MINT)
                             + dot(130, 60, 2.5) + text(62, 65, "Oct", role="tick") + text(199, 65, "Apr", role="tick")
                             + text(59, 24, "Jan", role="tick") + line(77, 21, 130, 26, GRAY, 1) + dot(130, 26, 4, RUST))


def geometry():
    yield "field", cells([[max(0, 5-round(sqrt((i-4)**2+(j-7)**2))) for j in range(16)]
                          for i in range(8)], 34, 12, 12,
                         ["#f1f5f4", MINT, "#acd0c7", "#7baca0", "#467e73", GREEN])
    yield "prediction-set", (dot(115, 60, 49, MINT, GREEN) + series([(85, 55), (120, 36), (129, 77)])
                             + dot(176, 80, 4, PAPER, RUST) + text(203, 85, "out", role="condition") + text(109, 66, "in", role="condition"))
    yield "level-set", (dot(111, 60, 49, "none", GREEN) + dot(111, 60, 2)
                        + line(160, 60, 172, 60, GRAY, 1) + text(177, 64, "r = 49", align="start", role="formula"))
    yield "vector-field", row(arrow(x, y, x+(y-60)*.34, y-(x-130)*.23, GREEN, 1.5)
                              for x in range(50, 211, 32) for y in [29, 50, 71, 92])
    yield "gradient", (dot(105, 63, 44, "none", FAINT) + dot(105, 63, 25, "none", GREEN)
                       + dot(130, 63, 4) + arrow(130, 63, 193, 63, RUST) + text(163, 48, "∇f", RUST, role="formula")
                       + text(106, 67, "f", role="symbol") + text(93, 117, "f increases outwards", role="annotation"))
    yield "basis", (arrow(64, 90, 211, 90) + arrow(64, 90, 108, 19, RUST) + dot(64, 90)
                    + text(203, 108, "u", role="symbol") + text(123, 22, "v", role="symbol"))
    yield "voronoi", (box(40, 12, 180, 96, PAPER, GRAY)
                      + path([(40, 12), (130, 12), (130, 56), (78, 108), (40, 108)], "none", 0, MINT)
                      + path([(78, 108), (130, 56), (182, 108)]) + line(130, 12, 130, 56)
                      + series([(98, 56), (162, 56), (130, 88)]))
    yield "projection", (line(28, 89, 232, 89, GRAY, 1) + arrow(50, 89, 180, 21)
                         + arrow(50, 89, 180, 89, RUST) + line(180, 21, 180, 89, GRAY, 1.4, "none", "4 3")
                         + path([(169, 89), (169, 78), (180, 78)], GRAY, 1) + text(117, 108, "projection", role="annotation"))
    yield "geodesic", (box(95, 34, 70, 71, FAINT) + line(30, 61, 230, 61, RUST, 1.5, "none", "4 3")
                       + path([(30, 61), (95, 34), (165, 34), (230, 61)])
                       + series([(30, 61), (230, 61)]) + text(130, 84, "barrier"))


def arrays():
    colors = [FAINT, MINT, "#7fb0a5", GREEN]
    yield "matrix", (cells(["122310", "011032", "330123", "013222"], 70, 28, 20, colors)
                     + box(129, 67, 21, 21, "none", RUST, 2)
                     + text(139, 20, "j", role="symbol") + text(58, 82, "i", role="symbol"))
    yield "tensor-slice", row(
        box(x-2, y-2, 103, 63, PAPER, RUST if i == 1 else GRAY) +
        cells(["32100", "01231", "11320"], x, y, 20, colors if i == 1 else [FAINT]*4)
        for i, (x, y) in enumerate([(101, 10), (77, 29), (53, 48)])) + text(213, 96, "k = 1", RUST, role="formula") + line(179, 85, 193, 91, RUST, 1)
    yield "permutation", row(
        text(70, 25+25*i, c) + line(84, 21+25*i, 176, 21+25*j, RUST if i == 0 else GREEN)
        + text(190, 25+25*j, c) for i, (c, j) in enumerate(zip("ABCD", [2, 0, 3, 1])))
    yield "embedding", (series([(46, 56), (57, 57), (52, 72), (85, 80), (77, 67), (109, 88),
                                (140, 39), (156, 25), (172, 35), (188, 24), (206, 44)])
                        + dot(151, 46, 7, PAPER, RUST) + dot(151, 46, 3, RUST)
                        + text(151, 71, "S7", RUST))
    yield "covariance-ellipse", ('<g transform="rotate(-22 130 60)"><ellipse cx="130" cy="60" '
                                 'rx="94" ry="29" fill="#d5e6e2" stroke="#024638"/>'
                                 + line(36, 60, 224, 60) + line(130, 31, 130, 89, RUST) + dot(130, 60) + '</g>')
    yield "feature-vector", line(135, 10, 135, 99, GRAY, 1) + text(135, 114, "0", role="tick") + row(
        text(38, 26+22*i, label) + box(min(135, 135+v), 15+22*i, abs(v), 13, GREEN if v > 0 else RUST)
        for i, (label, v) in enumerate(zip("abcd", [47, -66, 85, -23])))
    yield "stencil", row(box(82+32*j, 12+32*i, 31, 31, SAND if v < 0 else MINT if v else FAINT)
                         + text(97+32*j, 32+32*i, v)
                         for i, r in enumerate([[0,1,0], [1,-4,1], [0,1,0]]) for j, v in enumerate(r))
    yield "attention", text(31, 66, "q", role="symbol") + row(
        box(48+i*51, 43, 50, 36, colors[i]) + text(73+i*51, 65, v, PAPER if i == 3 else INK)
        + text(73+i*51, 33, k) for i, (k, v) in enumerate(zip("ABCD", [0, 0.1, 0.2, 0.7])))
    yield "decomposition", (box(28, 27, 33, 66) + text(44, 65, "A", role="formula") + text(77, 65, "×", role="formula")
                            + box(93, 27, 55, 33, SAND) + text(121, 48, "B", role="formula") + text(163, 65, "=", role="formula")
                            + box(179, 27, 55, 66, MINT, GREEN) + text(207, 65, "AB", role="formula"))
    yield "kernel", (axis("−3", "3") + path([(130+i, 92-68*exp(-.5*(i/33)**2)) for i in range(-99, 100)])
                     + line(130, 92, 130, 24, GRAY, 1, "none", "3 3")
                     + line(130, 51, 163, 51, RUST) + text(151, 69, "σ", RUST, role="symbol") + text(130, 109, "0", role="tick"))


def node(x, y, word, fill=MINT, role="object"):
    return dot(x, y, 16, fill, GREEN) + text(x, y+5, word, role=role)


def graph():
    yield "operation", (text(30, 65, "x", role="symbol") + arrow(46, 60, 90, 60) + box(94, 40, 72, 40)
                        + text(130, 65, "x^2", role="formula") + arrow(169, 60, 214, 60) + text(230, 65, "y", role="symbol"))
    yield "edges", (arrow(46, 40, 124, 40) + text(138, 45, "data", align="start", role="legend")
                    + line(46, 78, 124, 78, GRAY, 2, "none", "5 4") + text(138, 83, "constraint", align="start", role="legend"))
    yield "node", (node(130, 60, "A") + line(69, 28, 116, 52) + line(69, 92, 116, 68)
                   + line(146, 60, 204, 60) + text(56, 31, "p") + text(56, 96, "q") + text(216, 65, "r"))
    yield "hyperedge", ('<ellipse cx="110" cy="60" rx="79" ry="42" fill="#d5e6e2" stroke="#024638"/>'
                         + series([(67, 46), (110, 80), (155, 55), (220, 63)]) + text(113, 43, "H"))
    tree = [(130, 18), (82, 57), (178, 57), (48, 96), (116, 96), (178, 96)]
    yield "tree", row(line(*tree[i], *tree[j]) for i, j in [(0,1), (0,2), (1,3), (1,4), (2,5)]) + series(tree)
    yield "component", row(path(points) + series(points) + text(x, 102, name)
                           for points, x, name in [([(38,65),(61,28),(95,67),(38,65)], 64, "A"),
                                                   ([(154,32),(175,68),(216,48)], 178, "B")])
    yield "queue", (arrow(28, 59, 62, 59) + arrow(198, 59, 232, 59)
                    + text(38, 85, "in") + text(218, 85, "out") +
                    row(box(68+42*i, 40, 40, 38, SAND if i == 2 else MINT)
                        + text(88+42*i, 64, v) for i, v in enumerate("CBA")))
    yield "stack", (row(box(78, 19+29*i, 68, 27, SAND if i == 0 else MINT)
                        + text(112, 37+29*i, v) for i, v in enumerate("CBA"))
                    + arrow(192, 32, 151, 32) + text(209, 37, "top", role="annotation"))
    yield "gate", (text(38, 65, "0.7") + arrow(56, 60, 84, 60) + box(87, 43, 65, 34)
                   + text(119, 65, "≥ 0.5", role="formula") + arrow(152, 60, 200, 27, RUST)
                   + line(152, 60, 200, 93, GRAY, 1.5, "none", "4 4")
                   + text(218, 32, "yes", RUST, role="condition") + text(218, 98, "no", role="condition"))
    yield "memory-bank", (row(text(92, 28+24*i, i, role="tick") + box(105, 12+24*i, 82, 22, SAND if i == 2 else MINT)
                               + text(146, 28+24*i, value) for i, value in enumerate(["K", "A", "T", "G"]))
                          + text(36, 76, "read", role="annotation") + arrow(57, 71, 77, 71, RUST))


def distribution():
    yield "weights", (box(30, 45, 180, 29, GREEN) + box(210, 45, 20, 29, RUST)
                      + text(120, 64, "90%", PAPER) + text(220, 37, "10%", RUST))
    yield "histogram", axis("0", "8") + row(
        box(31+i*25, 92-h, 24, h, GREEN) for i, h in enumerate([16, 24, 48, 64, 49, 31, 8, 16]))
    curve = [(130+i, 92-72*exp(-.5*(i/30)**2)) for i in range(-100, 101)]
    yield "density", (axis("−3", "3") + path([(100,92)]+curve[70:131]+[(160,92)], "none", 0, SAND)
                      + path(curve) + text(130, 109, "0", role="tick"))
    yield "ecdf", (axis("0", "10", "1") + path([(30,92), (70,92), (70,73), (90,73), (90,35),
                                             (190,35), (190,16), (230,16)]) + series([(70,73),(90,35),(190,16)]))
    yield "quantiles", (line(38, 59, 222, 59) + line(38, 46, 38, 72) + line(222, 46, 222, 72)
                        + box(73, 36, 110, 46, MINT, GREEN) + line(112, 36, 112, 82, RUST, 3)
                        + text(73, 100, "Q_1", role="symbol") + text(183, 100, "Q_3", role="symbol") + text(112, 27, "median"))
    yield "interval", (line(74, 18, 74, 89, GRAY, 1, "none", "4 3") + text(74, 105, "0", role="tick")
                       + line(52, 59, 204, 59) + dot(137, 59, 6) + text(137, 37, "95% CI")
                       + line(52, 51, 52, 67) + line(204, 51, 204, 67))
    yield "survival", (axis("0", "days", "1", right_role="axis_label") + path([(30,16),(63,16),(63,35),(145,35),(145,63.5),(228,63.5)])
                       + line(102, 29, 102, 41, RUST) + line(228, 57, 228, 70, RUST))
    yield "dotplot", axis("0", "10") + row(dot(30+20*i, 85-11*j, 4.5)
                                         for i, n in enumerate([0,2,1,4,6,1,0,1,4,2]) for j in range(n))
    yield "simplex", (path([(50,99),(130,15),(210,99),(50,99)], GREEN, 1.5, MINT) + dot(130, 57, 5, RUST)
                      + text(37, 104, "A") + text(145, 17, "B") + text(224, 104, "C")
                      + text(130, 83, "¼, ½, ¼"))
    yield "missingness", (cells(["11011","10011","11111","11110","11110"], 46, 12, 19, [FAINT,GREEN], 2)
                          + box(158, 38, 13, 13, GREEN) + text(179, 49, "seen", align="start", role="legend")
                          + box(158, 69, 13, 13, FAINT) + text(179, 80, "missing", align="start", role="legend"))


def diagnostics():
    yield "residual", (axis("0", "x", right_role="symbol") + line(30, 82, 230, 32) + arrow(150, 52, 150, 24, RUST)
                       + dot(150, 18, 4, RUST) + dot(150, 52) + text(163, 34, "e", RUST, role="symbol"))
    unit = axis("0", "1", "1")
    chance = line(30, 92, 230, 16, GRAY, 1, "none", "5 3")
    yield "calibration", (unit + chance + series([(46,84), (85,78), (120,65), (163,54), (210,27)])
                          + text(104, 109, "predicted", role="axis_label") + text(76, 24, "observed", role="axis_label"))
    yield "confusion", (text(104, 17, "prediction") + text(76, 34, "−") + text(128, 34, "+")
                        + text(37, 60, "−") + text(37, 96, "+") + text(179, 60, "true −", align="start")
                        + text(179, 96, "true +", align="start") + row(
        box(x, y, 50, 34, MINT if v > 5 else SAND) + text(x+25, y+22, v)
        for x, y, v in [(51,39,23), (103,39,2), (51,75,4), (103,75,11)]))
    yield "roc", (unit + chance + path([(30,92),(30,54),(80,54),(80,35),(130,35),(130,16),(230,16)])
                  + text(130, 109, "FPR", role="axis_label") + text(207, 70, "TPR", role="axis_label"))
    yield "precision-recall", (unit + line(30,54,230,54,GRAY,1,"none","5 3")
                               + path([(80,16),(130,16),(130,41.33),(180,35),(180,46.4),(230,41.33),(230,54)])
                               + text(130, 109, "recall", role="axis_label") + text(125, 78, "precision", role="axis_label"))
    yield "learning-curve", (axis("0", "step", right_role="axis_label") + trace([67, 44, 33, 26, 24, 18, 16, 14, 12, 11, 10])
                             + trace([73, 54, 44, 35, 31, 35, 41, 46, 48, 52, 56], color=RUST)
                             + text(178, 25, "validation", RUST, role="legend") + text(177, 72, "train", GREEN, role="legend"))
    yield "resource-budget", (box(30, 44, 200, 30, PAPER, GRAY) + box(30, 44, 120, 30, GREEN)
                              + box(150, 44, 50, 30, SAND) + text(90, 64, "12", PAPER)
                              + text(175, 64, "5") + text(215, 64, "3") + text(215, 34, "free")
                              + text(130, 97, "20 GiB budget", role="annotation"))
    yield "pareto", (axis("0", "cost", right_role="axis_label") + text(63, 21, "error", role="axis_label") +
                     series([(55,39), (77,58), (141,73), (205,82)]) +
                     row(dot(x, y, 4, PAPER, GRAY) for x,y in [(84,31),(109,45),(151,59),(192,46)])
                     + arrow(222, 50, 200, 68, RUST))
    yield "waterfall", (axis("0") + box(43, 60, 36, 32, GRAY) + box(90, 28, 36, 32, GREEN)
                        + box(137, 28, 36, 16, RUST) + box(184, 44, 36, 48, INK)
                        + row(text(61+47*i, y, s) for i, (s, y) in enumerate([(2,53),("+2",21),("−1",21),(3,37)]))
                        + row(line(x, y, x+11, y, GRAY, 1) for x, y in [(79,60),(126,28),(173,44)]))
    yield "rank", row(text(59, 31+i*33, f"{i+1}. {name}") + text(201, 31+j*33, f"{j+1}. {name}")
                      + line(82, 26+i*33, 178, 26+j*33, RUST if j == 0 else GREEN)
                      for i, (name,j) in enumerate(zip("ABC", [1,2,0])))


def causal():
    yield "latent", (arrow(113, 38, 74, 75) + arrow(147, 38, 186, 75)
                     + '<circle cx="130" cy="26" r="17" fill="none" stroke="#68737d" stroke-dasharray="4 3"/>'
                     + text(130, 31, "U", role="symbol") + node(60, 89, "X", role="symbol") + node(200, 89, "Y", role="symbol"))
    yield "intervention", (node(40, 60, "U", role="symbol") + line(59, 60, 90, 60, GRAY, 1, "none", "4 3")
                           + line(69, 53, 80, 67, RUST) + line(69, 67, 80, 53, RUST)
                           + box(93, 44, 75, 32, SAND) + text(130, 64, "do(X = 1)", role="formula")
                           + arrow(170, 60, 201, 60) + node(221, 60, "Y", role="symbol"))
    yield "counterfactual", (text(55, 65, "unit 7") + row(
        line(84, 60, 117, y, GRAY, 1.5) + text(154, y+4, name, role="formula") + node(210, y, v, fill)
        for y, name, v, fill in [(30,"Y(1)",5,MINT), (90,"Y(0)","?",PAPER)]))
    yield "collider", (node(63, 30, "X", role="symbol") + node(197, 30, "Y", role="symbol") + node(130, 87, "C", SAND, role="symbol")
                       + arrow(78, 43, 114, 74) + arrow(182, 43, 146, 74))
    yield "instrument", (node(40, 60, "Z", SAND, role="symbol") + node(130, 60, "X", role="symbol") + node(220, 60, "Y", role="symbol")
                         + arrow(60, 60, 110, 60) + arrow(150, 60, 200, 60) + text(44, 95, "candidate", role="annotation"))
    yield "cohort", (axis("0", "month", right_role="axis_label") + line(217, 13, 217, 94, RUST)
                     + row(box(44+i*41, 21+23*i, 173-i*41, 13, GREEN) + text(18, 32+23*i, c)
                           for i, c in enumerate("ABC")))
    yield "dose-response", axis("0", "10 mg") + series([(30,85), (50,67), (70,44), (130,31), (230,27)])
    yield "censor", (line(32, 36, 122, 36) + line(122, 28, 122, 44, RUST)
                     + text(133, 40, "censored", align="start", role="legend") + line(32, 78, 164, 78)
                     + dot(164, 78, 5) + text(175, 82, "event", align="start", role="legend"))
    yield "risk-set", (line(129, 22, 129, 106, RUST, 1, "none", "4 3") + text(129, 16, "2 at risk", role="annotation")
                       + row(line(x, y, u, y, GREEN if x < 129 <= u else GRAY)
                             + (dot(129, y, 5, PAPER, RUST) if x < 129 <= u else "")
                             for x, u, y in [(34,100,36), (46,205,57), (75,169,78), (155,222,99)]))
    yield "randomization", (node(52, 60, "i", role="symbol") + arrow(70, 56, 193, 27) + arrow(70, 64, 193, 93)
                            + text(125, 31, "2/3", role="formula") + text(125, 98, "1/3", role="formula")
                            + node(214, 24, "A") + node(214, 96, "B"))


def specimen(entry, drawing, profile="diagnostic"):
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 120" width="260" height="120" role="img">
<title>{escape(entry['name'])}</title>
<desc>Illustrative synthetic example. {escape(entry['purpose'])}</desc>
<g stroke-linejoin="round" stroke-linecap="round">
{drawing}
</g>
</svg>
"""
    return preview(svg, profile=profile, fraction=2/3)


def index(entries):
    sections = []
    nav = []
    for number, group in enumerate(dict.fromkeys(e["group"] for e in entries.values()), 1):
        nav.append(f'<a href="#group-{number}">{escape(group)}</a>')
        sections.append(f'<h2 id="group-{number}">{escape(group)}</h2><div class="grid">')
        for key, e in entries.items():
            if e["group"] != group:
                continue
            fields = {"Inputs": ", ".join(e["inputs"]), "Combine": e["combine"],
                      "Preserve": e["invariant"], "Limit": e["avoid"]}
            details = "".join(f"<dt>{n}</dt><dd>{escape(value)}</dd>" for n, value in fields.items())
            sections.append(f"""<article id="{key}"><h3><a href="#{key}">{escape(e['name'])}</a></h3>
<a href="{key}.svg"><img src="{key}.svg" alt="{escape(e['purpose'])}"></a>
<p>{escape(e['purpose'])}</p><dl>{details}</dl><a href="{key}.svg">{key}.svg</a>{study_links("L2", key)}</article>""")
        sections.append("</div>")
    return """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Scientific primitives · SciVisRecipe</title>
<style>
body{margin:auto;max-width:1380px;padding:2em;color:#2d3236;font:16px/1.5 Arial,sans-serif}
h1,h2,h3{font-weight:400;margin:0}h1,h2{font-family:Georgia,serif}h2{margin-top:2em}
a{color:#024638;text-underline-offset:.2em}nav{display:flex;flex-wrap:wrap;gap:.5em 2em}
header{max-width:75ch}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr));gap:2em}
article{border-top:1px solid #bccac7;margin-top:1em;padding:.8em 0;font-size:15px}
article:target{border-color:#bf5700;background:#fffbf6}img{display:block;margin:.8em auto;max-width:100%}
dt{color:#024638;float:left;clear:left}dd{margin:0 0 .55em 5em}p{max-width:70ch}
</style><header><h1>Scientific primitives</h1>
<p>Choose a scientific object, then check which measurements and assumptions it needs.
Open a drawing to edit the SVG. These original, synthetic sketches isolate one visual idea each.
Supply the full scales, units, uncertainty and caption when adapting one for a paper.</p>
<p>Green often carries the object and orange a selected part or contrast. Assign new colors by meaning
when combining objects. Live text follows the local browser font stack. Check it again after export.</p>
<p><a href="../studies/index.html">From symbol to complete figure</a> ·
<a href="../../docs/preview-type.md">How live preview type works</a></p>
<p><a href="../index.html">Stylebook</a> · <a href="../../knowledge/primitives.json">Catalog and provenance</a> ·
<a href="../../scripts/primitives.py">Drawing source</a></p></header><nav>""" + "\n".join(nav) + "</nav><main>" + "\n".join(sections) + "</main></html>\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check the generated files without writing.")
    args = parser.parse_args()
    entries = json.loads((ROOT / "knowledge/primitives.json").read_text(encoding="utf-8"))
    drawings = {}
    for group in (samples, dynamics, geometry, arrays, graph, distribution, diagnostics, causal):
        for key, body in group():
            if key in drawings or body in drawings.values():
                raise ValueError(f"Duplicate specimen {key}")
            drawings[key] = body
    if drawings.keys() != entries.keys():
        raise ValueError(drawings.keys() ^ entries.keys())
    outputs = {}
    for key, body in drawings.items():
        profile = "theory" if key in {"basis", "operation", "matrix", "gradient"} else "diagnostic"
        outputs[BOOK / f"{key}.svg"] = specimen(entries[key], body, profile)
    outputs[BOOK / "index.html"] = index(entries)
    if not args.check:
        BOOK.mkdir(exist_ok=True, parents=True)
    for target, data in outputs.items():
        if args.check:
            if target.read_text(encoding="utf-8") != data:
                raise SystemExit(f"Outdated file {target}")
        else:
            target.write_text(data, encoding="utf-8")
    print(f"{len(drawings)} distinct SVG specimens and index {'verified' if args.check else 'built'}")


if __name__ == "__main__":
    main()
