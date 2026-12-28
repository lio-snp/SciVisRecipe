"""Build the synthetic study inputs offline. No author artwork or training run."""

from pathlib import Path
import json
import numpy as np


def put(data):
    Path("data.json").write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=True) + "\n")


rng = np.random.default_rng(281204)
y, x = np.mgrid[0:1:160j, 0:1:160j]
sky = (0.4 + y[..., None]) * [12, 25, 54]
rgb = sky + rng.normal(0, 1.5, sky.shape)


def paint(m, col):
    rgb[m] = np.broadcast_to(col, rgb.shape)[m]


def box(a, b, c, d):
    return (x > a) & (x < c) & (y > b) & (y < d)


def light(m, col, r=1.0):
    paint(m, np.array(col) * (r + rng.normal(0, 0.034, x.shape))[..., None])


for i in range(20):
    u = i / 20
    light(box(u, rng.uniform(0.50, 0.74), u + 0.05, 0.91), [35, 40, 52])
d = x - 0.36
level = np.sqrt(np.maximum(0, 1 - (d / 0.122) ** 2))


def stone(mask, b):
    light(mask, [218, 157, 86], b)


stone(
    (abs(d) < 0.122) & (y > 0.362 - 0.163 * level) & (y < 0.39),
    (0.49 + 0.46 * level + 0.16 * np.cos(d * 205)),
)
stone(box(0.237, 0.36, 0.483, 0.65), 0.60 + 0.26 * np.cos(d * 150))
for e in [0.362, 0.385, 0.483, 0.502]:
    stone(box(0.22, e, 0.5, e + 0.012), 1.12)
stone(box(0.336, 0.138, 0.384, 0.215), 0.93 + 0.18 * np.cos(d * 237))
stone(box(0.352, 0.065, 0.368, 0.165), 0.98)
stone((d * d + (y - 0.120) ** 2) < 0.017**2, 1.16)
stone(box(0, 0.55, 1, 0.861), 0.72 + 0.13 * np.cos(x * 27))
for row, h in [(13, 0.66), (13, 0.768), (5, 0.404)]:
    for a in np.linspace(0.028, 0.972, row) if row > 5 else np.linspace(0.27, 0.45, row):
        w = 0.014 if row == 5 else 0.021
        mask = (
            (abs(x - a) < w)
            & (y > h - 0.017 * np.sqrt(np.maximum(0, 1 - ((x - a) / w) ** 2)))
            & (y < h + 0.054)
        )
        light(mask, [49, 32, 25])
        if rng.random() < 0.72:
            light(
                mask & (abs(x - a) < w * 0.65) & (y < h + 0.046), [252, 196, 99], rng.uniform(0.7, 1.14)
            )
        stone(box(a - w * 1.3, h + 0.053, a + w * 1.3, h + 0.063), 0.97)
for a in [0.535, 0.56, 0.586, 0.735, 0.85]:
    stone(box(0, a, 1, a + 0.01), 1.0)
for a in np.arange(0.065, 1, 0.0786):
    stone(box(a, 0.603, a + 0.01, 0.845), 0.99)
stone(box(0.22, 0.542, 0.5, 0.86), 0.71 + 0.13 * np.cos(d * 62))
stone((abs(d) < 0.17) & (y > 0.456 + abs(d) * 0.55) & (y < 0.568), 0.79)
for a in [0.244, 0.275, 0.445, 0.476]:
    stone(box(a, 0.57, a + 0.01, 0.857), 1.07)
paint(
    (abs(d) < 0.054) & (y > 0.722 - 0.078 * np.sqrt(np.maximum(0, 1 - (d / 0.054) ** 2))) & (y < 0.86),
    [38, 31, 24],
)
light(y > 0.86, [21, 26, 34], 0.83 + 0.21 * np.cos(x * 22))
Y, X = np.mgrid[0:1:14j, 0:1:14j]


def spot(a, b, w, h):
    return np.exp(-0.5 * ((X - a) ** 2 / w**2 + (Y - b) ** 2 / h**2))


F = np.array(
    [
        spot(0.36, 0.31, 0.086, 0.125),
        spot(0.52, 0.699, 0.33, 0.098),
        spot(0.36, 0.69, 0.108, 0.116),
        spot(0.81, 0.675, 0.10, 0.10),
    ]
).round(6)
W = np.array(
    [
        [0.62, 0.78, 0.28, 0.10],
        [1, 0.068, 0.025, -0.02],
        [0.74, 0.19, 0.66, 0],
        [0.23, 0.28, 0.71, -0.12],
        [0.52, 0.42, 0.23, 0.23],
    ]
)
fields = (W @ F.reshape(4, -1)).reshape(-1, 14, 14)
bias = np.array([0.425, 0.10, -0.46, -0.71, -1.12])
scores = fields.mean(axis=(1, 2)) * 6 + bias
p = np.exp(scores) / np.exp(scores).sum()
put(
    dict(
        status="synthetic illustration and activations",
        seed=281204,
        rgb=np.uint8(rgb.clip(0, 255)).tolist(),
        truth="dome",
        channels=F.tolist(),
        classes=[
            dict(name=n, weights=w.tolist(), bias=b, response=f.round(8).tolist(), probability=q)
            for n, w, b, f, q in zip(
                ["palace", "dome", "church", "gate", "monastery"], W, bias, fields, p
            )
        ],
    )
)
