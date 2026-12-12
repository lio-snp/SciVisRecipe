"""Exercise text ownership, placed equations and replay metadata on real artists."""
import unittest

from scripts.render import DESIGN, Page, configure, resolve
from scripts.groups import group


def page(publication="double", **kwargs):
    configure()
    recipe = dict(id="group-test", profile="theory", layout="equation_map")
    return Page(144, resolve(DESIGN, recipe, publication=publication, **kwargs))


class GroupTests(unittest.TestCase):
    def test_open_and_framed_keep_the_same_multiline_math(self):
        rows = [("Log score", "panel_title"),
                (r"$\ell_i(\theta)=-\log(p_{\theta,i})$", "formula"),
                (r"$L=\frac{1}{n}\sum_{i=1}^{n}\ell_i$", "formula")]
        for width in ("single", "double"):
            positions = []
            for outside, inside in (("open", "open"), ("panel", "dashed")):
                p = page(width)
                bounds = group(p, 121, 63, rows, meaning="module", appearance=outside,
                               formula_appearance=inside)
                p.fig.canvas.draw()
                positions.append((bounds, [t.get_position() for t in p.ax.texts]))
                boxes = [t.get_window_extent() for t in p.ax.texts]
                self.assertTrue(all(not a.overlaps(b) for a, b in zip(boxes, boxes[1:])))
                if outside == "open":
                    self.assertFalse(p.ax.patches)
                else:
                    self.assertEqual(len(p.ax.patches), 2)
                    inner = p.ax.patches[1].get_window_extent()
                    self.assertFalse(inner.overlaps(boxes[0]))
                    for box in boxes[1:]:
                        self.assertTrue(all(inner.contains(*pt) for pt in box.get_points()))
                    record = p.used["groups"][0]["embedded"]
                    self.assertEqual(record["rows"], rows[1:])
                    self.assertEqual(record["dash_pt"], p.spec["strokes"]["inset"]["dash_pt"])
            self.assertEqual(*positions)

    def test_marks_and_leader_follow_the_resolved_spec(self):
        p = page("single", marks="light", palette="tide", typography="scientific")
        left, _, right, _ = group(p, 150, 76, [("Rim", "object", "focal")], align="right",
                                  meaning="callout", appearance="panel", anchor=(35, 76), color="anchor")
        self.assertEqual(right, 150)
        self.assertEqual(list(p.ax.lines[0].get_xdata()), [35, left])
        self.assertEqual(p.used["connectors"][0]["kind"], "correspondence")
        self.assertEqual(p.ax.patches[0].get_linewidth(), p.spec["strokes"]["leader"]["width_pt"])
        self.assertEqual(p.ax.patches[0].get_facecolor()[-1], p.spec["fills"]["context"]["opacity"])
        self.assertEqual(p.ax.texts[0].get_color(), p.colors["focal"])
        self.assertEqual(p.ax.texts[0].get_fontsize(), p.spec["roles"]["object"]["size_pt"])

    def test_refuse_overflow_and_keep_existing_node_semantics(self):
        p = page("single")
        for kwargs in (dict(meaning="formula", max_width=5), dict(meaning="node"),
                       dict(meaning="callout", anchor=(110, 36)), dict(meaning="module", anchor=(1, 1))):
            with self.assertRaises(ValueError):
                group(p, 110, 36, [("$x+y$", "formula")], appearance="outline", **kwargs)
        self.assertFalse(p.ax.texts)
        self.assertFalse(p.ax.patches)
        self.assertFalse(p.used["roles"])
