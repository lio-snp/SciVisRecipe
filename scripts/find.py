"""Browse exact tags, inspect references, or select compositions for an evidence brief."""
import argparse
import json
from pathlib import Path

from lineage import feedback_for
import library
import comparison
import discovery
import reuse
from planning import (COMPONENTS, INDEX, INPUTS, PATTERNS, PROOFS, RELATIONS, VOCAB, coverage,
                      read, requirements, select, tags)


def matches(filters):
    """Exact intersection for browsing. No rank is implied by alphabetical order."""
    catalog = dict(INDEX["recipes"])
    catalog.update({key: tags(p) for key, p in PATTERNS.items()})
    context = {k: v[0] for k, v in filters.items() if len(v) == 1}
    context["objects"] = filters.get("object", [])
    for key, dimensions in sorted(catalog.items()):
        if not all(set(values) <= set(dimensions[k]) for k, values in filters.items()):
            continue
        pattern = PATTERNS.get(key)
        row = dict(id=key, tags=dimensions, feedback=feedback_for(key, context))
        if pattern:
            row.update(kind="pattern", source="knowledge/patterns.json", focus=pattern["focus"],
                       requires={r: requirements(pattern, r) for r in pattern["relations"]},
                       evidence_meaning="admissible", components=pattern["components"])
        elif key in PROOFS:
            row.update(kind="illustration", source=f"examples/{key}/recipe.json",
                       evidence_meaning="origin", state=PROOFS[key]["state"])
        else:
            row.update(kind="seed", source="knowledge/recipes.json", evidence_meaning="admissible")
        yield row


def print_task(result):
    print(result["action"].upper(), result["reason"])
    print(result["task"]["claim"])
    print("  First drawing", result["drawing_policy"]["command"], result["drawing_policy"]["scope"])
    print("  Evidence", result["evidence"], "·", result["status"])
    if "comparison_needed" in result:
        print(" ", result["comparison_needed"])
    if "comparison" in result:
        for msg in comparison.summary(result["comparison"]):
            print(" ", msg)
        for candidate in result["candidates"]:
            print(json.dumps(candidate["plan"], indent=2, ensure_ascii=False))
    if "hierarchy" in result:
        print("  Focus", result["hierarchy"]["focal"])
        print("  Context", result["hierarchy"]["context"])
        if result["hierarchy"]["compress"]:
            print("  Compress", ", ".join(result["hierarchy"]["compress"]))
    if "presentation" in result:
        proposal = result["presentation"]
        print("  Entry", proposal["entry"])
        print("  Tension", proposal["tension"], proposal["basis"])
        print("  Lettering", proposal["lettering"])
        for item in proposal["views"]:
            print("  View", item["view"], "via", item["via"], item["expand"])
            print("   ", item["example"] or "Relation only", "from", *item["references"])
            print("   ", item.get("reuse", {}))
            print("   ", " → ".join(k + " " + ", ".join(v) for k, v in item["layers"].items()))
            print("   ", item["loss"], *item["checks"])
        print(" ", proposal["scope"])
    for lesson in result.get("history", []):
        print("  History", lesson["lesson"])
    for key in result.get("existing", []):
        print("  Reuse", key)
    for c in result["candidates"]:
        fit = c["fit"]
        print(f"\n{c['id']} ({c['perspective']})  {c['focus']}")
        print("  Fits", fit["relation"], "via", ", ".join(fit["objects"]), "using",
              ", ".join(fit["supported_by"]))
        print("  Read", c["profile"], "/", c["layout"], " → ".join(c["reading"]["order"]))
        print("  Check", c["reading"]["gate"])
        guide = c["visual_guidance"]
        print("  Inspect", guide["composition"], "· related devices", *guide["related_micro"])
        if "application" in guide:
            print("  Application", guide["application"]["source"], guide["application"]["condition"])
        if guide["proposed_recipes"]:
            print("  Proposed L5 adaptations", *guide["proposed_recipes"])
        for study in guide.get("studies", []):
            print("  Placed example", study["version"], "via", *study["objects"], "using", *study["inputs"])
            print("   ", study["lesson"], study["location"])
            print("   ", study["condition"], study["inspection"], study["figure"])
            if "example" in study:
                print("    Applied", study["example"], "· check", study["check"])
        for part in c["components"]:
            print(f"  {part['component']} [{part['source']}]  {part['job']}  {part['preserve']}")
        for item in c["omit"]:
            print("  Omit", item["component"], item["reason"], *item.get("missing", []))
        for f in c["feedback"]:
            print("  Feedback", f["lesson"])
        print("  Limit", c["avoid"])
    for row in result["blocked"]:
        detail = ["missing", *row["missing"]] if row["missing"] else []
        print("Withheld", row["id"], *row["reasons"], *detail)
    for ex in result["illustrations"]:
        print("Illustration only", ex["source"], *ex["origin"], ex["state"],
              "in-scope acceptance" if ex["accepted_here"] else "no in-scope acceptance")
        for item in ex["feedback"]:
            print(" ", item["lesson"])


