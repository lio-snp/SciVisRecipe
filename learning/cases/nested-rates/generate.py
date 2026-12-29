"""Rebuild synthetic teaching inputs, independently of any paper artwork."""

from pathlib import Path
import json


def answers():
    # Hand-authored nested counts per 100 assessments. Whiskers are illustrative.
    total = [
        [31, 35, 28, 34, 51, 42, 38, 44, 39, 28, 45, 37],
        [38, 55, 44, 39, 68, 77, 42, 78, 92, 36, 64, 66],
    ]
    both = [
        [19, 24, 20, 21, 26, 24, 25, 32, 30, 18, 33, 29],
        [21, 26, 22, 22, 28, 26, 25, 29, 26, 24, 32, 28],
    ]
    rows = [
        dict(
            prompt=prompt,
            model=name,
            capacity=size,
            n=100,
            true=total[j][i],
            true_helpful=both[j][i],
            half_true=round(1.6 + (total[j][i] % 7) * 0.38, 2),
            half_both=round(1.7 + (both[j][i] % 5) * 0.45, 2),
        )
        for j, prompt in enumerate(["QA", "With abstention instruction"])
        for i, (name, size) in enumerate(
            (n, s) for n in ["Base", "Tuned", "Policy", "Mixed"] for s in ["S", "M", "L"]
        )
    ]
    return dict(seed=None, rows=rows)


if __name__ == "__main__":
    data = dict(status="Synthetic illustration only. No observed performance.", **answers())
    Path("data.json").write_text(json.dumps(data, indent=1) + "\n")
