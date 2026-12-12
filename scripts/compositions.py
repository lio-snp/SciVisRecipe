"""Rebuild the editable composition miniatures and the offline L4 guide.

Run python3 scripts/compositions.py from a checkout. All examples are original
constructions. Coordinates are in the 420 by 180 SVG frame, including labels.
"""

import json
from html import escape
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .svg_type import preview, study_links
else:
    from svg_type import preview, study_links

ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "stylebook" / "compositions"
INK, FAINT, RULE = "#183642", "#4e6671", "#a6b9be"
TEAL, MINT = "#00655e", "#d5ebe4"
RUST, PEACH = "#ac450d", "#ffdfbc"
WHITE = "#ffffff"


class Scene:
    def __init__(self, item):
        self.parts = [
            '<svg xmlns="http://www.w3.org/2000/svg" width="420" height="180" '
            'viewBox="0 0 420 180" '
            'stroke-linecap="round" stroke-linejoin="round">',
            f'<title>{escape(item["title"])}</title>',
            f'<desc>Illustrative example. {escape(item["example"])}</desc>',
            '<defs><marker id="tip" markerWidth="7" markerHeight="7" refX="6" '
            'refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#183642"/>'
            '</marker></defs>',
        ]
        self.box(0, 0, 420, 180, WHITE)

    def label(self, x, y, text, color=INK, anchor="middle", *, role="object"):
        self.parts.append(f'<text x="{x}" y="{y}" fill="{color}" '
                          f'data-role="{role}" text-anchor="{anchor}">{escape(str(text))}</text>')

    def line(self, coords, color=INK, width=1.6, dashed=False, arrow=False):
        points = " ".join(f"{x:g},{y:g}" for x, y in coords)
        style = ' stroke-dasharray="4 4"' if dashed else ''
        if arrow:
            style += ' marker-end="url(#tip)"'
        self.parts.append(f'<polyline points="{points}" stroke="{color}" '
                          f'stroke-width="{width}" fill="none"{style}/>')

    def box(self, x, y, w, h, fill, border="none"):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" '
                          f'fill="{fill}" stroke="{border}" stroke-width="1.5"/>')

    def dot(self, x, y, r=5, fill=TEAL, border="none"):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" '
                          f'stroke="{border}" stroke-width="1.8"/>')

    def grid(self, x, y, size, rows, selected=()):
        for i, row in enumerate(rows):
            for j, value in enumerate(row):
                u, v = x + size*j, y + size*i
                hot = (i, j) in selected
                self.box(u, v, size-2, size-2, PEACH if hot else MINT,
                         RUST if hot else "none")
                self.label(u+size/2-1, v+size/2+4, value, RUST if hot else INK)

    def save(self, path):
        profile = "diagnostic"
        if path.stem in {"proof-bound", "local-warp", "operator-map"}:
            profile = "theory"
        elif path.stem in {"typed-flow", "structural-contrast", "tensor-slice"}:
            profile = "architecture"
        svg = preview("\n".join(self.parts + ["</svg>"]), profile=profile)
        path.write_text(svg, encoding="utf-8")


def group_comparison(s):
    for i, (name, count, n) in enumerate([("A", 16, 16), ("B", 1, 4), ("Pool", 17, 20)]):
        y = 39 + 43*i
        s.label(58, y+5, name, anchor="end")
        s.line([(76, y), (316, y)], RULE, 1)
        s.dot(76 + 240*count/n, y, 6, RUST if i == 1 else TEAL)
        s.label(365, y+5, f"{count}/{n}", role="annotation")
    s.line([(280, 17), (280, 138)], TEAL, 1.4, True)
    for k in range(5):
        s.label(76+60*k, 161, f"{25*k}%", role="tick")


