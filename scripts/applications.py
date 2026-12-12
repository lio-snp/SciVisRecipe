"""Build proposed L5 plans and original, editable example sketches. Run from any directory."""
from html import escape
import json
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .svg_type import DESIGN, preview, study_links
else:
    from svg_type import DESIGN, preview, study_links

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "stylebook" / "recipes"
PLANS = {}
# SVG sketches use two role swatches. Full manuscript exports must resolve the
# proposed typography and placement against the actual publication environment.
INK, GRID, WHITE = "#24292F", "#BFC7CB", "#FFFFFF"


class Sketch:
    """Drawing units are viewBox coordinates. Labels remain editable SVG text."""

    def __init__(self, key, title, composition, role, perspective, profile, palette, typography,
                 purpose, inputs, combine, invariant, avoid, example, text, variant,
                 evidence="synthetic", placement="single"):
        self.key = key
        self.body = []
        colors = {**DESIGN["colors"], **DESIGN["palettes"][palette]["colors"]}
        self.a, self.b = colors["anchor"], colors["focal"]
        if key in PLANS:
            raise ValueError(key)
        PLANS[key] = {
            "title": title, "version": 1, "status": "proposed", "role": role,
            "perspective": perspective, "composition": composition,
            "purpose": purpose, "inputs": inputs, "combine": combine,
            "invariant": invariant, "avoid": avoid, "recipe": example,
            "style": dict(profile=profile, palette=palette, typography=typography,
                          placement=placement, text=text,
                          strategy="standalone" if profile == "teaser" else "local"),
            "variants": [variant], "evidence": evidence,
            "provenance": "Original design and constructed example in scripts/applications.py. No external artwork.",
            "image": f"stylebook/recipes/{key}.svg",
        }

    def label(self, x, y, s, color=INK, align="middle", *, role="object"):
        self.body.append(f'<text data-role="{role}" x="{x}" y="{y}" text-anchor="{align}" '
                         f'fill="{color}">{escape(str(s))}</text>')

    def box(self, x, y, w, h, fill=WHITE, edge="none", width=1):
        self.body.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{edge}" stroke-width="{width}"/>')

    def line(self, points, color=INK, width=2, dash="", arrow=False):
        attr = f' stroke-dasharray="{dash}"' if dash else ""
        if arrow:
            attr += f' marker-end="url(#arrow{color[1:]})"'
        pts = " ".join(f"{x:g},{y:g}" for x, y in points)
        self.body.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}"{attr}/>')

    def dot(self, x, y, radius=5, color=None, open_mark=False):
        color = color or self.a
        fill = WHITE if open_mark else color
        self.body.append(f'<circle cx="{x}" cy="{y}" r="{radius}" stroke="{color}" stroke-width="2" fill="{fill}"/>')

    def save(self):
        plan = PLANS[self.key]
        title = escape(plan["title"])
        desc = escape(plan["recipe"])
        defs = "".join(f'<marker id="arrow{c[1:]}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L8 4L0 8Z" fill="{c}"/></marker>' for c in (INK, self.a, self.b))
        svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 160" width="360" height="160" role="img">',
               f'<title>{title} · Constructed illustration</title><desc>{desc}</desc>',
               f'<defs>{defs}</defs>', '<rect width="360" height="160" fill="white"/>',
               *self.body, '</svg>']
        style = plan["style"]
        # A two-column plan can expand beyond its one-column sketch.
        typed = preview("\n".join(svg), profile=style["profile"], typography=style["typography"],
                        placement=style["placement"], fraction=.5 if style["placement"] == "double" else 1)
        (ROOT / plan["image"]).write_text(typed, encoding="utf-8")


