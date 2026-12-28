"""Build the synthetic study inputs offline. No author artwork or training run."""

from pathlib import Path
import json
import numpy as np


def put(data):
    Path("data.json").write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=True) + "\n")


C = np.array([[0.23, 0.46], [0.72, 0.74], [0.69, 0.23]])
offsets = np.array([[-0.13, 0.06], [0.02, 0.15], [0.10, 0.03], [-0.06, -0.11], [0.07, -0.13]])
s = [
    np.round(c + offsets @ np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]]), 4).tolist()
    for c, t in zip(C, [0, 0.78, 1.7])
]
put(
    dict(
        status="synthetic",
        supports=s,
        descriptors=C[:, ::-1].tolist(),
        query=[0.53, 0.54],
        classes=[1, 2, 3],
    )
)