def nested_exceptions(s):
    for j in range(8):
        for i in range(4):
            x, y = 35+33*j, 29+33*i
            s.box(x, y, 31, 31, MINT if j < 6 else PEACH)
            if (i, j) in [(2, 1), (0, 7), (1, 6), (3, 7)]:
                s.line([(x+10, y+10), (x+21, y+21)], INK, 2.5)
                s.line([(x+10, y+21), (x+21, y+10)], INK, 2.5)
    s.line([(232, 28), (232, 159)], FAINT, 1.5)
    s.label(132, 21, "A · 24", role="condition")
    s.label(267, 21, "B · 8", role="condition")
    s.label(357, 73, "×  miss", role="legend")
    s.label(357, 104, "4 of 32", role="annotation")


def error_geometry(s):
    s.dot(119, 97, 64, MINT, TEAL)
    s.line([(28, 97), (215, 97)], FAINT, 1)
    s.line([(119, 14), (119, 169)], FAINT, 1)
    s.line([(119, 97), (167, 33)], RUST, 2)
    s.line([(167, 33), (230, 33), (252, 53)], RUST, 1)
    s.dot(167, 33, 5, WHITE, RUST)
    s.label(270, 58, "P = (3, 4)", RUST, "start", role="formula")
    s.label(110, 115, "0", role="tick")
    s.label(94, 135, "r = 4", TEAL, role="formula")
    s.label(311, 102, "√(3^2 + 4^2) = 5", role="formula")
    s.label(311, 128, "5 > 4", RUST, role="formula")


def time_alignment(s):
    s.line([(145, 27), (145, 140)], RULE, 1.5, True)
    s.line([(45, 135), (362, 135)], FAINT, 1)
    for name, values, color in [("A", [0, 0, 5, 2, 1, 0, 0], TEAL),
                                ("B", [0, 0, 1, 4, 2, 0, 0], RUST)]:
        pts = [(45+50*j, 135-18*v) for j, v in enumerate(values)]
        s.line(pts, color, 2, name == "B")
        x, y = pts[values.index(max(values))]
        s.dot(x, y, 4, color)
        s.label(x+16, y-6, name, color)
    for j in range(7):
        s.label(45+50*j, 157, j-2, role="tick")
    s.label(145, 21, "event", role="condition")
    s.label(385, 157, "lag", role="axis_label")


def operator_map(s):
    s.line([(45, 20), (45, 141), (251, 141)], FAINT, 1)
    s.line([(45, 141), (195, 41)], INK, 2.4, arrow=True)
    s.line([(45, 141), (195, 91)], TEAL, 2.4)
    s.dot(195, 91)
    s.line([(195, 47), (195, 84)], RUST, 1.5, True)
    s.label(219, 45, "(3, 2)", anchor="start")
    s.label(219, 96, "(3, 1)", TEAL, "start")
    s.label(336, 70, "y ↦ y/2", RUST, role="formula")
    s.label(195, 161, "x = 3", role="formula")


def indexed_coupling(s):
    s.grid(56, 37, 38, [[0, 1, 0], [1, 0, 1], [0, 1, 0]], [(1, 2), (2, 1)])
    for j, name in enumerate("ABC"):
        s.label(74+38*j, 27, name, role="axis_label")
        s.label(37, 60+38*j, name, role="axis_label")
    s.line([(269, 50), (322, 127)], TEAL, 2)
    s.line([(322, 127), (373, 50)], RUST, 3)
    s.line([(171, 93), (222, 93), (222, 159), (345, 159), (345, 92)], RUST, 1, True)
    for x, y, name in [(269, 50, "A"), (322, 127, "B"), (373, 50, "C")]:
        s.dot(x, y, 15, WHITE, RUST if name != "A" else TEAL)
        s.label(x, y+5, name)


def sample_correspondence(s):
    s.label(30, 74, "S")
    s.line([(56, 69), (379, 69)], FAINT, 1, True)
    s.label(394, 74, "0")
    points = []
    for j, val in enumerate([-1, 3, 1, -2, -1, 2]):
        x, y = 79+54*j, 69-16*val
        s.line([(x, y), (x, 126)], RULE, 1)
        s.box(x-20, 126, 40, 32, MINT if val > 0 else WHITE, TEAL)
        s.label(x, 147, int(val > 0))
        points.append((x, y))
    s.line(points, TEAL, 2.2)
    for x, y in points:
        s.dot(x, y, 4)


