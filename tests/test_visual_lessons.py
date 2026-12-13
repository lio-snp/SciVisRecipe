"""Check the route from a reading to a physical mark. A passing test cannot approve the design."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import body, comparison, library, planning

ROOT = Path(__file__).resolve().parents[1]
CASE = ROOT / "research" / "transit-forecast"


def read(path):
    return json.loads(path.read_text())


def options(brief):
    return {o["plan"]["option"]: o["plan"] for o in planning.select(brief)["candidates"]}


class VisualLessonTests(unittest.TestCase):
    def test_an_unrelated_field_without_prose_cues(self):
        task = read(CASE / "brief.json")
        task.update(
            gap="Which readings escape during the change?",
            claim="The devices differ.",
            prior="Same sensor and clock.",
        )
        c = task["comparison"]
        c.update(
            metric="Discharge",
            unit="L/s",
            subfield="hydrology",
            axis="Time (h)",
            method="A",
            identity={"A": "#ff3300", "B": "#006677"},
            reading=dict(
                first="Find the misses.",
                primary=["local", "trend"],
                caption="Two estimates.",
                verify="Check paired observations.",
            ),
        )
        del c["methods"]
        for uncertainty in [
            "Prediction Intervals",
            "FORECAST-band",
            "predictive_interval",
            "预测带",
        ]:
            c.update(uncertainty=uncertainty)
            plans = options(task)
            self.assertEqual(set(plans), {"prediction-bands.columns", "prediction-bands.rows"})
            for plan in plans.values():
                self.assertEqual(plan["lesson"]["reference"], "spci-f5")
                self.assertEqual(plan["binding"], plan["lesson"]["hold"])
                self.assertIn(plan["lesson"]["check"], plan["review_checks"])
                self.assertFalse(plan["lesson"]["evidence_for_claim"])
        c.update(question="uncertainty", style={"publication": "single"})
        self.assertEqual(list(options(task)), ["prediction-bands.rows"])

    def test_defers_missing_evidence_and_disallows_injected_lessons(self):
        for field in [
            "paired_ids",
            "clock_alignment",
            "metric_units",
            "interval_method",
            "sample_ids",
        ]:
            brief = read(CASE / "brief.json")
            brief["inputs"].remove(field)
            result = planning.select(brief)
            self.assertEqual(result["action"], "defer")
            self.assertFalse(result["candidates"])
        brief = read(CASE / "brief.json")
        with patch.object(comparison, "applied_studies", return_value={}):
            self.assertEqual(planning.select(brief)["action"], "defer")
        brief["comparison"]["lesson"] = {"version": "forced"}
        with self.assertRaisesRegex(ValueError, "library binds"):
            planning.select(brief)

    def test_rolling_and_replicate_uncertainty_are_distinct(self):
        brief = read(CASE / "diagnostic.json")
        plan = options(brief)["rolling-pair"]
        self.assertEqual(plan["lesson"]["reference"], "spci-f4")
        self.assertTrue(any("solid series" in s for s in plan["review_checks"]))
        self.assertFalse(
            any(
                "solid series" in s
                for s in options(read(CASE / "brief.json"))["prediction-bands.rows"][
                    "review_checks"
                ]
            )
        )
        for field, value in [
            ("target", 90),
            ("window", 1),
            ("window", 15.5),
            ("variable", "category"),
            ("uncertainty", "SD"),
        ]:
            task = read(CASE / "diagnostic.json")
            task["comparison"][field] = value
            self.assertEqual(planning.select(task)["action"], "defer")
        spread = read(ROOT / "research" / "coverage-spread" / "brief.json")
        selected = planning.select(spread)
        self.assertIn("spread", selected["comparison"]["required"])
        self.assertNotIn("prediction", selected["comparison"]["required"])

    def test_links_from_each_level_return_the_same_version(self):
        for key, row in library.applied_studies().items():
            for layer, ids in (
                ("L2", row["primitives"]),
                ("L3", row["micro"]),
                ("L4", [row["composition"]]),
            ):
                records = library.placed_views(layer)
                for entry in ids:
                    self.assertEqual(records[entry]["applications"][key], row)
            self.assertEqual(library.placed_views("L5")[key], row)
            self.assertEqual(
                list(library.precedents(row["reference"]))[0]["applications"][0]["version"], key
            )

    def test_changing_a_lesson_changes_pixels_and_invalidates_a_review(self):
        brief, csv = CASE / "brief.json", CASE / "observations.csv"
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            keys = body.previews(brief, csv, root)
            self.assertEqual(len(keys), 2)
            decision = read(CASE / "decision.json")
            for key in keys:
                spec = read(root / key / "resolved.json")
                roles = {r["role"] for r in spec["used"]["roles"]}
                self.assertFalse(roles & {"panel_title", "annotation"})
                caption = (root / key / "caption.txt").read_text()
                self.assertIn("Top to bottom" if key.endswith("rows") else "Left to right", caption)
                self.assertIn("Fixed (114/141 covered, mean width 0.180 pp)", caption)
                self.assertIn("Phase-aware (131/141 covered, mean width 0.251 pp)", caption)
                self.assertEqual(spec["identities"], read(brief)["comparison"]["identity"])
                proof = root / key / "proof.json"
                entry = decision["previews"][key]
                entry.update(
                    path=key,
                    proof_sha256=body.digest(proof),
                    sha256=body.digest(proof.parent / "figure.png"),
                )
            body.save(root / "decision.json", decision)
            lessons = library.applied_studies()
            lessons["matched-bands@1"]["drawing"]["alpha"] = 0.63
            with patch.object(comparison, "applied_studies", return_value=lessons):
                key = decision["choice"]
                body.generate(brief, csv, root / "variant", preview=key)
                self.assertNotEqual(
                    body.digest(root / key / "figure.png"),
                    body.digest(root / "variant" / "figure.png"),
                )
                self.assertEqual(read(root / "variant" / "resolved.json")["drawing"]["alpha"], 0.63)
                with self.assertRaisesRegex(ValueError, "changed since review"):
                    body.generate(brief, csv, root / "final", decision=root / "decision.json")

    def test_panel_heading_requires_an_explicit_request(self):
        task = read(CASE / "brief.json")
        reading = task["comparison"]["reading"]
        reading["panel_header"] = "false"
        with self.assertRaisesRegex(ValueError, "panel_header"):
            planning.select(task)
        reading["panel_header"] = True
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            body.save(root / "brief.json", task)
            body.generate(root / "brief.json", CASE / "observations.csv", root / "proof",
                          preview="prediction-bands.rows")
            spec = read(root / "proof/resolved.json")
            self.assertIn({"role": "panel_title", "color": "ink"}, spec["used"]["roles"])
            self.assertNotIn("114/141", (root / "proof/caption.txt").read_text())
