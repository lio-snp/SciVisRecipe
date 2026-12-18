"""Exposure checks, separate from the owner's assessment of the artwork."""
import json
from pathlib import Path
import tempfile
import unittest

from scripts import discovery, library, history_packet


class ReuseTest(unittest.TestCase):
    def test_geometry_is_available_without_old_paint(self):
        cases = discovery.browse("Can one output still identify a contributor?",
                                 ["head-join", "shared-context", "nested-forecast"])["inspect"]
        self.assertTrue(cases["head-join"]["image"].endswith("unboxed.png"))
        for key in ("shared-context", "nested-forecast"):
            row = cases[key]
            self.assertEqual(row["reuse"]["use"], "logic")
            self.assertIsNone(row["image"])
            self.assertTrue(row["reuse"]["transfer"] and row["reuse"]["avoid"])
            self.assertNotIn("appearance", json.dumps(row["details"]))

    def test_new_or_changed_case_cannot_self_promote(self):
        from scripts import reuse
        pool = discovery.collect(lambda name: json.loads((library.ROOT / name).read_text()))
        row = pool["head-join"]
        for changed in (dict(row, reading="new advice"), dict(row, image=pool["shared-context"]["image"])):
            self.assertFalse(reuse.screen({"head-join": changed}))
        self.assertFalse(reuse.screen({"unknown": row}))
        ledger = library.load("reuse")
        ledger["cases"]["shared-context"]["use"] = "visual"
        self.assertFalse(reuse.screen({"shared-context": pool["shared-context"]}, ledger=ledger))
        self.assertFalse(reuse.screen({"head-join": row}, lambda path: b"replacement"))
        self.assertFalse(reuse.screen({"head-join": row}, ledger=dict(library.load("reuse"), policy="stale")))

    def test_frozen_examples_obey_current_limits(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory) / "pool"
            receipt = history_packet.export_history(folder, history_packet.commit("HEAD"), ["unseen enquiry"])
            packet = json.loads((folder / "index.json").read_text())
            self.assertNotIn("DejaVu", json.dumps(packet["style"]))
            self.assertNotIn("paper_composition", json.dumps(packet["examples"]))
            self.assertNotIn("paper_text", json.dumps(packet["examples"]))
            names = {row["name"]: k for k, row in receipt["examples"].items()}
            for name in ("shared-context", "dual-head-loss", "causal-path"):
                key = names[name]
                self.assertEqual(packet["examples"][key]["reuse"]["use"], "logic")
                self.assertFalse((folder / (key + ".png")).exists())
            self.assertTrue((folder / (names["head-join"] + ".png")).is_file())

    def test_archived_source_and_active_selection_are_separate(self):
        from scripts import reuse
        rules = reuse.by_image()
        for layer in ("L2", "L3", "L4", "L5", "studies", "atlas", "papers"):
            for row in library.search(layer, ""):
                self.assertIn("use", row["reuse"])
                for item in (row, *row.get("applications", {}).values()):
                    image = item.get("image")
                    if image:
                        rule = rules.get(str(Path(image).with_suffix(".png")))
                        if rule:
                            self.assertEqual(rule["use"], "visual", (layer, row["id"]))
        self.assertEqual(discovery.browse("Views", ["timesnet-fold"], atlas=True)
                         ["inspect"]["timesnet-fold"]["reuse"]["use"], "observation")

    def test_current_assets_and_legacy_choices_have_different_roles(self):
        rows = {row["id"]: row for row in library.search("L1", "")}
        self.assertEqual(rows["academic"]["reuse"]["use"], "default")
        self.assertEqual(rows["legacy"]["reuse"]["use"], "archive")
        self.assertNotEqual(rows["academic"]["image"], rows["legacy"]["image"])
        self.assertTrue((library.ROOT / rows["academic"]["image"]).is_file())