def state_sequence(s):
    for step in range(4):
        y = 31+39*step
        s.label(53, y+5, f"t = {step}", role="formula")
        for j in range(-4, 5):
            x = 236+34*j
            s.dot(x, y, 10, RUST if abs(j) == step else MINT if abs(j) < step else WHITE,
                  TEAL if abs(j) < step else RULE if abs(j) > step else RUST)


def scale_expansion(s):
    s.grid(18, 38, 26, [[1, 3, 1, 1], [5, 3, 1, 1], [4, 4, 2, 2], [4, 4, 2, 2]],
           [(0, 0), (0, 1), (1, 0), (1, 1)])
    s.line([(68, 38), (141, 20), (175, 20)], RUST, 1)
    s.line([(68, 89), (125, 89), (152, 108), (175, 108)], RUST, 1)
    s.grid(175, 20, 45, [[1, 3], [5, 3]], [(0, 0), (0, 1), (1, 0), (1, 1)])
    s.label(220, 141, "12 / 4 = 3", RUST, role="formula")
    s.line([(276, 66), (316, 66)], arrow=True)
    s.grid(324, 47, 38, [[3, 1], [4, 2]], [(0, 0)])


def typed_flow(s):
    s.dot(59, 48, 21, MINT)
    s.label(59, 53, "3")
    s.line([(84, 48), (190, 48)], arrow=True)
    s.label(137, 35, "× 2", role="formula")
    s.dot(218, 48, 21, MINT)
    s.label(218, 53, "6")
    s.label(218, 91, "prediction", TEAL)
    s.line([(243, 48), (350, 48), (350, 80)], INK, 1.5, True, True)
    s.label(350, 100, "(6 − 5)^2 = 1", role="formula")
    s.line([(243, 136), (350, 136), (350, 111)], INK, 1.5, True, True)
    s.dot(218, 136, 21, PEACH)
    s.label(218, 141, "5")
    s.label(176, 141, "target", RUST, "end")
    s.label(82, 112, "training only", FAINT, role="condition")
    s.line([(42, 125), (125, 125)], INK, 1.5, True)


def matched_intervention(s):
    for i, (name, u, x, y) in enumerate([("Observed", 2, 2, 3), ("Set X = 0", 2, 0, 1)]):
        v = 47+83*i
        s.label(21, v+5, name, anchor="start", role="condition")
        if i == 0:
            s.line([(168, v), (226, v)], arrow=True)
        else:
            s.line([(168, v), (226, v)], RULE, 1, True)
            s.line([(192, v-8), (202, v+8)], RUST, 2)
            s.line([(202, v-8), (192, v+8)], RUST, 2)
        s.line([(283, v), (340, v)], arrow=True)
        for j, val in enumerate([u, x, y]):
            px = 140 + 115*j
            s.dot(px, v, 25, PEACH if i and j == 1 else MINT)
            s.label(px, v+5, f"{'UXY'[j]} = {val}", role="symbol")


def field_location(s):
    for level in [3, 2, 1]:
        s.dot(102, 88, 24*level, MINT if level == 2 else WHITE, TEAL)
    s.line([(15, 88), (193, 88)], FAINT, 1, True)
    s.dot(150, 88, 5, RUST)
    s.label(138, 77, "P", RUST)
    s.label(102, 82, "0", role="tick")
    s.line([(225, 139), (393, 139)], FAINT, 1)
    s.line([(309+2.4*x, 139-0.12*x*x) for x in range(-30, 31)], TEAL, 2)
    s.line([(309, 91), (357, 91), (357, 139)], RUST, 1, True)
    s.dot(357, 91, 5, RUST)
    s.label(376, 96, "P", RUST)
    s.label(296, 96, "4", role="tick")
    s.label(357, 158, "2", role="tick")
    s.label(309, 158, "0", role="tick")
    s.label(308, 27, "y = 0", role="formula")


