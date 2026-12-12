"""Navigate rendered assets independently of the evidence-gated task selector."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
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
    if layer == "L1":
        design = load("design")
        return {key: dict(row, image=f"stylebook/{path}/figure.svg", status="rendered")
                for group in ("palettes", "type_profiles") for key, row in design[group].items()
                for path in ["palettes" if group == "palettes" else f"type/{key}"]
                if (ROOT / "stylebook" / path / "figure.svg").is_file()}
    if layer == "atlas":
        return load("inspections")
    rows = load(LAYERS[layer])
    if layer == "L5":
        for key, proof in load("reviews")["examples"].items():
            folder = ROOT / "examples" / key
            if key in rows:
                raise ValueError(f"Duplicate recipe {key}")
            recipe = json.loads((folder / "recipe.json").read_text())
            rows[key] = {**recipe, "purpose": recipe["claim"], "status": proof["state"],
                         "image": f"examples/{key}/figure.svg", **load("index")["recipes"][key]}
    return rows


def search(layer, query, role=None, perspective=None):
    for key, row in catalog(layer).items():
        if query.casefold() not in (key + " " + json.dumps(row, ensure_ascii=False)).casefold():
            continue
        for dim, value in (("role", role), ("perspective", perspective)):
            tags = row.get(dim, [])
            if value and value not in (tags if isinstance(tags, list) else [tags]):
                break
        else:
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


def attach_examples(candidates):
    """Offer visual reading aids only after eligibility and ranking are settled."""
    if not candidates:
        return
    compositions = load("compositions")
    recipes = load("applications")
    micro, primitives = load("micro"), load("primitives")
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
