"""Regression checks for scientific eligibility, composition and scope."""
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from scripts.lineage import ancestry, feedback_for, graph
from scripts.planning import DESIGN, PATTERNS, PROOFS, requirements, select
from scripts.portfolio import plan
from scripts.style import resolve

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def task(name):
    return read(f"evals/tasks/{name}.json")


def cli(name, *args):
    return subprocess.check_output([sys.executable, str(ROOT / "scripts" / name), *args],
                                   cwd=ROOT, text=True)


class Decisions(unittest.TestCase):
    def test_briefs_through_cli(self):
        for case in read("evals/challenges.json"):
            path = f"evals/tasks/{case['id']}.json"
            candidate = json.loads(cli("find.py", "--task", path, "--json"))
            self.assertEqual(candidate["action"], case["expected_action"])
            self.assertNotIn("expected_action", candidate["task"])
            for option in candidate["candidates"]:
                spec = resolve(DESIGN, option, publication="single", family="editorial")
                self.assertEqual(spec["layout"], option["layout"])
                self.assertTrue(option["reading"]["gate"])

    def test_unsupported_time_and_existing_evidence(self):
        lag = task("sensor-lag")
        row = next(r for r in select(lag)["blocked"] if r["id"] == "time-alignment")
        self.assertTrue({"clock_alignment", "time_index"} <= set(row["missing"]))
        recovered = dict(lag, inputs=PATTERNS["time-alignment"]["requires"] + ["ordered_states", "shared_frame"])
        result = select(recovered)
        self.assertEqual(result["action"], "propose")
        self.assertEqual(result["evidence"], "observed_data")
        self.assertEqual(result["illustrations"][0]["origin"], ["synthetic"])
        self.assertFalse(result["illustrations"][0]["evidence_for_claim"])
        runtime = task("paired-runtime")
        self.assertEqual(select(runtime)["existing"], ["Figure 4"])
        del runtime["existing"][0]["inspection"]
        self.assertEqual(select(runtime)["action"], "propose")

    def test_counts_cannot_authorize_traces(self):
        example = task("pooled-detection")
        result = select(example)
        self.assertFalse(result["illustrations"])
        for c in result["candidates"]:
            self.assertEqual([p["component"] for p in c["components"]], ["weights"])
            self.assertEqual([f["id"] for f in c["feedback"]], ["coverage-outline"])
        self.assertEqual(select(dict(example, inputs=["denominators"]))["action"], "defer")
        self.assertEqual(select(dict(example, evidence="hypothesis"))["action"], "defer")

    def test_diversification_preserves_all_eligible_options(self):
        brief = dict(task("pooled-detection"), objects=["distribution", "group", "trajectory", "set"],
                     inputs=requirements(PATTERNS["error-geometry"], "aggregate_local") + ["partition"],
                     audience="specialist", position="introduction")
        raw = select(brief, diversify=False)["candidates"]
        ranked = select(brief)["candidates"]
        self.assertEqual(raw[0]["perspective"], raw[1]["perspective"])
        self.assertNotEqual(ranked[0]["perspective"], ranked[1]["perspective"])
        self.assertCountEqual(raw, ranked)

    def test_primary_and_complement(self):
        brief = task("shadow-boundary")
        options = select(brief)["candidates"]
        self.assertEqual({o["perspective"] for o in options}, {"landscape", "dynamical"})
        self.assertIn("field_definition", options[0]["fit"]["focal_inputs"])
        self.assertEqual(options[0]["components"][-1]["binding"], ["trajectory"])
        self.assertEqual(len({part["source"] for part in options[0]["components"]}), 2)
        brief["additions"][0]["binding"] = "unrelated"
        self.assertEqual(select(brief)["candidates"][0]["omit"][0]["reason"], "no declared shared object")

    def test_incomplete_or_invalid_brief(self):
        for invalid in ([], {"known": [{}]}, {"lineage": "bad"}, {"claim": " "}, {"inputs": ["invented"]},
                        {"focal_inputs": ["time_index"]}, {"additions": [{"component": []}]}):
            with self.assertRaises(ValueError):
                select(dict(task("delayed-release"), **invalid) if isinstance(invalid, dict) else invalid)

    def test_paper_decisions(self):
        paper = read("portfolio/paper.json")
        rows = plan(paper)["decisions"]
        self.assertEqual([r["action"] for r in rows], ["propose", "propose", "keep", "reuse", "defer"])
        self.assertEqual([f["id"] for f in rows[0]["history"]], ["style-shortfall", "direct-paper-labels"])
        first = rows[0]["candidates"][0]
        self.assertEqual({r["component"] for r in first["omit"]}, {"sample", "operation"})
        self.assertEqual(rows[3]["existing"], [rows[0]["id"]])
        paper["sources"]["definition"]["inputs"] = []
        changed = plan(paper)["decisions"]
        self.assertEqual(changed[0]["action"], "defer")
        self.assertEqual(changed[3]["action"], "defer")

    def test_reports_are_reproducible(self):
        self.assertEqual(cli("evaluate.py"), (ROOT / "evals/report.md").read_text())
        self.assertEqual(cli("portfolio.py", "portfolio/paper.json"), (ROOT / "portfolio/decisions.md").read_text())


class History(unittest.TestCase):
    def test_chain_scopes(self):
        self.assertTrue({"patch-router@2", "patch-router@1", "sample-trace@1",
                         "equation-object-map@1"} <= ancestry("sensor-pooling@1"))
        self.assertEqual([f["id"] for f in feedback_for("sensor-pooling@1", {})], ["style-shortfall"])
        self.assertIn("patch-router-v1", {f["id"] for f in feedback_for("patch-router", {})})

    def test_invalid_lineage(self):
        node = {"ref": "case@1", "parents": [{"ref": "case@2", "kind": "adapt"}]}
        with self.assertRaisesRegex(ValueError, "Missing"):
            ancestry("case@1", graph([node]))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            graph([node, node])
        with self.assertRaisesRegex(ValueError, "Cycle"):
            ancestry("case@1", graph([node, {"ref": "case@2", "parents": [
                {"ref": "case@1", "kind": "revise"}]}]))

    def test_feedback_switch_and_controls(self):
        brief = read("evals/feedback-probe.json")

        def top(t, enabled):
            return select(t, use_feedback=enabled)["candidates"][0]["id"]

        self.assertEqual(top(brief, True), top(brief, False))
        for condition in [dict(known=[]), dict(purpose="teaching"), dict(audience="general")]:
            probe = dict(brief, **condition)
            self.assertEqual(top(probe, True), top(probe, False))

    def test_simulated_owner_decision_stays_on_version_and_use(self):
        brief = read("evals/feedback-probe.json")
        decision = dict(id="fixture", decision="accepted", targets=["patch-router@1"], inherit=False,
                        use="owner", author="owner", adjustment=0, source="fixture", revision="fixture",
                        applies={"purpose": "research"}, exclude={"audience": "general"})
        self.assertFalse(feedback_for("patch-router@2", brief, [decision]))
        with patch.dict(PROOFS["patch-router"], state="accepted"), patch.dict(
                "scripts.lineage.FEEDBACK", records=[decision]):
            self.assertEqual(select(brief)["illustrations"][0]["accepted_here"], ["fixture"])
            control = dict(brief, audience="general")
            self.assertFalse(select(control)["illustrations"][0]["accepted_here"])
