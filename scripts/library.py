"""Navigate rendered assets independently of the evidence-gated task selector."""
import json
import re
from pathlib import Path
from typing import TYPE_CHECKING

ROOT: Path = Path(__file__).resolve().parents[1]
LAYERS = {"L2": "primitives", "L3": "micro", "L4": "compositions", "L5": "applications"}


def unique(pairs):
    result = {}
    for key, row in pairs:
        if key in result:
            raise ValueError(f"Duplicate library key {key}")
        result[key] = row
    return result


def load(name):
    return json.loads((ROOT / "knowledge" / (name + ".json")).read_text(encoding="utf-8"),
                      object_pairs_hook=unique)


def catalog(layer):
    if layer == "papers":
        return {key: dict(record, purpose=record["division"], locator=record["url"])
                for key, record in load("paper_roles").items()}
    if layer == "L1":
        design = load("design")
        profiles = {key: dict(row, image=f"stylebook/{path}/figure.svg", status="rendered")
                for group in ("palettes", "type_profiles") for key, row in design[group].items()
                for path in ["palettes" if group == "palettes" else f"type/{key}"]
                if (ROOT / "stylebook" / path / "figure.svg").is_file()}
        profiles["academic"] = dict(design["type_profiles"]["academic"],
                                    palette=design["palettes"]["academic"],
                                    marks=design["marks"]["academic"],
                                    faces=design["typography"]["families"]["academic"],
                                    image=load("relationships")["examples"]["translation-probe"]["image"],
                                    status="rendered")
        profiles["legacy"] = dict(design["type_profiles"]["legacy"], image=None, status="archive")
        return profiles
    if layer == "studies":
        return studies()
    if layer == "atlas":
        atlas = load("inspections")
        for key, study in studies().items():
            for ref in study["references"]:
                atlas[ref].setdefault("applications", {})[key] = {
                    k: study[k] for k in ("lesson", "location", "inspection", "image")}
        return atlas
    rows = load(LAYERS[layer])
    if layer == "L5":
        for key, proof in load("reviews")["examples"].items():
            folder = ROOT / "examples" / key
            if key in rows:
                raise ValueError(f"Duplicate recipe {key}")
            recipe = json.loads((folder / "recipe.json").read_text())
            rows[key] = {**recipe, "purpose": recipe["claim"], "status": proof["state"],
                         "image": f"examples/{key}/figure.svg", **load("index")["recipes"][key]}
    if layer in ("L4", "L5"):
        for key, audit in load("maturity")[layer].items():
            rows[key]["baseline_review"] = audit
            if layer == "L5" and audit["status"] == "placed":
                rows[key]["archive"] = rows[key]["image"]
                rows[key]["image"] = f"stylebook/auto/{key}/figure.svg"
        for name, study in studies().items():
            key = study["composition"] if layer == "L4" else name
            if key in rows:
                rows[key]["placed_variant"] = study["source"]
    return rows


def comparison_examples():
    for mark, view in load("comparisons").items():
        if "example" in view:
            route = view["example"]
            example = json.loads((ROOT / route["recipe"]).read_text())
            if example["mark"] != mark or example["composition"] != view["pattern"]:
                raise ValueError(f"Unresolved comparison example for {mark}")
            yield route, example


def placed_views(layer):
    """Expose scene applications without renumbering the archived sketch inventory."""
    rows = catalog(layer)
    for version, item in applied_studies().items():
        if layer in ("studies", "L5"):
            rows[version] = item
        elif layer in ("L2", "L3", "L4"):
            links = {"L2": item["primitives"], "L3": item["micro"], "L4": [item["composition"]]}
            for key in links[layer]:
                rows[key].setdefault("applications", {})[version] = item
    if layer in ("studies", "papers"):
        return rows
    if layer == "L1":
        rows["group-spacing"] = dict(load("groups"), status="rendered",
                                     purpose="Measure text, fractions and padding at placement size.",
                                     image="scenes/readout/detail/figure.svg")
    if layer == "L2":
        rows["text-group"] = dict(load("groups"), status="rendered", source="scripts/groups.py",
                                  purpose="Choose text ownership before its frame.",
                                  image="scenes/readout/grouped/figure.svg")
    if layer == "L3":
        for key, purpose, specimen in (
                ("embedded-formula", "Bind a local formula inside a named module.", "readout/grouped"),
                ("condition-bracket", "Group alternatives without a new computing step.", "readout/light"),
                ("texture-callout", "Anchor tinted lettering over a textured scene.", "rim/relief"),
                ("window-center", "Connect a sample extent to its enlarged center.", "rim/photo")):
            rows[key] = dict(purpose=purpose, image=f"scenes/{specimen}/figure.svg", status="rendered",
                             source=f"scenes/{specimen.split('/')[0]}/review.md")
    if layer in ("L4", "L5"):
        for _, example in comparison_examples():
            key = example["composition" if layer == "L4" else "adapted_from"]
            rows[key].setdefault("applications", {})[example["version"]] = example
    for name, view in load("views").items():
        image = Path(view["image"])
        folder = image.parent.parent
        record = dict(lesson=view["expand"], location=view["image"],
                      inspection=str(folder / "review.md"), image=view["image"])
        if layer == "L5":
            recipe = json.loads((ROOT / folder / "recipe.json").read_text())
            rows.setdefault(view["version"], dict(recipe, image=str(image), status=recipe["state"],
                                                  source=str(folder / "recipe.json")))
            rows[view["version"]].setdefault("applications", {})[name] = record
        keys = view["references"] if layer == "atlas" else view["links"][layer]
        for key in keys:
            rows[key].setdefault("applications", {})[name] = record
    return rows


