"""Resolve placement, scientific role and visual family independently of layout code."""
from copy import deepcopy


def resolve(design, recipe, *, family="legacy", publication="double", identities=None):
    """Return JSON-ready settings. The argument design remains unchanged."""
    profile, layout = recipe["profile"], recipe["layout"]
    rhetoric = design["profiles"][profile]
    if layout not in rhetoric["layouts"]:
        raise ValueError(f"Undeclared layout {layout} for profile {profile}")
    context = design["publication_profiles"][publication]
    style = design["style_families"][family]
    typography = design["typography"]
    if "role_source" in context:
        ranges = typography[context["role_source"]][rhetoric["type_scale"]]
        sizes = {key: pair[1] for key, pair in ranges.items() if pair}
    else:
        sizes = context["role_pt"]
    roles = {}
    for key, size in sizes.items():
        role = typography["roles"][key]
        title = key == "panel_title"
        roles[key] = dict(size_pt=size, weight=style["title_weight"] if title else role["weight"],
                          family=style["title_family"] if title else design["render"]["sans"])
    colors = {**design["colors"], **style["palette"]}
    entities = deepcopy(design["encodings"]["entities"].get(recipe["id"], {}))
    for name, identity in (identities or {}).items():
        if name in entities and identity != entities[name]:
            raise ValueError(f"Paper and local identity conflict: {name}")
        entities[name] = dict(identity)
    for entity in entities.values():
        entity["hex"] = colors[entity["color"]]
    arrows = deepcopy(design["arrows"])
    if "transform_head_pt" in style:
        arrows["transform"]["length_pt"], arrows["transform"]["width_pt"] = style["transform_head_pt"]
    strokes = deepcopy(design["strokes"])
    for stroke in strokes.values():
        stroke["width_pt"] *= style["stroke_factor"]
    fills = deepcopy(design["fills"])
    for fill in fills.values():
        if fill["color"] is not None:
            fill["opacity"] *= style["fill_factor"]
    return dict(recipe=recipe["id"], profile=profile, layout=layout, publication=publication,
                style=family, width_pt=context["width_pt"], dpi=design["render"]["dpi"],
                mathtext=design["render"]["math"], roles=roles, colors=colors, entities=entities,
                strokes=strokes, fills=fills, connectors=arrows,
                states=design["encodings"]["states"], selected=design["markers"]["selected"],
                importance=design["encodings"]["importance"], scales=design["encodings"]["scales"])
