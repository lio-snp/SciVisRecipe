"""Deterministic synthetic terrain and moving red sail. Write data.json beside the caller."""

import json
import numpy as np
from PIL import Image, ImageDraw

h, w = 16, 24
y, x = np.mgrid[:128, :192]


def frame(t):
    wave = 6 * np.sin(x * 0.21 + y * 1.51) + 3 * np.sin(x * 0.73 - y * 1.55) + 4 * np.cos(x / 15 + y / 8)
    img = (
        np.array([59 + y * 0.13 + wave, 129 + y * 0.25 + wave, 148 + y * 0.36 + wave])
        .clip(0, 255)
        .astype("uint8")
    )
    f = Image.fromarray(img.transpose(1, 2, 0))
    d = ImageDraw.Draw(f)
    d.polygon([(0, 0), (192, 0), (192, 19), (130, 12), (99, 20), (45, 6), (0, 23)], (46, 80, 81))
    a, b = 68 + 40 * t, 68 - 8 * t
    d.polygon([(a - 27, b + 12), (a + 24, b + 12), (a + 12, b + 20), (a - 19, b + 20)], (45, 44, 42))
    d.line((a - 3, b + 12, a - 3, b - 32), fill="black", width=2)
    d.polygon([(a, b - 30), (a + 19, b + 8), (a, b + 8)], (246, 102, 57))
    d.polygon([(a - 6, b - 26), (a - 22, b + 8), (a - 6, b + 8)], (255, 248, 226))
    return np.array(f).tolist()


i, j = np.mgrid[:h, :w]


def features(t):
    a, b = j - (8 + 5 * t), i - (8 - t)
    return np.stack(
        [np.exp(-0.5 * (a * a + b * b) / 2), np.cos(0.5 * a + 0.22 * b) * 0.36, np.sin(0.8 * b) * 0.31], -1
    )


c = np.einsum("ijd,kld->ijkl", features(0), features(1))
levels = {s: c.reshape(h, w, h // s, s, w // s, s).mean((3, 5))[8, 8].round(7).tolist() for s in (1, 2, 4, 8)}
with open("data.json", "w") as f:
    json.dump(
        dict(
            scope="Synthetic analytic descriptors, no trained model",
            H=h,
            W=w,
            site=[8, 8],
            I1=frame(0),
            I2=frame(1),
            response=levels,
        ),
        f,
        separators=(",", ":"),
    )
