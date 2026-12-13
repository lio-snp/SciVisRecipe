"""Matched prediction intervals for one series at a fixed forecast lead."""

from dataclasses import dataclass
from math import isfinite

import numpy as np


@dataclass(frozen=True)
class Band:
    x: np.ndarray
    observed: np.ndarray
    lower: np.ndarray
    upper: np.ndarray
    facet: str
    horizon: str
    pair_ids: tuple[str, ...]

    @property
    def hit(self):
        return (self.lower <= self.observed) & (self.observed <= self.upper)

    @property
    def width(self):
        return self.upper - self.lower


def _number(row, field) -> float:
    try:
        value = float(row.get(field))
    except (TypeError, ValueError, OverflowError):
        raise ValueError(f"Provide a numeric {field}.") from None
    if not isfinite(value):
        raise ValueError(f"Provide a finite {field}.")
    return value


def read_bands(plan, rows) -> dict[str, Band]:
    """Join on time and verify the sample and observation before sharing either."""
    identity = plan.get("identity")
    if not isinstance(identity, dict):
        raise ValueError("Declare the method identities.")
    methods = plan.get("methods", list(identity))
    if (
        not isinstance(methods, (list, tuple))
        or not 2 <= len(methods) <= 4
        or not all(isinstance(m, str) and m.strip() for m in methods)
        or len(set(methods)) != len(methods)
        or set(methods) != identity.keys()
        or plan.get("method") not in methods
    ):
        raise ValueError("Match two to four distinct methods to their identities and focal method.")
    if plan.get("transform", "native") != "native":
        raise ValueError("Use absolute interval endpoints in the native unit.")
    if not rows:
        raise ValueError("Supply observed prediction intervals.")

    facet = rows[0].get("facet")
    horizon = plan.get("horizon", rows[0].get("horizon"))
    unit = plan.get("unit")
    if not all(isinstance(s, str) and s.strip() for s in (facet, horizon, unit)):
        raise ValueError("Name the facet, forecast horizon and unit.")

    samples: dict[float, tuple[str, float]] = {}
    bounds: dict[str, dict[float, tuple[float, float]]] = {m: {} for m in methods}
    for row in rows:
        if (row.get("facet"), row.get("horizon"), row.get("unit")) != (facet, horizon, unit):
            raise ValueError("Use one facet and forecast horizon in the declared unit.")
        pair = row.get("pair_id")
        if not isinstance(pair, str) or not pair.strip():
            raise ValueError("Identify each paired observation.")
        x, y, lo, hi = (_number(row, key) for key in ("x", "observed", "lower", "upper"))
        if lo > hi or not isfinite(hi - lo):
            raise ValueError(f"Require ordered bounds with finite width at x={x}.")
        if samples.setdefault(x, (pair, y)) != (pair, y):
            raise ValueError(f"Match pair IDs and observations across methods at x={x}.")
        method = row.get("method")
        if method not in bounds or x in bounds[method]:
            raise ValueError(f"Require one row per declared method at x={x}.")
        bounds[method][x] = (lo, hi)

    if len(samples) < 2 or any(series.keys() != samples.keys() for series in bounds.values()):
        raise ValueError("Provide the same two or more timestamps for every method.")
    times = np.array(sorted(samples))
    with np.errstate(over="ignore"):
        steps = np.diff(times)
    cadence = _number(plan, "cadence") if "cadence" in plan else steps[0]
    if cadence <= 0 or not isfinite(cadence) or not np.allclose(steps, cadence, rtol=1e-8, atol=0):
        raise ValueError("Supply a complete series with constant positive cadence.")

    pair_ids, values = zip(*(samples[t] for t in times))
    if len(set(pair_ids)) != len(pair_ids):
        raise ValueError("Each paired observation ID must identify exactly one timestamp.")
    observed = np.array(values)
    bands = {}
    for method, series in bounds.items():
        lower, upper = np.array([series[t] for t in times]).T
        bands[method] = Band(times, observed, lower, upper, facet, horizon, pair_ids)
    return bands


def rolling(band: Band, window: object) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return the right endpoint, coverage fraction and mean width of full windows."""
    if not isinstance(window, (int, np.integer)) or not 2 <= window < len(band.x):
        raise ValueError("Use an integer window of at least two samples yielding at least two windows.")

    n = int(window)

    def means(values):
        return np.lib.stride_tricks.sliding_window_view(values, n).mean(axis=-1)

    return band.x[n - 1 :], means(band.hit), means(band.width)
