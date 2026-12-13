"""Numerical and pairing checks for prediction intervals."""

import unittest

import numpy as np

from scripts.band_data import read_bands, rolling


class BandDataTests(unittest.TestCase):
    def setUp(self):
        self.plan = dict(identity={"A": "blue", "B": "red"}, method="B", unit="m")
        self.rows = [
            dict(
                facet="Height", x=str(i / 10), pair_id=f"p{i}", method=method,
                observed=str(y), lower="0", upper=str(i if method == "A" else 3),
                unit="m", horizon="1 h",
            )
            for i, y in enumerate([0, 1, 3, -1, 2])
            for method in ("A", "B")
        ]

    def test_sort_and_match_in_declared_order(self):
        self.assertEqual(list(read_bands(self.plan, self.rows)), ["A", "B"])
        plan = dict(self.plan, methods=["B", "A"], cadence=0.1, horizon="1 h")
        bands = read_bands(plan, self.rows[::-1])
        self.assertEqual(list(bands), ["B", "A"])
        a, b = bands["A"], bands["B"]
        self.assertEqual((a.facet, a.horizon), ("Height", "1 h"))
        self.assertEqual(a.pair_ids, ("p0", "p1", "p2", "p3", "p4"))
        np.testing.assert_array_equal(a.x, [0, 0.1, 0.2, 0.3, 0.4])
        np.testing.assert_array_equal(a.observed, [0, 1, 3, -1, 2])
        np.testing.assert_array_equal(b.observed, a.observed)
        np.testing.assert_array_equal(a.lower, np.zeros(5))
        np.testing.assert_array_equal(a.upper, [0, 1, 2, 3, 4])
        np.testing.assert_array_equal(a.hit, [True, True, False, False, True])
        np.testing.assert_array_equal(b.hit, [True, True, True, False, True])
        np.testing.assert_array_equal(b.width, np.full(5, 3))

    def test_negative_absolute_endpoints(self):
        self.rows[6].update(lower="-4", upper="-1")
        band = read_bands(self.plan, self.rows)["A"]
        self.assertTrue(band.hit[3])
        self.assertEqual(band.width[3], 3)

    def test_full_windows_include_the_right_endpoint(self):
        band = read_bands(self.plan, self.rows)["A"]
        x, coverage, width = rolling(band, 3)
        np.testing.assert_array_equal(x, [0.2, 0.3, 0.4])
        np.testing.assert_allclose(coverage, [2 / 3, 1 / 3, 1 / 3])
        np.testing.assert_allclose(width, [1, 2, 3])
        np.testing.assert_array_equal(rolling(band, 4)[0], [0.3, 0.4])
        for window in (0, 1, 2.0, "2", 5, 6):
            with self.subTest(window=window), self.assertRaises(ValueError):
                rolling(band, window)

    def test_invalid_measurements_and_inverted_intervals(self):
        for key in ("x", "observed", "lower", "upper"):
            for bad in ("nan", "-inf", "inf", "", "?", None):
                with self.subTest(key=key, bad=bad), self.assertRaises(ValueError):
                    read_bands(self.plan, [dict(self.rows[0], **{key: bad}), *self.rows[1:]])
        for key in self.rows[0]:
            row = self.rows[0].copy()
            del row[key]
            with self.subTest(missing=key), self.assertRaises(ValueError):
                read_bands(self.plan, [row, *self.rows[1:]])
        with self.assertRaises(ValueError):
            read_bands(self.plan, [dict(self.rows[0], lower="1"), *self.rows[1:]])

    def test_reject_mismatched_samples_and_scope(self):
        for change in (
            dict(facet="Other"), dict(horizon="2 h"), dict(unit="cm"), dict(method="C"),
            dict(x="0.01"), dict(observed="0.001"), dict(pair_id="p2"), dict(pair_id="  "),
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                read_bands(self.plan, [dict(self.rows[0], **change), *self.rows[1:]])

    def test_reject_id_reused_at_another_time_by_both_methods(self):
        rows = [dict(row, pair_id="p1") for row in self.rows[:2]] + self.rows[2:]
        with self.assertRaisesRegex(ValueError, "exactly one timestamp"):
            read_bands(self.plan, rows)

    def test_reject_missing_duplicate_or_extra_measurements(self):
        rows = self.rows
        for case in (
            [], rows[:2], rows[1:], rows[::2], rows[:4] + rows[6:],
            rows + [rows[0]], rows + [dict(rows[0], method="C")],
        ):
            with self.subTest(count=len(case)), self.assertRaises(ValueError):
                read_bands(self.plan, case)

    def test_reject_conflicting_plan(self):
        for change in (
            dict(methods=["A", "B", "A"]), dict(methods=["B"]), dict(method="C"),
            dict(identity={"A": "blue", "B": "red", "C": "grey"}, methods=["A", "B"]),
            dict(horizon="2 h"), dict(unit="cm"), dict(transform="root"),
            dict(cadence=0.2), dict(cadence=0), dict(cadence="nan"),
        ):
            with self.subTest(change=change), self.assertRaises(ValueError):
                read_bands(dict(self.plan, **change), self.rows)

    def test_method_count_limits(self):
        for methods in ("A", "ABC", "ABCD", "ABCDE"):
            plan = dict(self.plan, method="A", identity={m: m for m in methods})
            rows = [dict(row, method=m) for row in self.rows[::2] for m in methods]
            with self.subTest(methods=methods):
                if len(methods) in (1, 5):
                    with self.assertRaises(ValueError):
                        read_bands(plan, rows)
                else:
                    self.assertEqual(list(read_bands(plan, rows)), list(methods))
