"""Synthetic interval examples. No original observations, model fits or digitized traces."""

from dataclasses import dataclass

import numpy as np

SEED = 56113
METHODS = ("SPCI", "EnbPI", "AdaptiveCI", "NEXCP")
PAIRS = (("EnbPI", 1), ("EnbPI", 4), ("SPCI", 1), ("SPCI", 2), ("SPCI", 3), ("SPCI", 4))


@dataclass(frozen=True)
class Band:
    x: np.ndarray
    observed: np.ndarray
    low: np.ndarray
    high: np.ndarray

    @property
    def hit(self):
        return (self.low <= self.observed) & (self.observed <= self.high)

    @property
    def width(self):
        return self.high - self.low


def wind(trial=0):
    """One shared synthetic realization. These envelopes illustrate shapes, not forecasts."""
    x = np.arange(608, 759)
    rng = np.random.default_rng(SEED)
    # Plateau, drop, low regime, recovery and an isolated extreme.
    knots = [
        608,
        612,
        617,
        618,
        629,
        641,
        645,
        656,
        664,
        672,
        677,
        682,
        685,
        690,
        701,
        706,
        710,
        719,
        726,
        737,
        748,
        758,
    ]
    levels = [
        7.4,
        7.2,
        5.8,
        4.4,
        4.1,
        3.8,
        3.2,
        3.4,
        4.8,
        4.2,
        4.0,
        5.9,
        7.2,
        7.4,
        7.8,
        8.1,
        6.9,
        5.1,
        4.6,
        3.6,
        3.3,
        2.7,
    ]
    latent = np.interp(x, knots, levels)
    y = latent + np.round(rng.normal(0, 0.14, x.size), 1)
    y[98:102] += [1.34, 0.96, 0.75, 0.56]
    y[[2, 22, 33, 71, 118, 146]] += [0.64, 0.5, -0.39, 0.67, 0.68, -0.66]
    bands = {}
    for index, (method, h) in enumerate(PAIRS):
        rng = np.random.default_rng(SEED + index + 1 + trial * 100)
        if method == "EnbPI":
            width = (
                6.32
                + 0.08 * np.cos(x / 21)
                + 0.1 * trial
                - 0.10 * (h == 4)
                + rng.normal(0, 0.045, x.size)
            )
            center = 4.81 + 0.13 * np.sin(x / 19) + rng.normal(0, 0.04, x.size)
            center[:3] -= [0.92, 0.61, 0.47]
            center[-3:] += [0, 0.37, 0.76]
        else:
            delayed = np.interp(x - h, x, latent)
            center = np.interp(
                delayed, [2.5, 3.3, 4.8, 5.7, 7.5, 8.5], [3.52, 3.69, 4.36, 5.0, 7.36, 7.55]
            )
            # A rapid switch between low and high regimes. It lags the observation.
            center = np.where((delayed > 5.8), np.maximum(center, 7.17), np.minimum(center, 4.42))
            center += 0.12 * np.sin(x / 8) + rng.normal(0, 0.055 * h, x.size)
            # Local perturbations allow misses and transient widening at longer leads.
            bursts = rng.random(x.size) < 0.051 * h
            center += bursts * rng.uniform(-1.6, 2.35, x.size)
            width = 2.47 + 0.34 * (h - 1) + 0.17 * np.sin(x / 18) + 0.07 * trial
            width += rng.uniform(-0.33, 0.32, x.size) + rng.exponential(0.13 * h, x.size)
        bands[method, h] = Band(x, y, np.maximum(0, center - width / 2), center + width / 2)
    return bands


@dataclass(frozen=True)
class Rolling:
    x: np.ndarray
    window: int
    hits: np.ndarray
    widths: np.ndarray

    def mean(self, values):
        # Last axis indexes samples. Index each window by its inclusive right edge.
        return np.lib.stride_tricks.sliding_window_view(values, self.window, axis=-1).mean(-1)

    @property
    def times(self):
        return self.x[self.window - 1 :]


