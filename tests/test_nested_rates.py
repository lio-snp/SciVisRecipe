"""Evidence and geometry checks for two binary events on the same population."""

from copy import deepcopy
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import body, comparison, nested_rates, planning, render

ROOT = Path(__file__).resolve().parents[1] / "research" / "nested-rates"


def choices(task):
    return {r["plan"]["option"]: r for r in planning.select(task)["candidates"]}


class NestedRatesTests(unittest.TestCase):
    def setUp(self):
        self.task = json.loads((ROOT / "brief.json").read_text())
        self.c = self.task["comparison"]
        with (ROOT / "data.csv").open() as f:
            self.rows = list(csv.DictReader(f))

    def test_structured_reading_selects_without_lexical_cues(self):
        self.task.update(claim="X", prior="Y", gap="Z")
        self.c.update(
            metric="Frequency",
            subfield="Ecology",
            axis="Site",
            outcomes={"inclusive": "Hatched", "qualified": "Tagged"},
        )
        result = planning.select(self.task)
        self.assertIsNone(result["comparison"]["selected"])
        self.assertEqual(
            {item["plan"]["option"] for item in result["candidates"]},
            {"nested-rates." + k for k in ("overlaid", "paired", "partitioned")},
        )
        self.assertTrue(all(item["plan"]["renderer"] == "automatic" for item in result["candidates"]))

    def test_unreviewed_visual_example_is_withheld(self):
        with patch("scripts.reuse.policy_id", return_value="stale"):
            self.assertFalse(choices(self.task))

    def test_unrelated_fixed_comparison_is_unchanged(self):
        self.c["reading"].update(primary=["absolute"], local=["identity"], table=[])
        ordinary = planning.select(self.task)
        with patch.object(
            comparison, "VIEWS", {k: v for k, v in comparison.VIEWS.items() if k != "nested-rates"}
        ):
            self.assertEqual(ordinary, planning.select(self.task))
        self.assertTrue(ordinary["candidates"])

    def test_missing_or_incompatible_support_defers(self):
        for key in self.task["inputs"]:
            task = deepcopy(self.task)
            task["inputs"].remove(key)
            self.assertEqual(planning.select(task)["action"], "defer", key)
        for key, value in (
            ("uncertainty", "SD"),
            ("pairing", "none"),
            ("eligibility", "filtered"),
            ("transform", "root"),
            ("variable", "time"),
            ("unit", "kg"),
            ("outcomes", {"inclusive": "Passed", "qualified": "passed"}),
            ("populations", {"x": {"id": "A", "total": True}}),
            ("populations", {"x": {"id": "A", "total": 30}, "y": {"id": "A", "total": 40}}),
        ):
            task = deepcopy(self.task)
            task["comparison"][key] = value
            self.assertFalse(choices(task), key)

    def test_invalid_cells_duplicates_and_unrecorded_intervals_fail(self):
        for key, value in (
            ("total", "201"),
            ("total", "0"),
            ("sample_id", "other"),
            ("qualified", "156"),
            ("inclusive", "130"),
            ("joint", "156"),
            ("joint", "136"),  # Both upper bounds hold but neither would be negative.
            ("inclusive", "-2"),
            ("joint", "123.8"),
            ("joint", ""),
            ("method", "other"),
            ("interval_low", "23"),
        ):
            with self.assertRaises(ValueError, msg=(key, value)):
                nested_rates.counts(self.c, [dict(self.rows[0], **{key: value}), *self.rows[1:]])
        for rows in (self.rows[1:], self.rows + self.rows[:1], self.rows[:-3]):
            with self.assertRaises(ValueError):
                nested_rates.counts(self.c, rows)

    def test_counts_preserve_ties_zero_and_both_denominators(self):
        plan = choices(self.task)["nested-rates.overlaid"]["plan"]
        data = list(body.companion(plan, self.rows[::-1]))
        self.assertEqual(
            [(r["facet"], r["method"]) for r in data], [(r["facet"], r["method"]) for r in self.rows]
        )
        self.assertEqual((data[0]["inclusive_pct"], data[0]["joint_pct"]), (91, 68.5))
        self.assertEqual(data[3]["joint_pct"], data[4]["joint_pct"])
        self.assertEqual(data[5]["inclusive_only"], 0)
        for d in data:
            self.assertEqual(
                sum(d[k] for k in ("joint", "inclusive_only", "qualified_only", "neither")), d["total"]
            )
        self.rows[0].update(inclusive="0", joint="0")
        self.assertEqual(nested_rates.counts(plan, self.rows)[0]["joint_pct"], 0)

    def test_geometry_is_bound_to_native_counts(self):
        render.configure()
        for name, item in choices(self.task).items():
            plan = item["plan"]
            page = nested_rates.draw(
                plan, self.rows, render.resolve(render.DESIGN, item, **plan["style"])
            )
            ax = page.fig.axes[1]
            self.assertEqual(len(ax.patches), 2 * len(self.rows))
            self.assertTrue(all(spine.get_visible() for spine in ax.spines.values()))
            self.assertGreater(ax.get_xlim()[1], 100)
            for i, d in enumerate(page.used["counts"]):
                a, b = ax.patches[2 * i : 2 * i + 2]
                self.assertEqual(a.get_x(), 0)
                if name.endswith("partitioned"):
                    self.assertEqual(a.get_width(), d["joint_pct"])
                    self.assertEqual(b.get_x(), a.get_width())
                    self.assertAlmostEqual(b.get_x() + b.get_width(), d["inclusive_pct"])
                else:
                    self.assertEqual(
                        (a.get_width(), b.get_width()), (d["inclusive_pct"], d["joint_pct"])
                    )
                    self.assertEqual(b.get_x(), 0)
                    if name.endswith("overlaid"):
                        self.assertGreater(a.get_height(), b.get_height())
                        self.assertAlmostEqual(
                            a.get_y() + a.get_height() / 2, b.get_y() + b.get_height() / 2
                        )

    def test_review_and_refusal_leave_no_unchecked_export(self):
        inputs = {k: body.digest(ROOT / f) for k, f in (("brief", "brief.json"), ("data", "data.csv"))}
        decision = body.reviewed(ROOT / "decision.json", choices(self.task), inputs)
        self.assertEqual(decision["choice"], "nested-rates.overlaid")
        with TemporaryDirectory() as temp:
            out = Path(temp) / "proofs"
            with self.assertRaisesRegex(ValueError, "Do not draw"):
                body.previews(ROOT / "missing-denominators.json", ROOT / "data.csv", out)
            bad = Path(temp) / "bad.csv"
            source = (ROOT / "data.csv").read_text()
            for content in (source.replace("B17", "other", 1), source.replace("total,", "total,total,")):
                bad.write_text(content)
                with self.assertRaises(ValueError):
                    body.previews(ROOT / "brief.json", bad, out)
            self.assertFalse(out.exists())
