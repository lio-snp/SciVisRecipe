"""Deterministic one-dimensional quadratics with a common unit step size."""

import csv
from pathlib import Path


def observations():
    for curvature in (0.04, 0.22):
        for name, beta in (("Momentum", 0.75), ("Gradient", 0.0)):
            prev = x = 1.0
            for k in range(13):
                yield (f"Curvature {curvature}", k, name, abs(x), 1, 1, f"h{curvature}-start1-step1-k{k}")
                prev, x = x, x - curvature * x + beta * (x - prev)


if __name__ == "__main__":
    with Path(__file__).with_name("data.csv").open("w", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow("facet x method value d ok pair_id".split())
        writer.writerows(observations())
