"""Locate one authorized source without opening, copying or redistributing it."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def resolve(key, private_map=None):
    catalog = read(ROOT / "knowledge/references.json")
    rows = {row["id"]: row for row in catalog["records"]}
    if key not in rows:
        raise ValueError("Unknown reference ID")
    row = rows[key]
    result = dict(id=key, title=row["title"], audit_locator=row["audit_locator"],
                  license=catalog["license"], kind="audit_only")
    view = row["publication_view"]
    if private_map is None and view:
        result.update(kind="public_pdf", url=f"{view['source']}#page={view['pdf_page']}",
                      locator=view["locator"], pdf_sha256=view["pdf_sha256"])
    if private_map is not None:
        # A supplied map explicitly requests the original. Do not silently substitute a paper.
        index = Path(private_map).expanduser().resolve(strict=True)
        if index.is_relative_to(ROOT):
            raise ValueError("Keep private maps outside this repository")
        paths = read(index)
        if not isinstance(paths, dict) or not isinstance(paths.get(key), str) or not paths[key]:
            raise ValueError("Missing private mapping for this ID")
        path = (index.parent / Path(paths[key]).expanduser()).resolve(strict=True)
        if path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError("Expected an external local file")
        result.update(kind="private_file", path=str(path))
    return result


def validate():
    rows = read(ROOT / "knowledge/references.json")["records"]
    views = {row["id"]: row["publication_view"] for row in rows}
    if len(views) != len(rows):
        raise ValueError("Duplicate reference ID")
    fields = ("hierarchy", "mark_weight", "semantic_color", "density", "mathematics", "complementarity")
    for key, view in views.items():
        if view is None:
            continue
        url = urlparse(view["source"])
        if (url.scheme != "https" or not url.hostname or url.username or url.fragment
                or not re.fullmatch(r"[0-9a-f]{64}", view["pdf_sha256"])
                or not isinstance(view["pdf_page"], int) or view["pdf_page"] < 1
                or not all(view.get(k) for k in ("authors", "locator", "visible", "confidence", "method", "viewed"))
                or not all(view["composition"].get(k) for k in fields)
                or {"limit", "transfer"}.intersection(view)):
            raise ValueError(f"Invalid publication observation: {key}")
    expected = set()
    for path in (ROOT / "examples").glob("*/recipe.json"):
        recipe = read(path)
        expected.update((recipe["id"], recipe["version"], ref) for ref in recipe["references"])
    for row in read(ROOT / "knowledge/adaptations.json")["records"]:
        link = (row["recipe"], row["version"], row["reference"])
        if (link not in expected or not views.get(row["reference"])
                or not row["transfer"].strip() or not row["limit"].strip()):
            raise ValueError(f"Invalid or duplicate adaptation: {link}")
        expected.remove(link)
    if expected:
        raise ValueError(f"Missing adaptations: {sorted(expected)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference")
    parser.add_argument("--private-map", type=Path, help="authorized user-owned JSON map outside the repo")
    args = parser.parse_args()
    try:
        print(json.dumps(resolve(args.reference, args.private_map), indent=2, ensure_ascii=False))
    except (OSError, RuntimeError):
        parser.error("Private map or mapped asset unavailable")
    except ValueError as error:
        parser.error(str(error))
