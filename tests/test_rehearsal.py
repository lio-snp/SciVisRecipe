"""Exposure and provenance checks, independent of design quality."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

from scripts import rehearse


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

    def intent(self):
        research = dict(
            reader_task="trace two relationships",
            invariant="membership",
            change="the grouping",
            false_reading="similarity by amplitude",
            evidence="indexed values",
        )
        rehearse.save(self.root / "B/intent.json", research)
        rehearse.intent(self.root, "B")

    def request(self, key, number=1):
        reason = dict(correspondence="same element across views", test="can we trace it?")
        rehearse.save(self.root / f"B/request-{number}.json", {key: reason})
        rehearse.inspect(self.root, "B")

    def choose(self, key):
        move = dict(
            decision="reject",
            scope="composition",
            without="membership is easier to read",
            observation="linked samples",
            principle="stable identity",
            where="an aligned axis would hide membership",
            limit="not a time lookup",
        )
        design = dict(
            first_read="A point changes groups",
            tradeoff="preserve groups over time lookup",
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
        self.assertTrue({"nerf", "unet", "spci"} <= set(pack["excluded_families"]))
        self.assertEqual([p.name for p in (self.root / "A").iterdir()], ["problem.md"])
        self.assertEqual(
            (self.root / "A/problem.md").read_bytes(), (self.root / "B/problem.md").read_bytes()
        )
        self.assertEqual([p.name for p in (self.root / "B").iterdir()], ["problem.md"])
        self.assertNotIn("direct", pack)
        self.intent()
        self.assertFalse((self.root / "B/history").exists())
        self.assertNotIn("nerf", (self.root / "B/questions.json").read_text().lower())
        for row in pack["examples"].values():
            self.assertTrue(
                set(row["references"]).isdisjoint({"nerf-1", "nerf-2", "unet-1", "spci-f4", "spci-f5"})
            )
        with self.assertRaises(ValueError):
            rehearse.reveal(self.root, self.brief, "fixture")

    def test_zero_match_does_not_preclude_rejection_or_analogy(self):
        pack = self.prepare("TimesNet")
        self.intent()
        key = next(iter(pack["examples"]))
        self.request(key)
        self.choose(key)
        rehearse.plan(self.root, "B")
        lock = json.loads((self.root / "B.plan.json").read_text())
        self.assertEqual(lock["routes"], {key: dict(decision="reject", scope="composition")})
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
        self.intent()
        self.request(next(iter(pack["examples"])))
        self.choose("unseen")
        with self.assertRaisesRegex(ValueError, "Account for every"):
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

    def test_no_lexical_fallback_and_no_unrequested_history(self):
        with patch("scripts.library.relationship_matches", side_effect=AssertionError):
            pack = self.prepare("wire-test")
            one, two, *rest = list(pack["examples"])
            with self.assertRaisesRegex(ValueError, "Lock intent"):
                rehearse.inspect(self.root, "B")
            self.intent()
            self.request(one)
            self.request(two, 2)
            history = self.root / "B/history"
            self.assertEqual({p.stem for p in history.glob("*.png")}, {one, two})
            self.assertTrue(rest)
            self.choose(one)
            with self.assertRaisesRegex(ValueError, "Account for every"):
                rehearse.plan(self.root, "B")
            (self.root / "B/request-1.json").write_text("{}")
            with self.assertRaisesRegex(ValueError, "Changed input"):
                rehearse.checked(self.root)

    def test_unavailable_reference_never_unlocks_artwork(self):
        self.prepare("TimesNet")
        self.intent()
        with self.assertRaisesRegex(ValueError, "Unknown example"):
            self.request("cycle-fold")
        self.assertFalse((self.root / "B/history").exists())
