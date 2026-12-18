"""Check what reaches the artists, saved fonts and historical replays."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts.groups import group
from scripts.render import DESIGN, ROOT, Page, configure
from scripts.style import resolve


TASK = dict(id="routing-demo", profile="architecture", layout="operator_zoom")
STACK = ["Arial", "Helvetica", "Liberation Sans"]


class AcademicDefault(unittest.TestCase):
    def test_auto_is_academic_at_actual_artists(self):
        configure()
        spec = resolve(DESIGN, TASK)
        self.assertEqual(spec, resolve(DESIGN, TASK, family="academic-default"))
        self.assertEqual(spec["style"], "academic-default")
        self.assertEqual(spec["roles"]["module"]["requested"], STACK)
        self.assertEqual([spec["colors"][k] for k in ("primary", "auxiliary", "accent")],
                         ["#483E8C", "#1B76D2", "#DC8969"])
        page = Page(100, spec)
        group(page, 60, 40, [("Encoder", "module")], meaning="module", appearance="panel")
        label = page.ax.texts[0]
        self.assertEqual(label.get_weight(), 400)
        self.assertEqual(label.get_color(), "#000000")
        self.assertEqual(label.get_math_fontfamily(), "stix")
        self.assertIn(label.get_fontfamily()[0], STACK)
        page.connector((80, 40), (130, 40), "transform")
        frame, arrow = page.ax.patches
        self.assertEqual(frame.get_facecolor(), (1., 1., 1., 1.))
        for patch_ in (frame, arrow):
            self.assertEqual(patch_.get_edgecolor(), (0., 0., 0., 1.))
            self.assertLessEqual(patch_.get_linewidth(), .8)
        page.connector((145, 40), (185, 40), "correspondence")
        self.assertEqual(len(page.ax.patches), 2)
        self.assertEqual(page.text(60, 65, "1", color="white").get_color(), "#FFFFFF")
        self.assertEqual(spec["scales"], DESIGN["encodings"]["scales"])

    def test_frames_belong_to_measurement_axes_and_keys_only(self):
        from matplotlib.colors import to_rgba
        for marks, closed in (("academic", True), ("standard", False)):
            page = Page(160, resolve(DESIGN, TASK, marks=marks))
            ax = page.fig.add_axes([.1, .1, .8, .6])
            page.plot_frame(ax)
            self.assertFalse(page.ax.axison)
            self.assertTrue(ax.spines["left"].get_visible())
            self.assertEqual(ax.spines["right"].get_visible(), closed)
            self.assertEqual(ax.spines["top"].get_visible(), closed)
            key = page.legend(handles=ax.plot([1, 2], label="Response"))
            self.assertEqual(key.get_frame_on(), closed)
            if closed:
                self.assertEqual(ax.spines["right"].get_linewidth(), .48)
                self.assertEqual(key.get_frame().get_edgecolor(), to_rgba(page.colors["grid"]))
                self.assertFalse(page.legend(["Response"], frameon=False).get_frame_on())

    def test_explicit_overrides_and_receipts(self):
        source = dict(TASK, appearance=dict(palette="berry", typography="serif", marks="light"))
        self.assertEqual(resolve(DESIGN, source)["typography"], "serif")
        spec = resolve(DESIGN, source, palette="tide", paper_font="STIXGeneral")
        self.assertEqual(spec["roles"]["module"]["family"], "STIXGeneral")
        self.assertEqual((spec["palette"], spec["marks"]), ("tide", "light"))
        self.assertEqual(resolve(DESIGN, source, typography="regular")["typography"], "regular")
        self.assertEqual(resolve(DESIGN, dict(TASK, appearance=dict(family="editorial")))["marks"], "light")
        self.assertEqual(resolve(DESIGN, TASK, family="previous-auto")["palette"], "evergreen")
        old = dict(TASK, id="channel-sum", version=2)
        self.assertEqual(resolve(DESIGN, old)["palette"], "evergreen")
        self.assertEqual(resolve(DESIGN, dict(old, version=3))["palette"], "academic")

    def test_missing_stack_refuses_implicit_substitution(self):
        with patch("matplotlib.font_manager.findfont", side_effect=ValueError()) as lookup:
            with self.assertRaisesRegex(ValueError, "Liberation Sans"):
                resolve(DESIGN, TASK)
        self.assertEqual([call.args[0].get_family()[0] for call in lookup.call_args_list], STACK)
        self.assertTrue(all(not call.kwargs["fallback_to_default"] for call in lookup.call_args_list))

    def test_cli_without_flags_uses_new_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, str(ROOT / "scripts/render.py"), "patch-router",
                            "--out", tmp], check=True, capture_output=True)
            folder = Path(tmp) / "patch-router"
            report = json.loads((folder / "resolved.json").read_text())
            self.assertEqual(report["style"], "academic-default")
            self.assertEqual(report["entities"]["high"]["hex"], "#483E8C")
            for faces in report["export"].values():
                self.assertIn(report["roles"]["module"]["postscript"], faces)
                self.assertTrue(any(name.startswith("STIX") for name in faces))
                self.assertFalse(any(name.startswith("DejaVu") for name in faces))