def resource_frontier(s):
    s.label(30, 23, "score", anchor="start", role="axis_label")
    s.line([(56, 33), (56, 137), (376, 137)], FAINT, 1)
    for score in (0, 50, 100):
        s.label(34, 142-score, score, FAINT, role="tick")
    for j, y in enumerate([105, 78, 54, 39]):
        x = 108+77*j
        s.line([(x, y-8), (x, y+8)], TEAL, 2)
        s.dot(x, y)
        s.dot(x, y+22, 5, WHITE, FAINT)
        s.label(x, 159, 10*(j+1), role="tick")
    s.label(379, 159, "ms", role="axis_label")


def gallery_pairs(s):
    s.label(126, 19, "source", role="condition")
    s.label(253, 19, "filtered", role="condition")
    for i, case in enumerate("AB"):
        y = 28+74*i
        s.label(48, y+35, case)
        for x in (76, 203):
            s.box(x, y, 100, 60, MINT)
            for j, row in enumerate(["011100", "110110", "011110", "001100"]):
                for k, pixel in enumerate(row):
                    if pixel == "1":
                        s.box(x+20+10*k, y+10+10*j, 10, 10, TEAL)
            if i == 0 and x == 76:
                s.box(x+80, y, 10, 10, TEAL)
    s.label(360, 63, "1 lost", RUST, role="annotation")
    s.label(360, 137, "intact", role="annotation")


def metric_profile(s):
    s.dot(146, 20)
    s.label(164, 25, "A", role="legend")
    s.box(228, 15, 10, 10, RUST)
    s.label(252, 25, "B", role="legend")
    for i, (name, a, b, lo, hi) in enumerate([("Recall % ↑", 74, 88, 60, 100),
                                             ("Precision % ↑", 95, 81, 60, 100),
                                             ("Time (ms) ↓", 14, 21, 0, 30)]):
        y = 60+47*i
        s.label(103, y+5, name, anchor="end", role="axis_label")
        s.line([(150, y), (350, y)], RULE, 1.3)
        s.label(127, y+5, lo, FAINT, role="tick")
        s.label(376, y+5, hi, FAINT, role="tick")
        for j, value in enumerate([a, b]):
            x = 150+200*(value-lo)/(hi-lo)
            if j:
                s.box(x-5, y-5, 10, 10, RUST)
            else:
                s.dot(x, y)
            s.label(x, y-10, value, RUST if j else TEAL, role="annotation")


def filtration(s):
    for j, r in enumerate([0, 1, 3]):
        x = 34+139*j
        for a, b in [(0, 1), (1, 4), (4, 5)]:
            if b-a <= r:
                s.line([(x+17*a, 39), (x+17*b, 39)], RUST if b-a == 3 else TEAL, 2.6)
        for i in [0, 1, 4, 5]:
            s.dot(x+17*i, 39)
        s.label(x+42, 22, f"r = {r}", role="formula")
    s.label(25, 69, "count", anchor="start", role="axis_label")
    s.line([(72, 80), (166, 80), (166, 114), (354, 114), (354, 131), (399, 131)], TEAL, 2.2)
    for r, n in [(0, 4), (1, 2), (3, 1)]:
        x, y = 72+94*r, 148-17*n
        s.dot(x, y, 4.5, RUST if r == 3 else TEAL)
        s.label(x, 159, r, role="tick")
        s.label(48, y+5, n, role="tick")
    s.line([(354, 45), (354, 123)], RUST, 1, True)
    s.label(395, 159, "r", role="symbol")


def structural_contrast(s):
    for i, name in enumerate(["Direct", "Skip"]):
        y = 35+101*i
        s.label(54, y+5, name, role="condition")
        s.label(122, y+5, "2")
        s.line([(140, y), (205, y)], arrow=True)
        s.dot(232, y, 21, MINT)
        s.label(232, y+5, "× 2", role="formula")
        s.line([(258, y), (302, y)], arrow=True)
        s.dot(324, y, 16, PEACH if i else WHITE, INK)
        s.label(324, y+5, "+" if i else "4")
        s.line([(345, y), (375, y)], arrow=True)
        s.label(390, y+5, 4 if not i else 6)
    s.line([(155, 136), (155, 87), (324, 87), (324, 119)], INK, 1.8, arrow=True)
    s.dot(155, 136, 4, RUST)
    s.label(232, 79, "x", RUST, role="symbol")


