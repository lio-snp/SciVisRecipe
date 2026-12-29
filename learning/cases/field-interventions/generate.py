"""Rebuild synthetic teaching inputs, independently of any paper artwork."""

from pathlib import Path
import json
import numpy as np


def speech():
    rng = np.random.default_rng(293)
    t = np.linspace(0, 1, 384)
    f = np.arange(64.0)[:, None]
    base = rng.normal(0, 0.18, (64, len(t))) + 0.1 * np.cos(t * 160)
    for i, (pos, width) in enumerate(
        zip(
            [0.11, 0.205, 0.31, 0.46, 0.54, 0.68, 0.78, 0.87],
            [0.055, 0.023, 0.065, 0.037, 0.04, 0.042, 0.033, 0.052],
        )
    ):
        pitch = (3 + i % 3) * (0.99 + 0.09 * np.sin(t * 36 + i))
        signal = sum(
            np.exp(-(((f - h * pitch) / (0.88 + 0.12 * h)) ** 2)) * np.exp(-h / 9) for h in range(1, 16)
        )
        formant = np.exp(-(((f - 17 - 5 * np.sin(24 * t)) / 6) ** 2)) + 0.6 * np.exp(
            -(((f - 43 + i) / 9) ** 2)
        )
        base += (2.0 * signal + formant) * np.exp(-(((t - pos) / width) ** 2))
        base += rng.uniform(0.2, 0.8) * np.exp(-(((t - pos + width) / 0.009) ** 2)) * f / 40
    base = (base - base.mean()) / base.std()
    warp = np.interp(t, [0, 0.62, 1], [0, 0.46, 1])
    return dict(
        seed=293,
        base=base.round(5).tolist(),
        warp_read=warp.tolist(),
        time_mask=[149, 199],
        band_mask=[23, 34],
    )


if __name__ == "__main__":
    data = dict(status="Synthetic illustration only. No observed performance.", **speech())
    Path("data.json").write_text(json.dumps(data, indent=1) + "\n")
