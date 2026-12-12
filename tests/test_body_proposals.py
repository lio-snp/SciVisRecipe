"""Exercise the selection-to-export boundary. These are not aesthetic ratings."""

import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import body, comparison, library, ratio_view, stages, traces
from scripts.planning import select

CASE = Path(__file__).resolve().parents[1] / "research/optimization-path"


def read(path):
    return json.loads(path.read_text())


def case():
    return read(CASE / "brief.json")


def choices(brief):
    return {row["plan"]["option"]: row["plan"] for row in select(brief)["candidates"]}


class BodyProposals(unittest.TestCase):
    def test_measure_and_display_are_separate_but_direct_requests_are_binding(self):
        task = case()
        c = task["comparison"]
        self.assertNotIn("current", c)
        self.assertIsNone(select(task)["comparison"]["selected"])
        self.assertEqual(set(choices(task)), {"absolute-series.aligned", "absolute-series.overlay"})
        direct = c["reading"]
        direct["primary"].append("ratio")
        self.assertFalse(choices(task))  # a table cannot fill a primary requirement
        direct.update(primary=["anchor_ratio", "ratio"], table=[])
        task["inputs"].append("eligibility_flags")
        self.assertEqual(set(choices(task)), {"ratio-series"})
        plan = choices(task)["ratio-series"]
        a = dict(
            x=11,
            facet="one",
            ref="Gradient",
            focal_ok="1",
            ref_ok="1",
            numerator=1,
            denominator=2,
            value=0.5,
        )
        with self.assertRaisesRegex(ValueError, "qualified pair"):
            ratio_view._points([a, dict(a, x=12, ref_ok="0")], plan)
        c["annotations"] = []
        self.assertFalse(choices(task))
        direct.update(primary=["trajectories"])
        self.assertIn("absolute-series.overlay", choices(task))
        task["inputs"].remove("paired_ids")
        self.assertFalse(choices(task))

    def test_transfer_does_not_depend_on_retrieving_its_own_recipe(self):
        # Withhold all application examples and learned guidance. Keep the scientific gates.
        with patch.object(library, "comparison_examples", return_value=()):
            decision = select(case(), use_feedback=False)
        plans = decision["candidates"]
        self.assertEqual(
            {row["plan"]["option"] for row in plans},
            {"absolute-series.overlay", "absolute-series.aligned"},
        )
        self.assertTrue(all("application" not in row["visual_guidance"] for row in plans))
        self.assertIsNone(decision["comparison"]["selected"])

    def test_shared_support_and_native_ratios(self):
        task = case()
        c = task["comparison"]
        c.update(
            transform="root",
            eligibility="Pass at the measured setting",
            annotations=[0, 1],
            reference={"kind": "changing", "name": "best eligible", "pool": ["Gradient", "Other"]},
        )
        c["methods"].append("Other")
        c["identity"]["Other"] = "#234567"
        c["reading"].update(primary=["trajectories", "root_scale"], local=["full_support"])
        task["inputs"].extend(["native_values", "eligibility_flags", "reference_ids"])
        self.assertEqual(set(choices(task)), {"absolute-series.aligned"})
        plan = choices(task)["absolute-series.aligned"]
        rows = [
            dict(facet="X", x=x, method=m, value=v, d=2, ok="1", pair_id=str(x))
            for x in (0, 1)
            for m, v in zip(c["methods"], [4, 16, 9])
        ]
        rows[-1]["ok"] = "0"
        curves, _ = traces._series(plan, rows)
        self.assertEqual(curves["X"][0, "Other"], (3, True))
        first, second = body.companion(plan, rows)
        self.assertEqual((first["reference"], first["ratio"]), ("Other", 4 / 9))
        self.assertEqual((second["reference"], second["ratio"]), ("Gradient", 0.25))
        self.assertEqual(second["failed_methods"], "Other")
        rows[-2]["ok"] = "0"
        self.assertIsNone(list(body.companion(plan, rows))[-1]["ratio"])
        rows[-1].update(ok="1", value=0)
        with self.assertRaisesRegex(ValueError, "denominator"):
            list(body.companion(plan, rows))
        rows[-1].update(value=16)
        rows[-2]["ok"] = "1"
        self.assertEqual(len(list(body.companion(plan, rows))), 3)  # disclose ties
        for bad in [
            rows[:-1],
            rows + [rows[-1]],
            rows[:-1] + [dict(rows[-1], pair_id="other")],
            rows[:-1] + [dict(rows[-1], d=3)],
        ]:
            with self.assertRaises(ValueError):
                traces._series(plan, bad)

    def test_stages_preserve_levels_and_negative_changes(self):
        task = case()
        c = task["comparison"]
        c.update(
            question="contribution",
            duty="ablation",
            variable="configuration",
            measure="contribution",
            operations=["Split", "Scale + refit"],
            must=["order", "sign"],
            annotations=[],
        )
        c["reading"].update(
            primary=["levels", "terminal"], local=["sign", "denominator", "contribution"], table=[]
        )
        self.assertEqual(set(choices(task)), {"stage-levels.staircase", "stage-levels.connected"})
        rows = [
            dict(facet="X", step=1, before=20, after=22),
            dict(facet="X", step=2, before=22, after=12),
        ]
        levels, savings = stages.levels(rows, c["operations"])["X"]
        self.assertAlmostEqual(levels[1], 110)
        self.assertEqual(levels[-1], 60)
        self.assertEqual(savings, [-10, 50])
        rows[1]["before"] += 1e-9
        with self.assertRaisesRegex(ValueError, "Unmatched"):
            stages.levels(rows, c["operations"])

    def test_review_survives_reordering_and_rejects_staleness(self):
        self.assertEqual(set(body.DRAW), comparison.AUTOMATIC)
        brief = CASE / "brief.json"
        data = CASE / "data.csv"
        record = CASE / "decision.json"
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            with self.assertRaisesRegex(ValueError, "--preview"):
                body.generate(brief, data, out)
            views = dict(reversed(list(comparison.VIEWS.items())))
            views["absolute-series"] = {
                **views["absolute-series"],
                "variants": dict(reversed(list(views["absolute-series"]["variants"].items()))),
            }
            with patch.object(comparison, "VIEWS", views):
                inputs = dict(brief=body.digest(brief), data=body.digest(data))
                options = {row["plan"]["option"]: row for row in select(case())["candidates"]}
                self.assertEqual(
                    body.reviewed(record, options, inputs)["choice"], "absolute-series.overlay"
                )
                with self.assertRaisesRegex(ValueError, "Stale"):
                    body.reviewed(record, options, dict(inputs, data="changed"))
                with self.assertRaisesRegex(ValueError, "Unavailable"):
                    body.reviewed(record, {}, inputs)
            modified = case()
            modified["comparison"]["style"] = dict(
                publication="double", family="editorial", marks="standard", palette="tide"
            )
            body.save(out / "task.json", modified)
            body.generate(out / "task.json", data, out / "other", preview="absolute-series.overlay")
            actual = read(out / "other/resolved.json")
            self.assertEqual(
                (actual["width_pt"], actual["style"], actual["marks"], actual["palette"]),
                (504, "editorial", "standard", "tide"),
            )
            self.assertEqual(read(CASE / "full/resolved.json")["width_pt"], 252)
            self.assertNotEqual(
                body.digest(out / "other/figure.png"), body.digest(CASE / "full/figure.png")
            )
            with (out / "other/table.csv").open() as f:
                self.assertEqual(
                    [round(float(row["ratio"]), 3) for row in csv.DictReader(f)], [0.110, 3.137]
                )
