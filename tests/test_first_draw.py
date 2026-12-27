"""The first drawing gets a common, source-free starting point."""
import json
import shutil
import subprocess
import sys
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

    def test_author_constraints_precede_history_without_case_hints(self):
        for arm in ("A", "B"):
            raw = (self.run_dir/arm/"appearance.json").read_text()
            defaults = " ".join(json.loads(raw)["defaults"]).lower()
            for treatment in ("sparse trace", "numeric tiles", "colored output strips",
                              "parallel strokes", "progress bars", "two-point forks",
                              "detached coefficient plots", "number-to-number arrows"):
                self.assertIn(treatment, defaults)
            for clue in ("SciVisRecipe-gallery", "translation-probe", "head-join",
                         "Graph Attention", "e887317"):
                self.assertNotIn(clue, raw)

    def test_revised_gallery_feedback_is_specific_and_unscored(self):
        from scripts.lineage import feedback_for
        for pattern, task, ids in (
            ("operator-map", dict(position="method", objects=["graph"]),
             {"detached-coefficients", "score-without-context"}),
            ("sample-correspondence", dict(position="introduction", objects=["image"],
                                           inputs=["ordered_states"]), {"redundant-endpoints"}),
        ):
            matching = {r["id"]: r for r in feedback_for(pattern, task)}
            for key in ids:
                self.assertEqual(matching[key]["adjustment"], 0)
                self.assertIn("SciVisRecipe-gallery-revised.pdf", matching[key]["source"])
            other = feedback_for(pattern, dict(task, position="appendix"))
            self.assertTrue(ids.isdisjoint(r["id"] for r in other))

    def test_case_replay_exports_only_the_current_example(self):
        from scripts.discovery import browse
        cases = ("translation-probe", "head-join")
        examples = browse("Which relation needs a drawing?", cases)["inspect"]
        for name in cases:
            with self.subTest(name=name):
                image = rehearse.ROOT / examples[name]["image"]
                work = self.run_dir.parent / name
                work.mkdir()
                for file in ("paper.py", "appearance.json"):
                    shutil.copy(self.run_dir / "A" / file, work)
                for file in ("revise.py", "data.json"):
                    shutil.copy(image.parent / file, work)
                subprocess.run([sys.executable, "revise.py"], cwd=work, check=True)
                rendered = {p.name for p in work.glob("*/*") if p.suffix in {".pdf", ".png", ".svg"}}
                self.assertEqual(rendered, {image.with_suffix(ext).name for ext in (".pdf", ".png", ".svg")})

    def test_owner_objections_reach_matching_tasks_without_changing_scores(self):
        from scripts.lineage import feedback_for
        cases = [
            ("sample-correspondence", "introduction", "image", {"sparse-trace-scale"}),
            ("operator-map", "method", "graph", {"unboxed-results", "no-output-strips",
                                                 "no-progress-cells"}),
            ("structural-contrast", "method", "graph", {"separate-dense-paths"}),
        ]
        for pattern, position, obj, expected in cases:
            task = dict(position=position, objects=[obj], inputs=["ordered_states"])
            notes = {r["id"]: r for r in feedback_for(pattern, task)}
            self.assertTrue(expected <= notes.keys())
            for key in expected:
                self.assertEqual(notes[key]["author"], "owner")
                self.assertEqual(notes[key]["adjustment"], 0)
                self.assertIn("SciVisRecipe-gallery.pdf", notes[key]["source"])
            # A static image or a non-graph module has no such case-specific objection.
            unrelated = dict(task, inputs=[]) if obj == "image" else dict(task, objects=["model_module"])
            self.assertTrue(expected.isdisjoint(r["id"] for r in feedback_for(pattern, unrelated)))
            later = feedback_for(pattern, dict(task, position="appendix"))
            self.assertTrue(expected.isdisjoint(r["id"] for r in later))

    def test_wordless_source_requires_review_of_exact_reconstruction(self):
        from hashlib import sha256
        from matplotlib.figure import Figure
        from io import BytesIO
        fig = Figure()
        ax = fig.add_subplot()
        ax.set_axis_off()
        ax.plot([0, 1], [0, 1])
        buf = BytesIO()
        fig.savefig(buf, format="pdf")
        data = buf.getvalue()
        folder = self.run_dir / "C"
        folder.mkdir()
        self.assertFalse(rehearse.reviewed_wordless_art(folder, "one", data))
        receipt = dict(sha256=sha256(data).hexdigest(), source_boundary="page text outside",
                       render_check="single path")
        for path in (folder, self.run_dir / "A"):
            (path / "wordless.json").write_text(json.dumps(dict(one=receipt)))
        self.assertTrue(rehearse.reviewed_wordless_art(folder, "one", data))
        self.assertFalse(rehearse.reviewed_wordless_art(folder, "one", data + b" "))
        self.assertFalse(rehearse.reviewed_wordless_art(self.run_dir / "A", "one", data))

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
        from matplotlib.colors import to_rgba
        from matplotlib.axes import Axes
        from matplotlib.figure import Figure
        spec = importlib.util.spec_from_file_location("shared_start", self.run_dir/"A/paper.py")
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with rc_context({"axes.spines.right": False, "axes.spines.top": False,
                         "legend.frameon": False, "legend.shadow": True}):
            cfg = module.apply()
            fig = Figure()
            ax = fig.subplots()
            assert isinstance(ax, Axes)
            try:
                self.assertEqual(ax.xaxis.label.get_fontfamily(), [cfg["regular"]["family"]])
                self.assertEqual(ax.xaxis.label.get_math_fontfamily(), "stix")
                self.assertEqual(ax.plot([1, 2])[0].get_color(), cfg["colors"]["primary"])
                self.assertEqual(module.block(cfg)["edgecolor"], "#000000")
                self.assertEqual(module.arrow(cfg)["linewidth"], .75)
                for spine in ax.spines.values():
                    self.assertTrue(spine.get_visible())
                    self.assertEqual(spine.get_linewidth(), .48)
                self.assertFalse(ax.xaxis.get_major_ticks()[0].tick2line.get_visible())
                for key in (fig.legend(["Trial"]), ax.legend(["Trial"])):
                    self.assertTrue(key.get_frame_on())
                    self.assertFalse(key.shadow)
                    self.assertEqual(key.get_frame().get_edgecolor(),
                                     to_rgba(cfg["colors"]["grid"]))
                self.assertFalse(ax.legend(["Trial"], frameon=False).get_frame_on())
            finally:
                fig.clear()

    def test_key_proportions_survive_external_theme(self):
        from matplotlib import rc_context
        from matplotlib.axes import Axes
        from matplotlib.figure import Figure
        from scripts import paper
        common = json.loads((self.run_dir / "A/appearance.json").read_text())
        with rc_context({"lines.linewidth": 4, "lines.markersize": 16, "legend.markerscale": 2}):
            for size in (7.5, 9):
                common["pt"]["legend"] = size
                paper.apply(common)
                ax = Figure().subplots()
                assert isinstance(ax, Axes)
                line, = ax.plot([0, 1], marker="o", label="One")
                key = ax.legend()
                self.assertEqual(key.texts[0].get_fontsize(), size)
                self.assertAlmostEqual(line.get_linewidth(), .11 * size)
                self.assertAlmostEqual(line.get_markersize(), .34 * size)
                self.assertAlmostEqual(line.get_markeredgewidth(), .08 * size)
                self.assertAlmostEqual(key.get_lines()[0].get_markersize(), line.get_markersize())

    def test_guidance_only_in_open_discovery(self):
        from scripts.discovery import browse
        live = browse("Where did the change occur?", ["shared-context"])
        self.assertTrue(live["first_drawing"]["compare"])
        self.assertEqual(len(live["first_drawing"]["review"]), 3)
        common = json.loads((self.run_dir / "A/appearance.json").read_text())
        self.assertEqual(live["first_drawing"]["author_defaults"], common["defaults"])
        self.assertEqual(live["first_drawing"]["before_selection"], common["review"])
        for arm in ("A", "B"):
            appearance = (self.run_dir/arm/"appearance.json").read_text()
            self.assertNotIn("examples/", appearance)
            self.assertNotIn("shared-context", appearance)

    def test_reveal_and_close_require_a_complete_c_triplet(self):
        from unittest.mock import patch
        from PIL import Image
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
            fields = "exposure first_read scientific_check gap_to_original writeback new_task_probe limits A B"
            review: dict[str, object] = dict.fromkeys(fields.split(), "fixture")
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
