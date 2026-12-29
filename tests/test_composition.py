"""Drawing jobs inherit the same starting point and cannot see one another's plans."""
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from scripts import rehearse as flow


class CompositionTest(unittest.TestCase):
    def test_separate_jobs_share_a_real_source_and_lock_inputs(self):
        self.check_jobs(False)

    def test_source_first_designer_has_neither_draft_nor_layout_notes(self):
        self.check_jobs(True)

    def check_jobs(self, from_source):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        work = Path(temp.name)
        root, b = work / "run", work / "run/B"
        question = work / "task.md"
        question.write_text("How many crossings survive?")
        flow.prepare(root, question, ["unrelated holdout"], transfer=True)
        intent = dict.fromkeys(("reader_task", "invariant", "change", "false_reading", "evidence",
                                "secondary", "unaided"), "crossing")
        flow.save(b / "intent.json", dict(intent, priority="lookup"))
        (b / "options").mkdir()
        Image.new("RGB", (80, 50)).save(b / "options/one.png")
        (b / "options/one.pdf").write_bytes(b"%PDF-1.4")
        (b / "initial.py").write_text("# first")
        (b / "initial-review.md").write_text("Thin lines")
        flow.intent(root, "B")
        records = flow.checked(root)["B"]["history"]["examples"]
        key = next(k for k, row in records.items() if row["use"] == "visual")
        flow.save(b / "primary.json", dict(test="change", witness="tie", answer="0", failure="overlap"))
        flow.save(b / "request-1.json", {key: dict(correspondence="pair", test="residual")})
        flow.inspect(root, "B")
        path = b / "route.json"
        task = dict(change="group by crossing", prediction="all switches", undo="restore order")
        record = dict(source="unseen", source_read="level then rank", invariant="pair", exception="tie",
                      already="positions", limit="lost adjacency", whole=task, detail=dict(task, change="add sign"))
        flow.save(path, record)
        with self.assertRaisesRegex(ValueError, "opened visual"):
            flow.diverge(root, 12)
        path.write_text(json.dumps(dict(record, source=key)))
        flow.diverge(root, 12, from_source=from_source)
        roles = json.loads((root / "B.step-diverge.json").read_text())["roles"]
        for name in ("north", "south"):
            folder = root / name
            hidden = from_source and name == roles["whole"]
            for filename in ("initial.py", "initial.png"):
                self.assertEqual((folder / filename).exists(), not hidden)
            self.assertEqual("already" in json.loads((folder / "assignment.json").read_text()), not hidden)
            self.assertEqual((folder / "reference.png").read_bytes(), (b / f"history/{key}.png").read_bytes())
            self.assertFalse((folder / "route.json").exists())
            text = (folder / "assignment.json").read_text()
            self.assertNotEqual("group by crossing" in text, "add sign" in text)
        with self.assertRaises(ValueError):
            flow.diverge(root, 7)
        (root / "north/reference.png").write_bytes(b"swapped")
        with self.assertRaisesRegex(ValueError, "Changed branch"):
            flow.seal(root)
