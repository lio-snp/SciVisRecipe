"""Runtime and checked-in preview guards. Visual judgment lives in the screen review."""
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

from scripts.svg_type import DESIGN, NS, preview
from scripts.library import load, studies

BOOK = Path(__file__).resolve().parents[1] / "stylebook"


class PreviewTypeTests(unittest.TestCase):
    def test_same_geometry_different_roles_and_math(self):
        source = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 160">'
                  '<path d="M0 0H120"/><text data-role="panel_label">a</text>'
                  '<text data-role="conclusion">Shared step</text>'
                  '<text data-role="formula">x_1^2 = 4</text></svg>')
        simple, mixed = (ET.fromstring(preview(source, typography=key))
                         for key in ("scientific", "mixed"))
        fresh = ET.fromstring(preview(source))
        self.assertEqual(fresh.get("data-typography"), "academic")
        self.assertTrue(fresh[2].get("font-family").startswith("Arial, Helvetica"))
        self.assertEqual(simple[0].attrib, mixed[0].attrib)
        self.assertEqual(mixed[1].get("font-weight"), "700")
        self.assertNotEqual(mixed[2].get("font-family"), simple[2].get("font-family"))
        self.assertNotEqual(mixed[2].get("font-size"), simple[2].get("font-size"))
        self.assertNotEqual(mixed[3].get("font-family"), simple[3].get("font-family"))
        self.assertEqual(mixed[3][0].get("font-style"), "italic")
        self.assertEqual([x.get("baseline-shift") for x in mixed[3][1:]], ["sub", "super"])

    def test_checked_in_dimensions_and_role_stacks(self):
        for chapter in ("primitives", "micro", "compositions", "recipes"):
            for path in (BOOK / chapter).glob("*.svg"):
                root = ET.parse(path).getroot()
                units = float(root.attrib["viewBox"].split()[2]) / float(root.attrib["data-slot-pt"])
                self.assertEqual(root.get("data-math"),
                                 DESIGN["type_profiles"][root.attrib["data-typography"]]["math"])
                for label in root.iter(NS + "text"):
                    self.assertIn(label.get("data-role"), DESIGN["typography"]["roles"], path)
                    self.assertAlmostEqual(float(label.attrib["font-size"]) / units,
                                           float(label.attrib["data-size-pt"]), places=3, msg=path)
                    self.assertTrue(label.get("font-weight") and label.get("font-family"), path)
        ellipse = ET.parse(BOOK / "primitives/covariance-ellipse.svg")
        self.assertIsNone(ellipse.find(".//" + NS + "text"))

    def test_micro_edit_is_stable_and_plan_settings_reach_sketch(self):
        for path in (BOOK / "micro").glob("*.svg"):
            svg = path.read_text()
            profile = ET.fromstring(svg).attrib["data-profile"]
            self.assertEqual(preview(svg, profile=profile, fraction=3/4), svg, path)
        for plan in load("applications").values():
            svg = ET.parse(BOOK.parent / plan["image"]).getroot()
            for key in ("profile", "typography", "placement"):
                self.assertEqual(svg.get("data-" + key), plan["style"][key], plan["image"])

    def test_navigation_and_current_downloads(self):
        for case, recipe in studies().items():
            for layer, keys in [("primitives", recipe["primitives"]), ("micro", recipe["micro"]),
                                ("compositions", [recipe["composition"]])]:
                html = (BOOK / layer / "index.html").read_text()
                for key in keys:
                    card = html.split(f'<article id="{key}">')[1].split("</article>")[0]
                    self.assertIn(f'../studies/index.html#{case}"', card)
        html = (BOOK / "recipes/index.html").read_text()
        for key in load("reviews")["examples"]:
            self.assertIn(f'src="../auto/{key}/figure.svg"', html)
            for ext in ("png", "pdf", "svg"):
                self.assertIn(f'href="../auto/{key}/figure.{ext}"', html)
                self.assertTrue((BOOK / f"auto/{key}/figure.{ext}").is_file())
            self.assertIn(f'href="../../examples/{key}/figure.svg"', html)
