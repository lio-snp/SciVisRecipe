"""Arithmetic and identity tests, independent of visual review."""
import json
from pathlib import Path
import runpy
import unittest

import numpy as np

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def load(name):
    return runpy.run_path(str(EXAMPLES / name / "draw.py"))


class Constructions(unittest.TestCase):
    def test_wind_panels_and_rolling_windows(self):
        case = EXAMPLES.parent / "learning/cases/width-at-target/spci"
        study = runpy.run_path(str(case / "samples.py"))
        panels = study["wind"]()
        report = json.loads((case / "fig5/resolved.json").read_text())
        summaries = report["illustrative_summaries"]
        self.assertEqual([(r["method"], r["horizon"]) for r in summaries], list(panels))
        reference = panels["SPCI", 1]
        for row in summaries:
            band = panels[row["method"], row["horizon"]]
            np.testing.assert_array_equal(band.x, reference.x)
            np.testing.assert_array_equal(band.observed, reference.observed)
            self.assertEqual(row["count"], band.x.size)
            self.assertEqual(row["hits"], int(band.hit.sum()))
            self.assertAlmostEqual(row["mean_width"], band.width.mean())
            self.assertAlmostEqual(row["observed_coverage"], band.hit.mean())
        self.assertLess(panels["EnbPI", 4].width.mean(), panels["EnbPI", 1].width.mean())
        self.assertTrue(np.all(np.diff([panels["SPCI", h].width.mean() for h in range(1, 5)]) > 0))
        for name, window in (("Wind", 50), ("Solar", 100), ("Electric", 100)):
            data = study["rolling"](name)
            np.testing.assert_array_equal(data.times, data.x[window-1:])
            self.assertTrue(np.all(data.widths > 0))
            for series in (data.hits, data.widths):
                rolling = data.mean(series)
                np.testing.assert_allclose(rolling[..., 0], series[..., :window].mean(-1))
                np.testing.assert_allclose(rolling[..., -1], series[..., -window:].mean(-1))
            if name == "Wind":
                for method in ("SPCI", "EnbPI"):
                    i = study["METHODS"].index(method)
                    np.testing.assert_array_equal(data.hits[i, 0], panels[method, 1].hit)
                    np.testing.assert_allclose(data.widths[i, 0], panels[method, 1].width)

    def test_membership_and_horizons(self):
        data = load("residual-shell")
        points = data["population"]()
        self.assertEqual(points.shape, (100, 2))
        radius = np.linalg.norm(points, axis=1)
        inside = radius <= 1
        self.assertEqual((inside[:90].sum(), inside[90:].sum(), inside.sum()), (85, 5, 90))
        self.assertTrue(np.all(radius <= data["SCALE"]))
        self.assertAlmostEqual(data["SCALE"]**2 - 1, .3225)
        forecast, actual = data["traces"](points)
        errors = actual - forecast
        np.testing.assert_allclose(errors[:, [11, 5]], points[-2:])
        self.assertTrue(np.all(radius[-2:] > 1))
        self.assertEqual(errors[0].argmax(), 5)
        self.assertTrue(np.all(np.diff(errors[1, 5:]) > 0))

    def test_filter(self):
        u, v, operator, x, y = load("spectral-filter")["example"]()
        basis = np.column_stack((u, v))
        np.testing.assert_allclose(basis.T @ basis, np.eye(2), atol=1e-14)
        np.testing.assert_allclose(basis.T @ operator @ basis, np.diag([1, .25]), atol=1e-14)
        np.testing.assert_allclose(basis.T @ x, [.8, .6])
        np.testing.assert_allclose(basis.T @ y, [.8, .15])
        np.testing.assert_allclose(y, [.55, .6])
        self.assertAlmostEqual(float(np.linalg.norm(x)), 1.0)

    def test_dispatch_and_scatter(self):
        data = load("patch-router")
        image = data["scene"]()
        inputs, means, high, outputs, result = data["route"](image)
        self.assertEqual(high.sum(), 7)
        self.assertEqual(tuple(np.argwhere(high)[5]), data["SELECTED"])
        self.assertAlmostEqual(means[data["SELECTED"]], .5625)
        for i, j in np.ndindex(4, 4):
            window = np.s_[4*i:4*i+4, 4*j:4*j+4]
            tile = image[window]
            np.testing.assert_array_equal(inputs[i, j], tile)
            expected = (tile + int(tile.mean() >= .5))/2
            np.testing.assert_allclose(outputs[i, j], expected)
            np.testing.assert_allclose(result[window], expected)
        *_, tie = data["route"](np.full_like(image, .5))
        np.testing.assert_allclose(tie, .75)


if __name__ == "__main__":
    unittest.main()
