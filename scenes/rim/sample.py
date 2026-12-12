"""One unmodified RGB sample, integer windows and their translation cost."""
from pathlib import Path

import numpy as np
from PIL import Image

from scripts.render import DESIGN, Page, resolve

HERE = Path(__file__).resolve().parent
CENTER = (290, 198)
RADIUS = 20
LIMIT = 12
RAMP = ["#fdf3dc", "#b9e2dc", "#67b2c1", "#387498", "#213862"]
SHIFTS = {"A": (8, 0), "B": (0, 8)}
IDS = {"A": {"color": "anchor", "shape": "circle"},
       "B": {"color": "focal", "shape": "diamond"}}


def photo():
    with Image.open(HERE / "coffee.png") as image:
        return np.asarray(image.convert("RGB"))


def patch(image, dx=0, dy=0):
    x, y = CENTER[0] + dx, CENTER[1] + dy
    r = RADIUS
    if x-r < 0 or y-r < 0 or x+r >= image.shape[1] or y+r >= image.shape[0]:
        raise ValueError("Patch would leave the photograph")
    return image[y-r:y+r+1, x-r:x+r+1]


def field(image):
    origin = patch(image).astype(float)
    offsets = range(-LIMIT, LIMIT + 1)
    return np.array([[np.abs(patch(image, i, j) - origin).mean()
                      for i in offsets] for j in offsets])


def page(height, layout="field_links"):
    spec = resolve(DESIGN, dict(id="rim", profile="motivation", layout=layout),
                   identities=IDS, palette="tide", typography="scientific")
    spec["states"] = {**spec["states"], "probe": dict(face="entity", edge_pt=0.7)}
    return Page(height, spec)
