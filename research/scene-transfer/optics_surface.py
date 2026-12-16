"""Generate two deterministic transfer problems from synthetic signals."""
import json
from pathlib import Path

import numpy as np


def emit(case, **data):
    folder = Path(__file__).parent / case
    folder.mkdir(exist_ok=True)
    path = folder / "data.json"
    path.write_text(json.dumps(dict(synthetic=True, **data), indent=1,
                               default=lambda a: a.round(8).tolist()) + "\n")


def optical():
    u = np.arange(24)
    pattern = .5 * np.cos(2*np.pi*u/8) + .28 * np.sin(2*np.pi*u/4)
    starts = [24, 72, 144]
    x = np.tile(pattern, 8)*np.repeat([.3, .32, .47, .66, .73, .91, .98, 1.1], 24)
    x += np.repeat([-.36, -.33, -.18, 0, .12, .21, .32, .4], 24)
    weights = {k: [] for k in ("raw", "standardized", "conditioned")}
    for s in starts:
        a = x[s:s+24]
        mu, sd = a.mean(), a.std()
        z = (a-mu)/sd
        for k, v in zip(weights, (a, z, (.35+sd)*z + mu)):
            logits = np.outer(v, v) + .22*np.cos(2*np.pi*(u[:, None]-u[None, :])/8)
            b = np.exp(logits-logits.max(1, keepdims=True))
            weights[k].append(b/b.sum(1, keepdims=True))
    emit("window-collapse", x=x, starts=starts, weights=weights)


def surface():
    x = np.arange(480)
    y = .69*np.sin(x/62)+.48*np.cos(x/7)+.12*np.cos(.9*x)
    c = np.arange(192)
    knots = np.linspace(0, 191, 25)
    parts = [np.interp(c, np.linspace(0, 191, 5), [-.74, -.55, .13, .57, .7]),
             np.interp(c, knots, .53*np.cos((288+knots)/7)), .14*np.cos(.88*(288+c))]
    emit("nested-forecast", origin=288, signal=y, contributions=parts,
         pool_widths=[16, 3, 1], knot_counts=[5, 25, 192], blocks=3)


if __name__ == "__main__":
    optical()
    surface()
