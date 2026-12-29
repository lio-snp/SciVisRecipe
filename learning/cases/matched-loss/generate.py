"""Rebuild synthetic teaching inputs, independently of any paper artwork."""

from pathlib import Path
import json
import numpy as np


def forecast():
    rng = np.random.default_rng(291)
    time = np.arange(121)
    target = np.where(time < 50, 1.0, 0.04) + rng.uniform(-0.018, 0.018, len(time))
    ramp = np.maximum(0.04, 1 - 0.0095 * time) + rng.uniform(-0.02, 0.02, len(time))
    delay = np.where(time < 58, 1.0, 0.04) + rng.uniform(-0.04, 0.04, len(time))
    biased = np.where(time < 50, 1.0, 0.04) + rng.uniform(-0.02, 0.02, len(time))
    forecasts = {}
    for key, x in zip("ABC", (ramp, delay, biased)):
        if key == "C":
            x[50:] += 0.3
        # Equalize the L2 lengths while preserving each error direction.
        y = target + (x - target) * np.linalg.norm(delay - target) / np.linalg.norm(x - target)
        forecasts[key] = y.round(8).tolist()
    return dict(seed=291, time=time.tolist(), observed=target.round(8).tolist(), forecasts=forecasts)


if __name__ == "__main__":
    data = dict(status="Synthetic illustration only. No observed performance.", **forecast())
    Path("data.json").write_text(json.dumps(data, indent=1) + "\n")
