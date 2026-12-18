"""The first drawing gets a common, source-free starting point."""
import json
from pathlib import Path
import tempfile
import unittest

from scripts import rehearse


class FirstDrawing(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.run_dir = Path(tmp.name) / "study"
        self.brief = Path(tmp.name) / "brief.md"
        self.brief.write_text("How does a sample change?")
        rehearse.prepare(self.run_dir, self.brief, ["withheld"])

    def test_same_defaults_before_any_search(self):
        root = self.run_dir
        self.assertEqual(rehearse.snapshot(root/"A"), rehearse.snapshot(root/"B"))
        profile = json.loads((root/"A/appearance.json").read_text())
        self.assertEqual(profile["family"], "academic-default")
        self.assertEqual(profile["math"], "stix")
        self.assertNotIn("DejaVu", profile["regular"]["family"])
        self.assertNotIn("history", profile)
        (root/"A/appearance.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "Changed input"):
            rehearse.checked(root)

    def test_all_fonts_need_an_explanation(self):
        folder = self.run_dir/"A"
        (folder/"options").mkdir()
        from PIL import Image
        for i, key in enumerate(rehearse.OPTIONS):
            Image.new("RGB", (8, 6), (i, 0, 0)).save(folder/f"options/{key}.png")
            (folder/f"options/{key}.pdf").write_bytes(
                b"%PDF-1.4\n/MediaBox [0 0 8 6] /BaseFont /ABCDEF+Unrequested\n")
        with self.assertRaisesRegex(ValueError, "Unrequested"):
            rehearse.candidate_proofs(folder)

    def test_portable_first_drawing_matches_manuscript(self):
        import importlib.util
        from matplotlib import rc_context
        from matplotlib.figure import Figure
        spec = importlib.util.spec_from_file_location("shared_start", self.run_dir/"A/paper.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with rc_context():
            cfg = module.apply()
            fig = Figure()
            ax = fig.subplots()
            try:
                self.assertEqual(ax.xaxis.label.get_fontfamily(), [cfg["regular"]["family"]])
                self.assertEqual(ax.xaxis.label.get_math_fontfamily(), "stix")
                self.assertEqual(ax.plot([1, 2])[0].get_color(), cfg["colors"]["primary"])
                self.assertEqual(module.block(cfg)["edgecolor"], "#000000")
                self.assertEqual(module.arrow(cfg)["linewidth"], .75)
            finally:
                fig.clear()

    def test_guidance_only_in_open_discovery(self):
        from scripts.discovery import browse
        live = browse("Where did the change occur?", ["shared-context"])
        self.assertTrue(live["first_drawing"]["compare"])
        self.assertEqual(len(live["first_drawing"]["review"]), 3)
        for arm in ("A", "B"):
            appearance = (self.run_dir/arm/"appearance.json").read_text()
            self.assertNotIn("examples/", appearance)
            self.assertNotIn("shared-context", appearance)

    def test_reveal_and_close_require_a_complete_c_triplet(self):
        from unittest.mock import patch
        from PIL import Image
        import shutil
        root = self.run_dir
        expected = json.loads((root/"A/appearance.json").read_text())["regular"]["postscript"]
        page = root/"original.png"
        Image.new("RGB", (50, 40)).save(page)
        for a in ["A", "B"]:
            rehearse.save(root/f"{a}.frozen.json", {"candidates":{"one":{"points":[50,40]}}})
        # Isolate the post-reveal contract from the separate A/B provenance tests.
        with patch.object(rehearse, "checked", return_value=json.loads(
                (root/"manifest.json").read_text())["arms"]):
            rehearse.reveal(root, page, "fixture")
            c = root/"C"
            self.assertEqual(rehearse.snapshot(c).keys(), {"appearance.json","paper.py"})
            (c/"options").mkdir()
            for i, k in enumerate(rehearse.OPTIONS):
                Image.new("RGB",(50,40),(0,0,i)).save(c/f"options/{k}.png")
                (c/f"options/{k}.pdf").write_bytes(
                    b"%PDF-1.4\n/MediaBox [0 0 50 40] /BaseFont /"+expected.encode()+b"\n")
            review = dict.fromkeys("exposure first_read scientific_check gap_to_original writeback new_task_probe limits A B".split(), "fixture")
            review.update(selected="two",choices={k:dict(change=k,cost="detail") for k in rehearse.OPTIONS})
            rehearse.save(c/"review.json",review)
            (c/"choice.md").write_text("test")
            (c/"draw.py").write_text("# fixture")
            for suffix in ("pdf","png"):
                shutil.copy(c/f"options/one.{suffix}",c/f"figure.{suffix}")
            with self.assertRaisesRegex(ValueError,"selected candidate"):
                rehearse.close(root)
            shutil.copy(c/"options/two.png", c/"figure.png")
            rehearse.close(root)
            self.assertEqual(json.loads((root/"record.json").read_text())["selected"], "two")
