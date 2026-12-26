"""Regression tests for eligibility and arithmetic, independent of visual review."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts import discovery, transfer
from scripts.planning import ROOT, select


CASES = ("event-clock", "reverse-coupling", "linked-quantiles", "shared-latent", "decision-window",
         "nested-draws", "shared-origin", "ordered-pairs", "known-sites", "group-update", "joint-futures",
         "site-histories", "track-gains", "bearing-gap", "tile-support", "site-offsets", "pooled-support")


def folder(case):
    return ROOT / "learning" / "cases" / case / "probe"


def brief(case):
    return json.loads((folder(case) / "brief.json").read_text())


def views(task):
    return select(task).get("presentation", {}).get("views", [])


class TransferTests(unittest.TestCase):
    def test_center_is_stationary_only_in_radial_case(self):
        task = brief("site-offsets")
        data = views(task)[0]["binding"]
        center = data["sites"].index([0, 0])
        self.assertEqual([r["ends"][center] for r in data["alternatives"]], [[.95, .73], [0, 0]])
        task["presentation"]["observables"].remove("common_units")
        self.assertFalse(views(task))

    def test_count_is_not_membership(self):
        task = brief("pooled-support")
        groups = views(task)[0]["binding"]["groups"]
        self.assertEqual([g["count"] for g in groups], [30, 30, 10])
        self.assertNotEqual(groups[0]["extent"], groups[1]["extent"])
        task["presentation"]["observables"].append("unequal_weights")
        self.assertFalse(views(task))

    def test_lead_changes_eligibility_without_rotating_measurements(self):
        task = brief("bearing-gap")
        sample = task["presentation"]["samples"]
        data = views(task)[0]["binding"]
        self.assertEqual(data["lost"], [30, 41])
        self.assertAlmostEqual(sum(data["bounds"]), sample["separation_deg"])
        sample["lead"] = 0
        self.assertFalse(views(task))
        sample["lead"] = .24
        task["presentation"]["observables"].append("learned_drift")
        self.assertFalse(views(task))

    def test_exact_tile_requires_disjoint_complete_footprints(self):
        task = brief("tile-support")
        sample = task["presentation"]["samples"]
        self.assertEqual(views(task)[0]["binding"]["half_open_boxes"][0], [8, 16, 16, 24])
        sample["target"] = [0, 3]
        self.assertEqual(views(task)[0]["binding"]["half_open_boxes"][0], [0, 8, 24, 32])
        for key, value in (("target", [0, 4]), ("kernel", 3), ("sides", [30, 16, 8, 4])):
            changed = deepcopy(task)
            changed["presentation"]["samples"][key] = value
            self.assertFalse(views(changed))

    def test_history_edges_are_supplied_and_clock_is_shared(self):
        task = brief("site-histories")
        sample = task["presentation"]["samples"]
        self.assertEqual(views(task)[0]["binding"]["hub"], "B")
        self.assertEqual(sample["signals"]["A"], sample["signals"]["C"])
        self.assertNotIn(["A", "C"], sample["links"])
        sample["links"].reverse()
        self.assertEqual(views(task)[0]["binding"]["hub"], "B")
        sample["links"][0] = sample["links"][1]
        self.assertFalse(views(task))
        task = brief("site-histories")
        task["presentation"]["samples"]["times"][1] = 0
        self.assertFalse(views(task))

    def test_joint_controller_does_not_mix_waveforms(self):
        task = brief("track-gains")
        sample = task["presentation"]["samples"]
        initial = views(task)[0]["binding"]
        sample["tracks"] = dict(reversed(list(sample["tracks"].items())))
        self.assertEqual(initial["gains"], views(task)[0]["binding"]["gains"])
        sample["tracks"]["B"][0] = 1
        changed = views(task)[0]["binding"]
        self.assertLess(changed["gains"]["A"], initial["gains"]["A"])
        for x, y in zip(sample["tracks"]["A"], changed["output"]["A"]):
            self.assertAlmostEqual(y, x * changed["gains"]["A"])
        task["presentation"]["observables"].append("mixed_samples")
        self.assertFalse(views(task))

    def test_paired_snapshots_need_both_objects_at_one_time(self):
        task = brief("joint-futures")
        marked = views(task)[0]["binding"]["marked"]
        self.assertEqual([a == b for a, b in marked], [False, True, False])
        sample = task["presentation"]["samples"]
        sample["mark_time"] = 1.5
        self.assertFalse(views(task))
        sample["mark_time"] = 2
        sample["scenarios"][0]["paths"].reverse()
        self.assertFalse(views(task))
        sample["scenarios"][0]["paths"].reverse()
        task["presentation"]["observables"].append("future_truth")
        self.assertFalse(views(task))

    def test_repeated_support_and_reduction_order(self):
        task = brief("known-sites")
        bound = views(task)[0]["binding"]
        self.assertEqual(bound["observed_time"][5], 18)
        self.assertGreater(bound["values"][5] - bound["models"][0]["mean"][18], 2)
        task["presentation"]["samples"]["models"][1]["indices"][5] = 17
        self.assertFalse(views(task))
        task = brief("group-update")
        data = task["presentation"]["samples"]
        self.assertAlmostEqual(views(task)[0]["binding"]["updated"], 1.1)
        data["groups"][1]["weight"] = -2
        self.assertEqual(views(task)[0]["binding"]["updated"], 0)
        data["groups"][0]["members"][0] = "D"
        self.assertFalse(views(task))

    def test_owner_entry_preserves_compositions_and_exposes_reviewed_art(self):
        for key in CASES:
            root = folder(key)
            record = json.loads((root / "selection.json").read_text())
            self.assertEqual(record["before"]["views"], [])
            self.assertEqual(sha256((root / "brief.json").read_bytes()).hexdigest(), record["brief_sha256"])
            for name, state in (("brief", "after"), ("missing", "missing")):
                out = json.loads(subprocess.check_output(
                    [sys.executable, "scripts/find.py", "--task", root / (name + ".json"), "--json"], cwd=ROOT))
                options = [{"id": c["id"], "score": c["score"]} for c in out["candidates"]]
                self.assertEqual(options, record["before"]["candidates"])
                choices = out["presentation"]["views"]
                self.assertEqual([v["view"] for v in choices], record[state]["views"])
                if state == "after":
                    view, = choices
                    self.assertEqual(view["via"], options[0]["id"])
                    inspected = discovery.browse("How is this possible?", [key])["inspect"][key]
                    self.assertEqual(inspected["image"], view["example"])
                    self.assertEqual(inspected["reuse"]["use"], "visual")
                    self.assertTrue(inspected["reuse"]["avoid"])
                    self.assertNotIn(key, json.dumps(out["task"]))
                else:
                    self.assertFalse(choices)
                    with tempfile.TemporaryDirectory() as tmp:
                        dest = Path(tmp) / "new"
                        with self.assertRaises(ValueError):
                            transfer.render(out["task"], dest)
                        self.assertFalse(dest.exists())

    def test_no_inference_from_prose_or_missing_observables(self):
        for key in CASES:
            task = brief(key)
            task["claim"] = task["gap"] = task["prior"] = "Unrelated vocabulary"
            self.assertEqual(views(task)[0]["view"], key)
            self.assertFalse(views(dict(task, evidence="observed_data")))
            self.assertFalse(views(dict(task, position="appendix")))
            spec = task["presentation"]
            for item in spec["observables"]:
                changed = deepcopy(task)
                changed["presentation"]["observables"].remove(item)
                self.assertFalse(views(changed))
            del spec["samples"]
            self.assertFalse(views(task))

    def test_evidence_distinguishes_response_inference_and_decisions(self):
        task = brief("linked-quantiles")
        data = task["presentation"]["samples"]
        lo, mid, hi = views(task)[0]["binding"]["mapped"]
        self.assertLess(lo[-1], .12)
        self.assertTrue(.99 < mid[-1] < hi[-1] < 1)
        data["q10"][0] = 30
        self.assertFalse(views(task))
        for name, change in [
            ("shared-latent", {"prior": "fixed"}),
            ("shared-latent", {"inference": "exact"}),
            ("decision-window", {"selected": [15, 15]}),
            ("decision-window", {"selection_set": "evaluation"}),
        ]:
            task = brief(name)
            task["presentation"]["samples"].update(change)
            self.assertFalse(views(task))
        task = brief("decision-window")
        task["presentation"]["samples"]["selected"].reverse()
        bound = views(task)[0]["binding"]
        self.assertEqual(bound["bounds"], [15, 45])
        self.assertEqual(bound["selected"], [45, 15])

    def test_two_repeat_scopes_need_distinct_evidence(self):
        for change in (dict(source_scope="group"), dict(emission_scope="group"),
                       dict(conditional_independence=False), dict(counts=[1, True]),
                       dict(counts=[1, 1]), dict(mixture_prior="fixed"),
                       dict(observed="source"), dict(inference="approximate")):
            task = brief("nested-draws")
            task["presentation"]["samples"].update(change)
            self.assertFalse(views(task), change)
        task = brief("nested-draws")
        task["presentation"]["observables"].append("approximate_posterior")
        self.assertFalse(views(task))

    def test_no_invented_limits_or_interpolation(self):
        task = brief("event-clock")
        for field in ("before", "after", "inside"):
            changed = deepcopy(task)
            del changed["presentation"]["samples"]["models"][1][field]
            self.assertFalse(views(changed))
        for change in (dict(trajectory="unknown"), dict(report_times=[0, 2, 4, 6]),
                       dict(interior_times=[[1], [3, 2, 6], [8, 9]]),
                       dict(interior_times=[[1], [], [8, 9]])):
            altered = deepcopy(task)
            altered["presentation"]["samples"].update(change)
            self.assertFalse(views(altered))
        task["presentation"]["samples"]["models"][1]["inside"][1][0] = 5.2
        self.assertEqual(views(task)[0]["binding"]["models"][1]["inside"][1][0], 5.2)

    def test_recompute_from_the_preserved_channel(self):
        task = brief("reverse-coupling")
        for change in (dict(pilot_out=4), dict(gain_slope=-1/3), dict(gain_slope=-1),
                       dict(gain_slope=float("nan")), dict(offset_slope=0), dict(order=["add", "multiply"])):
            altered = deepcopy(task)
            altered["presentation"]["samples"].update(change)
            self.assertFalse(views(altered))
        task["presentation"]["samples"].update(pilot_in=2, pilot_out=2, signal_in=5)
        b = views(task)[0]["binding"]
        self.assertEqual((b["gain"], b["offset"], b["scaled"], b["signal_out"]), (2, 4, 10, 14))
        self.assertEqual((b["inverse_gain"], b["inverse_offset"], b["centered"], b["recovered"]),
                         (2, 4, 10, 5))

    def test_forecasts_share_series_and_full_horizon(self):
        task = brief("shared-origin")
        bound = views(task)[0]["binding"]
        self.assertEqual(bound["time"][bound["split"]], bound["origin"])
        for change in ({"series_id": "other"}, {"prediction": [1]}, {"origin": True}):
            altered = deepcopy(task)
            altered["presentation"]["samples"]["models"][1].update(change)
            self.assertFalse(views(altered))

    def test_row_order_controls_orientation(self):
        task = brief("ordered-pairs")
        data = task["presentation"]["samples"]
        data["vectors"] = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        bound = views(task)[0]["binding"]
        self.assertEqual(bound["dot"][0], [1, 0, -1, 0])
        self.assertEqual(bound["det"][0], [0, 1, 0, -1])
        self.assertEqual(bound["det"][1][0], -1)
        data["row_first"] = False
        self.assertFalse(views(task))
        data["row_first"] = True
        data["vectors"][0] = [1, 1]
        self.assertFalse(views(task))

    def test_suspended_example_cannot_render(self):
        with tempfile.TemporaryDirectory() as tmp, patch("scripts.reuse.policy_id", return_value="changed"):
            for key in CASES:
                out = Path(tmp) / key
                with self.assertRaisesRegex(ValueError, "visual review"):
                    transfer.render(brief(key), out)
                self.assertFalse(out.exists())

    def test_clock_names_belong_to_the_caption_in_display_order(self):
        from matplotlib.figure import Figure
        from scripts import first_draw

        data = views(brief("event-clock"))[0]["binding"]
        data["models"].reverse()
        fig = Figure()
        caption = transfer.traces(fig, data, first_draw.packet())
        upper, lower = (m["name"] for m in data["models"])
        self.assertIn(f"{upper} (top) and {lower} (bottom)", caption)
        self.assertEqual(len(fig.axes), 2)
        for ax in fig.axes:
            self.assertFalse(ax.get_title())
            self.assertFalse(ax.texts)
            self.assertEqual(ax.get_ylabel(), "Level (L)")
        self.assertEqual(fig.axes[-1].get_xlabel(), "Time (h)")

    def test_rebuild_from_selected_binding(self):
        with tempfile.TemporaryDirectory() as tmp:
            for key in CASES:
                out = Path(tmp) / key
                selected = subprocess.check_output(
                    [sys.executable, "scripts/transfer.py", folder(key) / "brief.json", "--out", out],
                    cwd=ROOT, text=True)
                self.assertEqual(selected.strip(), key)
                record = json.loads((out / "resolved.json").read_text())
                self.assertEqual(record["binding"], views(brief(key))[0]["binding"])
                self.assertEqual(record["appearance"]["family"], "academic-default")
                for ext in ("png", "pdf", "svg"):
                    self.assertGreater((out / f"figure.{ext}").stat().st_size, 1000)
                self.assertNotIn(b"DejaVuSans", (out / "figure.pdf").read_bytes())
                with self.assertRaises(FileExistsError):
                    transfer.render(brief(key), out)


if __name__ == "__main__":
    unittest.main()