def applied_studies():
    """Join a reusable decision to its source, scoped comparison and actual example."""
    index = load("relationships")
    views = load("comparisons")
    patterns = load("patterns")
    figures = {item["id"]: (paper["url"], item["locator"])
               for paper in load("paper_roles").values() for item in paper["items"]}
    records = {}
    for version, lesson in index["lessons"].items():
        ref = lesson["reference"]
        source, locator = figures[ref]
        route = index["routes"][ref]
        view = views[lesson["mark"]]
        records[version] = dict(
            lesson, version=version, references=[ref], url=source, locator=locator,
            purpose=route["relationship"], limit=lesson["condition"], evidence_for_claim=False,
            composition=view["pattern"], inspection=route["inspection"],
            inputs=sorted(set(view["requires"]) | set(patterns[view["pattern"]]["requires"])
                          | set(lesson.get("requires", []))),
            graphic=view["graphic"], readings=view["shows"],
            image=route["image"], figure=route["image"])
    return records


def relationship_matches(query, index):
    """Return the matched groups using only the supplied vocabulary and routes."""
    # Keep word boundaries for English and allow unsegmented Chinese questions.
    def tokens(text):
        return " " + " ".join(re.findall(r"[a-z0-9]+|[\u3400-\u9fff]", text.casefold())) + " "

    text = tokens(query)
    hits = {key for key, terms in index["concepts"].items() if any(tokens(t) in text for t in terms)}
    matches = {}
    for key, route in index["routes"].items():
        groups = [group for group in route["any_of"] if set(group) <= hits]
        if groups or query.strip().casefold() == key:
            matches[key] = groups
    return matches


def review_rules():
    if TYPE_CHECKING or __package__:
        from . import reuse
    else:
        import reuse
    return reuse, reuse.by_image()


def precedents(query):
    """Legacy lexical audit only. Agent discovery does not call this matcher."""
    index = load("relationships")
    reuse, rules = review_rules()
    matches = relationship_matches(query, index)
    bindings = applied_studies()
    scenes = load("views")
    for paper, source in load("paper_roles").items():
        for item in source["items"]:
            route = index["routes"].get(item["id"])
            if item["id"] not in matches:
                continue
            groups = matches[item["id"]]
            applicable = [dict(version=key, mark=row["mark"], condition=row["condition"])
                          for key, row in bindings.items() if row["reference"] == item["id"]]
            applicable.extend(dict(version=view["version"], mark=name, condition=view["avoid"])
                              for name, view in scenes.items() if item["id"] in view["references"])
            result = dict(id=item["id"], paper=paper, locator=item["locator"], url=source["url"],
                          applications=applicable, matched=groups, relationship=route["relationship"],
                          limit=item["limits"], image=route["image"], inspection=route["inspection"],
                          evidence_for_claim=False)
            reuse.restrict(result, rules)
            yield result


def search(layer, query, role=None, perspective=None):
    reuse, rules = review_rules()
    links: dict[str, list[dict]] = {}
    if layer == "papers" and query:
        for match in precedents(query):
            links.setdefault(match["paper"], []).append(match)
    for key, row in placed_views(layer).items():
        if key in links:
            row["precedents"] = links[key]
        elif query.casefold() not in (key + " " + json.dumps(row, ensure_ascii=False)).casefold():
            continue
        for dim, value in (("role", role), ("perspective", perspective)):
            tags = row.get(dim, [])
            if value and value not in (tags if isinstance(tags, list) else [tags]):
                break
        else:
            reuse.restrict(row, rules)
            if layer == "L1":
                if key == "academic":
                    row["reuse"] = {"use": "default", "preview": row["reuse"]["use"]}
                else:
                    row["reuse"] = {"use": "archive"}
            else:
                row.setdefault("reuse", {"use": "observation" if layer in ("papers", "atlas") else "structure"})
                if "style" in row:
                    row["historical_style"] = row.pop("style")
            yield dict(row, id=key, layer=layer)