def motivation():
    s = Sketch("queue-burden", "Where the delays accumulate", "nested-exceptions", "change_belief",
               "geometric", "teaser", "evergreen", "mixed",
               "Show how a small service queue can account for most delays.",
               ["one queue per request", "delay rule and window", "counts by queue and delay"],
               "Give each request equal area. Partition by queue before filling delayed requests. Compare delayed cells across the partition.",
               "Both queues use the same clock and threshold. Include on-time requests in the denominator.",
               "Overlapping queues would double-count requests. Use an incidence table for multiple memberships.",
               "Of 40 requests, queue A has 2 delays in 32 and B has 6 in 8. B contributes 6/8 of all delays.",
               "For a standalone teaser, state the share once. Put queue totals under their cells and key the filled state.",
               "For thousands of requests, use exact area rectangles and print both counts.")
    s.label(180, 20, "Queue B has 75% of delays · synthetic", s.a, role="conclusion")
    for i in range(40):
        x = 24 + 29 * (i // 4) + 12 * (i >= 32)
        y = 34 + 20 * (i % 4)
        s.box(x, y, 23, 16, s.b if i < 2 or 32 <= i < 38 else WHITE, s.b if i < 2 or 32 <= i < 38 else GRID)
    s.label(134, 130, "A · 32 requests")
    s.label(292, 130, "B · 8")
    s.box(91, 141, 12, 11, s.b)
    s.label(110, 151, "delayed request", align="start", role="legend")
    s.save()

    s = Sketch("review-backlog", "The shift behind a pooled rate", "group-comparison", "expose_failure",
               "statistical", "motivation", "berry", "scientific",
               "Explain a fall in overall completion despite gains in each difficulty stratum.",
               ["period labels", "fixed difficulty rubric", "completed and assigned counts per cell"],
               "Pair periods within each row. Align all rates to one scale and place fractions alongside. Compute the pooled row last.",
               "Use the period-specific denominators as weights. Keep the difficulty definition fixed.",
               "If case labels changed, reclassify before comparing. Composition alone cannot explain why assignments changed.",
               "Easy completion rises from 8/9 to 1/1 and hard from 0/1 to 3/9. The mix shifts and pooled completion falls from 8/10 to 4/10.",
               "Put the periods on the count columns. Mark the pooled row with a rule and retain the tiny denominators.",
               "With many strata, append a fixed-mix estimate and declare the reference weights.")
    s.label(253, 20, "○ Before", s.a, role="legend")
    s.label(320, 20, "● After", s.b, role="legend")
    s.label(77, 20, "0%", role="legend")
    s.label(202, 20, "100%", role="legend")
    s.line([(10, 104), (349, 104)], GRID, 1)
    for y, name, a, b in [(45, "Easy", (8, 9), (1, 1)), (81, "Hard", (0, 1), (3, 9)), (129, "All", (8, 10), (4, 10))]:
        s.label(10, y+4, name, align="start")
        s.line([(77, y), (207, y)], GRID, 1)
        for j, (n, d) in enumerate([a, b]):
            c = [s.a, s.b][j]
            s.dot(77+130*n/d, y, 4, c, j == 0)
            s.label(255+65*j, y+4, f"{n}/{d}", c, role="annotation")
    s.save()

    s = Sketch("restart-gap", "Recovery after a restart", "time-alignment", "expose_failure",
               "temporal", "motivation", "tide", "scientific",
               "Distinguish an observed recovery from a period when logging stopped.",
               ["restart timestamp", "sample timestamps", "throughput units", "logging availability"],
               "Rebase both runs to their own restart. Align the zero tick. Break the trace wherever the logger was offline.",
               "Use elapsed minutes and the same throughput scale. Preserve missing samples separately from measured zeros.",
               "Without synchronized event logs, display wall time and a range of plausible offsets.",
               "The reference reaches 80 jobs/min at +2. Run B has no readings at +1 or +2 and first reaches an observed 80 at +3.",
               "Label the restart at zero and the gap at the break. Describe the recovery criterion in the caption.",
               "For variable sampling, replace connecting segments with timestamped points.")
    s.label(12, 19, "jobs/min", align="start", role="legend")
    s.line([(110, 32), (110, 124)], GRID, 2, "4 3")
    s.label(116, 19, "restart", align="start", role="condition")
    for n in [0, 80]:
        s.label(26, 128-n, n, role="annotation")
        s.line([(47, 124-n), (318, 124-n)], GRID, 1)
    for i in range(-1, 4):
        s.label(110+64*i, 146, i, role="annotation")
    s.label(327, 146, "min", role="legend")
    s.line([(46, 44), (110, 124), (174, 84), (238, 44), (302, 32)], s.a)
    s.label(257, 23, "Ref.", s.a, role="legend")
    s.line([(46, 58), (110, 116)], s.b, 2, "4 3")
    for x, y in [(46, 58), (110, 116), (302, 44)]:
        s.dot(x, y, 4, s.b, True)
    s.label(320, 52, "B", s.b, role="legend")
    s.label(223, 110, "B offline", s.b, role="condition")
    s.save()

    s = Sketch("drainage-ridge", "Which basin contains a release?", "field-location", "delimit_regime",
               "landscape", "diagnostic", "orchard", "serif",
               "Separate the two basins of an analytic gradient flow near an unstable equilibrium.",
               ["field and direction of flow", "initial states", "stationary points", "domain"],
               "Plot the potential on the state axis. Mark the stationary divider and annotate descent on either side.",
               "Compute the derivative using the displayed potential. Keep release positions distinct from attractors.",
               "A section through a higher-dimensional landscape need not show the true basin boundary.",
               "For V(x) = (x² − 1)² and dx/dt = −V′(x), releases at ±0.2 descend to ±1 respectively. Exactly zero stays fixed.",
               "Attach the formula to the profile. Put signs on the state axis and direction arrows on the flanks.",
               "For a measured two-dimensional field, trace trajectories from the measured vector field and flag interpolation.",
               "theoretical_result")
    s.line([(30, 121), (330, 121)], GRID)
    s.line([(180, 34), (180, 126)], s.b, 1.5, "4 3")
    s.label(180, 20, "V(x) = (x^2 − 1)^2", role="formula")
    def state(x):
        return 180+102*x, 121-71*(x*x-1)**2
    s.line([state(i/100) for i in range(-146, 147)], s.a, 2.5)
    for sign in [-1, 1]:
        s.dot(*state(sign*.2), 4, s.b)
        s.line([state(sign*i/100) for i in range(29, 82)], s.b, 2.5, arrow=True)
    for k in [-1, 0, 1]:
        s.label(180+102*k, 144, k, role="tick")
    s.label(337, 125, "x", role="symbol")
    s.save()


def mechanism():
    s = Sketch("cache-eviction", "Why the cache misses again", "state-sequence", "explain_mechanism",
               "algorithmic", "architecture", "mineral", "scientific",
               "Locate the access that evicts a later request under least-recently-used replacement.",
               ["ordered accesses", "initial contents", "capacity", "replacement policy"],
               "Stack snapshots by request. Place the most recent item first. Show the displaced item on the same row as the miss.",
               "Hits update recency. Compare equal capacities and preserve the actual ordering of ties.",
               "Concurrent access without a known serialization requires a partial order.",
               "A two-slot cache starts [A,B]. Access B hits and gives [B,A]. C evicts A, so a later A misses and displaces B.",
               "Put the slot convention over the stack and the hit state by each event. Explain initialization once.",
               "For a policy comparison, align a FIFO trace by access and mark the first diverging eviction.")
    for x, label in [(42, "Read"), (138, "Recent → old"), (238, "Result"), (311, "Out")]:
        s.label(x, 19, label, role="condition")
    for i, (read, slots, event, out) in enumerate([("—", "AB", "start", "—"), ("B", "BA", "hit", "—"), ("C", "CB", "miss", "A"), ("A", "AC", "miss", "B")]):
        y = 43+31*i
        s.label(42, y+4, read)
        for j, slot in enumerate(slots):
            x = 87+52*j
            s.box(x, y-12, 48, 24, s.a if slot == read else WHITE, s.a)
            s.label(x+24, y+4, slot, WHITE if slot == read else INK)
        s.label(238, y+4, event, s.b if event == "miss" else INK, role="annotation")
        s.label(311, y+4, out, s.b)
    s.save()

    s = Sketch("port-direction", "Read a directed transfer matrix", "indexed-coupling", "define_task",
               "relational", "theory", "tide", "manuscript",
               "Resolve whether a matrix row denotes an incoming or outgoing flow.",
               ["source and target order", "directed counts", "self-transfer convention"],
               "Use source rows and target columns. Pick an asymmetric pair and draw the same two values on opposite arrows.",
               "The selected ordered pair and units must agree in both views. Distinguish a zero count from an unavailable route.",
               "A symmetric similarity matrix cannot establish a transport direction.",
               "For transfers from A to B the row A entry is 7. The reverse entry is 2. Both graph arrows repeat the same counts.",
               "Place source and target names next to the indices and avoid an extra explanatory heading.",
               "If the matrix is normalized, display row totals and label the arrows as probabilities.")
    s.label(95, 21, "To", role="condition")
    s.label(14, 45, "From", align="start", role="condition")
    for i, name in enumerate("AB"):
        s.label(75+41*i, 45, name)
        s.label(34, 78+41*i, name)
        for j in range(2):
            c = s.a if i else s.b
            s.box(56+41*j, 54+41*i, 39, 39, WHITE if i == j else c, GRID)
            s.label(75+41*j, 79+41*i, [[0, 7], [2, 0]][i][j], INK if i == j else WHITE)
    for x, name in [(201, "A"), (319, "B")]:
        s.dot(x, 84, 18, s.a, True)
        s.label(x, 89, name)
    s.line([(220, 77), (299, 77)], s.b, 2.5, arrow=True)
    s.line([(299, 92), (220, 92)], s.a, 2.5, arrow=True)
    s.label(260, 65, "7", s.b, role="annotation")
    s.label(260, 115, "2", s.a, role="annotation")
    s.save()

    s = Sketch("dual-head-loss", "Training targets and inference ports", "typed-flow", "show_workflow",
               "information_flow", "architecture", "evergreen", "scientific",
               "Identify which output survives when an auxiliary training objective is removed.",
               ["encoder output", "head shapes", "loss operands", "deployment path"],
               "Fork one latent representation into task and auxiliary heads. Route target labels only into their loss ports.",
               "The auxiliary head must consume the same latent object. Distinguish a training-only operand from a prediction.",
               "If deployment requires both heads, the auxiliary route cannot be omitted.",
               "An 8-vector feeds a 3-logit classifier and a scalar depth head. Only the class logits are returned at inference.",
               "Name dimensions at ports. Use dashes on the training-only route and place the target by its own loss.",
               "If gradients matter, add a separate reverse-mode view and specify detached branches.",
               placement="double")
    s.box(16, 59, 65, 40, WHITE, s.a, 2)
    s.label(48, 84, "z ∈ ℝ^8", role="formula")
    s.line([(82, 79), (103, 79)], s.a)
    for i, (head, target) in enumerate([("3 logits", "class"), ("depth", "depth")]):
        y = 41+78*i
        c, d = (s.a, "") if not i else (s.b, "5 3")
        s.line([(103, 79), (103, y), (131, y)], c, 2, d, True)
        s.box(134, y-16, 76, 32, WHITE, c)
        s.label(172, y+4, head, c, role="module")
        s.line([(210, y), (252, y)], s.b, 2, "5 3", True)
        s.label(274, y+4, "loss", s.b, role="module")
        s.label(308, y-21, target+" truth", s.b, role="condition")
        s.line([(315, y-15), (315, y), (293, y)], s.b, 2, "5 3", True)
    s.label(221, 85, "dashed · training only", s.b, role="legend")
    s.save()

    s = Sketch("bypass-reach", "A shortcut changes path length", "structural-contrast", "explain_mechanism",
               "structural", "architecture", "graphite", "scientific",
               "Expose a new shortest dependency path when adding a bypass.",
               ["two directed computation graphs", "matched endpoints", "edge counting convention"],
               "Align the input, two transforms and merge node. Keep the original chain visible under the added edge.",
               "Count edges between identical ports. Confirm that tensor shapes permit the merge.",
               "A shorter path establishes no empirical speedup or improvement in gradient norms.",
               "The chain x → F → G → y takes three edges. A direct x → y connection reduces the minimum to one while preserving the chain.",
               "Put path lengths beside the matched rows. Label the added route at its bend.",
               "For asynchronous execution, replace edge count with separately measured critical-path times.")
    for i, y in enumerate([34, 128]):
        for k in range(3):
            s.line([(45+68*k, y), (81+68*k, y)], s.a, 2, arrow=True)
        for k, name in enumerate("xFGy"):
            s.dot(30+68*k, y, 14, s.a, True)
            s.label(30+68*k, y+5, name, role="symbol")
        s.label(302, y+5, ["3 edges", "1 edge"][i], role="annotation")
    s.line([(30, 113), (30, 84), (234, 84), (234, 113)], s.b, 2.5, arrow=True)
    s.label(132, 74, "bypass", s.b, role="annotation")
    s.save()

    s = Sketch("forced-valve", "Replacing an assignment rule", "matched-intervention", "isolate_effect",
               "counterfactual", "theory", "berry", "serif",
               "Expose the difference between setting a control and observing it under its ordinary rule.",
               ["structural equations", "fixed background state", "replaced equation", "outcome target"],
               "Align the two worlds. Mark the broken incoming edge at the intervened valve. Keep the direct background effect visible.",
               "Hold the same background U in both worlds. Recompute downstream variables after assignment.",
               "Observed strata cannot identify these responses without causal assumptions.",
               "Assume V = U and Y = U + 2V with U = 1. Under the assignment V = 0 the target falls from 3 to 1.",
               "Write the assignment at the altered node. Put the outcome equation beside its common input.",
               "For stochastic background states, report the averaging distribution and propagate each shared draw.",
               "theoretical_result")
    for i, x in enumerate((20, 201)):
        c = s.b if i else s.a
        s.label(x+66, 20, ["V = U", "do(V = 0)"][i], c, role="formula")
        s.label(x+20, 58, "U = 1", role="formula")
        s.label(x+113, 58, f"V = {1-i}", c, role="formula")
        if i:
            s.line([(x+46, 53), (x+81, 53)], GRID, 2, "3 3")
            for dy in [-6, 6]:
                s.line([(x+58, 53+dy), (x+70, 53-dy)], s.b)
        else:
            s.line([(x+46, 53), (x+81, 53)], c, 2, arrow=True)
        for u, v in [(20, 51), (113, 80)]:
            s.line([(x+u, 66), (x+v, 98)], INK, 1.8, arrow=True)
        s.label(x+66, 116, f"Y = {3-2*i}", c, role="formula")
    s.label(180, 148, "Y = U + 2V", role="formula")
    s.save()

    s = Sketch("level-set-merge", "A valley disappears into a larger basin", "filtration", "explain_intuition",
               "topological", "theory", "evergreen", "serif",
               "Find the height where two connected components become one in a sublevel filtration.",
               ["ordered spatial samples", "interpolation rule", "inclusive threshold", "adjacency"],
               "Draw the profile once. Place threshold lines through the valley and saddle and repeat each sublevel set as a strip under the same axis.",
               "Use linear interpolation and closed sublevel sets. Compute strip endpoints from the profile.",
               "Thresholding isolated observations without a neighborhood relation cannot determine connectivity.",
               "At x = 0,1,2,3,4 the heights are 4,0,2,0,4. The set f ≤ 1 has two intervals. At height 2 they meet at x = 2.",
               "Name each threshold beside its strip. Bind the merger to the central peak.",
               "For noisy measurements, show the lifetime of each component and report the noise model.",
               "theoretical_result")
    s.line([(25, 16), (89, 88), (153, 52), (217, 88), (281, 16)], INK, 2.5)
    for i, (level, segments, c) in enumerate([(1, [(0.75, 1.5), (2.5, 3.25)], s.a), (2, [(0.5, 3.5)], s.b)]):
        y, row = 88-18*level, 112+28*i
        s.line([(25, y), (281, y)], c, 1.5, "5 4")
        s.label(310, y+4, f"h = {level}", c, role="formula")
        for a, b in segments:
            s.line([(25+64*a, row), (25+64*b, row)], c, 7)
        s.label(310, row+4, f"f ≤ {level}", c, role="formula")
    s.dot(153, 52, 4, s.b)
    s.label(153, 32, "merge", s.b, role="annotation")
    s.save()

    s = Sketch("quadratic-slack", "How loose is the tangent bound?", "proof-bound", "explain_intuition",
               "geometric", "theory", "tide", "serif",
               "Make the equality condition and the size of a convexity gap visible in the same coordinates.",
               ["function and domain", "supporting line", "contact point", "evaluation point"],
               "Draw curve and tangent. Mark contact with a dot. At the evaluation point draw a vertical segment between the two values.",
               "Evaluate both functions at identical x. A perpendicular distance is a different quantity.",
               "A sampled plot cannot prove a global inequality. Supply the algebra in the surrounding text.",
               "On [0,2], x² ≥ 2x − 1. Contact occurs at 1 and the vertical slack at 2 is (2 − 1)² = 1.",
               "Write expressions next to their curves and reserve space beside the vertical gap.",
               "If the bound holds only on a subdomain, delimit this interval before drawing any continuation.",
               "theoretical_result")
    s.line([(28, 11), (28, 131)], GRID, 1)
    s.line([(28, 107), (296, 107)], GRID, 1)
    s.line([(28, 131), (268, 35)], s.b, 2, "6 3")
    s.line([(28+i*2.4, 107-24*(i/50)**2) for i in range(101)], s.a, 2.5)
    s.dot(148, 83, 4)
    s.line([(268, 11), (268, 35)], INK, 3)
    s.label(306, 29, "gap 1", role="annotation")
    s.label(219, 23, "x^2", s.a, role="formula")
    s.label(205, 87, "2x − 1", s.b, role="formula")
    for i in [0, 1, 2]:
        s.label(28+120*i, 149, i, role="tick")
    s.label(306, 111, "x", role="symbol")
    s.save()

    s = Sketch("channel-sum", "Collapse the channel axis", "tensor-slice", "explain_mechanism",
               "matrix_tensor", "architecture", "orchard", "scientific",
               "Explain how a pointwise reduction keeps spatial locations aligned.",
               ["channel order", "spatial extents", "reduction coefficients", "bias convention"],
               "Place the two slices beside their sum. Mark one shared row and column and expand its arithmetic below.",
               "Maintain the same spatial index and orientation in every slice. Include the bias even when zero.",
               "A spatial convolution requires a neighborhood footprint. A single corresponding cell is insufficient.",
               "With unit weights and zero bias, the upper-right location contributes 2 + 5 = 7. The output still has two rows and two columns.",
               "Use slice names over the matrices and attach one worked sum to the indexed location.",
               "For signed weights, add the coefficients above each source and show cancellation at one cell.")
    a, b = [1, 2, 3, 0], [4, 5, 0, 2]
    for i, mat in enumerate([a, b, [x+y for x, y in zip(a, b)]]):
        x = 18+124*i
        s.label(x+38, 19, ["C_1", "C_2", "Output"][i], role="symbol" if i < 2 else "object")
        for k, value in enumerate(mat):
            xx, yy = x+39*(k % 2), 30+39*(k // 2)
            s.box(xx, yy, 37, 37, s.b if k == 1 else WHITE, GRID)
            s.label(xx+18, yy+24, value, WHITE if k == 1 else INK, role="formula")
    for x, op in [(118, "+"), (242, "=")]:
        s.label(x, 74, op, role="formula")
    s.label(119, 139, "(row 1, col 2)", s.b, role="condition")
    s.label(229, 139, "2 + 5 + 0 = 7", s.b, role="formula")
    s.save()

    s = Sketch("shear-cell", "A sheared cell keeps its area", "local-warp", "define_task",
               "local_transform", "theory", "mineral", "serif",
               "Distinguish local angle distortion from area change under a shear.",
               ["coordinate map", "source grid", "shared axis scale", "cell identifier"],
               "Map every vertex. Outline the same lower-left cell in both grids and place the determinant beside the deformed grid.",
               "Keep axes equally scaled and use the same origin convention. Apply the full transform to the selected cell.",
               "For a nonlinear map, a determinant at one point does not give an exact finite-cell area.",
               "The shear (x,y) → (x + y/2,y) has determinant 1. Each unit square becomes a parallelogram with base and height 1.",
               "Use one mapping formula and a direct cell-area label. Keep the paired grids free of header rows.",
               "For a spatially varying warp, add a local magnification and label where the Jacobian is evaluated.",
               "theoretical_result")
    s.label(180, 21, "(x, y) → (x + y/2, y)", role="formula")
    for x0, k in [(34, 0), (205, .5)]:
        def p(x, y):
            return x0+40*(x+k*y), 116-40*y
        for i in range(3):
            s.line([p(i, 0), p(i, 2)], s.a)
            s.line([p(0, i), p(2, i)], s.a)
        s.line([p(0, 0), p(1, 0), p(1, 1), p(0, 1), p(0, 0)], s.b, 3)
        s.label(*p(.5, .4), "1", s.b)
    s.line([(139, 77), (187, 77)], INK, 2, arrow=True)
    s.label(73, 143, "unit area", s.b, role="annotation")
    s.label(265, 143, "det J = 1", s.b, role="formula")
    s.save()


def evidence():
    s = Sketch("budget-choice", "A deployment budget rules out the best score", "resource-frontier", "compare_alternatives",
               "resource", "empirical", "tide", "scientific",
               "Select the best feasible configuration while retaining dominated alternatives.",
               ["fixed evaluation split", "device and batch size", "latency statistic", "score and uncertainty", "hard budget"],
               "Plot each measured pair and mark the budget. Use an open symbol for a dominated point and identify the feasible winner.",
               "Lower latency and higher accuracy are desirable. Assess uncertainty before declaring dominance.",
               "Do not connect sparse runs as if interpolation were attainable on hardware.",
               "Treat (ms, %) pairs A (2,70), B (4,82), C (5,76), D (8,90) as exact toy values. At 6 ms choose B. C loses on both axes.",
               "Name each run at its point and write the constraint on the budget line.",
               "For repeated trials, add intervals on both axes and flag unresolved ties.")
    s.line([(47, 21), (47, 122), (330, 122)], GRID)
    s.label(12, 17, "accuracy %", align="start", role="axis_label")
    s.line([(239, 32), (239, 121)], s.b, 1.7, "4 3")
    s.label(239, 21, "6 ms limit", s.b, role="condition")
    for name, x, v in [("A", 2, 70), ("B", 4, 82), ("C", 5, 76), ("D", 8, 90)]:
        s.dot(47+32*x, 122-3*(v-60), 5, s.a, name == "C")
        s.label(60+32*x, 126-3*(v-60), name)
    s.label(175, 39, "pick B", s.a, role="annotation")
    for score in [70, 80, 90]:
        s.label(29, 126-3*(score-60), score, role="tick")
    for ms in [0, 2, 4, 6, 8]:
        s.label(47+32*ms, 142, ms, role="tick")
    s.label(335, 142, "ms", role="axis_label")
    s.save()

    s = Sketch("metric-reversal", "A model ranking depends on the endpoint", "metric-profile", "compare_alternatives",
               "multivariate", "empirical", "berry", "scientific",
               "Expose a ranking reversal between error, delay and model size.",
               ["model IDs", "metric directions and units", "evaluation cohort", "metric values"],
               "Arrange a pair of marks on a separate ruler for each endpoint. Keep model symbols constant and print the raw values.",
               "Label each scale independently. Lower is better for the three illustrated quantities.",
               "Do not join values across different units into an area or score without a defensible utility model.",
               "A has lower error (2 vs 4 percent) and size (4 vs 8 MB) but higher latency (9 vs 3 ms). Each ruler spans 0–10 in its own unit.",
               "Use a shared symbol key and unit-bearing row labels. State the preference direction once.",
               "If one endpoint is a constraint, shade its admissible range before ranking feasible runs.")
    s.dot(126, 15, 4)
    s.label(142, 20, "A", s.a, role="legend")
    s.dot(180, 15, 4, s.b, True)
    s.label(196, 20, "B", s.b, role="legend")
    s.label(285, 20, "lower is better", role="condition")
    for i, (label, a, b) in enumerate([("Error (%)", 2, 4), ("Delay (ms)", 9, 3), ("Size (MB)", 4, 8)]):
        y = 57 + i*42
        s.label(12, y+4, label, align="start", role="axis_label")
        s.line([(118, y), (318, y)], GRID)
        s.label(105, y+4, 0, role="tick")
        s.label(337, y+4, 10, role="tick")
        for k, v in enumerate([a, b]):
            c = [s.a, s.b][k]
            s.dot(118+20*v, y, 4, c, bool(k))
            s.label(118+20*v, y-10, v, c, role="annotation")
    s.save()

    s = Sketch("boundary-crops", "A narrow opening lost in a mask", "gallery-pairs", "expose_failure",
               "qualitative", "gallery", "graphite", "scientific",
               "Show which narrow structures a fill operation erases.",
               ["paired binary masks", "registration", "crop rule", "pixel scale"],
               "Align input and output masks by case. Preserve the exact pixel grid. Include an unchanged example selected by the same rule.",
               "Use identical crop limits and nearest-neighbor enlargement. Keep the foreground convention fixed.",
               "Two handpicked crops cannot estimate the frequency of failure.",
               "Display both toy masks. Filling one-pixel horizontal gaps closes the first opening. A two-pixel gap in the second remains.",
               "Label rows with the original gap width and columns with the operation state.",
               "With many cases, sample uniformly within prespecified width strata and publish counts.")
    for i, name in enumerate(["Input", "Filled"]):
        x = 118+126*i
        s.label(x+42, 20, name, role="condition")
        for j in range(2):
            y = 31+64*j
            if i == 0:
                s.label(48, y+29, f"{j+1} px gap", role="condition")
            for col in range(7):
                for row in range(4):
                    gap = 3 <= col <= 3+j and not (i == 1 and j == 0)
                    dark = row in [1, 2] and not gap
                    s.box(x+col*12, y+row*12, 12, 12, s.a if dark else WHITE, GRID, .7)
    s.save()

    s = Sketch("confused-glyphs", "Inspect the errors behind one off-diagonal count", "failure-atlas", "motivate_problem",
               "semantic", "diagnostic", "mineral", "scientific",
               "Identify a recurring substitution and link it to the records responsible.",
               ["true and predicted labels", "record IDs", "full confusion counts", "case selection rule"],
               "Select one off-diagonal cell. List all its cases beside it with the same source and target labels.",
               "Validate the count against unique records and preserve the reference-to-prediction orientation.",
               "When showing a subset, state the selection rule. Visual similarity alone cannot identify the cause.",
               "Of ten O records, two are predicted as 0. Records 04 and 08 exhaust that cell. One of ten zeros is predicted as O.",
               "Use row and column names to disambiguate the characters. Preserve raw transcription in each case.",
               "For long sequences, highlight only the differing span and retain enough context for disambiguation.")
    s.label(110, 18, "Prediction", role="axis_label")
    for i, name in enumerate(["O", "0"]):
        s.label(83+50*i, 41, name, role="condition")
        s.label(40, 77+i*50, name, role="condition")
        for j in range(2):
            flag = i == 0 and j == 1
            s.box(59+50*j, 47+50*i, 48, 48, s.b if flag else WHITE, GRID)
            s.label(83+50*j, 77+50*i, [[8, 2], [1, 9]][i][j], WHITE if flag else INK)
    s.label(27, 43, "True", role="axis_label")
    s.line([(160, 71), (187, 71), (187, 108), (202, 108)], s.b, 1.5)
    s.line([(187, 71), (202, 71)], s.b, 1.5)
    s.label(228, 41, "ID", role="condition")
    s.label(299, 41, "true → read", role="condition")
    for k, idx in enumerate(["04", "08"]):
        s.label(228, 76+37*k, f"#{idx}", s.b, role="condition")
        s.label(299, 76+37*k, "O → 0", s.b, role="condition")
    s.save()

    s = Sketch("step-stability", "When a scalar update starts oscillating", "phase-sweep", "delimit_regime",
               "phase", "theory", "orchard", "serif",
               "Separate monotone decay, sign alternation and failure to contract.",
               ["update law", "positive curvature values", "step sizes", "regime criteria"],
               "Classify each setting by its multiplier. Use one cell per tested pair. Distinguish exact zero and neutral magnitude.",
               "For x′ = (1 − ah)x, contraction requires |1 − ah| < 1. Treat equality separately.",
               "A one-dimensional linear recurrence cannot certify a nonlinear optimizer.",
               "Take steps a = 0.25, 0.5, 1, 2 and curvatures h = 1, 2, 4. At h = 2, a = 1 gives −1 and never decays for nonzero starts.",
               "Use symbols for signs and exact zero. Define each regime by the cell key.",
               "For sampled nonlinear runs, specify a finite horizon and add a separate undecided state.",
               "theoretical_result")
    for j, a in enumerate([.25, .5, 1, 2]):
        s.label(64+43*j, 25, a, role="tick")
        for i, h in enumerate([1, 2, 4]):
            m = 1-a*h
            sym = "+" if m > 0 else "0" if m == 0 else "−" if m > -1 else "=" if m == -1 else "×"
            c = s.a if abs(m) < 1 else s.b
            s.box(44+43*j, 33+37*i, 40, 33, c)
            s.label(64+43*j, 55+37*i, sym, WHITE, role="formula")
            if not j:
                s.label(24, 55+37*i, h, role="tick")
    s.label(21, 25, "h ↓", role="symbol")
    s.label(261, 15, "a → step", role="symbol")
    for i, desc in enumerate(["+  decay", "0  one step", "−  oscillate ↓", "=  neutral", "×  diverge"]):
        s.label(233, 41+25*i, desc, align="start", role="legend")
    s.save()

    s = Sketch("cache-ablation", "The marginal gain depends on what is enabled", "ablation-ladder", "isolate_effect",
               "structural", "empirical", "tide", "scientific",
               "Read the incremental savings of two nested optimizations.",
               ["component switches", "matched workload", "latency statistic", "replicate policy"],
               "Align an inclusion matrix with cost bars. Order by addition and label changes relative to the preceding row.",
               "Each adjacent pair changes exactly one switch. Preserve the measurement scope and run order.",
               "Without the prefetch-only run, this sequence cannot estimate the isolated prefetch effect or an interaction.",
               "Latency falls from 20 to 14 ms with caching and to 12 ms with both options. Prefetch saves 2 ms conditional on caching.",
               "Name each switch once and put milliseconds on the cost scale. Display conditional deltas by their endpoints.",
               "With a full factorial design, replace the ladder with an interaction plot.")
    for x, name in [(35, "Cache"), (103, "Prefetch"), (205, "Time (ms)"), (317, "Change")]:
        s.label(x, 24, name, role="condition")
    for i, val in enumerate([20, 14, 12]):
        y = 49+42*i
        for j, x in enumerate([35, 103]):
            s.box(x-7, y-7, 14, 14, s.a if i > j else WHITE, s.a)
        s.box(148, y-8, val*6, 16, s.a)
        s.label(162+val*6, y+4, val, role="annotation")
        s.label(317, y+4, ["—", "−6", "−2"][i], s.b, role="annotation")
    s.save()

    s = Sketch("bin-support", "A reliability gap in a sparse bin", "calibration-check", "validate_claim",
               "statistical", "diagnostic", "berry", "scientific",
               "Assess whether the largest calibration discrepancy occurs in a poorly supported bin.",
               ["predicted probabilities", "outcomes", "bin edges", "held-out cohort"],
               "Plot the predicted mean against the event fraction. Place success and total counts beside each point and add a diagonal reference.",
               "Use bin means, identical cases for both coordinates and a separate missing state for empty bins.",
               "A large point difference in a tiny bin gives weak population evidence. Add uncertainty for inferential use.",
               "Predicted means 0.2, 0.5 and 0.8 correspond to 8/40, 18/40 and 1/2 events. The last gap is −0.3 on just two trials.",
               "Distinguish observed fractions from sample counts and mark the sparse point with an open circle.",
               "For many bins, move counts to aligned lower bars and label the edge inclusion convention.")
    s.line([(60, 17), (60, 123), (300, 123)], INK, 1)
    s.line([(60, 123), (300, 17)], GRID, 1.6, "5 3")
    s.label(24, 73, "Rate", role="axis_label")
    s.label(180, 146, "Mean prediction", role="axis_label")
    for k in [0, 1]:
        s.label(44, 127-106*k, k, role="tick")
        s.label(60+240*k, 146, k, role="tick")
    for x, y, count in [(.2, .2, "8/40"), (.5, .45, "18/40"), (.8, .5, "1/2")]:
        c = s.b if x > .7 else s.a
        s.dot(60+240*x, 123-106*y, 5, c, x > .7)
        s.label(60+240*x + (27 if x > .7 else 0), (127 if x > .7 else 104)-106*y, count, c, role="annotation")
    s.save()

    s = Sketch("paired-runs", "An average improvement with a losing run", "paired-effects", "summarize_evidence",
               "statistical", "empirical", "mineral", "scientific",
               "Distinguish the average score difference from the proportion of positive changes.",
               ["paired run IDs", "before and after scores", "score units", "missing-pair policy"],
               "Compute after minus before per pair. Use a common zero and add the equal-weight mean as its own summary row.",
               "The same test items and run IDs must feed each difference. Report exclusions before averaging.",
               "Do not pair unrelated seeds or imply that runs are independent subjects.",
               "Accuracy changes of −2, +1, +1 and +4 percentage points yield a mean of +1. Three of the four paired runs improve.",
               "Print the subtraction order on the axis. Separate the summary by a rule.",
               "For correlated runs on one cohort, estimate sampling uncertainty at the underlying unit level.")
    s.line([(180, 10), (180, 123)], GRID)
    s.line([(10, 97), (345, 97)], GRID, 1)
    for i, d in enumerate([-2, 1, 1, 4, 1]):
        y = 15+22*i+11*(i == 4)
        c = s.b if d < 0 else s.a
        s.label(13, y+5, "Mean" if i == 4 else f"Run {i+1}", align="start")
        s.line([(180, y), (180+29*d, y)], c, 3)
        s.dot(180+29*d, y, 4, c, i == 4)
        s.label(180+29*d+(20 if d > 0 else -20), y+5, f"{d:+}", c, role="annotation")
    s.label(180, 149, "After − before (percentage points)", role="axis_label")
    s.save()

    s = Sketch("interval-by-site", "Unequal precision across sites", "evidence-forest", "quantify_uncertainty",
               "statistical", "empirical", "graphite", "manuscript",
               "Compare the uncertainty of site estimates against their common null.",
               ["site IDs", "estimand", "interval construction and level", "point estimates and endpoints"],
               "Plot one horizontal interval per site. Fix a common zero line and include the estimate inside each interval.",
               "Use the same difference definition, units and interval method throughout.",
               "Different zero crossings alone do not establish between-site heterogeneity. Test the contrast directly.",
               "Toy differences in seconds with assumed symmetric 95% intervals are A 2 [1,3], B 2 [−1,5], C −1 [−3,1]. Sites A and B have equal estimates.",
               "Print the interval level and scale once. Keep site identifiers adjacent to their rows.",
               "For ratios, use a log axis and shift the reference to one.")
    s.label(180, 18, "Difference (s) · 95% intervals", role="axis_label")
    s.line([(159, 30), (159, 129)], s.b, 1.5, "4 3")
    for i, (a, b, d) in enumerate([(1, 3, 2), (-1, 5, 2), (-3, 1, -1)]):
        y = 45+34*i
        s.label(25, y+4, "ABC"[i])
        s.line([(159+32*a, y), (159+32*b, y)], s.a)
        s.dot(159+32*d, y, 5)
    for x in range(-3, 6):
        s.label(159+32*x, 147, x, role="tick")
    s.save()

    s = Sketch("tolerance-samples", "The first tested perturbation outside tolerance", "perturbation-response", "test_robustness",
               "statistical", "diagnostic", "evergreen", "scientific",
               "Bound the observed range of acceptable shifts without inventing a continuous threshold.",
               ["perturbation grid", "baseline error", "fixed tolerance", "measured responses"],
               "Draw a horizontal acceptance limit and a point at every sampled magnitude. Flag the first observed failure.",
               "State which direction is harmful and whether equality passes. Use one unit throughout the sweep.",
               "Untested points may fail earlier. Do not infer a guaranteed radius from a coarse sweep.",
               "At shifts 0,1,2,3,4 px, errors are 1,2,2,4,7%. A 4% inclusive limit admits 3 px. The first observed failure is 4 px.",
               "Label the limit where it meets the response. Keep the discrete marks unjoined.",
               "For asymmetric perturbations, split positive and negative directions at the shared zero.")
    s.label(82, 18, "Error (%)", role="axis_label")
    s.line([(43, 122), (331, 122)], GRID)
    s.line([(43, 66), (331, 66)], s.b, 1.5, "5 3")
    s.label(102, 54, "≤ 4% passes", s.b, role="condition")
    for i, y in enumerate([1, 2, 2, 4, 7]):
        s.dot(55+61*i, 122-14*y, 5, s.b if i == 4 else s.a, i == 4)
        s.label(55+61*i, 144, i, role="tick")
    for y in (0, 4, 7):
        s.label(27, 126-14*y, y, role="tick")
    s.label(330, 144, "px", role="axis_label")
    s.save()


def audit():
    s = Sketch("fixed-point-stop", "The first iterate that passes the stopping test", "solver-trace", "document_protocol",
               "algorithmic", "supplement", "orchard", "serif",
               "Audit a numerical stopping decision using the evaluated state and its residual.",
               ["initial state", "recurrence", "residual definition", "tolerance", "iteration cap"],
               "Use one column per iterate and align the residual marks below it. Stop the trace at the first passing evaluation.",
               "Use the residual of the displayed state. Distinguish equality under ≤ from a strict test.",
               "A small residual need not imply a small state error for an ill-conditioned problem.",
               "With x₀ = 0 and x′ = (x + 1)/2, the test |1 − x| ≤ 0.125 first passes at k = 3 where x = 0.875. The cap is 8.",
               "Place the threshold beside the guide and show state values directly above each mark.",
               "For long runs use a log residual axis and flag zero residuals explicitly.",
               "theoretical_result")
    s.label(42, 20, "k", role="symbol")
    s.label(42, 44, "x", role="symbol")
    s.label(42, 85, "|1 − x|", role="formula")
    s.line([(79, 125), (335, 125)], s.b, 1.5, "4 3")
    s.label(42, 130, "0.125", s.b, role="condition")
    for i in range(4):
        x = 103+68*i
        s.label(x, 20, i, role="tick")
        s.label(x, 44, f"{1-2**(-i):g}")
        y = 133-64*2**(-i)
        s.line([(x, 133), (x, y)], GRID)
        s.dot(x, y, 4, s.b if i == 3 else s.a)
    s.label(307, 150, "stop", s.b, role="annotation")
    s.save()

    s = Sketch("rolling-embargo", "Which records were available at forecast time?", "split-timeline", "document_protocol",
               "temporal", "supplement", "berry", "scientific",
               "Make a one-period availability gap visible in an expanding-window evaluation.",
               ["forecast origins", "event and label release dates", "training windows", "evaluation horizon"],
               "Align folds by calendar period. Fill train and test blocks differently. Outline the withheld period and leave future cells blank.",
               "Apply the embargo to preprocessing and label access as well as model fitting.",
               "If availability varies by record, a fixed calendar gap may fail to prevent leakage.",
               "Fold A fits months 1–3, omits 4 and scores 5–6. Fold B fits 1–5, omits 6 and scores 7–8. Month 5 is available by the second fit.",
               "Label the time unit and mark each gap explicitly. Explain label release in the caption.",
               "For rolling windows with fixed length, show the months that expire at each origin.")
    s.label(39, 25, "Month", role="axis_label")
    for i in range(8):
        x = 77+34*i
        s.label(x+15, 25, i+1, role="tick")
        for j, n in enumerate([3, 5]):
            y = 39+43*j
            if i <= n+2:
                s.box(x, y, 31, 32, s.a if i < n else WHITE if i == n else s.b, INK if i == n else WHITE)
                s.label(x+15, y+21, "T" if i < n else "–" if i == n else "E", INK if i == n else WHITE)
    s.label(37, 60, "A")
    s.label(37, 103, "B")
    for x, name in [(65, "T  training"), (176, "–  gap"), (288, "E  evaluation")]:
        s.label(x, 144, name, role="legend")
    s.save()

    s = Sketch("runtime-ledger", "What dominates a serial runtime?", "scale-breakdown", "summarize_evidence",
               "multiscale", "supplement", "tide", "scientific",
               "Expose the subroutine that consumes most of a serial stage without counting the stage twice.",
               ["exclusive stage times", "parent-child mapping", "synchronization rule", "common run ID"],
               "Partition the end-to-end time. Split only the dominant parent below its original extent, keeping the same time scale.",
               "Children sum to the parent. Include unallocated time and use a single clock.",
               "Overlapping GPU kernels or asynchronous waits need a timeline, since inclusive durations need not add.",
               "A serial 100 ms run spends 20 ms reading, 60 ms computing and 20 ms writing. Compute divides into a 45 ms solve and 15 ms update.",
               "Print the unit once, keep parent and child labels inside their extents and use plain guides for containment.",
               "For replicated traces, decompose each run before reporting averages. Medians need not add.")
    s.label(180, 20, "Serial elapsed time (ms)", role="axis_label")
    for i, (x, w, name, val) in enumerate([(0, 20, "Read", 20), (20, 60, "Compute", 60), (80, 20, "Write", 20), (20, 45, "Solve", 45), (65, 15, "Upd.", 15)]):
        y, c = (31, s.a) if i <= 2 else (101, s.b)
        s.box(20+3.2*x, y, 3.2*w, 47, c, WHITE)
        s.label(20+3.2*(x+w/2), y+19, name, WHITE)
        s.label(20+3.2*(x+w/2), y+37, val, WHITE)
    for x in [84, 276]:
        s.line([(x, 78), (x, 101)], INK, 1)
    s.save()


def worked_case(source):
    key = source.parent.name
    recipe = json.loads(source.read_text(encoding="utf-8"))
    prefix = f"../auto/{key}"
    spec = json.loads((OUTPUT / prefix / "resolved.json").read_text(encoding="utf-8"))
    downloads = " · ".join(f'<a href="{prefix}/figure.{ext}" download="{key}.{ext}">{ext.upper()}</a>'
                           for ext in ("pdf", "svg", "png"))
    return f"""<article id="{key}"><figure class="worked">
<small>{escape(recipe["profile"])} · {spec["width_pt"]} pt · {escape(spec["typography"])}</small>
<h2>{key.replace("-", " ").capitalize()}</h2>
<a href="{prefix}/figure.svg"><img src="{prefix}/figure.svg" alt="{escape(recipe["claim"])}"></a>
<figcaption>{escape(recipe["caption"])}</figcaption>
<p>{downloads} · <a href="{prefix}/resolved.json">Font evidence</a> ·
<a href="../../examples/{key}/draw.py">Source</a> ·
<a href="../../examples/{key}/recipe.json">Recipe</a> ·
<a href="../../examples/{key}/figure.svg">Archived version</a></p>
{study_links("L5", key)}
</figure><a href="#top">All plans ↑</a></article>"""


def chapter():
    page = ['''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Scientific figure plans · SciVisRecipe</title>
<style>
*{box-sizing:border-box}body{font:16px/1.52 system-ui,sans-serif;color:#24292f;margin:auto;max-width:1160px;padding:3vw}
a{color:#075957;text-underline-offset:3px}h1,h2{font:normal 2.6rem/1.12 Georgia,serif;margin:.45em 0}h2{font-size:1.85rem}
header p{max-width:78ch}nav{columns:3 16rem;column-gap:2rem;margin:2em 0}nav a{display:block;break-inside:avoid;margin-bottom:.6em}
article{border-top:1px solid #9ab3b3;padding:2em 0;break-inside:avoid}
article:target{border-top:3px solid #bf5700}.worked{display:block;max-width:504pt;margin:auto}.plan{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:3vw}
figure{margin:0}img{width:100%;height:auto}figcaption{font-family:Georgia,serif;font-size:1.1rem}
small{color:#45545b}dl{margin:0}dt{font-weight:600;color:#024638}dd{margin:0 0 .8em}
@media(max-width:780px){.plan{display:block}figure{margin-bottom:1.5em}}
@media print{body{font-size:10pt}article{break-before:page}}
</style>
<header id="top"><a href="../index.html">Stylebook</a> / L5
<h1>Scientific figure plans</h1>
<p>Choose the question a reader needs to answer. Each proposed recipe pairs a worked example with
an editable sketch. All examples are constructed here. The measurements, records and model outputs are fictitious.
The mathematical examples illustrate derivations and require their own proof.</p>
<p>Use the suggested style for a full manuscript adaptation. These small live-text SVGs use browser font fallback.
Check resolved fonts, math and size in the final export. Keep the evidence description with any reused sketch.
No plan has manuscript review or owner approval.</p>
<p><a href="../studies/index.html">From symbol to complete figure</a> ·
<a href="../../docs/preview-type.md">How live preview type works</a></p>
<a href="../../knowledge/applications.json">Plan data</a> · <a href="../../scripts/applications.py">Drawing source</a>
</header><nav aria-label="Recipe index">''']
    worked = sorted((ROOT / "examples").glob("*/recipe.json"))
    for source in worked:
        key = source.parent.name
        page.append(f'<a href="#{key}">Placed · {key.replace("-", " ")}</a>')
    for key, plan in PLANS.items():
        page.append(f'<a href="#{key}">{escape(plan["title"])}</a>')
    page.append('</nav><main><h2>Worked figures</h2>')
    page.append('<p>The current exports use resolved fonts and outlined SVGs. '
                'Each archived drawing retains its original typography.</p>')
    page.extend(worked_case(source) for source in worked)
    page.append('<h2>Proposed sketches</h2>')
    compositions = json.loads((ROOT / "knowledge/compositions.json").read_text(encoding="utf-8"))
    for key, plan in PLANS.items():
        style = plan["style"]
        composition = compositions[plan["composition"]]
        if plan["role"] not in composition["role"] or plan["perspective"] not in composition["perspective"]:
            raise ValueError(f"Check the L4 mapping for {key}")
        title = escape(plan["title"])
        context = " · ".join(plan[k].replace("_", " ") for k in ("role", "perspective"))
        proposal = " · ".join(style[k] for k in ("profile", "placement", "palette", "typography", "strategy"))
        details = [("Gather", ", ".join(plan["inputs"])), ("Arrange", plan["combine"]),
                   ("Preserve", plan["invariant"]), ("Limits", plan["avoid"]),
                   ("Text and placement", style["text"]), ("Adapt", plan["variants"][0])]
        rows = "".join(f'<dt>{label}</dt><dd>{escape(text)}</dd>' for label, text in details)
        page.append(f'''<article id="{key}">
<small>Proposed · {context}</small>
<h2>{title}</h2><p>{escape(plan["purpose"])}</p>
<div class="plan"><figure>
<a href="{key}.svg"><img width="360" height="160" src="{key}.svg" alt="{title}"></a>
<figcaption>{escape(plan["recipe"])}</figcaption>
<p><a href="{key}.svg">Editable SVG</a> · <a href="../compositions/index.html#{plan["composition"]}">L4 · {escape(composition["title"])}</a></p>
<small>{proposal}</small>{study_links("L5", key)}</figure>
<dl>{rows}</dl></div><a href="#top">All plans ↑</a></article>''')
    page.append("</main></html>")
    (OUTPUT / "index.html").write_text("\n".join(page) + "\n", encoding="utf-8")


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True, parents=True)
    motivation()
    mechanism()
    evidence()
    audit()
    chapter()
    (ROOT / "knowledge/applications.json").write_text(
        json.dumps(PLANS, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
