"""Check paired operating points and refuse to invent a measurement."""

import csv
import json
from pathlib import Path
import unittest

from scripts import library, planning, traces, body

ROOT = Path(__file__).resolve().parents[1] / "research" / "sensor-budget"


def options(brief):
    return {p["plan"]["option"]: p["plan"] for p in planning.select(brief)["candidates"]}


class SampledTests(unittest.TestCase):
    def setUp(self):
        self.task = json.loads((ROOT / "brief.json").read_text())
        self.c = self.task["comparison"]
        with (ROOT / "synthetic.csv").open() as f:
            self.rows = list(csv.DictReader(f))

    def test_discover_without_method_or_domain_name(self):
        self.task["gap"] = "Which result changes?"
        self.c.update(axis="Time allowed (s)", metric="Loss", subfield="search")
        plans = options(self.task)
        self.assertIn("absolute-series.overlay", plans)
        plan = plans["absolute-series.sampled"]
        self.assertEqual(plan["lesson"]["reference"], "selectivenet-f2")
        for q in [
            "Compare modelS across BUDGETS",
            "How does selective risk vary with coverage?",
            "不同采样比例下两种算法的误差如何变化？",
        ]:
            self.assertIn("selectivenet-f2", [x["id"] for x in library.precedents(q)])
        self.assertFalse(list(library.precedents("Mean error for one budget")))
        self.task["inputs"].remove("paired_ids")
        self.assertNotIn("absolute-series.sampled", options(self.task))

    def test_settings_are_evidence(self):
        plan = options(self.task)["absolute-series.sampled"]
        for rows in [
            self.rows[:-1],
            self.rows[2:],
            self.rows + self.rows[:1],
            [dict(self.rows[0], pair_id="unmatched")] + self.rows[1:],
        ]:
            with self.assertRaises(ValueError):
                traces._series(plan, rows)
        for ticks in [[10], [10, 10, 90], [10, 7, 90], ["10", 50, 90]]:
            self.c["settings"]["Burst"] = ticks
            self.assertNotIn("absolute-series.sampled", options(self.task))

    def test_different_grids_do_not_imply_missing_samples(self):
        self.c["settings"]["Smooth"] = self.c["settings"]["Smooth"][1:]
        self.assertEqual(set(options(self.task)), {"absolute-series.sampled"})
        plan = options(self.task)["absolute-series.sampled"]
        data, _ = traces._series(plan, self.rows[2:])
        self.assertNotIn((10, "Scout"), data["Smooth"])
        self.assertIn((10, "Scout"), data["Burst"])

    def test_no_eligible_comparator_leaves_the_ratio_empty(self):
        self.c.update(
            measure="ratio",
            reference=dict(kind="changing", name="best", pool=["Grid"]),
            eligibility="At the specified budget",
            annotations=[10],
        )
        self.assertNotIn("absolute-series.sampled", options(self.task))
        self.rows[1]["ok"] = "0"
        first = next(body.companion(self.c, self.rows))
        self.assertEqual(first["reference"], "")
        self.assertIsNone(first["ratio"])