def check_library():
    """Reject broken visual and cross-layer references without grading a figure."""
    primitives, micro, compositions, recipes = (load(n) for n in LAYERS.values())
    components = load("components")
    if any((k in primitives) == (k in micro) for k in components):
        raise ValueError("Every operational component needs exactly one L2 or L3 home")
    if load("patterns").keys() - compositions.keys():
        raise ValueError("Missing L4 mapping")
    coordinates = load("coordinates")
    design = load("design")
    seen = set()
    for table in (primitives, micro, compositions, recipes):
        for key, row in table.items():
            for field in ("purpose", "inputs", "combine", "invariant", "avoid", "image", "provenance"):
                if not row.get(field):
                    raise ValueError(f"Missing {field} for {key}")
            path = ROOT / row["image"]
            if not path.is_file() or path in seen:
                raise ValueError(f"Broken or reused specimen {path}")
            seen.add(path)
    for key, row in micro.items():
        if not row["primitives"] or set(row["primitives"]) - primitives.keys():
            raise ValueError(f"Unresolved primitive in {key}")
    for key, row in compositions.items():
        if not row["micro"] or set(row["micro"]) - micro.keys():
            raise ValueError(f"Unresolved micro-pattern in {key}")
    for dim, vocab in coordinates.items():
        used = {tag for row in compositions.values() for tag in row[dim]}
        if used != vocab.keys() or any(r[dim] not in vocab for r in recipes.values()):
            raise ValueError(f"Unmapped {dim}")
    for key, row in recipes.items():
        if row["composition"] not in compositions:
            raise ValueError(f"Unresolved composition in {key}")
        for name, group in (("palette", "palettes"), ("typography", "type_profiles"),
                            ("strategy", "text_strategies"), ("profile", "profiles")):
            if row["style"][name] not in design[group]:
                raise ValueError(f"Unresolved {name} in {key}")
    seen_figures = set()
    for key, row in load("inspections").items():
        locator = row["pdf_sha256"], str(row["figure"])
        if locator in seen_figures or not all(row[f] for f in (
                "locator", "source", "viewed", "relationship", "composition", "local_detail",
                "text", "transfer", "limit", "artwork", "font_family", "font_size_pt")):
            raise ValueError(f"Duplicate or incomplete reading {key}")
        seen_figures.add(locator)


def attach_examples(candidates, task):
    """Offer visual reading aids only after eligibility and ranking are settled."""
    if not candidates:
        return
    compositions = load("compositions")
    recipes = load("applications")
    micro, primitives = load("micro"), load("primitives")
    examples = list(comparison_examples()) if "comparison" in task else []
    for option in candidates:
        plan = compositions[option["id"]]
        option["visual_guidance"] = {
            "composition": plan["image"],
            "components": {part["component"]: (micro | primitives)[part["component"]]["image"]
                           for part in option["components"]},
            "related_micro": plan["micro"],
            "proposed_recipes": [key for key, row in recipes.items() if row["composition"] == option["id"]],
            "scope": "Inspect the marks and bindings. Verify all new inputs before borrowing any device."
        }
        for route, example in examples:
            draw = option["plan"]
            if (draw["mark"] == example["mark"] and draw["uncertainty"] == route["uncertainty"]
                    and draw["reference"]["kind"] == route["reference"]):
                option["visual_guidance"]["application"] = example
        relevant = list(lessons(option, task))
        if relevant:
            option["visual_guidance"]["studies"] = relevant


def study_record(key):
    folder = ROOT / "studies" / key
    recipe = json.loads((folder / "recipe.json").read_text(encoding="utf-8"), object_pairs_hook=unique)
    return dict(recipe, image=f"studies/{key}/full/figure.svg",
                source=f"studies/{key}/recipe.json", inspection=f"studies/{key}/reference.md")


def studies():
    """The searchable lesson lives alongside the drawing it explains."""
    return {key: study_record(key) for key in load("study_routes")}


def lessons(option, task):
    """Intersect a previously eligible view with the additional needs of a local example."""
    plan = option.get("plan", {})
    if "lesson" in plan:
        yield dict(plan["lesson"], objects=option["fit"]["objects"])
    for key, route in load("study_routes").items():
        overlap = sorted(set(option["fit"]["objects"]) & set(route["objects"]))
        if (option["id"] != route["pattern"] or task["relation"] not in route["relations"]
                or not overlap or set(route["inputs"]) - set(task["inputs"])):
            continue
        row = study_record(key)
        yield dict(version=f"{key}@{row['version']}", objects=overlap, inputs=route["inputs"],
                   lesson=row["lesson"], location=row["location"], condition=route["transfer"],
                   references=row["references"], inspection=row["inspection"], recipe=row["source"],
                   figure=row["image"], evidence_for_claim=False)
