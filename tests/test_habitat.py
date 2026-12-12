"""Check the geometry, the exact endpoint semantics and feedback replay."""
import hashlib
from itertools import combinations
import json
from pathlib import Path
import runpy
import unittest

from scripts.lineage import feedback_for
from scripts.planning import select
from scripts.portfolio import markdown, plan

CASE = Path(__file__).resolve().parents[1] / "examples" / "habitat-links"
DATA = runpy.run_path(str(CASE / "draw.py"))


class Connectivity(unittest.TestCase):
    def test_partition_events(self):
        # Merge labels independently of the source's graph traversal.
        points = DATA["POINTS"]
        pairs = {}
        for a, b in combinations(points, 2):
            x, y = points[a]
            u, v = points[b]
            pairs.setdefault((x-u)**2 + (y-v)**2, []).append((a, b))
        self.assertEqual(sum(map(len, pairs.values())), 276)
        labels = {key: key for key in points}
        expected = [(0, 24, 24)]
        for d2, edges in sorted(pairs.items()):
            for a, b in edges:
                labels = {k: labels[a] if value == labels[b] else value for k, value in labels.items()}
            sizes = [list(labels.values()).count(v) for v in set(labels.values())]
            counts = (sizes.count(1), len(sizes))
            if counts != expected[-1][1:]:
                expected.append((d2, *counts))
        self.assertEqual(DATA["sweep"](), expected)
        self.assertEqual(DATA["thresholds"](), (140, 240))
        self.assertEqual(expected[-3:], [(16200, 1, 3), (19600, 0, 2), (57600, 0, 1)])
        self.assertEqual(pairs[140**2], [("A", "B")])
        self.assertEqual(pairs[240**2], [("L", "M")])

    def test_link_identity(self):
        graph = DATA["graph"]
        at_local, groups = graph(140**2)
        before, still = graph(240**2-1)
        after, joined = graph(240**2)
        self.assertEqual(groups, ["ABCDEFGHIJKL", "MNOPQRSTUVWX"])
        self.assertEqual(groups, still)
        self.assertEqual(len(joined), 1)
        self.assertEqual(list(map(len, [at_local, before, after])), [33, 72, 73])
        self.assertEqual(set(after)-set(before), {("L", "M")})

    def test_replay(self):
        brief = json.loads((CASE / "brief.json").read_text())
        paper = json.loads((CASE / "paper.json").read_text())
        report = plan(paper)
        self.assertEqual([r["action"] for r in report["decisions"]], ["keep", "propose", "defer"])
        self.assertEqual(markdown(report), (CASE / "decisions.md").read_text())
        row = report["decisions"][1]
        task = {**row["task"], "locator": row["locator"]}
        self.assertEqual(brief, {k: v for k, v in task.items() if k not in ("lineage", "existing")})
        self.assertEqual([f["id"] for f in row["history"]],
                         ["graph-threshold-readout", "direct-paper-labels", "habitat-hues"])
        result = select(brief)
        primary, other = result["candidates"]
        self.assertEqual([primary["perspective"], other["perspective"]], ["topological", "dynamical"])
        self.assertEqual([p["component"] for p in primary["components"]], ["states", "mapping", "term"])
        self.assertEqual(primary["omit"][0]["component"], "sample")
        self.assertEqual([f["id"] for f in primary["feedback"]], ["graph-threshold-readout"])
        self.assertFalse(other["feedback"])
        self.assertFalse(feedback_for("filtration", dict(brief, objects=["state"])))
        self.assertFalse(result["illustrations"][0]["evidence_for_claim"])
        draft = (CASE / "comparisons/first.png").read_bytes()
        self.assertEqual(primary["feedback"][0]["revision"], "sha256:"+hashlib.sha256(draft).hexdigest())
