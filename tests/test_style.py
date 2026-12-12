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
        single = resolve(DESIGN, source, publication="single")
        self.assertEqual(single["width_pt"], 252)
        self.assertEqual(single["roles"]["formula"]["size_pt"], 11)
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


if __name__ == "__main__":
    unittest.main()
