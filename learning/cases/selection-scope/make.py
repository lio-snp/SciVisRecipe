"""Construct illustrative survival counts with a hard certification limit.
No observations from a publication. Only run for the study CSV.
"""

import csv
from pathlib import Path
import numpy as np


def write(path):
    rng = np.random.default_rng(151226)
    # (fraction certified at zero, fraction just below the limit, drop rate)
    # within each scale the reference has one fixed configuration. The
    # second family can switch from a short-range to a long-range specialist.
    inputs = [
        ("B", 0.25, "fixed", 0.65, 0.29, 0.56),
        ("B", 0.5, "fixed", 0.58, 0.14, 0.57),
        ("B", 1.0, "fixed", 0.42, 0.035, 0.51),
        ("A", 0.25, "fixed", 0.615, 0.45, 0.32),
        ("A", 0.5, "fixed", 0.525, 0.272, 0.32),
        ("A", 1.0, "fixed", 0.405, 0.105, 0.29),
        ("A", 0.25, "alt", 0.668, 0.405, 0.58),
        ("A", 0.5, "alt", 0.598, 0.302, 0.39),
        ("A", 1.0, "alt", 0.457, 0.125, 0.32),
    ]
    with Path(path).open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(
            ["method", "scale", "configuration", "radius", "certified_correct", "total", "evidence"]
        )
        for method, scale, config, start, end, rate in inputs:
            cap = 3.82 * scale
            # 500 trials. Some never succeed, others last up to the hard cap.
            trials = round((start - end) * 500)
            r = -np.log1p(-rng.random(trials) * (1 - np.exp(-rate * cap))) / rate
            limits = np.r_[r, np.full(round(start * 500) - trials, cap)]
            for i in range(401):
                out.writerow(
                    [
                        method,
                        f"{scale:.2f}",
                        config,
                        f"{i/100:.2f}",
                        int((limits >= i / 100).sum()),
                        500,
                        "synthetic",
                    ]
                )


if __name__ == "__main__":
    write(Path(__file__).parent / "blind" / "packet" / "synthetic.csv")