def phase_sweep(s):
    s.label(106, 24, "|a|", role="formula")
    for j, a in enumerate([0.5, 1.5]):
        s.label(78+58*j, 47, a, role="tick")
    for i, sign in enumerate(["+", "−"]):
        y = 57+52*i
        s.label(29, y+29, sign, role="tick")
        for j, symbol in enumerate(["D", "G"]):
            x = 51+58*j
            s.box(x, y, 54, 48, MINT if not j else PEACH)
            s.label(x+27, y+29, symbol)
    for k, a in enumerate([0.5, -1.5]):
        y = 76+56*k
        s.line([(223, y), (386, y)], RULE, 1)
        pts = [(230+37*t, y-(32 if not k else 6)*a**t) for t in range(5)]
        s.line(pts, TEAL if not k else RUST, 2)
        for x, v in pts:
            s.dot(x, v, 3, TEAL if not k else RUST)
        s.label(305, y-36, "D · decay" if not k else "G · growth", role="legend")
    s.line([(78, 57), (78, 53), (201, 53), (219, 44)], TEAL, 1.3, True)
    s.line([(163, 133), (215, 133)], RUST, 1.3, True)


def ablation_ladder(s):
    for k, title in enumerate(["Base", "A", "B"]):
        s.label(46+52*k, 24, title, role="condition")
    s.label(283, 24, "score", role="axis_label")
    for i, score in enumerate([71, 75, 76]):
        y = 52+45*i
        for k in range(3):
            s.dot(46+52*k, y, 9, TEAL if k <= i else WHITE, RULE if k > i else TEAL)
        s.line([(199, y), (339, y)], RULE, 1)
        x = 199+20*(score-70)
        s.dot(x, y, 5, INK)
        s.label(x, y-10, score, role="annotation")
        if i:
            s.label(383, y-17, "+4" if i == 1 else "+1", RUST, role="annotation")
    s.label(199, 167, "70", FAINT, role="tick")
    s.label(339, 167, "77", FAINT, role="tick")


def calibration_check(s):
    s.line([(75, 18), (75, 111), (325, 111)], FAINT, 1)
    s.line([(75, 111), (325, 18)], RULE, 1.5, True)
    s.label(53, 22, "1", role="tick")
    s.label(53, 115, "0", role="tick")
    s.label(32, 67, "rate", role="axis_label")
    for p, k, n in [(0.2, 1, 5), (0.5, 10, 20), (0.8, 3, 5)]:
        x = 75+250*p
        y = 111-93*k/n
        s.dot(x, y, 5, RUST if p == 0.8 else TEAL)
        s.label(x+13, y+10, f"{k}/{n}", anchor="start", role="annotation")
        s.label(x, 128, p, role="tick")
        s.box(x-18, 165-n*1.5, 36, n*1.5, TEAL)
    s.label(55, 161, "n", role="symbol")
    s.label(365, 128, "forecast", role="axis_label")


def solver_trace(s):
    s.label(47, 34, "step", role="axis_label")
    s.label(47, 78, "x", role="symbol")
    s.label(47, 145, "|x|", role="formula")
    s.line([(90, 149), (388, 149)], RUST, 1.4, True)
    s.label(369, 140, "1", RUST, role="annotation")
    for i, n in enumerate([8, 4, 2, 1]):
        x = 106+79*i
        s.label(x, 34, i, role="tick")
        s.dot(x, 73, 19, PEACH if i == 3 else MINT)
        s.label(x, 78, n)
        if i < 3:
            s.line([(x+24, 73), (x+56, 73)], arrow=True)
        s.box(x-10, 156-7*n, 20, 7*n, RUST if i == 3 else TEAL)
    s.label(343, 117, "stop", RUST, role="annotation")


def tensor_slice(s):
    for x, title, matrix in [(26, "Channel 1", [[1, 2], [4, 3]]),
                             (168, "Channel 2", [[2, 5], [3, 1]]),
                             (310, "Sum", [[3, 7], [7, 4]])]:
        s.grid(x, 48, 43, matrix, [(0, 1)])
        s.label(x+42, 33, title, role="condition")
    s.label(138, 95, "+", role="formula")
    s.label(280, 95, "=", role="formula")
    s.label(209, 160, "2 + 5 = 7", RUST, role="formula")


