"""Read the version graph and apply feedback within its stated scope."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / "knowledge" / name).read_text(encoding="utf-8"))


def graph(rows):
    nodes = {}
    for node in rows:
        key = node["ref"]
        if not re.fullmatch(r"[a-z][a-z0-9-]*@[1-9][0-9]*", key) or key in nodes:
            raise ValueError(f"Invalid or duplicate version: {key}")
        nodes[key] = node
    return nodes


NODES = graph(load("lineage.json"))
FEEDBACK = load("feedback.json")
PATTERNS = load("patterns.json")
CURRENT = {s["id"]: s["id"] + "@1" for s in load("recipes.json")}
CURRENT.update({k: f"{k}@{proof['version']}" for k, proof in load("reviews.json")["examples"].items()})


def ancestry(key, nodes=NODES, path=()):
    if key not in nodes:
        raise ValueError(f"Missing version: {key}")
    if key in path:
        raise ValueError(f"Cycle through {key}")
    result = {key}
    for edge in nodes[key]["parents"]:
        if edge["kind"] not in {"revise", "compose", "adapt"}:
            raise ValueError(f"Unknown edge: {edge}")
        result.update(ancestry(edge["ref"], nodes, (*path, key)))
    return result


def metric_key(label):
    """Normalize the whole label for feedback only. Keep every qualifier and unit."""
    terms = re.split(r"[\s_-]+", label.strip().casefold())
    if terms[0] in ("average", "avg", "avg."):
        terms[0] = "mean"
    return terms


def in_scope(scope, task):
    for field, condition in scope.items():
        if isinstance(condition, list):
            if not set(condition) <= set(task.get(field, [])):
                return False
        elif field == "metric" and isinstance(condition, str):
            value = task.get(field)
            if not isinstance(value, str) or metric_key(value) != metric_key(condition):
                return False
        elif task.get(field) != condition:
            return False
    return True


OWNER_SOURCES = {"owner", "owner via task", "owner via audit", "owner via project audit"}


def _active(row):
    """Fail closed when a daily addition has not been reviewed for its intended use."""
    use = row.get("use")
    owner = row.get("author") in OWNER_SOURCES
    decision = row.get("decision")
    scoped = bool(row.get("applies"))
    if not all(row.get(field) for field in ("author", "source", "revision", "targets")):
        return False
    if row.get("adjustment") != 0 or "retired_reason" in row or "replaced_by" in row:
        return False
    if use == "local":
        return (not row["inherit"] and all(target in NODES for target in row["targets"])
                and decision == ("positive partial feedback" if owner else "local repair"))
    if use == "check":
        return not owner and scoped and decision == "conditional guidance"
    if use != "owner" or not owner:
        return False
    if decision == "accepted":
        return scoped and row["author"] == "owner" and not row["inherit"]
    if decision == "reselect":
        return scoped and bool(row.get("encodings"))
    if decision == "unmet preference":
        return True
    return scoped and decision in {"rejected composition", "scoped preference", "conditional guidance",
                                   "rejected treatment", "requested placement"}


def owner_preferences(records=None):
    """Carry current, scoped owner preferences into a new task or a historical replay."""
    rows = FEEDBACK["records"] if records is None else records
    return [row for row in rows if _active(row) and row["use"] == "owner"
            and row["applies"] and row["decision"] != "accepted"]


def feedback_for(key, task, records=None):
    key = CURRENT.get(key, key)
    family = ancestry(key) if key in NODES else {key}
    result = []
    for f in FEEDBACK["records"] if records is None else records:
        if not _active(f):
            continue
        targets = set(f["targets"])
        if not (targets & family if f["inherit"] else key in targets):
            continue
        if not in_scope(f["applies"], task) or (f["exclude"] and in_scope(f["exclude"], task)):
            continue
        # Policy metadata stays in the ledger. Preserve the selection format used by archived replays.
        note = {**f, "via": sorted(targets & family)}
        del note["use"]
        result.append(note)
    return result


def validate():
    seeds = {s["id"] for s in load("recipes.json")}
    proofs = load("reviews.json")["examples"]
    if any(NODES.get(key, {}).get("kind") != ("seed" if k in seeds else "example")
           for k, key in CURRENT.items()):
        raise ValueError("Each active catalog ID needs a version")
    for key, node in NODES.items():
        ancestry(key)
        if node["state"] not in FEEDBACK["states"] or not node["reason"].strip():
            raise ValueError(key)
        if node["kind"] == "proposal":
            if node["state"] != "candidate" or not node["parents"]:
                raise ValueError(f"Proposals need a parent and cannot certify use: {key}")
        elif node["kind"] in {"study", "sketch", "scene"}:
            name, ver = key.split("@")
            if ((node["kind"] != "scene" and name not in load("study_routes.json"))
                    or not (ROOT / node["artifact"]).is_file()):
                raise ValueError(f"Missing study or sketch: {key}")
            if node["kind"] in {"study", "scene"}:
                row = json.loads((ROOT / node["artifact"]).read_text())
                if (row["id"] != name or row["version"] != int(ver) or row["state"] != node["state"]
                        or row["parents"] != [edge["ref"] for edge in node["parents"]]):
                    raise ValueError(f"Study and lineage disagree: {key}")
            elif node["state"] != "candidate" or node["parents"]:
                raise ValueError(f"Unexpected baseline sketch: {key}")
        elif node["kind"] == "example":
            name, version = key.split("@")
            if name not in proofs:
                raise ValueError(f"Unregistered example: {name}")
            if CURRENT[name] != key:
                continue
            recipe = json.loads((ROOT / "examples" / name / "recipe.json").read_text(encoding="utf-8"))
            # Original recipes used bare parent IDs for v1. New links can pin any version.
            expected = [k if "@" in k else f"{k}@1" for k in recipe["parents"]]
            if (recipe["version"] != int(version) or node["state"] != recipe["state"]
                    or [p["ref"] for p in node["parents"]] != expected):
                raise ValueError(f"Recipe and lineage disagree: {key}")
        elif node["kind"] != "seed" or key.split("@")[0] not in seeds:
            raise ValueError(key)
    seen = set()
    for f in FEEDBACK["records"]:
        if f["id"] in seen or not f["targets"] or set(f["targets"]) - NODES.keys() - PATTERNS.keys():
            raise ValueError(f"Invalid feedback target or ID: {f['id']}")
        seen.add(f["id"])
        if not all(f.get(field) for field in ("dimension", "decision", "source", "lesson", "author", "revision")):
            raise ValueError(f["id"])
        if not isinstance(f["inherit"], bool) or f["adjustment"] != 0:
            raise ValueError(f["id"])
        if f.get("use") == "retired":
            if not f.get("retired_reason"):
                raise ValueError(f["id"])
            continue
        if not _active(f):
            raise ValueError(f"Invalid feedback use or authority: {f['id']}")
        if f["decision"] == "accepted" and (
                not f["applies"] or f["author"] != "owner" or f["inherit"]
                or any(t not in NODES or NODES[t]["state"] != "accepted" for t in f["targets"])):
            raise ValueError("An acceptance needs explicit owner scope")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="Versioned recipe, e.g. sensor-pooling@1")
    args = parser.parse_args()
    validate()
    if args.version not in NODES:
        parser.error("Unknown version. See knowledge/lineage.json.")
    print(json.dumps({"history": [NODES[key] for key in sorted(ancestry(args.version))],
                      "unconditional_feedback": feedback_for(args.version, {})}, indent=2))
