"""Exercise placed view eligibility separately from rendering and reader review."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from scripts import reuse
from scripts.planning import select
from scripts.library import precedents
from scripts.scene import render

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "research/scene-transfer"
ROUTES = {
    "window-collapse": ("indexed-coupling", "nst-attention", "time_index"),
    "nested-forecast": ("typed-flow", "nhits-stack", "extent"),
    "causal-path": ("typed-flow", "tcn-elements", "extent"),
    "cycle-fold": ("indexed-coupling", "timesnet-fold", "time_index"),
    "crop-join": ("typed-flow", "unet-1", "extent"),
    "posed-views": ("sample-correspondence", "nerf-1", "target"),
}


def read(path):
    return json.loads(path.read_text())


class OpeningTests(unittest.TestCase):
    def test_same_unnamed_brief_adds_a_precedent_without_reranking(self):
        for key, (pattern, reference, _) in ROUTES.items():
            with self.subTest(key=key):
                folder = CASES / key
                before = read(folder / "before.json")
                after = json.loads(subprocess.check_output(
                    [sys.executable, "scripts/find.py", "--task", str(folder / "brief.json"), "--json"],
                    cwd=ROOT))
                self.assertEqual(before["task"], after["task"])
                self.assertFalse({"lineage", "recipe", "pattern", "view"} & after["task"].keys())
                self.assertNotIn(key, json.dumps(after["task"]))
                self.assertNotIn(reference, json.dumps(after["task"]))
                self.assertEqual(before["presentation"]["views"], [])
                self.assertEqual([(c["id"], c["score"]) for c in before["candidates"]],
                                 [(c["id"], c["score"]) for c in after["candidates"]])
                view, = after["presentation"]["views"]
                self.assertEqual((view["view"], view["via"], view["references"]), (key, pattern, [reference]))
                self.assertEqual(view["version"], key + "@1")
                self.assertIsNone(view["example"])
                self.assertEqual(view["reuse"]["use"], "logic")
                self.assertEqual(view["layers"]["L1"], ["academic"])
                snapshot = read(folder / "applied/selection.json")
                reuse.guide_task(snapshot)
                self.assertEqual(after["candidates"], snapshot["candidates"])
                before_checks = snapshot["presentation"]["views"][0]
                if key == "causal-path":
                    self.assertIn("padded taps", view["checks"][0])
                    before_checks["checks"] = view["checks"]
                self.assertEqual(after, snapshot)
                self.assertEqual(read(folder / "applied/selection.json")["presentation"]["views"][0]["example"],
                                 f"learning/cases/{key}/full/figure.svg")

    def test_generic_composition_survives_without_the_local_evidence(self):
        for key, (pattern, _, extra) in ROUTES.items():
            task = read(CASES / key / "brief.json")
            spec = task["presentation"]
            for field in spec["observables"]:
                with self.subTest(key=key, missing=field):
                    fewer = [item for item in spec["observables"] if item != field]
                    result = select(dict(task, presentation=dict(spec, observables=fewer)))
                    self.assertEqual(result["presentation"]["views"], [])
                    self.assertIn(pattern, [c["id"] for c in result["candidates"]])
            task["inputs"].remove(extra)
            result = select(task)
            self.assertEqual(result["presentation"]["views"], [])
            self.assertIn(pattern, [c["id"] for c in result["candidates"]])

    def test_observables_are_optional_but_cannot_be_inferred_from_prose(self):
        for key in ROUTES:
            task = read(CASES / key / "brief.json")
            spec = task["presentation"]
            fields = spec.pop("observables")
            spec["entry"] = " ".join([key, *fields])
            self.assertEqual(select(task)["presentation"]["views"], [])
            spec["observables"] = spec["entry"]
            with self.assertRaisesRegex(ValueError, "observables"):
                select(task)

    def test_unpaired_windows_and_incompatible_grids_block_drawing(self):
        from importlib import import_module

        windows = import_module("learning.cases.window-collapse.draw").describe
        data = read(CASES / "window-collapse/data.json")
        with self.assertRaisesRegex(ValueError, "disjoint"):
            windows(**dict(data, starts=[24, 26, 144]))
        data["weights"]["raw"][0][0][0] += .01
        with self.assertRaisesRegex(ValueError, "mass"):
            windows(**data)
        stacks = import_module("learning.cases.nested-forecast.draw").describe
        data = read(CASES / "nested-forecast/data.json")
        with self.assertRaisesRegex(ValueError, "192"):
            stacks(**dict(data, origin=289))
        with self.assertRaisesRegex(ValueError, "knot counts"):
            stacks(**dict(data, knot_counts=[5, 5, 192]))
        total = stacks(**data)[1]["forecast"]
        # Python and NumPy may accumulate the same stack in different orders.
        expected = list(map(sum, zip(*data["contributions"])))
        self.assertEqual(len(total), len(expected))
        for actual, value in zip(total, expected):
            self.assertAlmostEqual(actual, value, delta=1e-14)

    def test_causal_reach_preserves_gaps_and_stops_at_padding(self):
        from importlib import import_module

        trace = import_module("learning.cases.causal-path.draw").trace

        params = read(CASES / "causal-path/data.json")
        graph = trace(**params)
        self.assertEqual(graph["nominal_span"], 25)
        self.assertEqual(graph["active"][0], list(range(0, 13, 2)))
        self.assertEqual(graph["missed"], [1, 3, 5, 7, 9, 11])
        self.assertEqual(graph["block"][0], [8, 9, 10, 11, 12])
        self.assertEqual(graph["identity"], 12)
        self.assertTrue(all(0 <= b and a <= b for stage in graph["links"] for a, b in stage))
        dense = trace(**dict(params, length=11, dilations=[1, 2, 4]))
        self.assertEqual(dense["active"][0], list(range(11)))
        self.assertEqual(dense["nominal_span"], 15)
        bad_inputs: list[dict[str, object]] = [
            {"padding": "wrap"}, {"merge": "concat"}, {"channels": [3, 4]},
            {"dilations": [1, 0, 4]}, {"length": 20},
        ]
        for invalid in bad_inputs:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                trace(**{**params, **invalid})

    def test_ordinary_scene_decisions_do_not_acquire_study_views(self):
        for path in (ROOT / "scenes").glob("*/*brief.json"):
            expected = read(path.with_name(path.name.replace("brief", "selection")))
            self.assertEqual(select(read(path))["presentation"], expected["presentation"], path)

    def test_text_search_is_separate_from_authorizing_a_drawing(self):
        for key, probes in read(CASES / "checks.json").items():
            for query, matches in probes["queries"].items():
                with self.subTest(query=query):
                    hits = list(precedents(query))
                    self.assertEqual([item["id"] for item in hits], matches)
                    for item in hits:
                        self.assertFalse(item["evidence_for_claim"])
                        self.assertIn(key + "@1", [v["version"] for v in item["applications"]])

    def test_scene_replay_requires_explicit_opt_in(self):
        case = CASES / "cycle-fold"
        with tempfile.TemporaryDirectory() as d:
            dest = Path(d) / "out"
            cmd = [sys.executable, "scripts/scene.py", str(case / "brief.json"),
                   str(case / "data.json"), "--out", str(dest)]
            for option in ([], ["--rep"]):
                rejected = subprocess.run(cmd + option, cwd=ROOT, capture_output=True, text=True)
                self.assertEqual(rejected.returncode, 2)
                self.assertIn("--replay", rejected.stderr)
                if not option:
                    self.assertIn("first_draw", rejected.stderr)
                self.assertFalse(dest.exists())
            with self.assertRaisesRegex(ValueError, "--replay"):
                render(read(case / "brief.json"), read(case / "data.json"), dest)
            self.assertFalse(dest.exists())

    def test_scene_replay_marks_historical_style_and_repeats_the_binding(self):
        case = CASES / "cycle-fold"
        with tempfile.TemporaryDirectory() as d:
            dest = Path(d) / "out"
            subprocess.check_output([sys.executable, "scripts/scene.py", "--replay",
                                     str(case / "brief.json"), str(case / "data.json"),
                                     "--out", str(dest)], cwd=ROOT)
            resolved = read(dest / "resolved.json")
            self.assertEqual(resolved["binding"], read(case / "applied/resolved.json")["binding"])
            self.assertTrue(resolved["replay"])
            self.assertEqual(resolved["reuse"], "logic_only")
            self.assertEqual(resolved["typography"], "historical")
            self.assertFalse(resolved["style_default"])
            digest = hashlib.sha256((dest / "resolved.json").read_bytes()).hexdigest()
            self.assertEqual(read(dest / "proof.json")["files"]["resolved.json"], digest)

    def test_drawing_stops_without_evidence_or_for_an_incompatible_operation(self):
        with tempfile.TemporaryDirectory() as d:
            dest = Path(d) / "out"
            for key, (_, _, missing) in ROUTES.items():
                brief = read(CASES / key / "brief.json")
                data = read(CASES / key / "data.json")
                brief["inputs"].remove(missing)
                with self.assertRaisesRegex(ValueError, "complete evidence"):
                    render(brief, data, dest, replay=True)
                self.assertFalse(dest.exists())
            task = read(CASES / "crop-join/brief.json")
            params = read(CASES / "crop-join/data.json")
            with self.assertRaisesRegex(ValueError, "concatenation"):
                render(task, dict(params, merge="add"), dest, replay=True)
            task = read(CASES / "posed-views/brief.json")
            params = read(CASES / "posed-views/data.json")
            with self.assertRaisesRegex(ValueError, "distinct"):
                render(task, dict(params, targets=[[0, 12], [360, 12]]), dest, replay=True)
            self.assertFalse(dest.exists())

    def test_application_artifacts_and_binding(self):
        for key in ROUTES:
            folder = CASES / key / "applied"
            proof = read(folder / "proof.json")
            resolved = read(folder / "resolved.json")
            self.assertEqual(proof["version"], key + "@1")
            data = json.dumps(read(folder.parent / "data.json"), sort_keys=True).encode()
            self.assertEqual(hashlib.sha256(data).hexdigest(), resolved["input_sha256"])
            self.assertEqual(set(proof["files"]), {"selection.json", "resolved.json", "caption.txt",
                                                  "figure.pdf", "figure.png", "figure.svg"})
            for path, digest in proof["files"].items():
                self.assertEqual(hashlib.sha256((folder / path).read_bytes()).hexdigest(), digest)
            source = ROOT / "learning/cases" / key
            self.assertEqual(proof["source"], {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                               for p in source.glob("*.py")})
        cycle = read(CASES / "cycle-fold/applied/resolved.json")["binding"]
        self.assertEqual(cycle["previous"], [44, 36, 20])
        self.assertEqual(cycle["adjacent"], [51, 53])
        joins = read(CASES / "crop-join/applied/resolved.json")["binding"]
        self.assertEqual(joins["trim"], [88, 40, 16, 4])
        self.assertEqual(joins["output"], [260, 3])
        poses = read(CASES / "posed-views/applied/resolved.json")["binding"]
        self.assertEqual(len(poses["azimuth_elevation_deg"]), 64)
        self.assertEqual(poses["nearest_input_deg"], [7.725, 3.122])
