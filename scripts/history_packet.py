"""Export prior, first-party examples without giving designers the checkout."""

import json
import re
import subprocess
from functools import lru_cache
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .discovery import collect
    from .library import ROOT
else:
    from discovery import collect
    from library import ROOT


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def commit(revision: str) -> str:
    return git("rev-parse", "--verify", "--end-of-options", revision + "^{commit}").decode().strip()


def normalize(value):
    return re.sub(r"[\W_]+", "", value.casefold())


def export_history(folder, revision, exclude):
    """Prepare the coordinator's private pool, never a dump into the design arm."""
    paths = set(git("ls-tree", "-r", "--name-only", revision, "knowledge").decode().splitlines())

    @lru_cache(maxsize=None)
    def read(path):
        if path == "knowledge/relationships.json" and path not in paths:
            return None
        return json.loads(git("show", f"{revision}:{path}"))

    denied = {normalize(s) for s in exclude}
    if not denied or "" in denied:
        raise ValueError("Specify meaningful holdout names")

    def blocked(*fields):
        text = normalize(json.dumps(fields, ensure_ascii=False))
        return any(term in text for term in denied)

    records = collect(read)
    atlas = read("knowledge/inspections.json")
    papers = read("knowledge/paper_roles.json")
    # A source cited by an older study can have a different local ID from
    # the same paper in the newer paper-role inventory. Follow both aliases.
    hidden = {
        entry["paper"] for ref, entry in atlas.items()
        if blocked(ref, entry["paper"], entry.get("source", ""))
    }
    for family, paper in papers.items():
        if blocked(family, paper.get("title", ""), paper.get("url", ""), [item["id"] for item in paper["items"]]):
            hidden.add(family)
    for name, row in records.items():
        for ref, source in row["references"].items():
            family = source["family"]
            paper = atlas.get(ref, {}).get("paper", "")
            if blocked(name, row["image"], ref, family, paper, papers.get(family, {}).get("title", "")):
                hidden.update(filter(None, (family, paper)))

    folder.mkdir()
    catalog = {}
    origins: dict[str, dict] = {}
    for name, row in records.items():
        refs = row["references"]
        if any(
            source["family"] in hidden or atlas.get(ref, {}).get("paper") in hidden
            for ref, source in refs.items()
        ):
            continue
        if blocked(row["reading"], row["details"]):
            continue
        key = f"E{len(origins) + 1:02}"
        path = row["image"]
        (folder / f"{key}.png").write_bytes(git("show", f"{revision}:{path}"))
        catalog[key] = dict(reading=row["reading"], **row["details"])
        origins[key] = dict(name=name, references=list(refs), image=path)

    taste = {}
    for row in read("knowledge/feedback.json")["records"]:
        if (
            row["author"].startswith("owner")
            and row["applies"]
            and not blocked(row["targets"], row["lesson"], row["applies"], row["exclude"])
        ):
            taste[row["id"]] = {k: row[k] for k in ("lesson", "applies", "exclude")}
    design = read("knowledge/design.json")
    # Preserve real project choices without exporting the target manuscript.
    style = {k: design[k] for k in ("type_profiles", "marks", "palettes")}
    style["families"] = design["typography"]["families"]
    packet = dict(examples=catalog, preferences=taste, style=style)
    (folder / "index.json").write_text(json.dumps(packet, indent=2, ensure_ascii=False) + "\n")
    return dict(revision=revision, examples=origins, excluded_families=sorted(hidden))