def local_warp(s):
    for j, offset in enumerate([35, 207]):
        for k in range(4):
            s.line([(offset+30*k, 130), (offset+30*(k+3*j), 40)], TEAL, 1.5)
            s.line([(offset+30*k*j, 130-30*k), (offset+30*(3+k*j), 130-30*k)], TEAL, 1.5)
        s.dot(offset+30*(1+2*j), 70, 6, RUST)
        s.label(offset+30*(1+2*j), 155, "(3, 2)" if j else "(1, 2)", RUST)
    s.label(213, 24, "(x + y, y)", role="formula")
    s.line([(143, 85), (210, 85)], arrow=True)


def paired_effects(s):
    for i, (a, b) in enumerate([(1, 4), (3, 2), (2, 3)]):
        y = 32+38*i
        s.label(40, y+5, "ABC"[i])
        s.line([(60+50*a, y), (60+50*b, y)], FAINT, 2)
        s.dot(60+50*a, y, 6, WHITE, TEAL)
        s.dot(60+50*b, y, 6, TEAL)
        s.label(348, y+5, f"{b-a:+d}", RUST if a > b else TEAL, role="annotation")
    for k in range(1, 5):
        s.label(60+50*k, 132, k, role="tick")
    s.label(349, 136, "Mean +1", role="annotation")
    s.dot(103, 157, 5, WHITE, TEAL)
    s.label(139, 162, "before", role="legend")
    s.dot(214, 157)
    s.label(244, 162, "after", role="legend")


def evidence_forest(s):
    s.label(170, 22, "difference", role="axis_label")
    s.label(349, 22, "95% CI", role="legend")
    s.line([(170, 32), (170, 140)], RULE, 1.6, True)
    for i, (lo, mid, hi) in enumerate([(1, 2, 3), (-1, 1, 3), (-3, -1, 1)]):
        y = 51+40*i
        s.label(35, y+5, "ABC"[i])
        s.line([(170+30*lo, y), (170+30*hi, y)], TEAL, 2)
        for v in (lo, hi):
            s.line([(170+30*v, y-5), (170+30*v, y+5)], TEAL, 1.4)
        s.dot(170+30*mid, y, 6)
        s.label(345, y+5, f"{mid} [{lo}, {hi}]", role="annotation")
    for k in [-3, 0, 3]:
        s.label(170+30*k, 160, k, role="tick")


def split_timeline(s):
    for i, end in enumerate([3, 5, 7]):
        y = 50+35*i
        s.label(39, y+17, f"Fold {i+1}", role="condition")
        for j in range(10):
            if i == 0:
                s.label(94+31*j, 38, j+1, role="tick")
            color = TEAL if j < end else RULE if j == end else RUST if j <= end+2 else WHITE
            s.box(80+31*j, y, 27, 22, color)
            if end < j <= end+2:
                s.line([(86+31*j, y+16), (101+31*j, y+6)], WHITE, 2)
    for i, (key, color) in enumerate([("train", TEAL), ("gap", RULE), ("test", RUST)]):
        s.box(95+100*i, 155, 17, 12, color)
        if key == "test":
            s.line([(299, 164), (307, 158)], WHITE, 1.8)
        s.label(138+100*i, 167, key, role="legend")


def failure_atlas(s):
    s.label(123, 20, "predicted", role="axis_label")
    s.label(36, 43, "true", FAINT, role="axis_label")
    for i, name in enumerate(["ring", "arc"]):
        s.label(94+i*58, 43, name)
        s.label(37, 84+57*i, name)
    s.grid(67, 51, 58, [[8, 2], [1, 9]], [(0, 1)])
    s.line([(183, 79), (217, 79), (250, 66)], RUST, 1.2)
    s.line([(217, 79), (250, 127)], RUST, 1.2)
    s.label(311, 24, "ring → arc", RUST, role="condition")
    for i, y in enumerate([63, 128]):
        s.dot(276, y, 20, WHITE, TEAL)
        s.box(268 if i == 0 else 250, y-25 if i == 0 else y-8, 16, 16, WHITE)
        s.label(350, y+5, f"case {i+1}")


