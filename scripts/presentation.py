"""Turn available material and local reading jobs into optional views after ranking."""
import json
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING or __package__:
    from .groups import GROUPS
    from .lineage import feedback_for
else:
    from groups import GROUPS
    from lineage import feedback_for

VIEWS = json.loads((Path(__file__).resolve().parents[1] / "knowledge/views.json").read_text())


def lettering(spec):
    """Recommend one treatment per owner. A caller may compare alternatives."""
    busy = spec["background"] == "textured"
    dense = spec["density"] == "dense"
    options = {
        "module": "panel" if dense or busy else "outline",
        "formula": "tint" if busy else "dashed" if dense else "open",
        "explanation": "tint" if busy else "bracket" if dense else "open",
        "emphasis": "side",
        "callout": "tint" if busy else "open",
        "node": "node",
    }
    return {key: options[key] for key in spec["ownership"]}


def validate(spec):
    if not isinstance(spec, dict) or not all(isinstance(spec.get(k), str) and spec[k].strip()
                                             for k in ("entry", "tension", "basis")):
        raise ValueError("Describe the entry, tension and evidence basis in presentation")
    for key, values in (("materials", {"photo", "field", "surface", "vector", "illustration"}),
                        ("ownership", {*GROUPS["meanings"], "node"})):
        items = spec.get(key)
        if not isinstance(items, list) or not items or any(
                not isinstance(i, str) or i not in values for i in items):
            raise ValueError(f"Choose presentation {key} from {sorted(values)}")
    observables = spec.get("observables", [])
    if not isinstance(observables, list) or any(
            not isinstance(item, str) or not item.strip() for item in observables):
        raise ValueError("Supply presentation observables as a list of available quantities")
    if (spec.get("background") not in ("plain", "textured")
            or spec.get("density") not in ("sparse", "dense")
            or not isinstance(spec.get("placement"), str) or spec["placement"] not in GROUPS["placement"]):
        raise ValueError("Specify background, density and publication placement")


def choose(task, candidates, use_feedback=True):
    """Match by declared materials, available evidence and eligible components only."""
    spec = task["presentation"]
    validate(spec)
    views = []
    for key, view in VIEWS.items():
        if (task["position"] not in view["positions"]
                or ("evidence" in view and task["evidence"] not in view["evidence"])
                or spec["placement"] not in view["placements"]
                or not set(view["materials"]) <= set(spec["materials"])
                or not set(view.get("objects", [])) <= set(task["objects"])
                or not set(view.get("observables", [])) <= set(spec.get("observables", []))
                or not set(view["requires"]) <= set(task["inputs"])):
            continue
        for candidate in candidates:
            if set(view["components"]) <= {p["component"] for p in candidate["components"]}:
                context = dict(task, view=key)
                notes = feedback_for(view["version"], context) if use_feedback else []
                views.append(dict(view=key, via=candidate["id"], expand=view["expand"],
                                  loss=view["avoid"], references=view["references"],
                                  layers=view["links"], version=view["version"],
                                  example=view["image"], checks=[n["lesson"] for n in notes]))
                break
    return dict(entry=spec["entry"], tension=spec["tension"], basis=spec["basis"],
                compress=task.get("known", []), lettering=lettering(spec), views=views,
                scope="Unranked precedents. Inspect sources and verify rights, values and object identities."
                      if views else "No placed precedent matches. Use the eligible plan and inspect fresh sources.")
