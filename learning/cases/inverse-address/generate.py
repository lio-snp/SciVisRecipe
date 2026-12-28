"""Build the synthetic study inputs offline. No author artwork or training run."""

from pathlib import Path
import json
import numpy as np


def put(data):
    Path("data.json").write_text(json.dumps(data, separators=(",", ":"), ensure_ascii=True) + "\n")


n = 51
y, x = np.mgrid[1 : -1 : complex(n), -1 : 1 : complex(n)]


def bell(x, y, x0, y0, w, h):
    return np.exp(-(((x - x0) / w) ** 2) - ((y - y0) / h) ** 2)


def object(x, y):
    return np.maximum.reduce(
        [bell(x, y, -0.18, yy, 0.065, 0.095) for yy in np.linspace(-0.5, 0.48, 32)]
        + [bell(x, y, xx, 0.47, 0.07, 0.084) for xx in np.linspace(-0.18, 0.31, 20)]
        + [bell(x, y, xx, 0.02, 0.075, 0.068) for xx in np.linspace(-0.18, 0.19, 15)]
    )


theta = np.array([[0.62, -0.35, 0.23], [0.35, 0.62, -0.18]])
xy = np.linalg.inv(theta[:, :2]) @ np.vstack([x.ravel() - 0.23, y.ravel() + 0.18])
U = object(*xy).reshape(n, n)
from scipy.ndimage import map_coordinates

gx, gy = (theta @ np.array([x, y, 0 * x + 1]).reshape(3, -1)).reshape(2, n, n)
V = map_coordinates(U, [(1 - gy) * 25, (gx + 1) * 25], order=1, mode="grid-constant", cval=0.0)
put(
    dict(
        status="synthetic example, illustrative predicted transform",
        theta=theta.tolist(),
        U=U.round(5).tolist(),
        V=V.round(5).tolist(),
        gx=gx.round(5).tolist(),
        gy=gy.round(5).tolist(),
    )
)