def events(x, centers, counts, rng):
    """Place a reproducible number of distinct misses around each event."""
    hit = np.ones(x.size, bool)
    for time, count in zip(centers, counts):
        ids = np.flatnonzero((np.abs(x - time) <= 12) & hit)
        hit[rng.choice(ids, min(count, ids.size), replace=False)] = False
    return hit


def rolling(series):
    """Shape (method, trial, sample). Wind and the six-panel scene share a trial."""
    start, end, w = {
        "Wind": (608, 758, 50),
        "Solar": (1601, 2000, 100),
        "Electric": (2756, 3445, 100),
    }[series]
    x = np.arange(start, end + 1)
    hits = np.empty((4, 3, len(x)), bool)
    widths = np.empty(hits.shape, float)
    for t in range(3):
        rng = np.random.default_rng(SEED + 300 + t)
        off = t - 1
        if series == "Wind":
            bands = wind(t)
            for i, m in enumerate(METHODS[:2]):
                b = bands[m, 1]
                hits[i, t], widths[i, t] = b.hit, b.width
            hits[2, t] = events(x, [621, 692, 707, 747], [3, 2, 3 + off, 1], rng)
            hits[3, t] = events(x, [623, 686, 701, 749], [2, 2, 5 + off, 1], rng)
            widths[2, t] = 9.25 + 0.21 * np.sin(x / 16) + 0.07 * off + rng.normal(0, 0.16, x.size)
            widths[3, t] = 7.07 - (x - 633) * 0.011 + 0.14 * off + rng.normal(0, 0.24, x.size)
        elif series == "Solar":
            solar_centers = [1620, 1657, 1699, 1730, 1786, 1830, 1891, 1942, 1982]
            solar_counts = [
                [3, 4, 1, 7, 1, 2, 4, 6, 4],
                [4, 3, 2, 8, 3, 3, 5, 11, 5],
                [3, 2, 2, 3, 2, 0, 3, 2, 1],
                [3, 4, 3, 5, 2, 4, 4, 10, 6],
            ]
            for i, n in enumerate(solar_counts):
                hits[i, t] = events(
                    x, solar_centers, np.maximum(0, np.array(n) + off * (i > 0)), rng
                )
            widths[0, t] = 46 + 5 * np.cos((x - 1725) / 42) + 2 * off + rng.normal(0, 4, x.size)
            widths[1, t] = 49 + 5 * np.cos((x - 1725) / 48) + 3 * off
            widths[2, t] = (
                46 + 15 * np.exp(-(((x - 1711) / 49) ** 2)) + 0.026 * (x - 1600) + 3 * off
            )
            # Short width pulses remain visible when they enter or exit the moving window.
            widths[2, t] += 9 * np.sin(x / 4) + rng.normal(0, 5, x.size)
            widths[2, t, (x - 1600) % 24 < 3] += 110
            widths[2, t] -= 13
            widths[0, t] += 6 * np.sin(x / 21) + rng.normal(0, 5, x.size)
            widths[3, t] = (
                np.interp(x, [1601, 1710, 1750, 1850, 1910, 2000], [106, 121, 112, 57, 82, 150])
                + 10 * off
            )
        else:
            shared = np.random.default_rng(SEED + 808)
            for i in (0, 1, 2, 3):
                centers = np.arange(2765, 3445, 38)
                density = [0.071, 0.093, 0.057, 0.104][i]
                prob = density + 0.056 * np.cos((centers - 2810 + i * 39) / 48)
                counts = shared.poisson(np.maximum(prob, 0) * 38)
                hits[i, t] = events(x, centers, counts, rng)
            widths[0, t] = (
                0.216 + 0.009 * np.cos(x / 24) + rng.normal(0, 0.02, x.size) + 0.004 * off
            )
            widths[1, t] = 0.365 - 0.00013 * (x - 2800) + 0.02 * np.cos(x / 38)
            widths[2, t] = (
                0.55
                - 0.16 * (np.maximum(x - 3020, 0) / 420) ** 1.45
                + 0.013 * off
                + 0.012 * np.sin(x / 27)
            )
            widths[3, t] = 0.44 + 0.07 * np.exp(-(((x - 3145) / 43) ** 2)) + 0.006 * off
    return Rolling(x, w, hits, widths)
