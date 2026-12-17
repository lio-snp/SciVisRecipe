"""Write the invented evaluation run and two interval rules to standard output."""

import csv
import json
from math import exp, sin
from pathlib import Path
import sys

comparison = json.loads(Path(__file__).with_name("brief.json").read_text())["comparison"]
anchors = [p["x"] for p in comparison["landmarks"]["samples"]]
out = csv.writer(sys.stdout, lineterminator="\n")
out.writerow("facet,x,pair_id,method,observed,lower,upper,unit,horizon".split(","))
for t in range(1, 41):
    temperature = 20 + 9 * (1 - exp(-t / 10))
    reference = temperature + 0.19 * sin(1.3 * t) + 0.07 * sin(3 * t)
    distance = min(abs(t - x) for x in anchors)
    center = temperature + 0.014 * (max(0, 11 - t) ** 2 - max(0, t - 28) ** 2)
    for method, radius in [("Constant", 0.50), ("Variable", 0.44 + 0.016 * distance**2)]:
        out.writerow(["Probe 1", t, f"E{t}", method, f"{reference:.3f}",
                      f"{center - radius:.3f}", f"{center + radius:.3f}", "°C", "1 s"])
