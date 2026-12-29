"""Exercise the coordinate contracts independently of appearance review."""
from copy import deepcopy
from hashlib import sha256
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from matplotlib.figure import Figure
import numpy as np

from scripts import first_draw, library, registered, transfer
from scripts.planning import ROOT, select

CASES = ("two-origins", "inverse-address", "registered-fields", "fixed-references",
         "matched-loss", "peak-route", "field-interventions")


def folder(case):
    return ROOT / "learning" / "cases" / case / "probe"


def brief(case):
    return json.loads((folder(case) / "brief.json").read_text())


def views(task):
    return select(task).get("presentation", {}).get("views", [])


class RegisteredTests(unittest.TestCase):
    def test_cli_keeps_scores_and_requires_a_current_review(self):
        for case in CASES:
            p = folder(case)
            receipt = json.loads((p / "selection.json").read_text())
            self.assertEqual(sha256((p / "brief.json").read_bytes()).hexdigest(), receipt["brief_sha256"])
            self.assertFalse(receipt["before"]["views"])
            for name, key in (("brief", "after"), ("missing", "missing")):
                result = json.loads(subprocess.check_output(
                    [sys.executable, "scripts/find.py", "--task", p / (name + ".json"), "--json"], cwd=ROOT))
                self.assertNotIn(case, json.dumps(result["task"]))
                candidates = [dict(id=c["id"], score=c["score"]) for c in result["candidates"]]
                self.assertEqual(candidates, receipt["before"]["candidates"])
                selected = result["presentation"]["views"]
                self.assertEqual([v["view"] for v in selected], receipt[key]["views"])
                if name == "brief":
                    view, = selected
                    base = "time-alignment" if case == "matched-loss" else "operator-map"
                    self.assertEqual((view["via"], view["reuse"]["use"]), (base, "visual"))
                    for layer in ("L2", "L3"):
                        self.assertLessEqual(set(view["layers"][layer]), set(library.placed_views(layer)))
                    self.assertEqual(view["binding"], json.loads((p / "resolved.json").read_text())["binding"])
                else:
                    self.assertFalse(selected)
                    with tempfile.TemporaryDirectory() as tmp:
                        dest = Path(tmp) / "missing"
                        with self.assertRaises(ValueError):
                            transfer.render(result["task"], dest)
                        self.assertFalse(dest.exists())
            with tempfile.TemporaryDirectory() as tmp, patch("scripts.reuse.policy_id", return_value="stale"):
                with self.assertRaisesRegex(ValueError, "visual review"):
                    transfer.render(brief(case), Path(tmp) / case)

    def test_scoped_evidence_only(self):
        for case in CASES:
            task = brief(case)
            task.update(claim="Other", gap="Where?", prior="Unknown")
            self.assertEqual(views(task)[0]["view"], case)
            self.assertFalse(views(dict(task, evidence="observed_data")))
            self.assertFalse(views(dict(task, position="appendix")))
            for observable in task["presentation"]["observables"]:
                changed = deepcopy(task)
                changed["presentation"]["observables"].remove(observable)
                self.assertFalse(views(changed))
            if case in {"inverse-address", "registered-fields", "fixed-references", "field-interventions"}:
                task["presentation"]["materials"].remove("field")
                self.assertFalse(views(task))

    def test_common_loss_uses_every_minute(self):
        task = brief("matched-loss")
        data = task["presentation"]["samples"]
        binding = views(task)[0]["binding"]
        np.testing.assert_allclose(binding["mse"], [21.28] * 3, rtol=1e-6)
        for i in (0, 12, 24):
            other = deepcopy(task)
            other["presentation"]["samples"]["estimates"][0]["values"][i] += 1
            self.assertFalse(views(other))
        data["estimates"][0]["values"] = data["estimates"][1]["values"]
        self.assertFalse(views(task))

    def test_valid_window_and_weighted_peaks(self):
        task = brief("peak-route")
        data = task["presentation"]["samples"]
        binding = views(task)[0]["binding"]
        for row, f in zip(binding["readouts"], data["filters"]):
            result = np.maximum(0, np.correlate(data["signal"], f["kernel"], mode="valid"))
            np.testing.assert_array_equal(result, row["response"])
            self.assertEqual(np.argmax(result), row["start"])
        self.assertAlmostEqual(6.2, binding["score"])
        self.assertTrue(binding["flag"])
        data["threshold"] = binding["score"]
        self.assertFalse(views(task)[0]["binding"]["flag"])
        data["filters"][0]["kernel"] = data["filters"][1]["kernel"]
        self.assertFalse(views(task))
        data["signal"] = [1, 0, 1, 0] * 3
        self.assertFalse(views(task))

    def test_separate_interventions_and_signed_support(self):
        task = brief("field-interventions")
        data = task["presentation"]["samples"]
        binding = views(task)[0]["binding"]
        src = np.asarray(data["field"])
        np.testing.assert_array_equal(src[:, 12], np.array(binding["warped"])[:, 19])
        expected = src.copy()
        expected[:, 10:15] = 0
        np.testing.assert_array_equal(expected, binding["masked"])
        for change in (dict(knots=[[0, 0], [31, 31]]), dict(span=[-1, 15]),
                       dict(knots=[[0, 0], [17, 18], [22, 16], [31, 31]]),
                       dict(field=[src[0].tolist(), []]), dict(fill=True)):
            other = deepcopy(task)
            other["presentation"]["samples"].update(change)
            self.assertFalse(views(other))

    def test_only_target_scores_are_averaged_after_normalization(self):
        task = brief("fixed-references")
        data = task["presentation"]["samples"]
        levels = views(task)[0]["binding"]["levels"]
        rows, cols = (np.array(data[k], dtype=float) for k in ("references", "observations"))
        rows /= np.linalg.norm(rows, axis=1, keepdims=True)
        cols /= np.linalg.norm(cols, axis=1, keepdims=True)
        for s, actual in zip(data["block_sizes"], levels):
            expected = (rows @ cols.T).reshape(len(rows), -1, s).mean(axis=-1)
            np.testing.assert_allclose(actual, expected)
        for change in (dict(axis="both"), dict(stride=1), dict(block_sizes=[1, 2, 3]),
                       dict(references=[[0, 0, 0]] * 4), dict(step=False),
                       dict(observations=[[1, 1]] * 16)):
            with self.subTest(change=change):
                altered = deepcopy(task)
                altered["presentation"]["samples"].update(change)
                self.assertFalse(views(altered))

    def test_same_query_two_sources_and_no_silent_tie_breaking(self):
        task = brief("two-origins")
        d = views(task)[0]["binding"]
        a, b = d["comparisons"]
        self.assertEqual([a["winner"], b["winner"]], ["A", "B"])
        self.assertEqual(a["representatives"][0], [14, 14])
        self.assertEqual(b["representatives"][1], [24, 21])
        fig = Figure()
        registered.signatures(fig, d, first_draw.packet())
        self.assertTrue(all(ax.get_aspect() == 1 for ax in fig.axes))
        self.assertEqual(fig.axes[0].get_xlim(), fig.axes[1].get_xlim())
        self.assertEqual(fig.axes[0].get_ylim(), fig.axes[1].get_ylim())
        data = task["presentation"]["samples"]
        data["query"] = [33, 12]
        self.assertEqual([c["winner"] for c in views(task)[0]["binding"]["comparisons"]], ["C", "C"])
        data["query"] = [19.5, 19.5]
        self.assertFalse(views(task))

    def test_inverse_sample_and_masked_border(self):
        task = brief("inverse-address")
        d = views(task)[0]["binding"]
        self.assertEqual(d["source"], [6, 13])
        fig = Figure()
        registered.registration(fig, d, first_draw.packet())
        self.assertEqual(sum(line.get_marker() == "o" for line in fig.axes[0].lines), 2)
        u, v = [image.get_array() for image in fig.axes[0].images]
        if u is None or v is None:
            self.fail("Both detector images must carry arrays.")
        self.assertAlmostEqual(v[10, 11], d["value"])
        np.testing.assert_array_equal(v[:-3, 5:], u[3:, :-5])
        mask = np.ma.getmaskarray(v)
        self.assertTrue(mask[-3:, :].all() and mask[:, :5].all())
        for bad in (dict(target=[1, 0]), dict(offset=[2.5, 3]), dict(outside="zero")):
            changed = deepcopy(task)
            changed["presentation"]["samples"].update(bad)
            self.assertFalse(views(changed))

    def test_holes_are_excluded_from_both_decisions(self):
        task = brief("registered-fields")
        d = views(task)[0]["binding"]
        self.assertEqual(d["area_mm2"], 9812)
        a, b = d["loads"]
        self.assertGreater(a["peak"], b["peak"])
        self.assertFalse(a["alarm"])
        self.assertTrue(b["alarm"])
        fig = Figure()
        registered.pressure(fig, d, first_draw.packet())
        y, x = np.indices((90, 120)) + .5
        mask = np.logical_and.reduce([np.hypot(x-u, y-v) > r for u, v, r in d["holes_mm"]])
        for ax, case in zip(fig.axes[:2], d["loads"]):
            self.assertEqual(ax.images[0].get_clim(), (0, 100))
            field = ax.images[0].get_array()
            if field is None:
                self.fail("The plotted pressure field is missing.")
            self.assertAlmostEqual(field[mask].mean(), case["mean"])
        data = task["presentation"]["samples"]
        data["threshold"] = 24
        self.assertFalse(any(c["alarm"] for c in views(task)[0]["binding"]["loads"]))
        data["scale"] = [0, 70]
        self.assertFalse(views(task))
