"""Compare each trace with its own declared setting. Never optimize across traces."""
from copy import deepcopy
import csv
import json
from math import sqrt
import unittest
from unittest.mock import patch

from scripts import body, discovery, library, planning, render, reuse, traces


CASE = library.ROOT / "research/probe-pressure"


class MatchedPeakTests(unittest.TestCase):
    def setUp(self):
        self.task = json.loads((CASE / "brief.json").read_text())
        self.c = self.task["comparison"]
        with (CASE / "synthetic.csv").open() as stream:
            self.rows = list(csv.DictReader(stream))

    def candidate(self):
        candidates = planning.select(self.task)["candidates"]
        self.assertEqual(len(candidates), 1)
        return candidates[0]

    def test_unnamed_transfer_and_release(self):
        self.task.update(gap="Where?", claim="Responses differ.", prior="Same outcome.")
        self.c.update(subfield="acoustics", metric="Loss", axis="Frequency (Hz)")
        self.c["reading"]["first"] = "Compare the reported values."
        plan = self.candidate()["plan"]
        self.assertEqual(plan["lesson"]["extension"]["version"], "matched-peak@1")
        self.assertIn("own_best", plan["allocation"]["main"])
        released = discovery.browse("Where?", ["matched-peak"])["inspect"]["matched-peak"]
        self.assertEqual(released["reuse"]["use"], "visual")
        self.assertEqual(body.digest(library.ROOT / released["image"]), body.digest(CASE / "full/figure.png"))
        proof = json.loads((CASE / "full/proof.json").read_text())
        for filename, digest in proof["files"].items():
            self.assertEqual(body.digest(CASE / "full" / filename), digest)
        inputs = dict(brief=body.digest(CASE / "brief.json"), data=body.digest(CASE / "synthetic.csv"))
        self.assertEqual(proof["inputs"], inputs)
        metadata = json.loads((CASE / "full/resolved.json").read_text())
        self.assertEqual(metadata["transfer"]["extension"], plan["lesson"]["extension"])
        pool = reuse.screen(reuse.current())
        del pool["matched-peak"]
        with patch.object(reuse, "screen", return_value=pool):
            self.assertEqual(planning.select(self.task)["action"], "defer")

    def test_no_reference_no_selection(self):
        ref = self.c["reference_settings"]
        for change in [None, dict(ref, source=""), dict(ref, predeclared=False),
                       dict(ref, values={"Probe A": 75}),
                       dict(ref, values={"Probe A": 75, "Probe B": 119.99})]:
            task = deepcopy(self.task)
            if change is None:
                del task["comparison"]["reference_settings"]
            else:
                task["comparison"]["reference_settings"] = change
            with self.subTest(change=change):
                self.assertEqual(planning.select(task)["action"], "defer")
        self.c["direction"] = "target"
        self.assertEqual(planning.select(self.task)["action"], "defer")
        self.c["direction"] = "higher"
        self.task["inputs"].remove("reference_ids")
        self.assertEqual(planning.select(self.task)["action"], "defer")
        del self.c["reading"]["own_best"]
        del self.c["reference_settings"]
        self.assertEqual(len(planning.select(self.task)["candidates"]), 3)

    def test_native_observations_and_both_directions(self):
        plan = self.candidate()["plan"]
        panels, xs = traces._series(plan, self.rows[::-1])
        readings = traces._best_settings(plan, panels["10 °C"], xs)
        self.assertEqual(readings["Probe A"], dict(reference_x=75, reference_value=3.4,
                                                   best_x=[100], best_value=1.5))
        self.assertEqual(readings["Probe B"]["best_x"], [145, 160])
        self.c["direction"] = "higher"
        high = traces._best_settings(self.candidate()["plan"], panels["10 °C"], xs)
        self.assertEqual(high["Probe B"]["best_x"], [60])
        self.assertEqual(high["Probe B"]["reference_x"], 120)
        with self.assertRaisesRegex(ValueError, "complete grid"):
            traces._series(plan, [row for row in self.rows if row["x"] != "75"])

    def test_caption_repeats_the_native_response_and_unit(self):
        plan = self.candidate()["plan"]
        used = json.loads((CASE / "full/resolved.json").read_text())["used"]
        caption = traces.sampled_caption(plan, used)
        self.assertIn("Displacement RMSE is measured in nm.", caption)
        self.assertEqual(caption, (CASE / "full/caption.txt").read_text().strip())
        other = dict(plan, metric="Velocity", unit="m/s")
        self.assertIn("Velocity is measured in m/s.", traces.sampled_caption(other, used))

    def draw(self):
        candidate = self.candidate()
        plan = candidate["plan"]
        spec = render.resolve(render.DESIGN, candidate)
        spec.update(drawing=plan["lesson"]["drawing"], transfer={}, width_pt=plan["width_pt"])
        return traces.draw(plan, self.rows, spec)

    def test_mark_coordinates_and_role_coincidence(self):
        page = self.draw()
        cool, warm = page.fig.axes[1:]
        self.assertEqual(cool.get_ylim(), warm.get_ylim())
        self.assertEqual(list(cool.get_xticks()), [60, 75, 85, 100, 120, 145, 160])
        self.assertEqual(page.used["by_method"]["35 °C"]["Probe B"]["best_value"], 1.45)
        key = page.fig.legends[0]
        handles = {text.get_text(): line for text, line in zip(key.get_texts(), key.get_lines())}
        self.assertEqual(list(handles), ["Probe A", "Probe B", "Predeclared", "Best tested", "Both"])
        self.assertEqual(key.get_texts()[0].get_fontsize(), 7.5)
        self.assertEqual(page.fig.get_figheight() * 72, 165)
        self.assertEqual(page.fig.get_figwidth() * 72, 440)

        def symbol(line):
            return (line.get_marker(), line.get_markerfacecolor() == "white",
                    line.get_markersize(), line.get_markeredgewidth())

        self.assertEqual(symbol(handles["Predeclared"])[:2], ("o", True))
        self.assertEqual(symbol(handles["Best tested"])[:2], ("D", False))
        self.assertEqual(symbol(handles["Both"])[:2], ("D", True))
        for label, line in handles.items():
            shape, _, size, stroke = symbol(line)
            if label.startswith("Probe"):
                self.assertAlmostEqual(size, 2.1)
                self.assertEqual(line.get_linewidth(), 0.82)
            else:
                envelope = (size + stroke) * (sqrt(2) if shape == "D" else 1)
                self.assertGreaterEqual(envelope, 4)
                self.assertLessEqual(envelope, 0.7 * key.get_texts()[0].get_fontsize())
        for ax, facet in zip((cool, warm), self.c["settings"]):
            seen = []
            for line in ax.lines:
                if line.get_marker() == "None":
                    continue
                probe = next(k for k, color in self.c["identity"].items() if color == line.get_color())
                record = page.used["by_method"][facet][probe]
                for x, y in zip(line.get_xdata(), line.get_ydata()):
                    seen.append((probe, x, y))
                    label = probe
                    if x in record["best_x"]:
                        label = "Both" if x == record["reference_x"] else "Best tested"
                    elif x == record["reference_x"]:
                        label = "Predeclared"
                    self.assertEqual(symbol(line), symbol(handles[label]))
            self.assertCountEqual(seen, [(r["method"], float(r["x"]), float(r["value"]))
                                         for r in self.rows if r["facet"] == facet])

    def test_key_and_caption_omit_unused_coincidence(self):
        self.c["reference_settings"]["values"]["Probe B"] = 85
        page = self.draw()
        self.assertNotIn("Both", [t.get_text() for t in page.fig.legends[0].get_texts()])
        caption = traces.sampled_caption(self.candidate()["plan"], page.used)
        self.assertNotIn("both roles", caption)
