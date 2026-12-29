"""Catalog consistency and search behavior. Visual review is separate."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def read(filename):
    return json.loads((ROOT / "knowledge" / filename).read_text(encoding="utf-8"))


def run_cli(*args, check=True):
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts/find.py"), *args],
        cwd=ROOT / "tests", capture_output=True, text=True, check=check,
    )


def search(*args):
    return json.loads(run_cli("--json", *args).stdout)


class CatalogSearch(unittest.TestCase):
    def test_vocabulary(self):
        index = read("index.json")
        listing = search("--list")
        vocab = listing["vocabulary"]
        self.assertEqual(set(vocab), {
            "position", "role", "object", "perspective", "composition", "evidence", "profile"
        })
        design = read("design.json")
        for dim in ("position", "profile"):
            self.assertEqual(set(vocab[dim]), set(design[dim + "s"]))
        for dim, aliases in listing["aliases"].items():
            self.assertTrue(set(aliases.values()) <= set(vocab[dim]))
        self.assertEqual(len(listing["families"]), 12)
        perspectives = set()
        for family in listing["families"]:
            self.assertTrue(family["use"] and family["avoid"] and family["tags"])
            perspectives.update(family["tags"])
        self.assertEqual(perspectives, set(vocab["perspective"]))
        for key, tags in index["recipes"].items():
            self.assertEqual(set(tags), set(vocab), key)
            for dim, values in tags.items():
                self.assertTrue(values and set(values) <= set(vocab[dim]), (key, dim))

    def test_catalog_separates_origins(self):
        seeds = {row["id"] for row in read("recipes.json")}
        examples = set(read("reviews.json")["examples"])
        patterns = set(read("patterns.json"))
        rows = search()
        self.assertEqual({row["id"] for row in rows}, seeds | examples | patterns)
        for row in rows:
            self.assertTrue((ROOT / row["source"]).is_file())
        measured = search("--object", "time-series", "--evidence", "observed_data")
        self.assertTrue(measured)
        self.assertTrue(all(r["evidence_meaning"] == "admissible" for r in measured))
        self.assertTrue(all(r["kind"] != "illustration" for r in measured))
        demo = search("--object", "time_series", "--evidence", "synthetic")
        self.assertIn("origin", {r["evidence_meaning"] for r in demo})

    def test_intersection_and_scope(self):
        rows = search("--position", "intro", "--role", "expose_failure")
        self.assertEqual({r["kind"] for r in rows}, {"illustration", "seed", "pattern"})
        seed = next(row for row in rows if row["id"] == "controlled-contrast")
        self.assertNotIn("residual plane", str(seed["feedback"]))
        rows = search("--object", "time_series", "--object", "matrix")
        self.assertTrue(rows)
        for row in rows:
            self.assertTrue({"time_series", "matrix"} <= set(row["tags"]["object"]))
        self.assertEqual(search("--object", "image", "--object", "resource"), [])

    def test_coverage_boundaries(self):
        report = search("--coverage")
        self.assertEqual(report["profile"]["slides"]["level"], "guidance")
        for name in ("causal", "topological", "multiscale", "counterfactual",
                     "multivariate", "relational", "landscape"):
            self.assertTrue(report["perspective"][name]["patterns"])
            self.assertFalse(report["perspective"][name]["accepted"])
            self.assertTrue(search("--perspective", name))
        self.assertTrue(search("--profile", "gallery"))
        self.assertEqual(search("--profile", "slides"), [])

    def test_reference_provenance(self):
        direct = search("--reference", "user-ref-11")["records"][0]
        self.assertFalse(direct["original_raster_viewed_here"])
        self.assertIn("Fig. 1", direct["publication_view"]["locator"])
        parts = search("--reference", "user-ref-04")["reusable_components"]["user-ref-04"]
        self.assertTrue({"matrix", "zoom", "mapping"} <= set(parts))
        audit = search("--reference", "DPCache")["records"][0]
        self.assertIsNone(audit["publication_view"])
        self.assertTrue(search("--reference", "attention")["records"])

    def test_agent_requests_are_not_keyword_rankings(self):
        unrelated = "There is only one scalar. No identities survive."
        question = "An item travels on a shared wire. Which two addresses must be distinguishable?"
        self.assertFalse(search("--lexical", "--query", question))
        pool = search("--query", question)
        self.assertEqual(pool["unranked"], search("--query", unrelated)["unranked"])
        self.assertIn("channel-sum", pool["unranked"])
        self.assertNotIn("inspect", pool)
        picks = search("--query", question, "--inspect", "cycle-fold", "--inspect", "channel-sum")
        self.assertEqual(list(picks["inspect"]), ["cycle-fold", "channel-sum"])
        self.assertEqual(pool["reading_checks"], picks["reading_checks"])
        self.assertIn("direction", pool["reading_checks"]["tests"])
        for case in picks["inspect"].values():
            self.assertIsNone(case["image"])
            self.assertEqual(case["reuse"]["use"], "logic")
            self.assertTrue(case["references"])
            self.assertFalse(case["evidence_for_claim"])
        source = search("--query", question, "--source-notes", "--inspect", "timesnet-fold")
        self.assertIn("Fig. 1", source["inspect"]["timesnet-fold"]["notes"]["locator"])
        self.assertEqual(run_cli("--query", question, "--inspect", "unknown", check=False).returncode, 2)

    def test_discovery_is_separate_from_evidence_and_task_scoring(self):
        task = str(ROOT / "research/scene-transfer/cycle-fold/brief.json")
        baseline = search("--task", task)
        result = search("--task", task, "--inspect", "crop-join")
        self.assertIn("crop-join", result.pop("discovery")["inspect"])
        self.assertEqual(baseline, result)
        self.assertNotIn("crop-join", [v["view"] for v in result["presentation"]["views"]])

    def test_legacy_relationship_queries(self):
        examples = {
            4: ["How do sliding-window hit rates and interval lengths shift?",
                "Track two diagnostics on a common time axis for each hospital",
                "How do throughput and latency change over time at each site?",
                "各数据集滚动覆盖率与区间宽度如何一起变化？"],
            5: ["Overlay forecast intervals on the same trace for different lead times",
                "Which simulators' envelopes follow the measured trace at the sensor?",
                "At different forecast steps how do the intervals follow the observed trajectory?",
                "不同预测步长下如何展示区间随真实值的变化",
                "不同模型的多步预测区间能否覆盖同一段观测序列？"],
        }
        for figure, questions in examples.items():
            for question in questions:
                with self.subTest(question=question):
                    row, = search("--lexical", "--query", question)
                    self.assertEqual(row["id"], f"spci-f{figure}")
                    self.assertTrue(row["matched"] and row["limit"])
                    self.assertFalse(row["evidence_for_claim"])
                    base = "learning/cases/width-at-target/spci/"
                    self.assertEqual(row["inspection"], base + f"README.md#fig-{figure}")
                    mark = "rolling-pair" if figure == 4 else "prediction-bands"
                    self.assertEqual(row["image"], base + f"current/{mark}/figure.png")
                    self.assertTrue((ROOT / base / f"fig{figure}/figure.png").is_file())
                    self.assertTrue((ROOT / row["image"]).is_file())
                    doc = ROOT / row["inspection"].split("#")[0]
                    self.assertIn(f"## Fig. {figure}\n", doc.read_text())
        paper, = search("--layer", "papers", "--query", examples[4][0])
        self.assertEqual(paper["precedents"][0]["id"], "spci-f4")
        self.assertIn("spci-t3", {item["id"] for item in paper["items"]})
        self.assertIn("spci-f5", run_cli("--lexical", "--query", examples[5][0]).stdout)
        self.assertEqual(search("--lexical", "--query", "spci-f4")[0]["matched"], [])

    def test_unrelated_questions_do_not_trigger_a_lexical_precedent(self):
        for question in ("", "Mean interval width and coverage at one target",
                         "Plot hourly latency for one service",
                         "Compare models by forecast horizon and average error",
                         "How wide is the band around the mean?",
                         "同一段观测序列在不同采样步长下的时间区间",
                         "不同模型在固定目标下的覆盖率和区间宽度"):
            with self.subTest(question=question):
                self.assertEqual(search("--lexical", "--query", question), [])
        self.assertEqual(run_cli("--query", "intervals", "--list", check=False).returncode, 2)

    def test_metric_aliases_preserve_options_and_scope(self):
        probe = ROOT / "learning/cases/width-at-target/probe.json"
        task = json.loads(probe.read_text())
        original = search("--task", str(probe))

        def options(result):
            return [(c["plan"]["option"], c["score"]) for c in result["candidates"]]

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "case.json"
            for label, expected in [("mean interval width", True), ("Average interval width", True),
                                    ("AVG.  interval-width", True), ("Median interval width", False),
                                    ("Mean normalized interval width", False),
                                    ("Mean interval width ratio", False)]:
                with self.subTest(label=label):
                    task["comparison"]["metric"] = label
                    path.write_text(json.dumps(task))
                    result = search("--task", str(path))
                    self.assertEqual(options(result), options(original))
                    self.assertIsNone(result["comparison"]["selected"])
                    self.assertEqual(result["task"]["comparison"]["metric"], label)
                    marked = {c["plan"]["option"] for c in result["candidates"]
                              if any(f["id"] == "width-comparator-switch" for f in c["feedback"])}
                    self.assertEqual(marked, {"aligned-dots", "lookup"} if expected else set())

    def test_invalid_tag(self):
        result = run_cli("--evidence", "unverified", check=False)
        self.assertEqual(result.returncode, 2)
        self.assertIn("unknown evidence", result.stderr)


if __name__ == "__main__":
    unittest.main()
