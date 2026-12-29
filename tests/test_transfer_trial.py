"""A controlled change is useful only if the starting point predates the library."""
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from scripts import discovery, rehearse, reuse


class TransferTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "test"
        self.folder = self.root / "B"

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
