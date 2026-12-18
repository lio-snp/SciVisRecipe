"""The command clock is independent of the observed response."""

from copy import deepcopy
import csv
import json
from pathlib import Path
import unittest

from scripts import events, planning, render

ROOT = Path(__file__).resolve().parents[1] / "research" / "event-tail"


def choices(task):
    return {item["plan"]["option"]: item for item in planning.select(task)["candidates"]}


class EventTests(unittest.TestCase):
    def setUp(self):
        self.task = json.loads((ROOT / "brief.json").read_text())
        self.c = self.task["comparison"]
        with (ROOT / "synthetic.csv").open() as f:
            self.rows = list(csv.DictReader(f))

    def test_optional_transfer_and_manual_fallback(self):
        self.c.update(metric="Response", subfield="unrelated", axis="Time (s)")
        self.assertEqual(set(choices(self.task)), {"event-response.overlay", "event-response.aligned"})
        self.c.pop("event")
        self.assertFalse(choices(self.task))
        self.c["must"] = self.c["reading"]["primary"] = ["local", "trend"]
        self.assertEqual(choices(self.task)["event-window"]["plan"]["renderer"], "manual handoff")

    def test_unknown_timing_and_unsupported_readings(self):
        for override in ({"source": ""}, {"source": "unknown"}, {"independent": False},
                         {"onset": None}, {"stop": True}, {"onset": 0}, {"stop": 22},
                         {"onset": 4.5}, {"stop": 4}, {"stop": 2}):
            task = deepcopy(self.task)
            task["comparison"]["event"].update(override)
            self.assertFalse(choices(task), override)
        for key in ("clock_alignment", "matched_conditions", "paired_ids", "sample_ids"):
            task = deepcopy(self.task)
            task["inputs"].remove(key)
            self.assertFalse(choices(task), key)
        for key, value in (("uncertainty", "prediction intervals"), ("duty", "main_results"),
                           ("methods", ["One"]), ("variable", "budget"), ("pairing", "none"),
                           ("settings", {"A": [0, 4, 10, 13]})):
            task = deepcopy(self.task)
            task["comparison"][key] = value
            self.assertFalse(choices(task), key)

    def test_misalignment_and_gaps_block_the_drawing(self):
        plan = choices(self.task)["event-response.overlay"]["plan"]
        rows = self.rows
        for invalid in [rows[2:], rows[:-1], rows[:-2], rows + rows[:1],
                        [dict(r, pair_id="reused") for r in rows]]:
            with self.assertRaises(ValueError):
                events.series(plan, invalid)
        for key, value in (("pair_id", "different"), ("observed", "0"), ("value", "nan"),
                           ("time_unit", "min"), ("unit", "Pa"), ("facet", "B"), ("method", "other"),
                           ("horizon", "5 min"), ("ok", "0")):
            with self.assertRaises(ValueError, msg=key):
                events.series(plan, [dict(rows[0], **{key: value}), *rows[1:]])

    def test_new_frame_keeps_the_clock_open_and_endpoints_visible(self):
        render.configure()
        self.c.pop("style")
        for item in choices(self.task).values():
            page = events.draw(item["plan"], self.rows, render.resolve(render.DESIGN, item))
            *plots, clock = page.fig.axes[1:]
            self.assertFalse(any(s.get_visible() for s in clock.spines.values()))
            self.assertTrue(page.fig.legends[0].get_frame_on())
            for ax in plots:
                self.assertTrue(all(s.get_visible() for s in ax.spines.values()))
                self.assertEqual(ax.get_xlim(), clock.get_xlim())
                lo, hi = ax.get_xlim()
                self.assertLess(lo, 0)
                self.assertGreater(hi, 22)

    def test_clock_has_no_response_units_and_retains_the_tail(self):
        render.configure()
        for name, item in choices(self.task).items():
            plan = item["plan"]
            spec = render.resolve(render.DESIGN, item, **plan["style"])
            page = events.draw(plan, list(reversed(self.rows)), spec)
            *plots, clock = page.fig.axes[1:]
            self.assertEqual(len(plots), 1 if name.endswith("overlay") else 2)
            self.assertEqual(len(clock.get_yticks()), 0)
            self.assertEqual(list(clock.lines[-1].get_xdata()), [4, 10])
            self.assertEqual(page.used["active_samples"], list(range(4, 10)))
            self.assertIn("[4, 10) s", events.caption(plan))
            for ax in plots:
                self.assertEqual(ax.get_xlim(), clock.get_xlim())
                self.assertEqual(ax.get_ylim(), plots[0].get_ylim())
                self.assertTrue(all(list(line.get_xdata()) == list(range(23)) for line in ax.lines))
            if len(plots) == 1:
                self.assertEqual([line.get_ydata()[18] for line in plots[0].lines], [98.2, 100.3, 100.7])
