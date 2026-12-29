"""Analytical phase-contrast surrogate with synthetic trajectories. No real micrographs."""

from pathlib import Path
import numpy as np, json

rng = np.random.default_rng(976)
H, W = 100, 160
Y, X = np.indices((H, W))
s = np.arange(25) / 24
times = [0, 4, 8, 12, 16, 20, 24]
cases = []
for i, tag in enumerate(["Drift", "Edge", "Crossing"]):
    tx, ty = [
        (25 + 99 * s, 35 + 18 * s + 19 * np.sin(1.8 * np.pi * s)),
        (29 + 88 * s, 31 - 46 * np.sin(s * np.pi) + 39 * s**3),
        (19 + 109 * s, 70 - 38 * s + 6 * np.sin(3 * s * np.pi)),
    ][i]
    ref = np.stack([tx, ty], axis=-1)

    def frame(t):
        x, y = ref[t]
        r = np.hypot(X - x, Y - y)
        img = 169 + 9 * np.sin(X / 27 + Y / 45) + rng.normal(0, 5, X.shape)
        for xx, yy, a in [
            (10, 12, 14),
            (149, 92, 22),
            (94, 4, 14),
            (50, 96, 13),
            (136, 52, 7),
            (16, 60, 5),
            (82, 78, 4),
        ]:
            d = np.hypot(X - xx, Y - yy)
            img += 8 * np.cos(d / 2) * np.exp(-d * d / 650) - 29 * np.exp(-(((d - a) / 2) ** 2))
        img += (
            -45 * np.exp(-(((r - 11) / 1.45) ** 2))
            + 34 * np.exp(-(((r - 13) / 1.5) ** 2))
            - 36 * np.exp(-((r / 8) ** 2))
            - 87 * np.exp(-((r / 3.3) ** 2))
        )
        for angle in np.arange(8) * np.pi / 4 + t * 0.04:
            img -= 24 * np.exp(-((X - x - 7 * np.cos(angle)) ** 2 + (Y - y - 7 * np.sin(angle)) ** 2) / 3)
        if i == 2:
            mask = np.abs(X - 0.29 * (Y - 50) - 73) < 15
            img[mask] = 72 + np.sin(Y[mask] / 5) * 4 + rng.normal(0, 3, mask.sum())
        return np.clip(img, 0, 255).round().astype(int).tolist()

    valid = [t for t in times if i == 0 or t not in ((8, 12, 16) if i == 1 else (12,))]
    anchors = {str(t): ref[t].round(3).tolist() for t in valid}
    pred = {}
    a = np.clip((s - 0.33) * 2.4, 0, 1)
    for j, name in enumerate(["R", "S", "T"]):
        v = ref.copy()
        v[1:] += rng.normal(0, 1.1, (24, 2))
        dx, dy = [
            [(0, 0), (-15, 23), (2, 6)],
            [(15, -40), (-3, 1), (-32, -32)],
            [(8, 22), (-43, 14), (1, -2)],
        ][i][j]
        v += np.stack([a * dx, a * dy], axis=-1)
        if i == 1 and j != 1:
            v[8:, 1] = np.maximum(v[8:, 1], 4)
        pred[name] = v.round(3).tolist()
    cases.append(dict(id=tag, images={str(t): frame(t) for t in [0, 12, 24]}, anchors=anchors, tracks=pred))
Path("data.json").write_text(
    json.dumps(dict(synthetic=True, unit="pixels", height=H, width=W, films=cases))
)
