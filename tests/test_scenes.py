"""Test numerical correspondence and routing. No image preference is inferred."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

import numpy as np

from scripts import reuse
from scripts.planning import select
from scripts.portfolio import plan
from scripts.relief import Relief
from scripts.windows import Window
from scenes.rim.sample import field, patch, photo

ROOT = Path(__file__).resolve().parents[1]


def load(task):
    return json.loads((ROOT / "scenes" / task / "brief.json").read_text())


class PresentationTests(unittest.TestCase):
    def test_role_changes_the_view_after_eligibility(self):
        task = load("rim")
        self.assertFalse({"recipe", "lineage", "pattern"} & task.keys())
        unstyled = {k: v for k, v in task.items() if k != "presentation"}
        result = select(task)
        self.assertEqual(result["candidates"], select(unstyled)["candidates"])
        self.assertEqual(result["candidates"], select(task, use_feedback=False)["candidates"])
        options = result["presentation"]["views"]
        self.assertEqual([v["view"] for v in options], ["sample-first", "surface-first"])
        self.assertEqual(len(options[0]["checks"]), 1)
        self.assertIn("distances", options[1]["checks"][0])
        self.assertEqual(select(task, use_feedback=False)["presentation"]["views"][0]["checks"], [])
        analysis = select(dict(task, position="analysis"))["presentation"]
        self.assertEqual([v["view"] for v in analysis["views"]], ["coordinate-check"])
        task["inputs"].remove("field_definition")
        self.assertEqual([v["view"] for v in select(task)["presentation"]["views"]], ["sample-first"])
        task["presentation"]["materials"].remove("photo")
        self.assertEqual(select(task)["presentation"]["views"], [])

    def test_existing_and_missing_evidence_override_presentation(self):
        task = load("rim")
        for action, changes in (("keep", dict(existing=[dict(id="other", covers=[task["gap"]],
                                                             inspection="Both shifts and scores visible")])),
                                ("defer", dict(inputs=[]))):
            decision = select(dict(task, **changes))
            self.assertEqual(decision["action"], action)
            self.assertNotIn("presentation", decision)
        task["presentation"]["ownership"] = ["axis"]
        with self.assertRaisesRegex(ValueError, "ownership"):
            select(task)

    def test_portfolio_reuse_drops_duplicate_scenes(self):
        task = load("rim")
        paper = dict(title="Patch shifts", shared={}, context=task, existing=[],
                     sources={"img": dict(locator="image", inputs=task["inputs"], evidence=task["evidence"])},
                     claims=[dict(id=i, source="img") for i in ("first", "second")])
        first, second = plan(paper)["decisions"]
        self.assertIn("presentation", first)
        self.assertEqual(second["action"], "reuse")
        self.assertNotIn("presentation", second)

    def test_owner_entry_and_recorded_lettering(self):
        for brief in sorted((ROOT / "scenes").glob("*/*brief.json")):
            raw = subprocess.check_output([sys.executable, "scripts/find.py", "--task", str(brief), "--json"],
                                          cwd=ROOT)
            current = json.loads(raw)
            archived = json.loads(brief.with_name(brief.name.replace("brief", "selection")).read_text())
            self.assertEqual(current["task"], archived["task"])
            self.assertEqual(current, reuse.guide_task(archived))
            self.assertEqual(current["presentation"]["lettering"], archived["presentation"]["lettering"])
            for view in current["presentation"]["views"]:
                self.assertEqual(bool(view["example"]), view["reuse"]["use"] == "visual")
                self.assertEqual(view["layers"]["L1"], ["academic"])
        self.assertEqual(select(load("paired-runs"))["presentation"]["lettering"], {"callout": "open"})
        self.assertEqual(select(load("readout"))["presentation"]["lettering"]["formula"], "dashed")


class RegistrationTests(unittest.TestCase):
    def test_real_patch_axes_denominator_and_clipping(self):
        img = photo()
        z = field(img)
        self.assertEqual(z.shape, (25, 25))
        self.assertEqual(z[12, 12], 0)
        self.assertAlmostEqual(z[12, 20], 33530 / 5043)
        self.assertAlmostEqual(z[20, 12], 304803 / 5043)
        np.testing.assert_array_equal(patch(img, 0, 8), img[186:227, 270:311])
        self.assertEqual(Window(270, 178, 41, 41, 0, 0, 2).center(290, 198), (41, 41))
        with self.assertRaises(ValueError):
            patch(img, -271, 0)

    def test_projection_rejects_folds_and_truncated_heights(self):
        offsets = np.arange(-12, 13)
        z = field(photo())
        for gain, upper, reason in [(1.7, 100, "folds"), (1.03, 89, "scale")]:
            cam = Relief((316, 177), 10.7, gain, 16, 31)
            with self.assertRaisesRegex(ValueError, reason):
                cam.surface(None, offsets, offsets, z, ramp=None, limits=(0, upper), stride=4, levels=[])


if __name__ == "__main__":
    unittest.main()
