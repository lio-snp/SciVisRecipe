"""A controlled change is useful only if the starting point predates the library."""
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from scripts import discovery, history_packet, rehearse, reuse


class TransferTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "test"
        self.folder = self.root / "B"

    def test_holdout_without_a_paper_alias_excludes_the_control_too(self):
        packet = history_packet.export_history(
            self.root, history_packet.commit("HEAD"), ["paired-readout"])
        released = [row["name"] for row in packet["examples"].values()]
        self.assertNotIn("paired-readout", released)
        self.assertIn("local-change", released)
        control = reuse.current()["paired-readout"]["details"]["control"]
        self.assertNotIn(reuse.read_bytes(control),
                         [path.read_bytes() for path in self.root.glob("*-without.png")])

    def test_control_drift_withholds_both_views(self):
        key = "local-change"
        item = discovery.browse("A reversal", [key])["inspect"][key]
        self.assertTrue((reuse.ROOT / item["details"]["control"]).exists())
        row = reuse.current()[key]

        def replace(path):
            return b"new control" if path == row["details"]["control"] else reuse.read_bytes(path)

        self.assertNotIn(key, reuse.screen({key: row}, read=replace))

    def test_first_art_is_fixed_before_exposure_and_adaptation(self):
        brief = self.root.parent / "question.md"
        brief.write_text("Is an apparent zero just rounding?")
        rehearse.prepare(self.root, brief, ["unrelated holdout"], transfer=True)
        rehearse.save(self.folder / "intent.json", dict.fromkeys(
            ("reader_task", "invariant", "change", "false_reading", "evidence", "secondary",
             "unaided", "priority"), "lookup"))
        with self.assertRaisesRegex(ValueError, "Render option one"):
            rehearse.intent(self.root, "B")
        self.assertFalse((self.folder / "questions.json").exists())
        (self.folder / "options").mkdir()
        (self.folder / "initial.py").write_text("# Editable fixture")
        (self.folder / "initial-review.md").write_text("The smallest pair looks equal.")
        (self.folder / "options/one.pdf").write_bytes(b"%PDF-1.4")
        image = self.folder / "options/one.png"
        Image.new("RGB", (40, 30)).save(image)
        rehearse.intent(self.root, "B")
        key = next(iter(json.loads((self.folder / "questions.json").read_text())))
        rehearse.save(self.folder / "primary.json",
                      dict(test="change", witness="tie", answer="0", failure="overlap"))
        rehearse.save(self.folder / "request-1.json", {key: dict(correspondence="pair", test="residual")})
        rehearse.inspect(self.root, "B")
        proposal = dict(change="register", prediction="tie", undo="remove", sources=[key])
        record = dict(check_data="all", preserve="unit", counterexample="tie",
                      variants=dict(two=proposal, three=dict(proposal, change="pair", sources=["unseen"])))
        path = self.folder / "adapt.json"
        rehearse.save(path, record)
        with self.assertRaisesRegex(ValueError, "inspected sources"):
            rehearse.adapt(self.root, "B")
        record["variants"]["three"]["sources"] = [key]
        path.write_text(json.dumps(record))
        rehearse.adapt(self.root, "B")
        image.write_bytes(b"edited")
        with self.assertRaisesRegex(ValueError, "Changed input"):
            rehearse.checked(self.root)

    def test_finalists_and_effects_keep_the_precommitted_borrowing(self):
        from unittest.mock import patch

        self.root.mkdir()
        rehearse.save(self.root / "manifest.json", dict(transfer=True, competition=True))
        for arm in ["A", "B"]:
            folder = self.root / arm
            (folder / "options").mkdir(parents=True)
            (folder / "problem.md").write_text("Which pair changed?")
            proofs = {}
            for i, name in enumerate(rehearse.OPTIONS):
                Image.new("RGB", (80, 60), (10 + i * 50, 20, 30)).save(folder / "options" / (name + ".png"))
                proofs[name] = dict(points=[40, 30], size=[80, 60])
            rehearse.save(self.root / (arm + ".frozen.json"), dict(selected="one", candidates=proofs))
        rehearse.save(self.folder / "plan.json", dict(challenge="three"))
        omission = self.folder / "omission"
        omission.mkdir()
        (omission / "draw.py").write_text("# omission")
        (omission / "change.md").write_text("Removed the difference.")
        # Only stub the lock check. Verify actual placed pixels and shuffled mapping.
        with patch.object(rehearse, "checked", return_value={"A": {}, "B": {}}):
            rehearse.finalists(self.root)
            key = json.loads((self.root / "final.blind.json").read_text())["key"]
            code = next(k for k, arm in key.items() if arm == "B")
            with Image.open(self.root / "final.reader" / (code + ".png")) as image:
                self.assertEqual(image.getpixel((10, 5)), (110, 20, 30))
            Image.new("RGB", (80, 60), (110, 20, 30)).save(omission / "without.png")
            with self.assertRaisesRegex(ValueError, "No visible change"):
                rehearse.effects(self.root)
            Image.new("RGB", (80, 60), (90, 20, 30)).save(omission / "without.png")
            rehearse.effects(self.root)
            key = json.loads((self.root / "effects.blind.json").read_text())["key"]
            self.assertEqual(set(key.values()), {"learned", "without", "initial"})
            reader = self.root / "effects.reader"
            verdict = dict(exposure="PNG only", preferred=[], reason="undecided",
                           readings={k: dict(answer="rise", cost="compare") for k in key})
            rehearse.save(reader / "verdict.json", verdict)
            rehearse.readback(self.root, "effects")
            self.assertEqual(json.loads((self.root / "effects.readback.json").read_text())["preferred"], [])
