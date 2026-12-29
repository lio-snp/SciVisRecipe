"""Generate synthetic shape/texture conflicts with changing response support."""

from pathlib import Path
import json, numpy as np

rng = np.random.default_rng(7061)
names = "Kite Bell Star Ring Arrow Tree Leaf Cloud Moon Heart Fish Lamp".split()
base = [27, 15, 18, 33, 21, 14, 31, 9, 15, 11, 13, 6]
shift = [19, 30, 2, -4, 32, 0, 23, 34, -2, 24, 29, 32]
records = []
for i, name in enumerate(names):
    signals = [
        91 - i * 5,
        base[i] + int(rng.integers(-8, 10)),
        base[i] + int(rng.integers(-4, 5)),
        base[i],
        base[i] + shift[i],
    ]
    row = {}
    for key, r in zip(["Panel", "Small", "Wide", "Base", "Revised"], signals):
        kept = int(rng.choice([100, 200, 300, 400]))
        shape = round(kept * r / 100)
        row[key] = dict(shape=shape, texture=kept - shape, other=500 - kept)
    records.append(dict(category=name, counts=row))
rng.shuffle(records)
Path("data.json").write_text(json.dumps(dict(synthetic=True, trials=500, records=records), indent=2))
