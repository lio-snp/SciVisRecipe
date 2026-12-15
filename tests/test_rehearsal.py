"""Exposure and provenance checks, independent of design quality."""

import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from scripts import rehearse
from scripts.library import precedents


class RehearsalTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "trial"
        self.brief = self.root.parent / "problem.md"
        self.brief.write_text("How do different periods change neighbors at the same phase?")

    def prepare(self, *exclude):
        rehearse.prepare(self.root, self.brief, list(exclude))
        return rehearse.checked(self.root)["B"]["history"]

    def choose(self, key):
        move = dict(
            decision="reject",
            observation="linked samples",
            principle="stable identity",
            where="an aligned axis would hide membership",
            limit="not a time lookup",
        )
        design = dict(
            first_read="A point changes groups",
            alternative="follow one lag",
            preference=None,
            preference_reason="no relevant condition",
            consulted={key: move},
        )
        rehearse.save(self.root / "B/plan.json", design)

    def draw(self, arm):
        folder = self.root / arm
        (folder / "choice.md").write_text("Test fixture")
        (folder / "draw.py").write_text("# fixture")
        Image.new("RGB", (40, 20)).save(folder / "figure.png")

    def test_paper_siblings_and_visual_aliases_are_withheld(self):
        pack = self.prepare("spci-f5", "posed-views", "U-Net")
        self.assertEqual(set(pack["excluded_families"]), {"nerf", "unet", "spci"})
        self.assertEqual([p.name for p in (self.root / "A").iterdir()], ["problem.md"])
        self.assertEqual(
            (self.root / "A/problem.md").read_bytes(), (self.root / "B/problem.md").read_bytes()
        )
        refs = [pack["examples"][key]["references"][0] for key in pack["direct"]]
        self.assertEqual(refs, [row["id"] for row in precedents(self.brief.read_text())])
        self.assertTrue(refs)
        for row in pack["examples"].values():
            self.assertTrue(
                set(row["references"]).isdisjoint({"nerf-1", "unet-1", "spci-f4", "spci-f5"})
            )
        with self.assertRaises(ValueError):
            rehearse.reveal(self.root, self.brief, "fixture")

    def test_zero_match_does_not_preclude_rejection_or_analogy(self):
        pack = self.prepare("TimesNet")
        self.assertFalse(pack["direct"])
        key = next(iter(pack["examples"]))
        self.choose(key)
        rehearse.plan(self.root, "B")
        lock = json.loads((self.root / "B.plan.json").read_text())
        self.assertEqual(lock["routes"], {key: "analogy"})
        self.draw("A")
        rehearse.freeze(self.root, "A")
        original = self.root.parent / "paper.png"
        Image.new("RGB", (12, 18)).save(original)
        with self.assertRaisesRegex(ValueError, "Freeze every"):
            rehearse.reveal(self.root, original, "fixture p.1")
        self.draw("B")
        rehearse.freeze(self.root, "B")
        rehearse.reveal(self.root, original, "fixture p.1")
        self.draw("C")
        review = dict.fromkeys(
            [
                "A",
                "B",
                "exposure",
                "first_read",
                "scientific_check",
                "gap_to_original",
                "writeback",
                "new_task_probe",
                "limits",
            ],
            "fixture",
        )
        rehearse.save(self.root / "C/review.json", review)
        rehearse.close(self.root)
        self.assertIn("no quality", (self.root / "record.json").read_text())
        (self.root / "A/choice.md").write_text("post hoc")
        with self.assertRaisesRegex(ValueError, "Changed frozen"):
            rehearse.checked(self.root)

    def test_commitment_must_precede_art_and_survive_edits(self):
        pack = self.prepare("timesnet")
        self.choose("unseen")
        with self.assertRaisesRegex(ValueError, "Unknown example"):
            rehearse.plan(self.root, "B")
        (self.root / "B/plan.json").unlink()
        self.choose(next(iter(pack["examples"])))
        self.draw("B")
        with self.assertRaisesRegex(ValueError, "before producing"):
            rehearse.plan(self.root, "B")
        with self.assertRaisesRegex(ValueError, "Lock history"):
            rehearse.freeze(self.root, "B")
        (self.root / "B/problem.md").write_text("changed")
        with self.assertRaisesRegex(ValueError, "Changed input"):
            rehearse.checked(self.root)
