"""Isolate text changes in the velocity comparison, including the shipped proofs."""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.render import ROOT, configure
from scripts.stylebook import specimen


class VelocityProofs(unittest.TestCase):
    def test_label_anchors_and_text_free_buffers_match(self):
        configure()
        reference = None
        for profile in ("scientific", "manuscript", "serif", "mixed"):
            with self.subTest(profile=profile):
                folder = ROOT / "stylebook/type" / profile
                report = json.loads((folder / "resolved.json").read_text())
                self.assertEqual(report["palette"], "evergreen")
                page = specimen(profile)
                for key in ("colors", "marks", "width_pt", "typography", "mathtext"):
                    self.assertEqual(report[key], page.spec[key])
                page.fig.canvas.draw()
                anchors = []
                boxes = []
                for label in page.ax.texts:
                    anchors.append((label.get_text(), label.get_position(), label.get_color()))
                    box = label.get_window_extent()
                    self.assertFalse(any(box.overlaps(other) for other in boxes), label.get_text())
                    boxes.append(box)
                    label.set_visible(False)
                page.fig.canvas.draw()
                pixels = bytes(page.fig.canvas.buffer_rgba())
                if reference is None:
                    reference = anchors, pixels
                else:
                    self.assertEqual(anchors, reference[0])
                    self.assertTrue(pixels == reference[1], "Non-text marks changed")
