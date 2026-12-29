"""Twelve synthetic calibration batches with identical sample moments."""

import numpy as np, json
from pathlib import Path

rng = np.random.default_rng(261229)
n = 144


def cycle(k):
    return np.tile(np.linspace(-1, 1, k), n // k)


def jitter(x, s=0.035):
    return x + rng.normal(scale=s, size=len(x))


u = cycle(n)
t = np.arange(n) * 2 * np.pi / n
z = rng.normal(size=(n, 2))


def centered(x):
    return (x - x.mean()) / x.std(ddof=1)


def cloud(x, y):
    a = centered(x)
    b = centered(y)
    b = centered(b - a * (a @ b) / (a @ a))
    return np.column_stack([a, b]).round(8).tolist()


q = cycle(3)
r = np.repeat(np.arange(3) - 1, 48)
groups = [
    cloud(*z.T),
    cloud(rng.uniform(-1, 1, n), jitter(cycle(6))),
    cloud(jitter(cycle(4)), rng.uniform(-1, 1, n)),
    cloud(u, jitter(u * (-1.0) ** np.arange(n))),
    cloud(np.cos(t) * (1 + 0.38 * np.cos(5 * t)), np.sin(t) * (1 + 0.38 * np.cos(5 * t))),
    cloud(jitter(u), jitter(np.sign(np.sin(2 * np.pi * np.arange(n) * 0.5 + 0.5)), 0.1)),
    cloud(jitter(q, 0.07), jitter(r, 0.07)),
    cloud(jitter(np.cos(t)), jitter(np.sin(t))),
    cloud(
        jitter(np.cos(t) * (1 + 0.35 * (-1.0) ** np.arange(n))),
        jitter(np.sin(t) * (1 + 0.35 * (-1.0) ** np.arange(n))),
    ),
    cloud(u, jitter(u * u, 0.02)),
    cloud(u, jitter(np.sin(2 * np.pi * u))),
    cloud(jitter(cycle(2), 0.1), jitter(u)),
]
for g in groups:
    a = np.asarray(g)
    assert np.allclose(a.mean(axis=0), 0, atol=1e-7) and np.allclose(np.cov(a.T), np.eye(2), atol=1e-7)
Path("data.json").write_text(
    json.dumps(
        dict(synthetic=True, axes=["x", "y"], batches={c: g for c, g in zip("ABCDEFGHIJKL", groups)})
    )
)