def print_precedent(row):
    print(row["id"], row["locator"], row["url"])
    print(" ", row["relationship"])
    print(" ", row["inspection"], row["image"], row.get("reuse", {}))
    print(" ", row["limit"])
    for item in row["applications"]:
        print(" ", item["version"], "→", item["mark"], item["condition"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--layer", choices=["L1", *library.LAYERS, "atlas", "studies", "papers"])
    parser.add_argument("--query", help="Start agent-led precedent discovery or search a specified layer")
    parser.add_argument("--lexical", action="store_true", help="Replay the old concept-group search")
    parser.add_argument("--inspect", action="append", default=[], metavar="CASE",
                        help="Open a precedent selected by the agent. Repeat to compare cases.")
    parser.add_argument("--discover", action="store_true", help="Also browse precedents for a structured task")
    parser.add_argument("--source-notes", action="store_true", help="Explore paper observations instead of local renders")
    mode.add_argument("--list", action="store_true")
    mode.add_argument("--reference", metavar="TEXT")
    mode.add_argument("--coverage", action="store_true")
    mode.add_argument("--task", type=Path, help="structured JSON brief, separate from tag browsing")
    parser.add_argument("--json", action="store_true")
    for dim in VOCAB:
        parser.add_argument(f"--{dim}", action="append", default=[], metavar="TAG")
    args = parser.parse_args()
    if args.lexical and (args.query is None or args.layer or args.inspect or args.discover or args.source_notes):
        parser.error("Use --lexical with a standalone --query")
    if args.discover and not args.task:
        parser.error("Use --discover with --task")
    if (args.inspect or args.source_notes) and (args.layer or (not args.task and args.query is None)):
        parser.error("Use --inspect and --source-notes with --query or --task")
    if args.layer:
        if any(getattr(args, dim) for dim in VOCAB if dim not in ("role", "perspective")):
            parser.error("Layer mode supports --query, --role and --perspective")
        if len(args.role) > 1 or len(args.perspective) > 1:
            parser.error("Choose one role and one perspective per layer query")
        if (args.role or args.perspective) and args.layer not in ("L4", "L5", "studies"):
            parser.error("Role and perspective coordinates apply to L4, L5 and studies")
        rows = list(library.search(args.layer, args.query or "",
                                  next(iter(args.role), None), next(iter(args.perspective), None)))
        if args.json:
            print(json.dumps(rows, indent=2, ensure_ascii=False))
        else:
            for row in rows:
                print(row["id"], row.get("status", row.get("state", row.get("evidence"))),
                      row.get("image", row.get("locator")), row["reuse"]["use"])
                print(" ", row.get("purpose") or row.get("use") or row.get("relationship") or row.get("claim"))
                print(" ", row.get("combine") or row.get("transfer") or row.get("lesson") or row.get("math", ""))
                print(" ", row.get("avoid") or row.get("limit", ""))
                for match in row.get("precedents", []):
                    print_precedent(match)
                if args.layer == "studies":
                    print(" ", row["location"], row["inspection"], row["source"])
                if "baseline_review" in row:
                    print(" ", row["baseline_review"]["status"], row["baseline_review"]["gap"])
                if "placed_variant" in row:
                    print(" ", row["placed_variant"])
                for study in row.get("applications", {}).values():
                    print(" ", study["lesson"], study["location"], study["inspection"])
        return
    if args.query is not None:
        if (args.reference is not None or args.list or args.coverage or args.task
                or any(getattr(args, dim) for dim in VOCAB)):
            parser.error("Use relationship search separately from tasks, tags and other modes.")
        if not args.lexical:
            try:
                result = discovery.browse(args.query, args.inspect, args.source_notes)
            except ValueError as exc:
                parser.error(str(exc))
            print(json.dumps(result, indent=2, ensure_ascii=False))
            return
        rows = list(library.precedents(args.query))
        if args.json:
            print(json.dumps(rows, indent=2, ensure_ascii=False))
        elif not rows:
            print("No lexical match. Drop --lexical to compare reader problems.")
        else:
            for row in rows:
                print_precedent(row)
        return
    filters: dict[str, list[str]] = {}
    for dim, allowed in VOCAB.items():
        for value in getattr(args, dim):
            tag = value.lower().replace("-", "_").replace(" ", "_")
            tag = INDEX["aliases"].get(dim, {}).get(tag, tag)
            if tag not in allowed:
                parser.error(f"unknown {dim} {value!r}. Choose from {', '.join(allowed)}")
            filters.setdefault(dim, []).append(tag)
    if filters and (args.reference is not None or args.list or args.coverage or args.task):
        parser.error("Use exact tags separately from task, coverage, vocabulary or reference modes.")
    if args.task:
        try:
            result = select(json.loads(args.task.read_text(encoding="utf-8")))
        except (ValueError, OSError) as exc:
            parser.error(str(exc))
        if "comparison" not in result:
            library.attach_examples(result["candidates"], result["task"])
        reuse.guide_task(result)
        if args.discover or args.inspect or args.source_notes:
            try:
                result["discovery"] = discovery.browse(result["task"]["gap"], args.inspect, args.source_notes)
            except ValueError as exc:
                parser.error(str(exc))
            if not args.json:
                print(json.dumps(result["discovery"], indent=2, ensure_ascii=False))
        if not args.json:
            return print_task(result)
    elif args.reference is not None:
        register = read("references")
        rows = [r for r in register["records"]
                if args.reference.casefold() in json.dumps(r, ensure_ascii=False).casefold()]
        components = {r["id"]: [key for key, part in COMPONENTS.items()
                                if part.get("reference") == r["id"]] for r in rows}
        result = {**register, "records": rows, "reusable_components": components}
        if not args.json:
            print(register["license"])
            for row in rows:
                print(f"\n{row['id']}  {row['title']}\n  Audit: {row['audit_locator']}")
                print(f"  {row['lesson']}\n  {row['caution']}")
                view = row["publication_view"]
                for key in components[row["id"]]:
                    part = COMPONENTS[key]
                    print(f"  Component {key} · {part['purpose']} Requires {', '.join(part['inputs'])}.")
                if view:
                    print(f"  Publication viewed: {view['source']}  {view['locator']}\n  {view['visible']}")
                else:
                    print("  Audit transcription only. Resolve the original before using it.")
            return
    elif args.coverage:
        result = coverage()
        if not args.json:
            for group, values in result.items():
                for name, row in values.items():
                    print(group, name, row["level"], *row["patterns"])
            return
    elif args.list:
        result = dict(vocabulary=VOCAB, layer_coordinates=library.load("coordinates"), aliases=INDEX["aliases"], families=INDEX["families"],
                      relations=RELATIONS, inputs=INPUTS)
        if not args.json:
            for dim, values in VOCAB.items():
                print(f"--{dim}  {' '.join(values)}")
            print("Task relations", *RELATIONS)
            print("Task inputs", *INPUTS)
            for family in INDEX["families"]:
                print(f"\n{' / '.join(family['tags'])}\n  {family['use']}\n  {family['avoid']}")
            return
    else:
        result = list(matches(filters))
        if not args.json:
            if not result:
                print("No exact match. Use --coverage to inspect guidance and gaps.")
            for row in result:
                print(row["kind"], row["id"], row["source"])
                print(" ", row.get("focus", ", ".join(row["tags"]["perspective"])))
                print(" ", row["evidence_meaning"], *row["tags"]["evidence"])
                for relation, inputs in row.get("requires", {}).items():
                    print(" ", relation, "requires", *inputs)
                for item in row["feedback"]:
                    print(" ", item["id"], item["lesson"])
            return
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
