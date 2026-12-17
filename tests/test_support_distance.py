"""Sparse support is independent of the complete evaluation run."""

from copy import deepcopy
import csv
import json
from pathlib import Path
import unittest

from scripts import band_views, planning, render


PROBE = Path(__file__).resolve().parents[1] / "learning/cases/support-distance/probe"


class SupportDistanceTests(unittest.TestCase):
    def setUp(self):
        self.task = json.loads((PROBE / "brief.json").read_text())
        with (PROBE / "observations.csv").open() as stream:
            self.rows = list(csv.DictReader(stream))

    def draw(self, candidate):
        plan = candidate["plan"]
        spec = render.resolve(render.DESIGN, candidate, **plan["style"])
        spec.update(drawing=plan["lesson"]["drawing"], transfer={})
        return band_views.prediction_bands(plan, self.rows, spec)

    def test_each_panel_uses_supplied_coordinates_but_only_counts_evaluation(self):
        c = self.task["comparison"]
        c["landmarks"]["role"] = "training"
        c["landmarks"]["samples"][0]["value"] = 32.0  # Beyond every evaluation bound.
        samples = [(p["x"], p["value"]) for p in c["landmarks"]["samples"]]
        candidates = planning.select(self.task)["candidates"]
        self.assertEqual(len(candidates), 2)
        for candidate in candidates:
            page = self.draw(candidate)
            self.assertEqual(page.used["count"], 40)
            self.assertEqual([m["covered"] for m in page.used["summaries"].values()], [29, 40])
            self.assertIn("6 separate training samples", band_views.caption(candidate["plan"], page.used))
            axes = page.fig.axes[1:]
            self.assertEqual(len(axes), 2)
            for ax in axes:
                crosses, = [line for line in ax.lines if line.get_marker() == "x"]
                self.assertEqual(list(zip(*crosses.get_data())), samples)
                self.assertEqual(ax.get_xlim(), axes[0].get_xlim())
                self.assertEqual(ax.get_ylim(), axes[0].get_ylim())
                self.assertGreater(ax.get_ylim()[1], 32.0)
        c["reading"]["observed_support"] = False
        plain = self.draw(planning.select(self.task)["candidates"][0])
        self.assertNotIn("landmarks", plain.used)
        self.assertEqual(plain.used["summaries"], page.used["summaries"])

    def test_no_extension_without_shared_evidence(self):
        samples = self.task["comparison"]["landmarks"]["samples"]
        for bad in (dict(role="evaluation"), dict(unit="K"), dict(source=""), dict(method="A"),
                    dict(samples=[]), dict(samples=[samples[0]] * 2), dict(samples=[[1, 2]]),
                    dict(samples=[dict(samples[0], value=float("nan"))])):
            task = deepcopy(self.task)
            task["comparison"]["landmarks"].update(bad)
            with self.subTest(invalid=bad):
                self.assertEqual(planning.select(task)["action"], "defer")
        task = deepcopy(self.task)
        del task["comparison"]["landmarks"]
        self.assertEqual(planning.select(task)["action"], "defer")
        self.task["inputs"].remove("samples")
        self.assertEqual(planning.select(self.task)["action"], "defer")

    def test_reject_conflicts_with_evaluation_csv(self):
        for change in (dict(id="E1"), dict(x=-1)):
            task = deepcopy(self.task)
            task["comparison"]["landmarks"]["samples"][0].update(change)
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "support"):
                self.draw(planning.select(task)["candidates"][0])
        self.task["comparison"]["landmarks"]["facet"] = "Probe 2"
        with self.assertRaisesRegex(ValueError, "facet"):
            self.draw(planning.select(self.task)["candidates"][0])
