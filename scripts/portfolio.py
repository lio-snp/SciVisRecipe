"""Make a paper figure inventory from explicit claims, source locators and gaps."""
import argparse
import json
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .comparison import summary
    from .planning import select
else:
    from comparison import summary
    from planning import select


def check_sequence(paper):
    """Check the author's reading order separately from the eligibility of each view."""
    sequence = paper["sequence"]
    if not isinstance(sequence, list) or not sequence:
        raise ValueError("Supply a nonempty sequence of paper roles")
    known = {entry["id"] for entry in paper["claims"] + paper["existing"]}
    seen, insights = set(), set()
    for item in sequence:
        if not isinstance(item, dict) or not all(
            isinstance(item.get(k), str) and item[k].strip()
            for k in ("id", "insight", "boundary", "joins")
        ):
            raise ValueError("Each paper role needs an id, insight, boundary and joins")
        if item["id"] not in known or item["id"] in seen:
            raise ValueError(f"Unknown or repeated paper role: {item['id']}")
        insight = " ".join(item["insight"].casefold().split())
        if insight in insights:
            raise ValueError("Repeated insight. Consolidate the evidence or specify the new reading.")
        seen.add(item["id"])
        insights.add(insight)


def plan(paper):
    rows = []
    proposed = {}
    identities = dict(paper.get("identity", {}))
    if len({c["id"] for c in paper["claims"]}) != len(paper["claims"]):
        raise ValueError("Duplicate claim ID")
    for claim in paper["claims"]:
        source = paper["sources"][claim["source"]]
        if not source["locator"]:
            raise ValueError(f"Missing evidence locator for {claim['id']}")
        task = {**paper["context"], **claim, "existing": paper["existing"],
                "inputs": source["inputs"], "evidence": source["evidence"]}
        if "comparison" in task:
            for method, color in task["comparison"]["identity"].items():
                if identities.setdefault(method, color) != color:
                    raise ValueError(f"Paper identity conflict for {method}")
        decision = select(task)
        key = (task["gap"], task["source"], task["relation"], tuple(sorted(task["objects"])),
               json.dumps(task.get("comparison"), sort_keys=True))
        if decision["action"] == "propose":
            if key in proposed:
                decision.pop("presentation", None)
                decision.update(action="reuse", existing=[proposed[key]], candidates=[],
                                illustrations=[], reason="Same gap, evidence, relation and objects.")
            else:
                proposed[key] = claim["id"]
        rows.append({"id": claim["id"], "locator": source["locator"], **decision})
    report = {"title": paper["title"], "context": paper.get("description", ""),
              "shared": paper["shared"], "decisions": rows}
    if "sequence" in paper:
        check_sequence(paper)
        report["sequence"] = paper["sequence"]
    return report


def comparison_notes(row):
    """Describe competing plans without treating the first one as the winner."""
    reading = row["task"]["comparison"].get("reading")
    if reading:
        yield f"Reader task — {reading['first']}"
        yield f"Caption — {reading['caption']}"
        yield f"Verify — {reading['verify']}"
    for candidate in row["candidates"]:
        draw = candidate["plan"]
        yield ""
        yield f"**{draw.get('option', draw['mark'])}** · {candidate['id']}"
        yield f"X — {draw['x']}. Y — {draw['y']}. Facets — {draw['facets']}."
        yield f"Reference — {draw['reference']['name']}. {draw['support']}"
        if "allocation" in draw:
            allocation = draw["allocation"]
            yield allocation["binding"]
            if allocation["table"]:
                yield draw["table"]
        else:
            yield draw["graphic"]
            yield draw["table"]
        for check in draw["review_checks"]:
            yield f"- Review — {check}"


def markdown(report):
    lines = [f"# {report['title']} · figure decisions", "",
             report["context"], "Proposed views have no acceptance or transfer rating.",
             "", "## Shared notation", ""]
    lines.extend(f"- {v}" for v in report["shared"].values())
    if "sequence" in report:
        lines.extend(["", "## Reading order", ""])
        for index, role in enumerate(report["sequence"], 1):
            lines.append(f"{index}. **{role['id']}** — {role['insight']} "
                         f"Link — {role['joins']} Limit — {role['boundary']}")
    for row in report["decisions"]:
        task = row["task"]
        lines.extend(["", f"## {row['action'].capitalize()} · {row['id']} · {task['position']}", "",
                      task["claim"], "", f"Reader prior — {task['prior']}",
                      "", f"Gap — {task['gap']}", "", f"Evidence — {row['evidence']}, {row['locator']}.", ""])
        if "comparison_needed" in row:
            lines.append(row["comparison_needed"])
        candidates = row["candidates"]
        compare = False
        if "comparison" in row:
            lines.extend(f"- {message}" for message in summary(row["comparison"]))
            selected = row["comparison"]["selected"]
            compare = row["comparison"]["action"] == "compare"
            if compare and candidates:
                lines.extend(["", *comparison_notes(row)])
            elif candidates:
                chosen = next(c for c in candidates if c["plan"]["mark"] == selected)
                candidates = [chosen, *(c for c in candidates if c is not chosen)]
                draw = chosen["plan"]
                lines.extend(["", f"{draw['graphic']} X — {draw['x']}. Y — {draw['y']}.",
                              f"Facets — {draw['facets']}. Reference — {draw['reference']['name']}.",
                              draw["support"], draw["table"], ""])
        for lesson in row.get("history", []):
            lines.extend([f"History · {task['lineage']} · {lesson['dimension']} — {lesson['lesson']}", ""])
        if row["action"] in ("keep", "reuse"):
            lines.append(f"Refer to {', '.join(row['existing'])}. {row['reason']}")
        elif row["action"] == "defer":
            lines.append(row["reason"])
            for blocked in row["blocked"]:
                lines.append(f"- {blocked['id']} — " + ", ".join(blocked["reasons"] + blocked["missing"]))
        else:
            if "presentation" in row:
                proposal = row["presentation"]
                lines.extend([proposal["entry"], proposal["tension"], proposal["basis"], ""])
                lines.extend(f"- {v['view']} via {v['via']} — {v['expand']}" for v in proposal["views"])
                lines.extend([proposal["scope"], ""])
            if compare:
                continue
            first, *others = candidates
            lines.append(f"**{first['id']}** — {first['focus']}")
            lines.extend(["", f"Read {first['profile']} / {first['layout']} in this order — "
                          + " → ".join(first["reading"]["order"]) + ".", ""])
            if first["id"] in task.get("bindings", {}):
                lines.extend([task["bindings"][first["id"]], ""])
            for item in first["components"]:
                lines.append(f"- {item['source']} · {item['component']} — {item['job']} {item['preserve']}")
            for item in first["omit"]:
                lines.append(f"- Omit {item['component']} — {item['reason']}.")
            for other in others:
                lines.append(f"- Alternative ({other['perspective'].replace('_', ' ')}) — {other['focus']}")
            lines.extend(["", first["avoid"]])
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    report = plan(json.loads(args.manifest.read_text(encoding="utf-8")))
    print(json.dumps(report, indent=2, ensure_ascii=False) if args.json else markdown(report), end="")