def proof_bound(s):
    s.line([(34, 25), (34, 147), (260, 147)], FAINT, 1)
    s.line([(34+9*i, 147-0.2*i*i) for i in range(26)], TEAL, 2.4)
    s.line([(79, 147), (259, 67)], INK, 1.5)
    s.dot(124, 127, 4, INK)
    s.line([(214, 67), (214, 87)], RUST, 3)
    s.label(333, 142, "at x = 2, gap = 1", RUST, role="formula")
    s.label(124, 166, "1", role="tick")
    s.label(214, 166, "2", role="tick")
    s.label(305, 35, "x^2", TEAL, role="formula")
    s.label(304, 71, "2x − 1", role="formula")
    s.label(333, 117, "gap = (x − 1)^2", RUST, role="formula")


def perturbation_response(s):
    s.box(53, 60, 310, 60, MINT)
    s.line([(53, 90), (363, 90)], FAINT, 1, True)
    for k in [-1, 0, 1]:
        s.label(34, 95-30*k, k, role="tick")
    for j, v in enumerate([-2, -0.5, 0, 0.8, 2]):
        x = 68+70*j
        s.line([(x, 90), (x, 90-v*30)], FAINT, 1.2)
        if abs(v) > 1:
            s.box(x-5, 85-v*30, 10, 10, RUST)
        else:
            s.dot(x, 90-v*30, 5.5, TEAL)
        s.label(x, 171, f"{j-2:+d}" if j != 2 else "0", role="tick")
    s.label(386, 171, "Δx", role="symbol")
    s.label(32, 28, "Δy", role="symbol")


def scale_breakdown(s):
    s.label(208, 26, "Total · 100 ms", role="condition")
    s.box(30, 36, 216, 32, MINT)
    s.box(246, 36, 144, 32, "#e8edef")
    s.line([(246, 36), (246, 68)], FAINT, 1.2)
    s.label(138, 57, "Search · 60")
    s.label(318, 57, "Other · 40")
    s.line([(30, 68), (30, 114)], RULE, 1.5)
    s.line([(246, 68), (390, 114)], RULE, 1.5)
    s.label(139, 96, "Search · 60 ms")
    s.box(30, 114, 270, 32, PEACH)
    s.box(300, 114, 90, 32, MINT)
    s.line([(300, 114), (300, 146)], FAINT, 1.2)
    s.label(165, 135, "Ranking · 45")
    s.label(345, 135, "Fetch · 15")


SECTIONS = {
    "Motivation and diagnosis": [group_comparison, nested_exceptions, error_geometry,
                                 time_alignment, failure_atlas],
    "Theory and mechanism": [operator_map, proof_bound, field_location, local_warp,
                             filtration, phase_sweep],
    "Architecture and algorithms": [indexed_coupling, sample_correspondence, tensor_slice,
                                    scale_expansion, typed_flow, structural_contrast,
                                    state_sequence, solver_trace],
    "Comparisons and uncertainty": [matched_intervention, paired_effects, evidence_forest,
                                    ablation_ladder, gallery_pairs, metric_profile],
    "Limits, resources and protocols": [resource_frontier, scale_breakdown, calibration_check,
                                        perturbation_response, split_timeline],
}

