"""Scientific reading checks. None of these tests judge visual quality."""

from copy import deepcopy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from scripts import body, library, lineage, portfolio, ratio_view
from scripts.planning import select

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text())


def task(**fields):
    paper = read("evals/comparisons/paper.json")
    obj = {**paper["context"], **paper["claims"][0], **paper["sources"]["fixture"]}
    obj["comparison"].update(fields)
    return obj


FIXED = {"kind": "fixed", "name": "Base"}


class ComparisonTests(unittest.TestCase):
    def test_width_guidance_changes_review_only(self):
        brief = read("learning/cases/width-at-target/probe.json")
        before = select(brief, use_feedback=False)
        after = select(brief)
        key = "width-comparator-switch"
        self.assertEqual(after["action"], "propose")
        self.assertIsNone(after["comparison"]["selected"])

        def options(result):
            return [(c["plan"]["option"], c["score"]) for c in result["candidates"]]

        self.assertEqual(options(before), options(after))
        marked = set()
        for candidate in after["candidates"]:
            for record in candidate["feedback"]:
                if record["id"] == key:
                    self.assertIn(record["lesson"], candidate["plan"]["review_checks"])
                    marked.add(candidate["plan"]["option"])
        self.assertEqual(marked, {"aligned-dots", "lookup"})
        control = deepcopy(brief)
        control["comparison"]["metric"] = "Mean absolute error"
        others = select(control)["candidates"]
        self.assertTrue(others)
        self.assertFalse(any(f["id"] == key for c in others for f in c["feedback"]))

    def test_action_depends_on_question_and_inspection(self):
        paper = read("evals/comparisons/paper.json")
        report = portfolio.plan(paper)
        self.assertEqual(
            portfolio.markdown(report), (ROOT / "evals/comparisons/decisions.md").read_text()
        )
        main, status, table = report["decisions"]
        self.assertEqual(
            [row["comparison"]["selected"] for row in (main, status, table)],
            ["ratio-series", "winner-grid", "lookup"],
        )
        self.assertEqual(table["action"], "table")
        self.assertEqual(status["comparison"]["action"], "retain")
        reasons = {row["mark"]: row for row in main["comparison"]["assessments"]}
        for mark in ["winner-grid", "direction-grid", "winner-and-snapshot"]:
            self.assertIn("magnitude", reasons[mark]["lost"])
            self.assertEqual(reasons[mark]["veto"], ["ordered-effect-loss"])
        self.assertIn("trend", reasons["snapshot"]["lost"])
        self.assertEqual(main["comparison"]["references"][0]["paper"], "copulacpts")
        self.assertEqual(len(main["comparison"]["references"][0]["matches"]), 4)
        old = task()
        old["existing"] = [
            dict(id="prior", covers=[old["gap"]], inspection="Checked reference and axes.")
        ]
        self.assertEqual(select(old)["comparison"]["action"], "replace")
        old["comparison"]["current"] = "ratio-series"
        self.assertEqual(select(old)["action"], "keep")

    def test_scoped_veto_can_reverse_an_otherwise_eligible_choice(self):
        # Synthetic counterfactual isolates the action of feedback from information loss.
        query = task(
            duty="diagnostics",
            question="eligibility",
            measure="status",
            reference=FIXED,
            current="winner-grid",
            must=["eligibility"],
        )
        lesson = dict(
            next(f for f in lineage.FEEDBACK["records"] if f["decision"] == "reselect"),
            id="test",
            applies=dict(question="eligibility", duty="diagnostics"),
            exclude=dict(variable="budget"),
            encodings=["winner-grid"],
        )
        with patch.dict(lineage.FEEDBACK, records=[lesson]):
            self.assertEqual(select(query, use_feedback=False)["comparison"]["selected"], "winner-grid")
            self.assertEqual(select(query)["comparison"]["selected"], "support-map")
            query["comparison"]["must"].append("winner")
            self.assertEqual(select(query)["comparison"]["action"], "expand")
            query["comparison"]["variable"] = "budget"
            self.assertEqual(select(query)["comparison"]["selected"], "winner-grid")

    def test_root_operands_and_qualification_cannot_be_scored_away(self):
        for key in ["paired_ids", "denominators", "reference_ids", "eligibility_flags", "ordered_states"]:
            t = task()
            t["inputs"].remove(key)
            self.assertEqual(select(t)["action"], "defer", key)
        t = task(transform="root")
        self.assertEqual(select(t)["action"], "defer")
        t["inputs"].append("native_values")
        self.assertIn("Native", select(t)["candidates"][0]["plan"]["binding"])
        t["comparison"]["variable"] = "category"
        self.assertEqual(select(t)["action"], "defer")

    def test_different_handoffs_with_same_ordinary_tags(self):
        fixed = dict(reference=FIXED, current=None, eligibility="none")
        for q, measure, must, mark in [
            ("fixed", "absolute", "absolute", "aligned-dots"),
            ("ordered", "absolute", "absolute", "absolute-series"),
            ("ordered", "difference", "difference", "difference-series"),
            ("paired", "ratio", "ratio", "paired-change"),
            ("paired", "difference", "difference", "paired-change"),
        ]:
            t = task(**fixed, question=q, measure=measure, must=[must])
            choice = select(t)["candidates"][0]["plan"]
            self.assertEqual(choice["mark"], mark)
            if q == "paired":
                self.assertIn("parity = 1" if measure == "ratio" else "parity = 0", choice["x"])
        t = task(**fixed, question="local", variable="time", measure="absolute", must=["local"])
        t["objects"] = ["time_series"]
        t["inputs"].extend(["time_index", "shared_frame", "clock_alignment"])
        self.assertEqual(select(t)["comparison"]["selected"], "event-window")
        t["inputs"].remove("clock_alignment")
        self.assertEqual(select(t)["action"], "defer")

    def test_common_initial_level_and_unbroken_order(self):
        t = task(
            reference=FIXED,
            question="contribution",
            measure="contribution",
            duty="ablation",
            variable="configuration",
            eligibility="none",
            must=["sign"],
            operations=["Split", "Adjust jointly"],
        )
        choice = select(t)
        self.assertEqual(choice["comparison"]["selected"], "signed-steps")
        self.assertTrue(all(r["scope"] == "duty only" for r in choice["comparison"]["references"]))
        ops = choice["candidates"][0]["plan"]["operations"]
        rows = [
            dict(facet="X", step=1, before=20, after=22),
            dict(facet="X", step=2, before=22, after=12),
        ]
        self.assertEqual(body.changes(rows, ops), {"X": [-10, 50]})
        rows[1]["before"] = 19
        with self.assertRaises(ValueError):
            body.changes(rows, ops)
        t["inputs"].remove("denominators")
        self.assertEqual(select(t)["action"], "defer")

    def test_identity_and_support_are_not_optional(self):
        paper = read("evals/comparisons/paper.json")
        paper["claims"][1]["comparison"]["identity"]["Trial"] = "#ff0000"
        with self.assertRaisesRegex(ValueError, "identity conflict"):
            portfolio.plan(paper)
        option = select(task())["candidates"][0]["plan"]
        a = dict(
            x=1,
            facet="X",
            focal_ok="1",
            ref_ok="1",
            ref="Base",
            value="0.5",
            numerator="1",
            denominator="2",
        )
        b = dict(a, x=2, ref="Other")
        self.assertEqual(ratio_view._points([a, b], option)[1], [1, 2])
        self.assertEqual(ratio_view._ranges([1, 2, 4]), "1–2, 4")
        for bad in [
            dict(b, x=3),
            dict(b, ref=""),
            dict(b, value=""),
            dict(b, value="nan"),
            dict(b, value="0.70710678"),
        ]:
            with self.assertRaises(ValueError):
                ratio_view._points([a, bad], option)
        with self.assertRaises(ValueError):
            ratio_view._points([a, b], dict(option, reference=FIXED))

    def test_distribution_requires_samples_not_just_summaries(self):
        t = task(
            question="distribution",
            variable="category",
            measure="absolute",
            must=["distribution"],
            eligibility="none",
            reference={"kind": "none", "name": "All methods"},
            current=None,
        )
        self.assertEqual(select(t)["action"], "defer")
        t["inputs"].extend(["samples", "group_counts"])
        self.assertEqual(select(t)["comparison"]["selected"], "empirical-cdf")

    def test_transfer_requires_reported_spread(self):
        t = read("research/coverage-spread/brief.json")
        decision = select(t)
        c = decision["candidates"][0]
        self.assertEqual((c["id"], c["plan"]["mark"]), ("evidence-forest", "interval-rows"))
        self.assertIn("interval-by-site", c["visual_guidance"]["proposed_recipes"])
        self.assertEqual(c["visual_guidance"]["application"]["state"], "reviewed")
        self.assertTrue(c["plan"]["review_checks"])
        self.assertIn("interval-by-site", [row["id"] for row in library.search("L5", "coverage-spread")])
        for key in ["replicate_count", "interval_method"]:
            bad = deepcopy(t)
            bad["inputs"].remove(key)
            self.assertEqual(select(bad)["action"], "defer")
        self.assertTrue(list(library.search("papers", "training size sweep")))
        self.assertEqual(decision, read("research/coverage-spread/full/selection.json"))
