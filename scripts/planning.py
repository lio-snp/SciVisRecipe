"""Select visual relationships from a structured brief. No natural-language inference."""
import json
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import bindings, comparison, library
    from .presentation import choose
    from .lineage import NODES, feedback_for
else:
    import bindings, comparison, library
    from presentation import choose
    from lineage import NODES, feedback_for

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / "knowledge" / f"{name}.json").read_text(encoding="utf-8"))


INDEX = read("index")
COMPONENTS = read("components")
PATTERNS = read("patterns")
REVIEWS = read("reviews")
PROOFS = REVIEWS["examples"]
DESIGN = read("design")
VOCAB = INDEX["vocabulary"]
RELATIONS = sorted({r for p in PATTERNS.values() for r in p["relations"]})
INPUTS = sorted(comparison.INPUTS | {i for p in PATTERNS.values() for i in p["requires"]} |
                {i for c in COMPONENTS.values() for i in c["inputs"]})


def tags(pattern):
    return {dim: pattern["admissible_evidence" if dim == "evidence" else dim] for dim in VOCAB}


def parts(pattern, relation):
    return pattern["components"] + pattern.get("when", {}).get(relation, [])


def requirements(pattern, relation):
    return sorted(set(pattern["requires"]).union(*(COMPONENTS[c]["inputs"]
                                                   for c in parts(pattern, relation))))


def coverage():
    """Keep catalog availability distinct from proof of transfer or acceptance."""
    refs = {r["id"] for r in read("references")["records"] if r["publication_view"]}
    result: dict[str, dict] = {}
    for dim in ("perspective", "profile"):
        result[dim] = {}
        for value in VOCAB[dim]:
            patterns = [k for k, p in PATTERNS.items() if value in p[dim]]
            examples = [k for k in PROOFS if value in INDEX["recipes"][k][dim]]
            sources = sorted({COMPONENTS[c].get("reference", "") for k in patterns
                              for c in PATTERNS[k]["components"]} & refs)
            accepted = {k: PROOFS[k]["owner_decision"] for k in examples
                        if PROOFS[k]["state"] == "accepted"}
            transfers = [t for t in REVIEWS["verified_transfers"] if t["pattern"] in patterns]
            level = ("accepted_for_use" if accepted else "verified_transfer" if transfers else
                     "worked_example" if examples else
                     "pattern_with_reference_parts" if sources else "proposal" if patterns else "guidance")
            result[dim][value] = dict(level=level, patterns=patterns, component_sources=sources,
                                      examples=examples, verified_transfers=transfers, accepted=accepted)
    return result


def validate_brief(task):
    if not isinstance(task, dict):
        raise ValueError("Expected a JSON object")
    if "comparison" in task:
        comparison.required(task["comparison"])
    if "lineage" in task and (not isinstance(task["lineage"], str) or task["lineage"] not in NODES):
        raise ValueError("Unknown version in lineage")
    for key in ("claim", "gap", "prior"):
        if not isinstance(task.get(key), str) or not task[key].strip():
            raise ValueError(f"Supply a nonempty {key}")
    for key, choices in {"relation": RELATIONS, "position": VOCAB["position"], "role": VOCAB["role"],
                         "evidence": VOCAB["evidence"], "audience": ["general", "specialist"],
                         "purpose": ["research", "teaching"]}.items():
        if task.get(key) not in choices:
            raise ValueError(f"Choose {key} from {choices}")
    for key, choices in (("objects", VOCAB["object"]), ("inputs", INPUTS)):
        if not isinstance(task.get(key), list) or not all(isinstance(i, str) for i in task[key]):
            raise ValueError(f"Supply a list of {key}")
        unknown = set(task[key]) - set(choices)
        if unknown:
            raise ValueError(f"Unknown {key}: {sorted(unknown)}")
    if not task["objects"]:
        raise ValueError("Identify the focal scientific object")
    for key in ("known", "existing", "additions", "focal_inputs"):
        if not isinstance(task.get(key, []), list):
            raise ValueError(f"Supply a list for {key}")
    if not all(isinstance(s, str) and s.strip() for s in task.get("known", [])):
        raise ValueError("Known details must be strings")
    if not all(i in task["inputs"] for i in task.get("focal_inputs", [])):
        raise ValueError("Focal inputs must be available")
    for view in task.get("existing", []):
        if (not isinstance(view, dict) or not isinstance(view.get("id"), str) or not view["id"].strip()
                or not isinstance(view.get("covers"), list)
                or not all(isinstance(q, str) for q in view["covers"])):
            raise ValueError("Existing views need an id and a list of gap IDs they cover")
    for item in task.get("additions", []):
        if (not isinstance(item, dict) or not isinstance(item.get("component"), str)
                or item["component"] not in COMPONENTS):
            raise ValueError("Unknown supplementary component")
        if not all(isinstance(item.get(k), str) and item[k].strip() for k in ("question", "binding")):
            raise ValueError("An addition needs a separate question and a shared object binding")


