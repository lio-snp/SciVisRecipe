"""Regenerate the paired, synthetic one-minute transit forecasts."""

import csv
import math
import random
from pathlib import Path

SEED = 37
COLUMNS = ("facet", "x", "pair_id", "method", "observed", "lower", "upper", "unit", "horizon")


def transit(t):
    """Smooth toy dip in percent of the out-of-transit flux."""
    edges = math.tanh((t + 32) / 4.5) - math.tanh((t - 32) / 4.5)
    rounding = 0.85 + 0.15 * math.exp(-0.5 * (t / 22) ** 2)
    return 100 - 0.775 * edges * rounding


def edge_weight(t):
    return 1 - math.tanh((abs(t) - 32) / 4.5) ** 2


def forecasts(t):
    # The schedule is known a minute ahead. Both systems share a timing error.
    u = t - 0.8
    center = round(transit(u), 6)
    for method, radius in (("Phase-aware", 0.11 + 0.12 * edge_weight(u)), ("Fixed", 0.09)):
        radius = round(radius, 6)
        yield method, center - radius, center + radius


def generate():
    rng = random.Random(SEED)
    with Path(__file__).with_name("observations.csv").open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(COLUMNS)
        for index, t in enumerate(range(-70, 71)):
            bump = 0.22 * math.exp(-0.5 * ((t - 3) / 3) ** 2)
            noise = rng.gauss(0, 0.052 + 0.020 * edge_weight(t))
            observed = transit(t) + bump + noise
            for method, lower, upper in forecasts(t):
                writer.writerow((
                    "Transit", t, f"T{index:03d}", method, f"{observed:.6f}",
                    f"{lower:.6f}", f"{upper:.6f}", "%", "1 min",
                ))


if __name__ == "__main__":
    generate()
