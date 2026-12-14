"""A selected value can change configuration. An empty eligible set has no value."""

import csv
import json
from pathlib import Path
import unittest

from scripts import library, planning

ROOT = Path(__file__).resolve().parents[1] / "research" / "delivery-window"


class ScopeTests(unittest.TestCase):
    def setUp(self):
        self.task = json.loads((ROOT / "brief.json").read_text())
        with (ROOT / "synthetic.csv").open() as f:
            self.rows = list(csv.DictReader(f))
        self.c = self.task["comparison"]

    def options(self):
        return [p["plan"] for p in planning.select(self.task)["candidates"]]

    def test_selection_requires_both_contracts(self):
        self.assertEqual(len(self.options()), 2)
        for question in [
            "Is a FIXED model as good as picking the best at each budget?",
            "Can a single configuration follow the upper envelope?",
            "按距离逐点择优和固定方案，运费差多少？",
        ]:
            self.assertIn("smoothadv-f2", {r["id"] for r in library.precedents(question)})
        self.assertNotIn("smoothadv-f2", {r["id"] for r in library.precedents("one fixed model")})
        self.c["fixed"]["Pine"] = "absent"
        self.assertFalse(self.options())
        self.c["fixed"]["Pine"] = "Rush"
        self.task["inputs"].remove("reference_ids")
        self.assertFalse(self.options())

    def test_tied_prices_and_a_gap(self):
        from scripts.selection_scope import summarize

        table = summarize(self.options()[0], self.rows)
        pine = {r["x"]: r for r in table if r["method"] == "Pine"}
        self.assertEqual(pine[5]["winners"], "Local | Link")
        self.assertIsNone(pine[6]["best"])
        self.assertIsNone(pine[6]["fixed_value"])
        self.assertEqual(pine[7]["best"], 11)
        self.assertEqual(pine[7]["fixed_value"], 14)
        self.c["direction"] = "higher"
        self.assertEqual(summarize(self.options()[0], self.rows)[0]["best"], 10)

    def test_support_is_observed_not_imputed(self):
        from scripts.selection_scope import summarize

        plan = self.options()[0]
        for rows in [
            self.rows[5:],
            self.rows[1:],
            self.rows + self.rows[:1],
            [dict(self.rows[0], pair_id="other")] + self.rows[1:],
            [dict(self.rows[0], config="unknown")] + self.rows[1:],
        ]:
            with self.assertRaises(ValueError):
                summarize(plan, rows)
        self.rows[0]["value"] = "0"
        self.assertEqual(summarize(plan, self.rows)[0]["best"], 0)
        self.rows[1]["ok"] = "0"
        first = summarize(plan, self.rows)[0]
        self.assertEqual(first["best"], 0)
        self.assertIsNone(first["fixed_value"])