def compose(task, pattern, overlap, required):
    """Expose a component only when its inputs and distinct reading job are present."""
    selected = parts(pattern, task["relation"])
    bindings = set(overlap) | set(required)
    plan = [{"component": key, "job": COMPONENTS[key]["purpose"],
             "binding": overlap} for key in selected]
    removed = []
    questions = {task["gap"], *task.get("known", [])}
    for item in task.get("additions", []):
        key, question = item["component"], item["question"]
        missing = sorted(set(COMPONENTS[key]["inputs"]) - set(task["inputs"]))
        if key in selected or question in questions:
            removed.append({"component": key, "reason": "already covered or known"})
        elif missing:
            removed.append({"component": key, "reason": "missing inputs", "missing": missing})
        elif item["binding"] not in bindings:
            removed.append({"component": key, "reason": "no declared shared object"})
        else:
            selected.append(key)
            questions.add(question)
            plan.append({"component": key, "job": question, "binding": [item["binding"]]})
    for entry in plan:
        part = COMPONENTS[entry["component"]]
        entry["source"] = part.get("reference", part.get("example"))
        entry["preserve"] = part["invariant"]
        entry["variants"] = part["variants"]
        entry["output"] = part["output"]
    return plan, removed


def select(task, *, use_feedback=True, diversify=True):
    validate_brief(task)
    result = {"task": task, "status": "planning only", "action": "defer", "candidates": [], "blocked": [],
              "illustrations": [], "evidence": task["evidence"]}
    existing = [view["id"] for view in task.get("existing", []) if task["gap"] in view["covers"]
                and isinstance(view.get("inspection"), str) and view["inspection"].strip()]
    if existing and "comparison" not in task:
        return dict(result, action="keep", reason="Gap already covered.", existing=existing)

    if ("comparison" not in task and "metric" in task["objects"] and
            task["position"] in ("experiment", "analysis", "appendix")):
        result["comparison_needed"] = ("Before choosing marks, translate claim, prior and gap into "
                                       "the readings in docs/body.md. This only proposes a layout.")

    if use_feedback and "lineage" in task:
        result["history"] = feedback_for(task["lineage"], task)
    eligible = []
    for key, pattern in PATTERNS.items():
        if pattern.get("comparison_only") and "comparison" not in task:
            continue
        if task["relation"] not in pattern["relations"]:
            continue
        overlap = sorted(set(pattern["object"]) & set(task["objects"]))
        required = requirements(pattern, task["relation"])
        missing = sorted(set(required) - set(task["inputs"]))
        reasons = []
        if task["evidence"] not in pattern["admissible_evidence"]:
            reasons.append("unsupported evidence type")
        if not overlap:
            reasons.append("no shared scientific object")
        if task["role"] not in pattern["role"]:
            reasons.append("different rhetorical job")
        if missing or reasons:
            result["blocked"].append(dict(id=key, missing=missing, reasons=reasons))
            continue

        feedback = feedback_for(key, task) if use_feedback else []
        focal = set(task.get("focal_inputs", [])) & set(required)
        score = {"objects": 2 * len(overlap), "focal_inputs": 2 * len(focal),
                 "section": int(task["position"] in pattern["position"]),
                 "audience": int(task["audience"] == pattern["audience"]),
                 "feedback": sum(f["adjustment"] for f in feedback)}
        plan, omissions = compose(task, pattern, overlap, required)
        preferred = DESIGN["positions"][task["position"]]["profile"]
        profile = preferred if preferred in pattern["profile"] else pattern["profile"][0]
        layout = pattern["layout"]
        eligible.append(dict(id=key, profile=profile, layout=layout,
                             reading=DESIGN["layouts"][layout], focus=pattern["focus"],
                             perspective=pattern["perspective"][0],
                             fit=dict(relation=task["relation"], role=task["role"], objects=overlap,
                                      focal_inputs=sorted(focal), supported_by=required),
                             score=score, feedback=feedback, components=plan, omit=omissions,
                             avoid=pattern["avoid"]))
    if not eligible and "comparison" not in task:
        return dict(result, reason="No eligible composition. Resolve the listed gaps or narrow the claim.")

    eligible.sort(key=lambda p: (-sum(p["score"].values()), p["id"]))
    # Retain all viable alternatives. Promote distinct ways of reading the relationship.
    if diversify:
        seen = set()
        first: list[dict] = []
        repeat: list[dict] = []
        for entry in eligible:
            (repeat if entry["perspective"] in seen else first).append(entry)
            seen.add(entry["perspective"])
        eligible = first + repeat
    if "comparison" in task:
        eligible, review = comparison.decide(task, eligible, result["blocked"], use_feedback)
        result["comparison"] = review
        if not eligible:
            return dict(result, reason=review["rationale"])
        library.attach_examples(eligible, task)
        if existing and review["action"] == "retain":
            return dict(result, action="keep", reason="Inspected encoding preserves the required readings.",
                        existing=existing)
    result.update(action="propose", candidates=eligible,
                  reason="Ranked by shared objects, focal inputs, section, reader and applicable feedback.",
                  hierarchy={"focal": task["gap"], "compress": task.get("known", []),
                             "context": task["prior"] if task["audience"] == "general" else
                             "Assume the stated prior. Label only what changes."})
    if "comparison" in result:
        result["reason"] = result["comparison"]["rationale"]
        if result["comparison"]["selected"] == "lookup":
            result["action"] = "table"
    for name in sorted({e for entry in eligible for e in PATTERNS[entry["id"]]["illustrations"]}):
        if not set(task["objects"]) & set(INDEX["recipes"][name]["object"]):
            continue
        proof = PROOFS[name]
        lessons = feedback_for(name, task) if use_feedback else []
        accepted = [f["id"] for f in lessons if f["decision"] == "accepted"
                    and f"{name}@{proof['version']}" in f["targets"] and proof["state"] == "accepted"]
        result["illustrations"].append(dict(id=name, source=f"examples/{name}/recipe.json",
                                            accepted_here=accepted,
                                            origin=INDEX["recipes"][name]["evidence"],
                                            state=proof["state"], evidence_for_claim=False,
                                            feedback=[f for f in lessons if f["inherit"]]))
    if "presentation" in task:
        proposal = choose(task, eligible, use_feedback)
        if "samples" in task["presentation"]:
            try:
                view = bindings.bind(task, eligible)
            except ValueError as error:
                proposal["scope"] = f"Withhold the bound drawing. {error}"
            else:
                if view:
                    proposal["views"].append(view)
                    proposal["scope"] = "Synthetic binding only. Verify the rendered relationships at placement."
        result["presentation"] = proposal
    result["illustrations"].sort(key=lambda item: not item["accepted_here"])
    return result
