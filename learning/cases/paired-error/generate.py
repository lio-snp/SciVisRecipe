"""Build the synthetic study inputs offline. No author artwork or training run."""

from pathlib import Path
import json
import numpy as np


def put(data):
    Path("data.json").write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=True) + "\n")


rng = np.random.default_rng(2812)
epoch = np.unique(np.round(np.geomspace(1, 4000, 520))).astype(int)
traces = []
for s, (tag, base, tail) in enumerate(
    [("Residual / 10", 0.35, 0.067), ("Residual / 100", 0.73, 0.305), ("Shallow / 10", 0.41, 0.083)]
):
    z = np.log10(epoch)
    for r, noise in enumerate([0, 10, 20]):
        y0 = [0.36, 0.76, 0.45][s] + [0.074, 0.032, 0.075][s] * r
        nkr = np.array([0, 0.3, 0.6, 1.0, 1.4, 1.8, 2.3, 3.1, 3.61])
        train = np.interp(
            z,
            nkr,
            [
                y0,
                y0 * 0.86,
                y0 * 0.73,
                y0 * 0.51,
                y0 * (0.27 + 0.048 * r),
                0.032 + 0.014 * r,
                0.004,
                0.0003,
                0,
            ],
        )
        lo = tail + r * [0.065, 0.085, 0.053][s]
        test = (
            lo
            + (base + 0.012 * r - lo) * np.exp(-0.72 * z**1.4)
            + ([0.0, 0.034, 0.072][r]) * np.exp(-(((z - 1.89) / 0.34) ** 2))
            - (0.017 * r) * np.exp(-(((z - 1.29) / 0.31) ** 2))
        )
        test += rng.normal(0, [0.004, 0.005, 0.005][s], len(z)) * (
            0.22 + (1 + r * 0.40) * np.exp(-(((z - 1.9) / 0.65) ** 2))
        )
        traces.append(
            dict(
                setting=tag,
                corruption_pct=noise,
                train=train.round(5).tolist(),
                test=test.round(5).tolist(),
            )
        )
put(dict(status="synthetic curves", seed=2812, epochs=epoch.tolist(), runs=traces))
