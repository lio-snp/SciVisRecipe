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
    return {"title": paper["title"], "context": paper.get("description", ""),
            "shared": paper["shared"], "decisions": rows}


def markdown(report):
    lines = [f"# {report['title']} · figure decisions", "",
             report["context"], "Proposed views have no acceptance or transfer rating.",
             "", "## Shared notation", ""]
    lines.extend(f"- {v}" for v in report["shared"].values())
    for row in report["decisions"]:
        task = row["task"]
        lines.extend(["", f"## {row['action'].capitalize()} · {row['id']} · {task['position']}", "",
                      task["claim"], "", f"Reader prior — {task['prior']}",
                      "", f"Gap — {task['gap']}", "", f"Evidence — {row['evidence']}, {row['locator']}.", ""])
        if "comparison_needed" in row:
            lines.append(row["comparison_needed"])
        if "comparison" in row:
            lines.extend(f"- {message}" for message in summary(row["comparison"]))
            if row["candidates"]:
                draw = row["candidates"][0]["plan"]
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
            first, *others = row["candidates"]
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
