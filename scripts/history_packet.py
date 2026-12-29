"""Export prior, first-party examples without giving designers the checkout."""

import json
import re
import subprocess
from functools import lru_cache
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import library, lineage, reuse
    from .discovery import collect
    from .library import ROOT
else:
    import library
    import lineage
    import reuse
    from discovery import collect
    from library import ROOT


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def commit(revision: str) -> str:
    # Archived trials keep the exact revision strings recorded at design time.
    # Public commits have the same trees with privacy-safe authorship.
    if re.fullmatch(r"[0-9a-fA-F]{7,40}", revision):
        aliases = json.loads((ROOT / "learning" / "revisions.json").read_text())
        matches = [new for old, new in aliases.items() if old.startswith(revision.lower())]
        if len(matches) == 1:
            revision = matches[0]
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

    @lru_cache(maxsize=None)
    def artifact(path):
        return git("show", f"{revision}:{path}")

    # Derive holdouts above from the original records, even when their art is withheld.
    released = reuse.screen(records, artifact)
    folder.mkdir()
    catalog = {}
    origins: dict[str, dict] = {}
    for name, row in released.items():
        refs = row["references"]
        if any(
            source["family"] in hidden or atlas.get(ref, {}).get("paper") in hidden
            for ref, source in refs.items()
        ):
            continue
        # Constructed comparisons may have no paper family to withhold above.
        if blocked(name, records[name]["image"], row["reading"], records[name]["details"], row["reuse"]):
            continue
        key = f"E{len(origins) + 1:02}"
        path = row["image"]
        if path:
            (folder / f"{key}.png").write_bytes(artifact(path))
        # Describe the released artifact. Manuscript observations belong to source inspection.
        details = {k: v for k, v in row["details"].items() if k not in ("paper_composition", "paper_text")}
        if control := details.pop("control", None):
            details["control"] = key + "-without.png"
            (folder / details["control"]).write_bytes(artifact(control))
        catalog[key] = dict(reading=row["reading"], reuse=row["reuse"], **details)
        origins[key] = dict(name=name, references=list(refs), image=path, use=row["reuse"]["use"])

    taste = {}
    for row in lineage.owner_preferences():
        if not blocked(row["targets"], row["lesson"], row["applies"], row["exclude"]):
            taste[row["id"]] = {k: row[k] for k in ("lesson", "applies", "exclude")}
    design = library.load("design")
    style = {k: {"academic": design[k]["academic"]} for k in ("type_profiles", "marks", "palettes")}
    style["families"] = {"academic": design["typography"]["families"]["academic"]}
    packet = dict(examples=catalog, preferences=taste, style=style)
    # Use only the tested snapshot's design advice, even when both arms share current safety limits.
    checks = (read("knowledge/relationships.json") or {}).get("reading_checks")
    if checks and not blocked(checks):
        packet["reading_checks"] = checks
    (folder / "index.json").write_text(json.dumps(packet, indent=2, ensure_ascii=False) + "\n")
    return dict(revision=revision, examples=origins, excluded_families=sorted(hidden))
