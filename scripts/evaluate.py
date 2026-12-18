"""Reproduce the catalog probes and matched selector checks without scoring artwork."""
import json
from pathlib import Path

from find import matches
from planning import select

ROOT = Path(__file__).resolve().parents[1] / "evals"

# Captured by running find.py --json in a git archive of 3fd8e74.
BASELINE = [
    (dict(position=["introduction"], role=["expose_failure"]), ["residual-shell", "controlled-contrast"]),
    (dict(object=["time_series"], evidence=["observed_data"]), []),
    (dict(object=["time_series"], evidence=["synthetic"]), ["residual-shell"]),
    (dict(perspective=["causal"]), []),
    (dict(profile=["gallery"]), []),
]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def choices(result, n):
    return ", ".join(c["id"] for c in result["candidates"][:n]) or "—"


def report():
    rows = ["# Retrieval checks", "", "## Exact browse", "",
            "The middle column preserves the first run on an archive of 3fd8e74. "
            "The current column lists alphabetical matches. A match can still lack required inputs.",
            "", "| Filters | 3fd8e74 | Current |", "| --- | --- | --- |"]
    for filters, old in BASELINE:
        query = " ".join(f"--{k} {v[0]}" for k, v in filters.items())
        current = ", ".join(r["id"] for r in matches(filters))
        rows.append(f"| `{query}` | {', '.join(old) or '—'} | {current or '—'} |")
    rows.extend(["", "## New briefs", "",
                 "Each run uses the same manually encoded task and catalog. A shows the first ranked "
                 "pattern. B exposes up to two perspectives with diversification enabled. "
                 "No model calls, rendering or reviewer scores enter either arm. "
                 "Only the action is compared with the [scenario key](challenges.json). "
                 "See the [separate local reading](review.md) for omissions.", "",
                 "| Task | Expected | Returned | A | B |",
                 "| --- | --- | --- | --- | --- |"])
    for case in read("challenges.json"):
        key = case["id"]
        path = f"tasks/{key}.json"
        task = read(path)
        a = select(task, diversify=False)
        b = select(task)
        rows.append(f"| [{key}]({path}) | {case['expected_action']} | {b['action']} "
                    f"| {choices(a, 1)} | {choices(b, 2)} |")
    rows.extend(["", "## Feedback switch", "",
                 "At d893df0 the [familiarity probe](feedback-probe.json) applied a reviewer’s "
                 "two-point penalty to scale-expansion, moving indexed-coupling ahead only in "
                 "the familiar case. This recorded a rule firing, with no evidence of reader benefit. "
                 "The penalty is retired. The current replay below checks that neither row changes "
                 "rank. Scoped owner vetoes for body comparisons are tested separately.", "",
                 "| Operation familiar | Feedback off | Feedback on |", "| --- | --- | --- |"])
    probe = read("feedback-probe.json")
    for label, brief in [("Yes", probe), ("No", {**probe, "known": []})]:
        off = select(brief, use_feedback=False)
        on = select(brief)
        rows.append(f"| {label} | {choices(off, 2)} | {choices(on, 2)} |")
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    print(report(), end="")
