import json, math

x = {
    "synthetic": True,
    "time": list(range(13)),
    "edges": [[1, 2], [3, 1], [3, 6], [4, 5], [4, 6], [7, 6], [7, 8], [8, 9]],
    "signals": {},
}
for i in range(1, 10):
    x["signals"][i] = [
        round(
            0.62 * math.sin(0.34 * t * (i % 4 + 1) + i)
            + 0.32 * math.cos(t * 1.8 + i * 0.6),
            3,
        )
        for t in x["time"]
    ]
with open("data.json", "w") as out:
    out.write(json.dumps(x, indent=2) + "\n")
