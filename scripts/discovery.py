"""Open the same prior work for a live agent and for a filtered historical replay.

The agent compares scientific relationships. No tokenizer, relevance score or
closed vocabulary decides which examples can be requested.
"""

import json
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from . import reuse
    from .library import ROOT
else:
    import reuse
    from library import ROOT


def collect(read):
    """Read a working tree or an immutable snapshot. Never import example code."""
    views = read("knowledge/views.json")
    atlas = read("knowledge/inspections.json")
    papers = read("knowledge/paper_roles.json")
    index = read("knowledge/relationships.json") or {"routes": {}, "lessons": {}}
    sources = {
        item["id"]: dict(family=name, locator=item["locator"], url=paper["url"])
        for name, paper in papers.items()
        for item in paper["items"]
    }
    rows = {}

    def add(name, refs, image, reading, **details):
        if name in rows:
            raise ValueError(f"Duplicate precedent {name}")
        path = Path(image).with_suffix(".png")
        if path.parts[0] not in ("scenes", "learning", "studies") or ".." in path.parts:
            raise ValueError(f"Check image provenance for {name}")
        references = {}
        for ref in refs:
            source = atlas.get(ref, {})
            references[ref] = sources.get(ref) or dict(
                family=source["paper"], locator=source["locator"], url=source["source"]
            )
        rows[name] = dict(
            reading=reading,
            image=str(path),
            references=references,
            details=details,
            evidence_for_claim=False,
        )

    for name, view in views.items():
        refs = view["references"]
        route = index["routes"].get(refs[0], {})
        add(
            name,
            refs,
            view["image"],
            view.get("reading") or route.get("relationship") or view["expand"],
            move=view["expand"],
            needs=view["requires"],
            limit=view["avoid"],
            roles=view["positions"],
            principles=[atlas[r]["transfer"] for r in refs if r in atlas],
        )
    for lesson in index["lessons"].values():
        ref = lesson["reference"]
        route = index["routes"][ref]
        add(
            lesson["mark"],
            [ref],
            route["image"],
            lesson["lesson"],
            **{
                k: lesson[k]
                for k in ("role", "hold", "vary", "location", "condition", "check", "omit", "drawing")
            },
        )
    for key, route in read("knowledge/study_routes.json").items():
        study = read(f"studies/{key}/recipe.json")
        add(
            key,
            study["references"],
            f"studies/{key}/full/figure.png",
            study["claim"],
            move=study["lesson"],
            invariant=study["invariant"],
            location=study["location"],
            condition=route["transfer"],
            limit=study["limit"],
        )
    for name, example in index.get("examples", {}).items():
        ref = example["reference"]
        source = atlas[ref]
        add(name, [ref], example["image"], example["reading"],
            move=index["decisions"][name]["problem"], limit=index["decisions"][name]["breaks"],
            roles=[source["role"]],
            paper_composition=source["composition"], paper_text=source["text"],
            rendered_example=example["rendered_example"])
    for name, pair in index.get("comparisons", {}).items():
        # A locally successful drawing and the same drawing with one operation removed.
        add(name, pair["refs"], pair["image"], pair["reading"],
            rendered_example=pair["example"], move=pair["operation"], combine=pair["compose"],
            remove=pair["control"], limit=pair["breaks"],
            control=str(Path(pair["image"]).with_name("control.png")))
    for name, decision in index.get("decisions", {}).items():
        rows[name]["details"]["decision"] = decision
    return rows


def browse(question, inspect=(), atlas=False):
    """The first call offers reader problems. Later calls resolve the agent's choices."""

    def read(path):
        return json.loads((ROOT / path).read_text(encoding="utf-8"))

    if atlas:
        # Open manuscript work only. An inspection is not redistributed artwork.
        pool = {
            key: dict(reading=row["relationship"], notes=row, reuse={"use": "observation"}, evidence_for_claim=False)
            for key, row in read("knowledge/inspections.json").items()
        }
    else:
        pool = reuse.screen(collect(read))
    checks = read("knowledge/relationships.json").get("reading_checks", {})
    if inspect:
        missing = set(inspect) - pool.keys()
        if missing:
            raise ValueError(f"Unknown precedents {sorted(missing)}")
        policy = read("knowledge/first_draw.json")
        return dict(
            first_drawing=dict(command="python3 scripts/first_draw.py NEW_FOLDER",
                               precedence=policy["shared"]["precedence"],
                               source=policy["source"], compare=policy["composition"],
                               author_defaults=policy["shared"]["defaults"],
                               before_selection=policy["shared"]["review"],
                               review=policy["negative_examples"]),
            reading_checks=checks,
            question=question,
            inspect={key: pool[key] for key in inspect},
            next_step="Transfer only the reviewed features. Logic has no visual template. Paper notes are observations. "
            "Map the invariant and operation. "
            "State what a sentence or the existing figure cannot show. Stop if either is sufficient. "
            "For a new figure compare independent, precedent-led and combined alternatives. Inspect the primary region "
            "alone and removed. Compare style, end result, lost reading and fallback. Protect exact lookup when that is "
            "the primary task. Check evidence separately.",
        )
    return dict(
        question=question,
        reading_checks=checks,
        next_step="Agent: identify the reader's inference, what persists and what changes. "
        "Before inspection write the primary distinction, expected answer and likely error. "
        "Compare the unranked cases by that logic, including a competing explanation. "
        "Request candidates with --inspect ID (repeatable). "
        "Use --source-notes to explore inspected papers separately. Abstain when none apply.",
        collection="paper observations" if atlas else "reviewed precedents",
        reuse={key: record["reuse"]["use"] for key, record in pool.items()},
        unranked={key: record["reading"] for key, record in pool.items()},
    )