HEADER = """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Composition patterns · SciVisRecipe</title>
<style>
body{font:16px/1.5 Arial,Helvetica,sans-serif;color:#183642;margin:auto;max-width:1080px;padding:2em 5%}
a{color:#00655e;text-underline-offset:.18em}nav{display:flex;flex-wrap:wrap;gap:6px 22px}
h1,h2,h3{font-family:Georgia,serif;font-weight:400;line-height:1.1}
h1{font-size:2.6rem}h2{font-size:2rem;margin:2em 0 .5em}h3{font-size:1.5rem;margin:0}
article:target{background:#f6fbf9}article{border-top:1px solid #a6b9be;padding:1.6rem 0;display:grid;gap:2rem;
grid-template-columns:minmax(340px,420px) 1fr;break-inside:avoid}
figure{margin:0}img{display:block;width:100%;height:auto}figcaption{font-size:.95em;color:#435d65}
dl{margin:0}dt{display:inline;color:#00655e}dd{display:inline;margin-left:.5em}
dd::after{content:"";display:block;margin-bottom:.45rem}small{display:block;margin-top:1em;color:#4e6671}
@media(max-width:820px){article{display:block}figure{margin-bottom:1.4em}}
@media print{nav{display:none}body{font-size:11px}article{grid-template-columns:48% 1fr}h2{break-after:avoid}}
</style><body id="top"><a href="../index.html">Stylebook</a> / L4
<h1>Composition patterns</h1>
<p>Choose the relationship first. A teaser might follow one missed case into its error plane.
A claim about prevalence also needs the population denominator. For a methods section,
follow one datum through the actual operation.</p>
<p>These editable sketches use original synthetic or mathematical examples.
The captions explain the constructions outside the artwork. Live SVG labels use the local
browser’s font fallback. Resolve manuscript fonts and review at publication width separately.</p>
<p><a href="../studies/index.html">From symbol to complete figure</a> ·
<a href="../../docs/preview-type.md">How live preview type works</a></p>
<p><a href="../../knowledge/compositions.json">Pattern records</a> ·
<a href="../../knowledge/coordinates.json">Role and perspective definitions</a> ·
<a href="../../scripts/compositions.py">Drawing source</a></p>"""


def entry(key, item):
    rows = [("Inputs", ", ".join(item["inputs"])), ("Assembly", item["combine"]),
            ("Preserve", item["invariant"]), ("Limit", item["avoid"])]
    details = "".join(f"<dt>{name}</dt><dd>{escape(value)}</dd>" for name, value in rows)
    links = " · ".join(f'<a href="../micro/index.html#{mid}">{mid}</a>' for mid in item["micro"])
    tags = [" · ".join(x.replace("_", " ") for x in item[field])
            for field in ["role", "perspective"]]
    return f"""<article id="{key}"><figure>
<a href="{key}.svg"><img width="420" height="180" src="{key}.svg" alt="{escape(item['title'])}"></a>
<figcaption>{escape(item['example'])} <a href="{key}.svg">SVG</a></figcaption>
<small>{escape(tags[0])}<br>{escape(tags[1])}</small></figure>
<div><h3>{escape(item['title'])}</h3><p>{escape(item['purpose'])}</p><dl>{details}</dl>
<small>Related local devices · {links}</small>{study_links("L4", key)}
<small><a href="#{key}">{key}</a> · <a href="#top">Contents</a></small></div></article>"""


def main():
    items = json.loads((ROOT / "knowledge/compositions.json").read_text(encoding="utf-8"))
    coordinates = json.loads((ROOT / "knowledge/coordinates.json").read_text(encoding="utf-8"))
    BOOK.mkdir(exist_ok=True, parents=True)
    links = [f'<a href="#part-{n}">{label}</a>' for n, label in enumerate(SECTIONS, 1)]
    html = [HEADER, "<nav>" + "".join(links) + "</nav>"]
    for n, (label, drawings) in enumerate(SECTIONS.items(), 1):
        html.append(f'<h2 id="part-{n}">{label}</h2>')
        for draw in drawings:
            key = draw.__name__.replace("_", "-")
            item = items.pop(key)
            for field in ("role", "perspective"):
                unknown = set(item[field]).difference(coordinates[field])
                if unknown:
                    raise ValueError(f"{key} has undefined {field}: {unknown}")
            path = BOOK / f"{key}.svg"
            if path.relative_to(ROOT).as_posix() != item["image"]:
                raise ValueError(f"Wrong image path for {key}")
            scene = Scene(item)
            draw(scene)
            scene.save(path)
            html.append(entry(key, item))
    if items:
        raise ValueError(f"Missing drawings: {list(items)}")
    html.append("</body></html>")
    (BOOK / "index.html").write_text("\n".join(html) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
