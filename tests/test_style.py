"""Exercise resolved token behavior on actual artists and one CLI export."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from render import Page, DESIGN, ROOT
from style import resolve


def recipe(name):
    return json.loads((ROOT / "examples" / name / "recipe.json").read_text())


class StyleTests(unittest.TestCase):
    def test_placement_and_section(self):
        self.assertTrue(all("layout" not in pos for pos in DESIGN["positions"].values()))
        source = recipe("spectral-filter")
        single = resolve(DESIGN, source, publication="single", family="previous-auto")
        self.assertEqual(single["width_pt"], 252)
        self.assertEqual(single["roles"]["formula"]["size_pt"], 11.5)
        base = resolve(DESIGN, source, publication="single", typography="scientific")
        self.assertEqual(base["roles"]["formula"]["size_pt"], 11)
        source["profile"], source["layout"] = "architecture", "operator_zoom"
        self.assertEqual(resolve(DESIGN, source, publication="single")["roles"]["formula"]["size_pt"], 10)
        with self.assertRaises(ValueError):
            resolve(DESIGN, {**source, "layout": "unknown"})

    def test_roles_and_connectors_reach_artists(self):
        spec = resolve(DESIGN, recipe("patch-router"), family="editorial")
        page = Page(200, spec)
        for idx, role in enumerate(DESIGN["typography"]["roles"]):
            label = page.text(10, 15*idx + 10, "a", role=role)
            self.assertEqual(label.get_fontsize(), spec["roles"][role]["size_pt"])
        self.assertEqual(page.ax.texts[1].get_weight(), 400)
        self.assertEqual(page.ax.texts[1].get_fontfamily(), ["DejaVu Serif"])
        for kind, arrow in DESIGN["arrows"].items():
            before = len(page.ax.patches)
            page.connector((30, 50), (100, 50), kind)
            if arrow["head"] == "none":
                self.assertEqual(len(page.ax.patches), before)
                self.assertEqual(page.ax.lines[-1].is_dashed(), kind == "magnification")
            else:
                self.assertEqual(len(page.ax.patches), before + 1)
                self.assertEqual(page.ax.patches[-1].get_arrowstyle().fillend, arrow["head"] == "filled")
        page.fig.canvas.draw()

    def test_state_keeps_paper_identity(self):
        paper = {"subject": {"color": "violet", "shape": "square"}}
        for key in ("patch-router", "residual-shell"):
            page = Page(100, resolve(DESIGN, recipe(key), identities=paper))
            page.marker(30, 25, "subject", "covered", 4)
            page.marker(50, 25, "subject", "missed", 4, selected=True)
            hit, miss, ring = page.ax.lines
            self.assertEqual(hit.get_marker(), miss.get_marker())
            self.assertEqual(hit.get_markeredgecolor(), miss.get_markeredgecolor())
            self.assertNotEqual(hit.get_markerfacecolor(), miss.get_markerfacecolor())
            self.assertEqual(ring.get_marker(), "o")
        self.assertNotIn("hex", paper["subject"])
        with self.assertRaises(ValueError):
            resolve(DESIGN, recipe("residual-shell"), identities={"tail": paper["subject"]})

    def test_cli_writes_alternate_proof(self):
        with tempfile.TemporaryDirectory() as tmp:
            name = "patch-router"
            subprocess.run([sys.executable, str(ROOT / "scripts/render.py"), name,
                            "--style", "editorial", "--out", tmp], check=True, capture_output=True)
            folder = Path(tmp) / name
            proof = json.loads((folder / "resolved.json").read_text())
            self.assertEqual(proof["style"], "editorial")
            self.assertEqual(proof["layout"], recipe(name)["layout"])
            self.assertIn("module", {use["role"] for use in proof["used"]["roles"]})
            self.assertIn(b"DejaVuSerif", (folder / "figure.pdf").read_bytes())
            self.assertNotEqual((folder / "figure.png").read_bytes(),
                                (ROOT / "examples" / name / "figure.png").read_bytes())


class ControlledProofs(unittest.TestCase):
    def test_weight_layout_and_font_are_independent(self):
        from functools import partial
        import runpy
        from render import configure
        configure()
        source = recipe("habitat-links")
        draw = runpy.run_path(str(ROOT / "examples/habitat-links/draw.py"))["draw"]
        rendered = []
        for options in (dict(family="legacy"), dict(family="legacy", typography="regular"),
                        dict(family="previous-auto", typography="regular"), dict(family="previous-auto")):
            spec = resolve(DESIGN, source, **options)
            page = draw(partial(Page, spec=spec), {**DESIGN, **spec})
            page.fig.canvas.draw()
            boxes = [t.get_window_extent() for t in page.ax.texts]
            for i, box in enumerate(boxes):
                self.assertFalse(any(box.overlaps(other) for other in boxes[:i]))
            labels = [(t.get_text(), t.get_position()) for t in page.ax.texts]
            for t in page.ax.texts:
                t.set_visible(False)
            page.fig.canvas.draw()
            rendered.append((spec, labels, bytes(page.fig.canvas.buffer_rgba())))
        original, regular, local, auto = rendered
        self.assertEqual(original[1], regular[1])
        self.assertEqual(local[1], auto[1])
        self.assertNotEqual(regular[1], local[1])
        self.assertEqual([x[0]["roles"]["panel_title"]["weight"] for x in rendered], [700,400,400,400])
        for spec, _, pixels in rendered[1:]:
            self.assertEqual(spec["colors"], original[0]["colors"])
            self.assertEqual(pixels, original[2])

    def test_mixed_equation_clears_residual_axis(self):
        from functools import partial
        import runpy
        source = recipe("residual-shell")
        spec = resolve(DESIGN, source, family="previous-auto", text="standalone")
        draw = runpy.run_path(str(ROOT / "examples/residual-shell/draw.py"))["draw"]
        page = draw(partial(Page, spec=spec), {**DESIGN, **spec})
        page.fig.canvas.draw()
        labels = {t.get_text(): t.get_window_extent() for t in page.ax.texts}
        self.assertLess(labels[r"$e_t=y_t-\hat{y}_t$"].x1, labels["$e_6$"].x0)

    def test_profile_resolution_and_missing_face(self):
        spec = resolve(DESIGN, recipe("patch-router"), paper_font="UnavailableTestFamily_xyz")
        role = spec["roles"]["module"]
        self.assertEqual(spec["typography"], "manuscript")
        self.assertEqual(role["unavailable"][0], "UnavailableTestFamily_xyz")
        self.assertIn(role["family"], role["requested"][1:])
        label = Page(70, spec).text(10, 20, "A", "module")
        self.assertEqual(label.get_fontfamily(), [role["family"]])
        self.assertEqual(label.get_weight(), 400)
        for name in ("scientific", "serif", "manuscript", "mixed"):
            folder = ROOT / "stylebook/type" / name
            saved = json.loads((folder / "resolved.json").read_text())
            self.assertEqual(saved["typography"], name)
            for key in ("conclusion", "object", "panel_label"):
                ps = saved["roles"][key]["postscript"]
                self.assertIn(ps, saved["export"]["svg_outlines"])
                self.assertIn(ps.encode(), (folder / "figure.pdf").read_bytes())


if __name__ == "__main__":
    unittest.main()
