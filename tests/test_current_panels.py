"""Keep identification and verifiable support without a second line above each panel."""
import unittest

from scripts import comparison, ratio_view, render, traces


def spec(family="auto"):
    recipe = dict(id="paired-effects", profile="empirical", layout="matched_series")
    return render.resolve(render.DESIGN, recipe, family=family)


def sweep(kind="changing"):
    plan = dict(method="A", reference=dict(name="B", kind=kind), identity={"A": "#226699", "B": "#555555"},
                axis="Target (%)", y="Width ratio", annotations=[82], precision=2)
    rows = [dict(facet="North", x=x, ref="B", numerator=1, denominator=2, value=.5,
                 focal_ok="1", ref_ok="0" if x == 81 else "1") for x in range(80, 85)]
    return plan, rows


class CurrentPanelTests(unittest.TestCase):
    def test_default_moves_exact_support_and_ratios_off_the_header(self):
        for kind in ("changing", "fixed"):
            plan, rows = sweep(kind)
            page = ratio_view.draw(plan, rows, spec())
            labels = [t.get_text() for t in page.fig.texts]
            self.assertNotIn("North", labels)
            self.assertFalse(any(t.startswith(("Both pass", "82:")) for t in labels))
            key = next(t for t in page.fig.texts if t.get_text() == "A / B")
            self.assertEqual(key.get_color(), page.colors["ink"])
            summary = page.used["support"]["North"]
            self.assertEqual(summary["joint"], "80, 82–84")
            self.assertEqual(summary["anchors"], {"82": 0.5})
            if kind == "changing":
                self.assertFalse(page.fig.axes[1].texts)
                plan["reading"] = {"primary": ["anchor_ratio"]}
                page = ratio_view.draw(plan, rows, spec())
            self.assertIn("82: 0.50×", [t.get_text() for t in page.fig.axes[1].texts])

    def test_allocation_matches_changing_reference_ink(self):
        plan, _ = sweep()
        reading: dict = dict(primary=["ratio"], caption="order", verify="targets", first="gap")
        plan.update(reading=reading, measure="ratio")
        for wants_label in (False, True):
            if wants_label:
                reading["primary"].append("anchor_ratio")
            _, allocation, _ = comparison.allocate(plan, "ratio-series", "", {}, {"ratio"},
                                                    set(reading["primary"]), [])
            self.assertEqual("anchor_ratio" in allocation["main"], wants_label)

    def test_unqualified_anchor_and_replay(self):
        plan, rows = sweep()
        plan["annotations"] = [81]
        page = ratio_view.draw(plan, rows, spec())
        self.assertEqual(page.used["support"]["North"]["anchors"], {"81": None})
        self.assertFalse(page.fig.axes[1].texts)
        old = ratio_view.draw(plan, rows, spec("previous-auto"))
        labels = [t.get_text() for t in old.fig.texts]
        self.assertIn("81: no pair", labels)
        self.assertIn("Both pass  80, 82–84", labels)

    def test_only_needed_or_requested_facet_ids_use_regular_ink(self):
        plan = dict(method="A", methods=["A", "B"], identity={"A": "#226699", "B": "#555555"},
                    axis="Update", metric="Distance", unit="m", transform="native", eligibility="none")
        rows = [dict(facet="North", x=x, d=1, method=m, ok="1", value=x + i, pair_id=str(x))
                for x in range(4) for i, m in enumerate(plan["methods"])]
        for variant in ("overlay", "aligned"):
            plan["variant"] = variant
            page = traces.draw(plan, rows, spec())
            self.assertNotIn("North", [t.get_text() for t in page.ax.texts])
            self.assertEqual(page.used["panel_order"], ["North"])
            for p, data in ((dict(plan, reading={"panel_header": True}), rows),
                            (plan, rows + [dict(r, facet="South") for r in rows])):
                page = traces.draw(p, data, spec())
                key = next(t for t in page.ax.texts if t.get_text() == "North")
                self.assertEqual((key.get_weight(), key.get_color()), (400, page.colors["ink"]))
        old = traces.draw(plan, rows, spec("previous-auto"))
        self.assertIn("North", [t.get_text() for t in old.ax.texts])
