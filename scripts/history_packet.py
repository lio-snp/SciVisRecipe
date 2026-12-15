"""Export prior, first-party examples without giving designers the checkout."""

import json
import re
import subprocess
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .library import ROOT, relationship_matches
else:
    from library import ROOT, relationship_matches


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def commit(revision: str) -> str:
    return git("rev-parse", "--verify", "--end-of-options", revision + "^{commit}").decode().strip()


def normalize(value):
    return re.sub(r"[\W_]+", "", value.casefold())


def export_history(folder, revision, exclude, question):
    """Export a fixed corpus. The coordinator must also check conceptual near copies."""
    paths = set(git("ls-tree", "-r", "--name-only", revision, "knowledge").decode().splitlines())

    def read(key):
        path = f"knowledge/{key}.json"
        return json.loads(git("show", f"{revision}:{path}"))

    views = read("views")
    atlas = read("inspections")
    papers = read("paper_roles")
    index = (
        read("relationships")
        if "knowledge/relationships.json" in paths
        else {"concepts": {}, "routes": {}, "lessons": {}}
    )
    owners = {r["id"]: k for k, p in papers.items() for r in p["items"]}
    lessons = {v["reference"]: v for v in index["lessons"].values()}
    hits = relationship_matches(question, index)
    denied = {normalize(s) for s in exclude}
    if "" in denied:
        raise ValueError("Specify meaningful holdout names")

    def blocked(*fields):
        text = normalize(json.dumps(fields, ensure_ascii=False))
        return any(term in text for term in denied)

    # Treat a case, its paper and sibling figures as a single exposure unit.
    def family(ref):
        return owners.get(ref) or atlas.get(ref, {}).get("paper", ref)

    rows = []
    for name, view in views.items():
        refs = view["references"]
        card = dict(
            roles=view["positions"],
            move=view["expand"],
            limit=view["avoid"],
            needs=view["requires"],
            principles=[atlas[r]["transfer"] for r in refs if r in atlas],
        )
        rows.append((name, refs, view["image"], card))
    for ref, route in index["routes"].items():
        if ref not in lessons:
            continue  # scene readings already have a view
        lesson = lessons[ref]
        card = {
            k: lesson[k]
            for k in (
                "role",
                "lesson",
                "hold",
                "vary",
                "location",
                "condition",
                "check",
                "omit",
                "drawing",
            )
        }
        rows.append((lesson["mark"], [ref], route["image"], card))

    hidden = set()
    for name, refs, image, card in rows:
        for ref in refs:
            if blocked(
                name,
                image,
                ref,
                family(ref),
                atlas.get(ref, {}).get("paper", ""),
                papers.get(family(ref), {}).get("title", ""),
            ):
                hidden.add(family(ref))

    folder.mkdir()
    catalog: dict[str, dict] = {}
    origins, direct = {}, {}
    for name, refs, image, card in rows:
        if any(family(r) in hidden for r in refs) or blocked(card):
            continue
        path = Path(image).with_suffix(".png")
        if path.parts[:1] not in (("scenes",), ("learning",)) or ".." in path.parts:
            raise ValueError(f"Check image provenance for {name}")
        key = f"E{len(catalog) + 1:02}"
        (folder / f"{key}.png").write_bytes(git("show", f"{revision}:{path}"))
        catalog[key] = card
        origins[key] = dict(name=name, references=refs, image=str(path))
        for ref in refs:
            if ref in hits:
                direct[key] = hits[ref]

    # Include only published, scoped owner guidance. Keep its targets for exclusion.
    taste = {}
    for row in read("feedback")["records"]:
        if (
            row["author"].startswith("owner")
            and row["applies"]
            and not blocked(row["targets"], row["lesson"], row["applies"], row["exclude"])
        ):
            taste[row["id"]] = {k: row[k] for k in ("lesson", "applies", "exclude")}
    packet = dict(direct=direct, examples=catalog, preferences=taste)
    (folder / "index.json").write_text(json.dumps(packet, indent=2, ensure_ascii=False) + "\n")
    return dict(revision=revision, examples=origins, direct=direct, excluded_families=sorted(hidden))
