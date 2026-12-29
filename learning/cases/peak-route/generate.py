"""Rebuild synthetic teaching inputs, independently of any paper artwork."""

from pathlib import Path
import json
import numpy as np


def text():
    rng = np.random.default_rng(292)
    words = "a slow start but a wonderfully warm ending".split()
    frozen = rng.standard_normal((len(words), 6))
    tuned = frozen + rng.normal(0, 0.3, frozen.shape)
    filters = []
    for window in (2, 2, 3, 3):
        w = rng.normal(0, 0.15, (window, 6))
        response = np.array(
            [
                max(0.0, np.sum(w * (frozen + tuned)[i : i + window]) + 0.1)
                for i in range(len(words) - window + 1)
            ]
        )
        filters.append(
            dict(
                width=window,
                kernel=w.tolist(),
                bias=0.1,
                response=response.tolist(),
                start=int(response.argmax()),
                peak=float(response.max()),
            )
        )
    head = np.array([[-0.16, 0.28, 0.24, 0.12], [0.1, -0.13, -0.21, 0.21]])
    logits = head @ [f["peak"] for f in filters]
    return dict(
        seed=292,
        tokens=words,
        frozen=frozen.tolist(),
        tuned=tuned.tolist(),
        filters=filters,
        head=head.tolist(),
        labels=["positive", "negative"],
        probabilities=(np.exp(logits) / sum(np.exp(logits))).tolist(),
    )


if __name__ == "__main__":
    data = dict(status="Synthetic illustration only. No observed performance.", **text())
    Path("data.json").write_text(json.dumps(data, indent=1) + "\n")
