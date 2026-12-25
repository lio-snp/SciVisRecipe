import math, json

m = 2 * math.sin(math.radians(22.5)) * math.sin(math.radians(10))
x = dict(
    synthetic=True,
    unit_prototypes_degrees={"1": 45, "2": 0},
    cosine_margin=m,
    points_degrees={
        "1": [26, 29, 31, 34, 37, 39, 42, 44, 46, 49, 51, 54],
        "2": [-6, -4, -2, 0, 2, 4, 5, 8, 10, 13, 16, 19],
    },
    score_rule="cosine only, distances from origin convey no quantity",
)
with open("data.json", "w") as out:
    out.write(json.dumps(x, indent=2) + "\n")
