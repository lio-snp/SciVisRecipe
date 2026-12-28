"""The same checkpoint has four observations and no implied optimum."""
from copy import deepcopy
import csv
import json
import unittest
from unittest.mock import patch

from scripts import body, library, planning, render, reuse, traces

CASE = library.ROOT / "research/paired-error"


class PairedErrorTests(unittest.TestCase):
    def setUp(self):
        self.task = json.loads((CASE / "brief.json").read_text())
        with (CASE / "synthetic.csv").open() as stream:
            self.rows = list(csv.DictReader(stream))

    def option(self):
        result = planning.select(self.task)
        options = {item["plan"]["variant"]: item for item in result["candidates"]}
        self.assertEqual(set(options), {"checkpoints", "linear", "by-condition"})
        return options["checkpoints"]

    def test_version_and_release(self):
        self.task.update(gap="What changes?", claim="The errors differ.", prior="One solver.")
        lesson = self.option()["plan"]["lesson"]
        self.assertEqual(lesson["version"], "paired-error@1")
        self.assertEqual(lesson["extension"]["parent"], "sampled-pair@1")
        self.assertFalse(lesson["evidence_for_claim"])
        pool = reuse.screen(reuse.current())
        self.assertEqual(body.digest(library.ROOT / pool.pop(lesson["reference"])["image"]),
                         body.digest(CASE / "full/figure.png"))
        with patch.object(reuse, "screen", return_value=pool):
            self.assertEqual(planning.select(self.task)["action"], "defer")
        proof = json.loads((CASE / "full/proof.json").read_text())
        for name, expected in proof["files"].items():
            self.assertEqual(body.digest(CASE / "full" / name), expected)
        self.assertEqual(proof["inputs"], dict(brief=body.digest(CASE / "brief.json"),
                                               data=body.digest(CASE / "synthetic.csv")))

    def test_each_lesson_matches_its_rendered_rows_and_available_readings(self):
        plans = [item["plan"] for item in planning.select(self.task)["candidates"]]
        self.assertEqual(len(plans), 3)
        for plan in plans:
            lesson = plan["lesson"]
            self.assertEqual(lesson["graphic"], plan["graphic"])
            self.assertEqual(lesson["readings"], plan["allocation"]["main"])
            self.assertTrue({"reference", "eligibility"}.isdisjoint(lesson["readings"]))
            root = CASE / "previews" / plan["option"]
            spec = json.loads((root / "resolved.json").read_text())
            by_condition = plan["variant"] == "by-condition"
            rows = plan["methods"] if by_condition else ["held_out", "fitting"]
            self.assertEqual(spec["used"]["panel_order"], rows)
            location = spec["transfer"]["location"]
            self.assertEqual(location, lesson["location"])
            self.assertEqual(location, spec["transfer"]["extension"]["location"])
            self.assertIn("one condition per row" if by_condition else "held-out error above", location)
            self.assertEqual("crossings" in lesson["readings"], not by_condition)

    def test_defer_missing_or_incompatible_evidence(self):
        for missing in ("paired_ids", "sample_ids", "matched_conditions", "metric_units"):
            task = deepcopy(self.task)
            task["inputs"].remove(missing)
            self.assertEqual(planning.select(task)["action"], "defer")
        for change in (dict(settings={"held_out": [1, 2, 7]}),
                       dict(settings={"held_out": [1, 2, 7], "fitting": [1, 3, 7]}),
                       dict(settings=dict.fromkeys(("held_out", "fitting"), [0, 2, 7])),
                       dict(variable="time"), dict(direction="higher"), dict(uncertainty="SD")):
            task = deepcopy(self.task)
            task["comparison"].update(change)
            self.assertEqual(planning.select(task)["action"], "defer")

    def test_no_join_across_missing_states_or_changing_samples(self):
        plan = self.option()["plan"]
        for change in (dict(unit="g/L"), dict(sample_id="other"), dict(value="-1"),
                       dict(pair_id="other"), dict(d="2")):
            rows = deepcopy(self.rows)
            rows[0].update(change)
            with self.assertRaises(ValueError):
                traces.draw(plan, rows, {})
        for rows in (self.rows[1:], self.rows + self.rows[:1],
                     [r for r in self.rows if r["x"] != "64"],
                     [dict(r, sample_id="one") for r in self.rows],
                     [dict(r, pair_id="reused") for r in self.rows]):
            with self.assertRaises(ValueError):
                traces.draw(plan, rows, {})

    def test_exact_adjacent_iteration_labels_and_crowding(self):
        item = self.option()
        plan = item["plan"]
        xs = [1000000, 1000001, 1000002]
        plan["settings"] = dict.fromkeys(("fitting", "held_out"), xs)
        rows = [dict(r, x=str(xs[int(r["x"]) - 1])) for r in self.rows if int(r["x"]) <= 3]
        render.configure()
        spec = render.resolve(render.DESIGN, item, **plan["style"])
        spec.update(drawing=plan["lesson"]["drawing"], transfer={})
        page = traces.draw(plan, rows, spec)
        labels = page.fig.axes[-1].get_xticklabels()
        self.assertEqual([t.get_text() for t in labels], [str(x) for x in xs])
        self.assertTrue(all(page.fig.bbox.contains(*xy) for t in labels
                            for xy in t.get_window_extent().get_points()))
        spec["width_pt"] = 100
        with self.assertRaisesRegex(ValueError, "ticks collide"):
            traces.draw(plan, rows, spec)

    def test_artists_keep_all_native_turns_and_flat_control(self):
        item = self.option()
        plan = item["plan"]
        render.configure()
        spec = render.resolve(render.DESIGN, item, **plan["style"])
        spec.update(drawing=plan["lesson"]["drawing"], transfer={})
        page = traces.draw(plan, self.rows[::-1], spec)
        upper, lower = page.fig.axes[1:]
        self.assertEqual(upper.get_xlim(), lower.get_xlim())
        self.assertEqual(upper.get_ylim(), lower.get_ylim())
        for role, ax in zip(("held_out", "fitting"), (upper, lower)):
            self.assertEqual(ax.get_xscale(), "log")
            self.assertEqual(len(ax.lines), 2)
            for method, line in zip(plan["methods"], ax.lines):
                values = [float(r["value"]) for r in self.rows if r["facet"] == role and r["method"] == method]
                self.assertEqual(list(line.get_xdata()), plan["settings"][role])
                self.assertEqual(list(line.get_ydata()), values)
                self.assertEqual(line.get_marker(), "None")
                self.assertEqual(line.get_color(), plan["identity"][method])
        self.assertEqual(set(upper.lines[1].get_ydata()[10:]), {3.2})
        self.assertEqual(list(upper.lines[0].get_ydata()[6:11:4]), [2.5, 4.5])
        self.assertEqual(list(lower.lines[0].get_ydata()[6:11:4]), [2.16, 0.96])
