"""Look up compatible figure recipes. A match supplies no evidence of efficacy."""
import argparse
import json
from pathlib import Path

KNOWLEDGE = Path(__file__).resolve().parents[1] / "knowledge"


def read(name):
    return json.loads((KNOWLEDGE / name).read_text(encoding="utf-8"))


def matches(index, filters):
    seeds = {r["id"] for r in read("recipes.json")}
    feedback = read("feedback.json")["records"]
    for key in sorted(index["recipes"], key=lambda k: k in seeds):
        tags = index["recipes"][key]
        if not all(set(values) <= set(tags[dim]) for dim, values in filters.items()):
            continue
        path = "knowledge/recipes.json" if key in seeds else f"examples/{key}/recipe.json"
        yield {
            "id": key,
            "source": path,
            "tags": tags,
            "feedback": [r for r in feedback if key in r["recipes"]],
        }


def main():
    index = read("index.json")
    parser = argparse.ArgumentParser(description=__doc__, epilog=(
        "All filters must match. Repeat a flag to require several tags. "
        "Examples appear before planning seeds."
    ))
    parser.add_argument("--list", action="store_true", help="show vocabulary and selection cues")
    parser.add_argument("--reference", metavar="TEXT",
                        help="search the audit register separately by ID, title, object or relation")
    parser.add_argument("--json", action="store_true", help="print machine-readable results")
    for dim in index["vocabulary"]:
        parser.add_argument(f"--{dim}", action="append", default=[], metavar="TAG")
    args = parser.parse_args()

    filters = {}
    for dim, allowed in index["vocabulary"].items():
        for value in getattr(args, dim):
            tag = value.lower().replace("-", "_").replace(" ", "_")
            tag = index["aliases"].get(dim, {}).get(tag, tag)
            if tag not in allowed:
                parser.error(f"unknown {dim} {value!r}. Choose from {', '.join(allowed)}")
            filters.setdefault(dim, []).append(tag)

    if args.reference is not None:
        if filters or args.list:
            parser.error("Search references separately from recipe tags.")
        register = read("references.json")
        rows = [r for r in register["records"]
                if args.reference.casefold() in json.dumps(r, ensure_ascii=False).casefold()]
        if args.json:
            print(json.dumps({**register, "records": rows}, indent=2))
            return
        print(register["license"])
        for row in rows:
            print(f"\n{row['id']}  {row['title']}\n  Audit: {row['audit_locator']}")
            print(f"  {row['lesson']}\n  {row['caution']}")
            view = row["publication_view"]
            if view:
                print(f"  Publication viewed: {view['source']}  {view['locator']}")
                print(f"  {view['visible']}\n  {view['transfer']}\n  {view['limit']}")
            else:
                print("  Audit transcription only. Original raster unavailable here.")
        return

    if args.list:
        if filters:
            parser.error("--list describes all tags. Omit it to filter recipes.")
        if args.json:
            print(json.dumps({k: v for k, v in index.items() if k != "recipes"}, indent=2))
            return
        for dim, tags in index["vocabulary"].items():
            print(f"--{dim}  {' '.join(tags)}")
        for family in index["families"]:
            print(f"\n{' / '.join(family['tags'])}\n  {family['use']}\n  {family['avoid']}")
        return

    results = list(matches(index, filters))
    if args.json:
        print(json.dumps(results, indent=2))
        return
    if not results:
        print("No matching recipe. Check --list for other perspectives and keep evidence limits explicit.")
    for result in results:
        tags = result["tags"]
        print(f"{result['id']}  {result['source']}")
        for dim in ("perspective", "composition", "evidence"):
            print(f"  {dim}  {', '.join(tags[dim])}")
        for item in result["feedback"]:
            print(f"  knowledge/feedback.json  {item['id']}  {item['lesson']}")


if __name__ == "__main__":
    main()
