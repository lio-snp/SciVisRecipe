import json, math

points = [[x, y] for y in (1, 0, -1) for x in (-1, 0, 1)]


def rotate(x, y):
    a = math.radians(32)
    return [
        round(2.35 * x * math.cos(a) - 1.35 * y * math.sin(a), 4),
        round(2.35 * x * math.sin(a) + 1.35 * y * math.cos(a), 4),
    ]


x = dict(
    synthetic=True,
    coordinates="Cartesian, +y up, common unit",
    fixed=points,
    free=[
        [-2.5, 1.2],
        [-0.9, 2.4],
        [1.7, 0.8],
        [-1.7, -0.35],
        [0.35, -0.1],
        [2.6, 0.55],
        [-1.4, -2.2],
        [0.55, -1.55],
        [2.1, -1.25],
    ],
    rescaled=[[2.6 * x, 1.6 * y] for x, y in points],
    rotated_after_rescaling=[rotate(x, y) for x, y in points],
)
with open("data.json", "w") as out:
    out.write(json.dumps(x, indent=2) + "\n")
