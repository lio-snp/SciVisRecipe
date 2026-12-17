"""Synthetic regression visual exercise, with no estimated parameters."""
from pathlib import Path
import json
import numpy as np

rng = np.random.default_rng(1831)
x = np.linspace(-6, 6, 241)
train = np.sort(np.r_[rng.uniform(-4, 4, 18), -3.88, 3.91])
y = train**3 + rng.normal(0, 3, len(train))
# Interior fits and tail widths are constructed piecewise, in response units.
knots = [-6, -4, -3.45, -2.9, -2, -1, 0, 1, 2, 3, 3.9, 4.5, 5, 6]
anchors = {
    "MSE-5": ([-132,-65,-41,-22,-7,-1,2,-3,7,26,57,96,128,189],
              [4,2.2,1.8,2,3,2.5,2,1.6,1.8,2,3,6,8,16]),
    "NLL-1": ([-130,-62,-40,-23,-10,-3,1,-6,8,23,48,69,106,180],
              [15,11,9,8,6,5,3.5,6,12,15,21,41,43,40]),
    "NLL-AT-1": ([-130,-62,-40,-21,-9,-2,1,-4,9,25,49,76,108,195],
                 [15,14,12,10,8,6,5,7,10,13,19,19,20,17]),
    "NLL-AT-5": ([-153,-63,-39,-23,-7,-1,0,-2,7,25,57,88,119,182],
                 [156,11,8,7,6,5,7,8,9,11,22,48,87,172])
}
# The last two tails use a smooth growth of spread.
def profile(values, smooth):
    z = np.interp(x, knots, values)
    if smooth:
        for lo, hi in [(-6,-4),(4.5,6)]:
            sel = (x >= lo) & (x <= hi)
            u = (x[sel] - lo)/(hi-lo)
            z[sel] = z[sel][0] + (z[sel][-1]-z[sel][0])*(1-(1-u)**1.42 if lo<0 else u**1.2)
    return z.round(5).tolist()

data = dict(status="Synthetic teaching example. No models were trained or evaluated.",
            seed=1831, x=x.round(4).tolist(), truth=(x**3).round(6).tolist(),
            train_x=train.round(6).tolist(), train_y=y.round(6).tolist(),
            methods={k: dict(mean=profile(mu,False),
                             sd=(np.array(profile(half,k=="NLL-AT-5"))/3).round(6).tolist())
                     for k,(mu,half) in anchors.items()})
Path('data.json').write_text(json.dumps(data, separators=(',', ':'))+'\n')
